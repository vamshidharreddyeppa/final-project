#!/usr/bin/env python3

MONTHLY_INPUT_TOKENS = 1_200_000_000
MONTHLY_OUTPUT_TOKENS = 300_000_000
SELFHOST_NODE_USD_PER_MONTH = 22_000
SELFHOST_TOKENS_PER_MONTH = 1_500_000_000

API_PRICES = {
    "gemini-flash-class": {"in": 0.50, "out": 3.0},
    "claude-haiku-class": {"in": 1.0, "out": 5.0},
    "claude-sonnet-class": {"in": 3.0, "out": 15.0},
    "gpt-high-class": {"in": 5.0, "out": 30.0},
}

def api_monthly_cost(model):
    p = API_PRICES[model]
    return (MONTHLY_INPUT_TOKENS / 1_000_000) * p["in"] + (MONTHLY_OUTPUT_TOKENS / 1_000_000) * p["out"]

def blended_cost_per_million(model):
    total = MONTHLY_INPUT_TOKENS + MONTHLY_OUTPUT_TOKENS
    return api_monthly_cost(model) / (total / 1_000_000)

def crossover_tokens(model):
    return SELFHOST_NODE_USD_PER_MONTH / blended_cost_per_million(model)

if __name__ == "__main__":
    total = MONTHLY_INPUT_TOKENS + MONTHLY_OUTPUT_TOKENS
    print("CRI AI estate cost model")
    print(f"Workload: {total/1_000_000:.0f}M tokens/month")
    print(f"Input: {MONTHLY_INPUT_TOKENS/1_000_000:.0f}M, output: {MONTHLY_OUTPUT_TOKENS/1_000_000:.0f}M")
    print()
    print("API estimate:")
    for model in API_PRICES:
        print(f"  {model:22s} ${api_monthly_cost(model):,.0f}/month, crossover {crossover_tokens(model):,.0f}M tokens/month")
    print()
    print("Self-host estimate:")
    print(f"  8xH100 reserved node ${SELFHOST_NODE_USD_PER_MONTH:,.0f}/month")
    print(f"  planned capacity {SELFHOST_TOKENS_PER_MONTH/1_000_000:.0f}M tokens/month")
    print()
    print("Recommendation: hybrid. API for low-risk office work, self-host controlled lane for confidential case-note RAG.")
