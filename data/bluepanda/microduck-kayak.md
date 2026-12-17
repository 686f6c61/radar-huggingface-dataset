# bluepanda/microduck-kayak

## Resumen

`bluepanda/microduck-kayak` es un controlador de politica neuronal para un robot cuadrupedo-bípedo de 15 servos (Microduck, de Pollen Robotics) que rema en un kayak sin motor dentro de un entorno de simulacion MuJoCo. El modelo no es un LLM ni un modelo generativo de texto: es un grafo ONNX que traduce ordenes de velocidad y giro en consignas de angulo para los 15 servos, combinando trayectorias de palada ajustadas con rampas de consigna, seleccion de fase y patron de palada, realimentacion giroscopica y limites articulares.

El repositorio incluye la escena MuJoCo completa (casco, asiento acolchado, pala de hoja unica, contactos y cargas de agua) y scripts de validacion. La relevancia es acotada: se trata de una demo de investigacion reproducible sobre control de robots con contacto y friccion, no de un modelo de proposito general. El tamano del repositorio es de 0,0 GB segun la ficha de Hugging Face, aunque contiene mallas STL, el fichero `policy.onnx` y un video de replay.

La licencia del repositorio en Hugging Face figura como no disponible, si bien la model card remite a Apache 2.0 para el codigo y a CC BY-NC-SA 4.0 para las mallas y el video renderizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX de control (politica con estado recurrente explicito); no es un transformer ni un LLM |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; memoria fija de 7 elementos) |
| Tipos de cuantizacion | no disponible (tensores float64 en la ejecucion de referencia) |
| Idiomas soportados | no disponible (no aplica; no procesa lenguaje) |
| Licencia | no disponible en la ficha de HF; la model card cita Apache 2.0 para codigo y CC BY-NC-SA 4.0 para mallas y video |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

El controlador es un grafo ONNX con entradas y salidas de tensores unidimensionales float64 que se ejecuta a 50 Hz. Las entradas son `sensors [36]` (direccion "up" en marco del cuerpo, giroscopio en rad/s, 15 posiciones de encoder y 15 velocidades), `command [3]` (velocidad con signo en m/s, yaw en rad/s y angulo de mandibula en radianes) y `memory [7]`. Las salidas son `targets [15]` (consignas de angulo de servo en radianes) y `next_memory [7]` (reloj, velocidad y yaw rampeados, fase, ganancia de palada, correccion de rumbo y tasa de yaw filtrada), ademas de `estimates [3]` (fase, tasa de yaw filtrada e instantanea).

Segun la model card, el grafo combina trayectorias de palada ajustadas con rampas de consigna, seleccion de fase y patron, realimentacion giroscopica, direccionamiento, liberacion de mandibula y limites articulares. Solo cuatro canales del IMU influyen en el grafo: componentes Y y Z de la direccion "up" y de la velocidad angular, en indices 1, 2, 4 y 5. El controlador no recibe pose del barco, velocidad del agua, posicion de la pala, fuerza de agarre, contacto ni seguimiento externo. No se detalla en la informacion disponible el procedimiento de entrenamiento (numero de episodios, algoritmo de RL o ajuste de trayectorias, datos utilizados). El orden articular de las 15 salidas es: yaw, roll y pitch de cadera izquierda, rodilla izquierda, tobillo izquierdo, pitch de cuello, pitch, yaw y roll de cabeza, boca, yaw, roll y pitch de cadera derecha, rodilla derecha y tobillo derecho.

## Capacidades

- Control de locomocion acuatica simulada: genera consignas para 15 servos BAM a partir de ordenes de velocidad (hasta ±0,15 m/s) y de tasa de giro (hasta ±0,10 rad/s).
- Pivotaje en el sitio: a velocidad cero, el pato gira apoyandose en un lado y remando hacia atras con el otro.
- Cambio de patron de palada: a ±0,15 m/s con |yaw| hasta 0,05 rad/s usa dos paladas por lado; a velocidades menores o giros mas cerrados alterna paladas. Los cambios de patron esperan a que la pala cruce la proa.
- Gestion de la mandibula: apertura y cierre del pico para sostener y soltar la pala, con ajuste fino de 5 grados.
- Realimentacion giroscopica: usa cuatro canales del IMU para correccion de rumbo y filtrado de la tasa de yaw.
- Memoria recurrente explicita de 7 elementos que se pasa de un tick al siguiente sin modificar por parte del codigo Python.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Validacion de controladores de robots con contacto: el repositorio permite ejecutar `audit.py` y comparar las 15 consignas aplicadas, la memoria y los diagnosticos durante 300 ticks frente a una ejecucion ONNX directa usando solo los cuatro canales del IMU, lo que sirve para verificar integraciones de simulacion.
- Investigacion en locomocion acuatica simulada: la escena MuJoCo modela volumen desplazado del casco, arrastre y presion sobre paneles sumergidos de la pala, y permite estudiar remada, pivotaje y cambios de patron en agua en calma.
- Pruebas de aislamiento de estado oculto: `evaluate_kayak.py --sweep` ejecuta una prueba de aislamiento de estado oculto, liberacion del pico, una secuencia de inversion de 58 segundos y 36 ensayos cortos, util para comprobar que la memoria recurrente no filtra informacion no permitida.
- Benchmarking de control con restricciones de observabilidad: el controlador funciona sin pose del barco, sin velocidad del agua y sin posicion de la pala, por lo que es un banco de pruebas para politicas que deben operar con observaciones parciales.
- Docencia y demostraciones de robotica: el visor interactivo (teclas de velocidad, yaw, centrado, parada, apertura de pico y pausa) permite mostrar en tiempo real como una politica neuronal gobierna un robot de 15 grados de libertad.
- Regeneracion de material audiovisual: `render.py` permite volver a generar `replay.mp4` (36 segundos, tres simulaciones de 12 segundos) con Pillow 10.1 o superior e imageio-ffmpeg.
- Integracion en pipelines de simulacion en CPU: al ejecutarse en CPU y a 50 Hz con tensores pequenos, el controlador puede incrustarse en bucles de simulacion o en pruebas de regresion sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta mediciones de la simulacion:

| Intervalo | Consigna | Desplazamiento con signo a lo largo del eje del casco | Cambio de rumbo |
|---|---|---:|---:|
| 0–12 s | Pivote a la izquierda a +0,10 rad/s | +0,12 m | +80,4° |
| 12–24 s | Avance a +0,15 m/s, yaw cero | +1,14 m | −19,4° |
| 24–36 s | Marcha atras a −0,15 m/s, yaw cero | −0,87 m | +9,8° |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la model card indica que la escena MuJoCo se ejecuta en CPU.
- GPU recomendadas: no disponible; no se requiere GPU para la ejecucion del controlador.
- Cabe en GPU de consumo: no aplica, el grafo ONNX y la simulacion estan pensados para CPU.
- Visor: requiere pantalla y OpenGL; en macOS debe usarse `mjpython` para el visor. Probado en Windows.
- Opciones de despliegue: ejecucion directa con Python 3.12 y `requirements.txt` (via `uv` o `pip`), con `demo.py` para la prueba sin interfaz y `ride.py` para el visor interactivo; el controlador se ejecuta como grafo ONNX a 50 Hz.
- Latencia y throughput: no disponibles de forma explicita; la unica referencia temporal es la frecuencia de ejecucion de 50 Hz del grafo.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la informacion recibida. Como referencia interna, la model card menciona otros "riding models" de Microduck cuyas ranuras de encoder se conservan por compatibilidad, pero no se ofrecen especificaciones ni resultados de esos modelos.

## Limitaciones y advertencias

- La simulacion no ha sido validada en hardware; los resultados son exclusivamente de MuJoCo.
- Velocidad y yaw son peticiones, no garantias: el kayak puede derivar durante un pivote o una trayectoria recta, y paladas individuales pueden superar una peticion de giro pequena en intervalos cortos.
- El modelo de agua es de agua en calma: integra volumen desplazado del casco y estima arrastre y presion sobre paneles sumergidos de la pala, pero omite olas, estelas, inundacion y natacion tras la eyeccion.
- El controlador no dispone de pose del barco, velocidad del agua, posicion de la pala, fuerza de agarre, contacto ni seguimiento externo; solo cuatro canales del IMU afectan al grafo.
- La orientacion del IMU esta idealizada.
- Riesgo de alucinacion y sesgos: no aplica, al no ser un modelo de lenguaje.
- Licencia: la ficha de Hugging Face indica "no disponible"; la model card remite a Apache 2.0 para el codigo y a CC BY-NC-SA 4.0 para mallas y video, lo que restringe el uso comercial de estos ultimos.
- Los creditos indican que la descripcion del robot, las mallas STL sin modificar, la integracion BAM y las definiciones de servo por articulacion son de Pollen Robotics (repositorio `microduck_rl`), con el XML adaptado para casco, asiento, pala, almohadillas del pico y colisiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bluepanda/microduck-kayak
- Repositorio de origen de Pollen Robotics: https://github.com/pollen-robotics/microduck_rl/tree/5cb94acc14fdaeca0e0e2b20e076b18761db0aaf
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Documentacion de `uv`: https://docs.astral.sh/uv/
