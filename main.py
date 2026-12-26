import os
from pathlib import Path


entry_path = Path(__file__).with_name("entry.txt")
entry = entry_path.read_text(encoding="utf-8")
lines = entry.splitlines()
assert len(lines) == 1 and 1 <= len(lines[0]) <= 160

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(lines[0] + "\n", encoding="utf-8")
print(len(lines[0]))
