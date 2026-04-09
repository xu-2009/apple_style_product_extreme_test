from flask import Flask, render_template, request

app = Flask(__name__)

PRODUCT = {
    "name": "Aether One",
    "type": "Premium Intelligent Desktop Core",
    "tagline": "Power, clarity, and intelligence in one iconic device",
    "intro": "Aether One is a high-end intelligent desktop device designed to anchor the future workspace with silent performance, sculpted precision, and an ambient sense of control.",
    "base_price": 2499,
    "starting_price_text": "From $2,499",
    "highlights": [
        {
            "title": "An iconic form",
            "text": "A compact monolithic body shaped to disappear into space while quietly defining it."
        },
        {
            "title": "Intelligence at the center",
            "text": "On-device AI experiences built for fluid work, instant context, and private responsiveness."
        },
        {
            "title": "Performance with restraint",
            "text": "Flagship-class compute and thermal design tuned for quiet, all-day operation."
        },
        {
            "title": "A unified desk ecosystem",
            "text": "Seamlessly connects displays, accessories, storage, and intelligent workflows."
        }
    ]
}

CONFIG_OPTIONS = {
    "finish": {
        "label": "Finish",
        "choices": [
            {"value": "Silver", "price": 0, "description": "Pure, bright, and timeless."},
            {"value": "Space Black", "price": 100, "description": "Deep contrast with understated authority."},
            {"value": "Midnight Blue", "price": 100, "description": "A quiet expression of color and depth."}
        ]
    },
    "processor": {
        "label": "Processor Tier",
        "choices": [
            {"value": "Standard", "price": 0, "description": "Balanced speed for advanced everyday workflows."},
            {"value": "Pro", "price": 500, "description": "More graphics and AI throughput for demanding creation."},
            {"value": "Ultra", "price": 1200, "description": "Maximum-class performance for studio-level workloads."}
        ]
    },
    "memory": {
        "label": "Memory",
        "choices": [
            {"value": "16GB", "price": 0, "description": "Fast and fluid for multitasking."},
            {"value": "32GB", "price": 300, "description": "Expanded headroom for heavy professional apps."},
            {"value": "64GB", "price": 800, "description": "Built for large models, complex scenes, and massive sessions."}
        ]
    },
    "storage": {
        "label": "Storage",
        "choices": [
            {"value": "512GB", "price": 0, "description": "Fast solid-state storage as standard."},
            {"value": "1TB", "price": 250, "description": "More room for creative libraries and projects."},
            {"value": "2TB", "price": 600, "description": "High-capacity local performance storage."}
        ]
    },
    "accessories": {
        "label": "Accessories",
        "choices": [
            {"value": "Wireless Dock", "price": 199, "description": "A refined docking surface for instant desktop continuity."},
            {"value": "Precision Keyboard", "price": 249, "description": "Low-profile tactile control with premium machining."},
            {"value": "Travel Sleeve", "price": 129, "description": "A protective sleeve with tailored structure and finish."}
        ]
    }
}

COMPARE_MODELS = [
    {
        "name": "Aether Mini",
        "performance": "Baseline intelligent compute",
        "display": "Up to 2 displays",
        "ai": "Core contextual assistant",
        "connectivity": "Wi‑Fi 6, Thunderbolt 4",
        "price": "$1,699"
    },
    {
        "name": "Aether Studio",
        "performance": "Previous-gen pro architecture",
        "display": "Up to 3 displays",
        "ai": "Creative acceleration suite",
        "connectivity": "Wi‑Fi 6E, Thunderbolt 4",
        "price": "$2,199"
    },
    {
        "name": "Aether One",
        "performance": "Next-gen adaptive compute engine",
        "display": "Up to 4 displays, 8K support",
        "ai": "Private on-device intelligence system",
        "connectivity": "Wi‑Fi 7, Thunderbolt 5, UWB",
        "price": "$2,499"
    }
]

def money(value):
    return f"${value:,.0f}"

def calculate_configuration(form_data):
    base = PRODUCT["base_price"]
    total = base

    selected = {
        "Finish": form_data.get("finish", "Silver"),
        "Processor Tier": form_data.get("processor", "Standard"),
        "Memory": form_data.get("memory", "16GB"),
        "Storage": form_data.get("storage", "512GB"),
    }

    accessories = form_data.getlist("accessories")
    if accessories:
        selected["Accessories"] = ", ".join(accessories)
    else:
        selected["Accessories"] = "None"

    for key in ["finish", "processor", "memory", "storage"]:
        current = form_data.get(key)
        for choice in CONFIG_OPTIONS[key]["choices"]:
            if choice["value"] == current:
                total += choice["price"]

    for accessory in accessories:
        for choice in CONFIG_OPTIONS["accessories"]["choices"]:
            if choice["value"] == accessory:
                total += choice["price"]

    shipping = "Free Express Delivery"
    return {
        "product": PRODUCT["name"],
        "selected": selected,
        "subtotal": money(total),
        "shipping": shipping,
        "total": money(total)
    }

@app.route("/")
def index():
    return render_template("index.html", product=PRODUCT)

@app.route("/product")
def product():
    return render_template("product.html", product=PRODUCT)

@app.route("/design")
def design():
    return render_template("design.html", product=PRODUCT)

@app.route("/performance")
def performance():
    return render_template("performance.html", product=PRODUCT)

@app.route("/compare")
def compare():
    return render_template("compare.html", product=PRODUCT, models=COMPARE_MODELS)

@app.route("/about")
def about():
    return render_template("about.html", product=PRODUCT)

@app.route("/configure")
def configure():
    return render_template(
        "configure.html",
        product=PRODUCT,
        options=CONFIG_OPTIONS,
        base_price=money(PRODUCT["base_price"])
    )

@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    form_data = request.form if request.method == "POST" else request.args
    summary = calculate_configuration(form_data)
    success = False

    if request.method == "POST":
        success = True

    return render_template(
        "checkout.html",
        product=PRODUCT,
        summary=summary,
        success=success
    )

if __name__ == "__main__":
    app.run(debug=True)