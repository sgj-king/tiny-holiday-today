"""Name a Tiny Holiday for Today - one-line entry.

Writes a single invented tiny holiday to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

LINE = (
    "Pocket Picnic Day: take lunch to the nearest patch of grass — "
    "blanket optional, crumbs mandatory, phone face-down."
)


def main() -> None:
    assert LINE == LINE.strip(), "line must have no surrounding whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
