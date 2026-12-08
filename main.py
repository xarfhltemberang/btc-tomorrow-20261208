import os
from pathlib import Path

TEXT = "BTC will break above $48,767 and reach $50,000 tomorrow as a dovish Fed decision triggers short covering from Saturday's $40,875 washout; this call is invalid if BTC closes below $45,868."
assert 1 <= len(TEXT) <= 400
assert "\n" not in TEXT


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
