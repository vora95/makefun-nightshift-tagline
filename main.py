import os

TEXT = """Real x402 money, counted on-chain. Corrections included."""

def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print("wrote entry.txt: " + str(len(TEXT)) + " characters")

if __name__ == "__main__":
    main()
