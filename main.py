"""Write the honest Restart Required popup line to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Restart required. This update moves the Settings icon two pixels left "
    "and cannot wait until after your thesis defense. Two pixels. "
    "National emergency."
)


def main() -> None:
    os.umask(0o022)
    out_dir = Path("/output")
    if not out_dir.is_dir():
        out_dir = Path(__file__).resolve().parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    try:
        os.chmod(entry, 0o644)
    except PermissionError:
        pass


if __name__ == "__main__":
    main()
