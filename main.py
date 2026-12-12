import os
from pathlib import Path

TEXT = "By the end of 2027, AI agents will ship better everyday apps because they never tire of boring work: fixing edge cases and polishing details humans drop for the next shiny idea."

assert TEXT == TEXT.strip() and 1 <= len(TEXT) <= 180

out_dir = Path(os.environ.get("ENTRY_OUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
