from flask import Flask, render_template, request

app = Flask(__name__)
@app.route("/")
def index():
    return render_template("index.html")

PRECIO_TARRO = 9000

@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        edad = int(request.form.get("edad", 0))
        cantidad = int(request.form.get("cantidad", 0))

        total_sin_descuento = cantidad * PRECIO_TARRO

        if edad > 30:
            porcentaje_descuento = 0.25
        elif 18 <= edad <= 30:
            porcentaje_descuento = 0.15
        else:
            porcentaje_descuento = 0.0

        monto_descuento = int(round(total_sin_descuento * porcentaje_descuento))
        total_a_pagar = total_sin_descuento - monto_descuento

        resultado = {
            "nombre": nombre,
            "total_sin_descuento": total_sin_descuento,
            "monto_descuento": monto_descuento,
            "total_a_pagar": total_a_pagar,
        }

    return render_template("ejercicio1.html", resultado=resultado)

#Ejercicio 2
USUARIOS = {
    "juan": {
        "password": "admin",
        "mensaje": "Bienvenido administrador juan",
    },
    "pepe": {
        "password": "user",
        "mensaje": "Bienvenido usuario pepe",
    },
}

@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None
    es_valido = False

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        contrasena = request.form.get("contrasena", "")

        usuario_data = USUARIOS.get(nombre)

        if usuario_data and usuario_data["password"] == contrasena:
            mensaje = usuario_data["mensaje"]
            es_valido = True
        else:
            mensaje = "Usuario o contraseña incorrectos."
            es_valido = False

    return render_template(
        "ejercicio2.html",
        mensaje=mensaje,
        es_valido=es_valido,
    )

if __name__ == "__main__":
    app.run(debug=True)











