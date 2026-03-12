from flask import Flask, render_template_string, request
from textblob import TextBlob
from deep_translator import GoogleTranslator  # для перевода с русского на английский

app = Flask(__name__)

html_code = """
<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<title>Интернет магазин </title>
<style>
body { font-family: Arial; background:#f4f4f4; text-align:center; }
header { background:#2c3e50; color:white; padding:20px; font-size:28px; }
.products { display:flex; flex-wrap:wrap; justify-content:center; padding:20px; }
.card { background:white; width:220px; margin:15px; padding:15px; border-radius:10px; box-shadow:0 0 10px rgba(0,0,0,0.1); }
.price { color:green; font-weight:bold; }
button { background:#3498db; color:white; border:none; padding:10px; border-radius:5px; cursor:pointer; margin-top:10px; }
button:hover { background:#2980b9; }
form { margin-top:30px; }
input[type=text] { width:300px; padding:10px; border-radius:5px; border:1px solid #ccc; }
h2 { color:#333; margin-top:20px; }
.cart { margin-top:20px; padding:10px; background:#fff; display:inline-block; border-radius:10px; box-shadow:0 0 10px rgba(0,0,0,0.1);}
</style>
<script>
function addToCart(name, price) {
    let cart = document.getElementById("cart");
    let totalElem = document.getElementById("total");
    let total = parseInt(totalElem.innerText);
    total += parseInt(price);
    totalElem.innerText = total;
    let item = document.createElement("div");
    item.innerText = name + " - " + price + " ₸";
    cart.appendChild(item);
}
</script>
</head>
<body>
<header>Интернет магазин техники </header>

<h2>Магазин товаров</h2>
<div class="products">
{% for product in products %}
<div class="card">
<h3>{{ product.name }}</h3>
<p class="price">{{ product.price }} ₸</p>
<button onclick="addToCart('{{ product.name }}', '{{ product.price }}'); alert('Товар добавлен в корзину')">Купить</button>
</div>
{% endfor %}
</div>

<div class="cart">
<h3>Корзина:</h3>
<div id="cart"></div>
<p>Итог: <span id="total">0</span> ₸</p>
</div>

<h2>ИИ распознаёт эмоции текста</h2>
<form method="POST">
<input type="text" name="user_text" placeholder="Напиши что-то...">
<button type="submit">Определить эмоцию</button>
</form>

{% if emotion %}
<h3>Эмоция текста: {{ emotion }}</h3>
{% endif %}

</body>
</html>
"""

# Список 20 товаров
products = [
{"name":"Смартфон", "price":"150000"},
{"name":"Ноутбук", "price":"320000"},
{"name":"Планшет", "price":"95000"},
{"name":"Наушники", "price":"20000"},
{"name":"Умные часы", "price":"45000"},
{"name":"Клавиатура", "price":"8000"},
{"name":"Монитор", "price":"110000"},
{"name":"Мышь", "price":"7000"},
{"name":"Колонка", "price":"25000"},
{"name":"Вебкамера", "price":"15000"},
{"name":"Power Bank", "price":"12000"},
{"name":"Игровая приставка", "price":"220000"},
{"name":"Телевизор", "price":"300000"},
{"name":"Смарт браслет", "price":"18000"},
{"name":"Фотоаппарат", "price":"90000"},
{"name":"Проектор", "price":"140000"},
{"name":"Наушники Bluetooth", "price":"28000"},
{"name":"Микрофон", "price":"12000"},
{"name":"Роутер", "price":"15000"},
{"name":"Жёсткий диск", "price":"35000"},
]

# Главная страница
@app.route("/", methods=["GET","POST"])
def index():
    emotion = None
    if request.method == "POST":
        text = request.form.get("user_text")
        if text:
            text_en = GoogleTranslator(source='ru', target='en').translate(text)
            blob = TextBlob(text_en)
            polarity = blob.sentiment.polarity
            if polarity > 0.1:
                emotion = "Положительная 😄"
            elif polarity < -0.1:
                emotion = "Отрицательная 😢"
            else:
                emotion = "Нейтральная 😐"
    return render_template_string(html_code, products=products, emotion=emotion)

if __name__ == "__main__":
    app.run(debug=True)