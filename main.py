from http.server import HTTPServer, BaseHTTPRequestHandler

class PizzaApp(BaseHTTPRequestHandler):

    def do_GET(self):
        html = """
        <html>
        <head>
        <title>Pizza Delivery</title>
        <style>
        body {
            font-family: Arial;
            text-align: center;
            background-color: #fff8ee;
        }
        h1 {
            color: darkred;
            margin-top: 60px;
        }
        button {
            background-color: darkred;
            color: white;
            padding: 12px 25px;
            border: none;
            cursor: pointer;
        }
        .pizzas {
            display: flex;
            justify-content: center;
            gap: 70px;
            margin-top: 50px;
        }
        .pizza {
            padding: 20px;
            background: white;
            border-radius: 10px;
        }
        </style>
        </head>

        <body>
        <h1>Fresh Pizza Delivery Hot & Fast</h1>

        <button>Order Now</button>

        <h2>Our Popular Pizzas</h2>

        <div class="pizzas">

        <div class="pizza">
        <h3>Margherita</h3>
        <h3>$9.99</h3>
        <button>Order</button>
        </div>

        <div class="pizza">
        <h3>Pepperoni</h3>
        <h3>$12.99</h3>
        <button>Order</button>
        </div>

        <div class="pizza">
        <h3>Veggie Supreme</h3>
        <h3>$11.49</h3>
        <button>Order</button>
        </div>

        </div>
        </body>
        </html>
        """

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(html.encode())

server = HTTPServer(("0.0.0.0", 8080), PizzaApp)
print("Pizza Application Running...")
server.serve_forever()
