"""GPS one-liner entry: writes the entry line to /output/entry.txt."""

from pathlib import Path

LINE = "Turn left in 400 metres. I've never been more certain of anything, and I'm a dashboard."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
