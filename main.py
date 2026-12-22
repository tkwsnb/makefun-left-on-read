from pathlib import Path

SETUP = "I left you on read because your message needed a good answer, and I have been workshopping one in the shower for three days"
PUNCHLINE = "the draft is excellent, the delivery is the problem."
ENTRY = "; ".join((SETUP, PUNCHLINE))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
