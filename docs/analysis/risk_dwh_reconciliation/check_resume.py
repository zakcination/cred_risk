"""Проверка маршрута продолжения DWH без подключения к БД."""
import re
from pathlib import Path

root = Path(__file__).resolve().parent
errors = []
for name in ("AGENTS.md", "CLAUDE.md", "FINDINGS.md"):
    text = (root / name).read_text(encoding="utf-8")
    if name == "FINDINGS.md":
        match = re.search(r"^## Продолжение работы\n(.*?)(?=^#{2,3} |\Z)", text, re.M | re.S)
        text = match[1] if match else ""
        for label in ("Обновлено", "Решение", "Что уже доказано", "Ближайшее действие", "Когда менять статусы"):
            if not re.search(r"\*\*" + label + r"(?:\.\*\* | )\S", text):
                errors.append(f"{name}: отсутствует поле «{label}»")
        if not re.search(r"\]\([^)]+\.md\)", text):
            errors.append("Нет ссылки на основание решения")
    elif "[FINDINGS.md](FINDINGS.md)" not in text or "Продолжение работы" not in text:
        errors.append(f"{name}: потеряна ссылка на текущий шаг")
    if name == "CLAUDE.md" and re.search(r"^## Следующий шаг", text, re.M):
        errors.append("Дублирующий раздел следующего шага в CLAUDE.md")
    for link in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", text):
        if not link.startswith(("https:", "http:")) and not (root / link).is_file():
            errors.append(f"{name}: отсутствует {link}")
if errors:
    raise SystemExit("\n".join(errors))
print("Разделы и локальные ссылки DWH проверены.")
