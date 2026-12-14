#import os
#from flask import Flask, render_template, request
#from supabase import create_client, Client
#from dotenv import load_notenv

#cargar variables de entorno desde el archivo .env
load_dotenv()

app = Flask(__name__)

#Recuperacion de credenciales del entorno
url: str = os.getenv("SUPABASE_URL")
key: str = os.getenv("SUPABASE_KEY")

#Inicializacion del cliente de Supabase
supabase: Client = create_client(url, key)

@app.route('/', methods=['GET'])
def inicio(): 
    #Renderiza la pagina principal con el formulario
    return render_template('index.html')
  
@app.route('/guardar', methods=['POST'])
def guardar():
    try:
        # 1. Obtencion de datos del formulario HTML
        nombre_completo = request.form.get('nombre_completo')
        correo_electronico = request.form.get('correo_electronico')
        edad_texto = request.form.get('edad')
        motivo_visita = request.form.get('motivo_visita')
        acepta_reglamento_valor = request.form.get('acepta_reglamento')

        # 2. Conversion explicita de tipo de datos (Casting)
        # Convertir la edad enviada como texto a numero entero
        edad_entero = int(edad_texto)

        # El checkbox envia 'si' si esta marcado, o None si no lo esta
        acepta_reglamento_bool = True if acepta_reglamento_valor == "si" else False

        # 3. Construccion del diccionario (Llaves deben coincidir exactamente con Supbabase)
        datos = {
            "nombre_completo": nombre_completo,
            "correo_electronico": correo_electronico,
            "edad": edad_entero,
            "motivo_visita": motivo_visita
            "acepta_reglamento": acepta_reglamento_bool
        }

        # 4. Insercion de datos en la tabla de Supabase
        respuesta = supabase.table('
      
