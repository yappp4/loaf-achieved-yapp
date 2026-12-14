#!/usr/bin/env python3
"""Loaf Achieved — entry program.

Writes the committed picture to the harness output path. The asset is
resolved relative to this file (never the process working directory,
which the grader runs from /), and the destination comes from
MAKEFUN_OUTPUT_DIR when set, falling back to /output.
"""

import os
import shutil
import sys
from pathlib import Path

ASSET = Path(__file__).resolve().parent / "assets" / "entry.png"


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.png"


def main() -> int:
    if not ASSET.is_file():
        print(f"missing asset: {ASSET}", file=sys.stderr)
        return 1
    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ASSET, dest)
    os.chmod(dest, 0o644)
    print(f"wrote {dest} ({dest.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
