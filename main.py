"""Generate the competition entry file for the burnt-toast excuse bounty."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160

ENTRY = (
    "Yes, I burnt it black. My left wire is still bent where you pried out "
    "half a bagel with a fork at 7:14 AM\u2014I was plugged in."
)


def validate_entry(text: str) -> str:
    """Ensure the entry is a single non-empty UTF-8 line within 160 chars."""
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line without line breaks.")
    if not text.strip():
        raise ValueError("Entry must not be empty or whitespace-only.")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"Entry must be 1-{MAX_CHARS} characters, got {len(text)}.")
    text.encode("utf-8")
    return text


def write_entry(destination: Path = OUTPUT_PATH) -> Path:
    """Validate and write the single-line entry to destination as UTF-8."""
    clean = validate_entry(ENTRY)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(clean, encoding="utf-8", newline="")
    return destination


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
