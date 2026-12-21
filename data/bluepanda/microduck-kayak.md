# bluepanda/microduck-kayak

## Resumen

Microduck kayak es un controlador de politica neuronal para un robot bípedo de 15 servos (Microduck, de Pollen Robotics) que rema en un kayak simulado. El repositorio, publicado por el usuario bluepanda, contiene el grafo ONNX que genera las consignas de articulación a partir de las lecturas de una IMU y de las ordenes de velocidad y giro del operador, junto con la escena MuJoCo que modela el casco, el asiento, la pala y las fuerzas del agua.

El modelo no es un modelo de lenguaje ni un transformer: es un controlador reactivo de 50 Hz con estado interno de 7 dimensiones que combina trayectorias de palada ajustadas, rampas de consigna, selección de patrón de remada, retroalimentación giroscópica y limites articulares. Resuelve el problema de mantener al robot sobre una superficie flotante sin motor, donde el contacto y la fricción sujetan al pasajero y a la pala, y donde la embarcación puede derivar durante un giro o una recta.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de control de cuerpo completo en simulación para robótica de bajo coste, con un pipeline de validación (auditoría del ONNX, pruebas de aislamiento de estado oculto, secuencia de inversión de 58 s y 36 ensayos cortos) y una licencia mixta que conviene revisar antes de reutilizar los mallas o el video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Controlador de politica neuronal en ONNX con estado recurrente (memoria de 7 dimensiones); no es un transformer ni un modelo de lenguaje |
| Parametros totales | no disponible (el repositorio ocupa 0,1 GB, pero no se desglosa el numero de parametros del grafo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; el estado interno se limita a 7 valores de memoria y 36 canales de sensores por tick |
| Tipos de cuantizacion | no disponible; el grafo se ejecuta en float64 a 50 Hz |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible en los metadatos de Hugging Face; la model card cita Apache 2.0 para el codigo y CC BY-NC-SA 4.0 para mallas y video |
| Formato de pesos | ONNX (policy.onnx); escena MuJoCo en XML con mallas STL |

## Arquitectura y entrenamiento

El controlador es un grafo ONNX que se ejecuta a 50 Hz con tensores float64 unidimensionales. Recibe 36 canales de sensores (dirección "arriba" en el marco del cuerpo, giroscopio en rad/s, 15 posiciones de encoder y 15 velocidades), 3 canales de orden (velocidad con signo en m/s, giro en rad/s y ángulo de mandíbula en radianes) y 7 valores de memoria previa; devuelve 15 consignas de ángulo para los servos y 7 valores de memoria siguiente. La memoria almacena reloj, velocidad y giro rampeados, fase, ganancia de palada, corrección de rumbo y velocidad de giro filtrada.

Solo cuatro canales de IMU afectan al grafo: las componentes Y y Z de la dirección "arriba" y de la velocidad angular, en los índices 1, 2, 4 y 5. La orientación de la IMU es idealizada y los slots de encoder se conservan por compatibilidad con otros modelos de monta. El controlador no recibe pose del barco, velocidad del agua, posición de la pala, fuerza de agarre, contacto ni seguimiento externo. El orden de articulaciones es: cadera izquierda (giro, roll, pitch), rodilla izquierda, tobillo izquierdo, cuello pitch, cabeza (pitch, yaw, roll), boca, y las equivalentes derechas.

No se detalla en la información disponible el procedimiento de entrenamiento (número de episodios, algoritmo de optimización, datos de demostración ni si hubo ajuste por refuerzo). La model card describe el controlador como una combinación de trayectorias de palada ajustadas con rampas de consigna, selección de fase y patrón, retroalimentación giroscópica, dirección, liberación de mandíbula y límites articulares. El entorno MuJoCo integra volumen desplazado del casco y estima arrastre y presión sobre los paneles sumergidos de la pala.

## Capacidades

- Control de cuerpo completo de un robot de 15 servos en una tarea de remada con pala de una sola hoja.
- Seguimiento de consignas de velocidad con signo (hasta ±0,15 m/s) y de velocidad de giro (hasta ±0,10 rad/s).
- Pivote en el sitio a velocidad cero, alternando paladas a un lado y paladas hacia atrás al otro.
- Remada simétrica a ±0,15 m/s con giro de hasta 0,05 rad/s (dos paladas por lado) y patrones alternos a velocidades menores o giros más cerrados.
- Cambio de patrón sincronizado con el cruce de la pala por la proa.
- Retroalimentación giroscópica para corrección de rumbo y filtrado de la velocidad de giro.
- Control de mandíbula y apertura/cierre del pico para sujetar o soltar la pala.
- Detección de liberación de la pala y reinicio del estado tras soltarla.
- No dispone de visión, audio, generación de texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Validación de controladores de cuerpo completo en simulación: el repositorio permite ejecutar `audit.py` para comparar las 15 consignas aplicadas, la memoria y los diagnósticos durante 300 ticks frente a una ejecución directa del ONNX usando solo los cuatro canales de IMU, lo que sirve como test de regresión antes de portar la política a otro runtime.
- Investigación en locomoción sobre superficies flotantes: la escena MuJoCo modela flotabilidad, arrastre, par restaurador y casco seco, de modo que se puede estudiar cómo el contacto y la fricción sujetan al pasajero y a la pala sin motor ni propulsión externa.
- Pruebas de robustez de políticas reactivas: `evaluate_kayak.py --sweep` ejecuta el test de aislamiento de estado oculto, la liberación del pico, una secuencia de inversión de 58 segundos y 36 ensayos cortos, útil para medir deriva y seguimiento de consigna en condiciones controladas.
- Desarrollo de controladores para robots bípedos de bajo coste: el orden de 15 articulaciones y el formato de sensores (IMU idealizada más encoders) sirven de plantilla para adaptar la política a otros montajes de Microduck.
- Docencia y demostraciones de robótica: el visor interactivo con teclas para ajustar velocidad, giro, centrado de dirección, parada, apertura del pico y ángulo de mandíbula permite mostrar en tiempo real cómo cambia el patrón de palada con la consigna.
- Integración en pipelines de simulación a gran escala: al ejecutarse en CPU y a 50 Hz con un grafo ONNX pequeño, se puede lanzar en paralelo en servidores sin GPU para barridos de parámetros de la escena (masa del casco, fricción del asiento, cargas de agua).
- Generación de material audiovisual reproducible: `render.py` regenera el replay de 36 segundos con Pillow 10.1 o superior e imageio-ffmpeg, útil para documentar resultados de control sin depender de hardware físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card sí incluye medidas de la propia simulación para una ejecución continua de 36 segundos:

| Tramo | Consigna | Desplazamiento con signo en el eje del casco | Cambio de rumbo |
|---|---|---:|---:|
| 0–12 s | Pivote a la izquierda a +0,10 rad/s | +0,12 m | +80,4° |
| 12–24 s | Avance a +0,15 m/s, guiñada cero | +1,26 m | −1,7° |
| 24–36 s | Marcha atrás a −0,15 m/s, guiñada cero | −0,30 m | −14,8° |

Durante la inversión, el barco planea hacia delante antes de que la pala venza su inercia. La auditoría de 300 ticks con solo los cuatro canales de IMU coincidió exactamente con la ejecución directa del ONNX.

## Requisitos de hardware

- Inferencia en CPU: la escena MuJoCo y el grafo ONNX están diseñados para ejecutarse en CPU; no se especifica VRAM porque no se requiere GPU.
- GPU recomendadas: no aplica; el visor necesita pantalla y OpenGL, y en macOS se debe usar `mjpython` para el visor.
- Cabe en cualquier equipo de consumo: el repositorio completo ocupa 0,1 GB y las dependencias se instalan con `requirements.txt` en Python 3.12.
- Opciones de despliegue: ejecución directa con `uv` o `pip` (`demo.py` para el test sin ventana, `ride.py` para el visor), y ejecución del grafo `policy.onnx` en cualquier runtime compatible con ONNX a 50 Hz con tensores float64 unidimensionales.
- Latencia y throughput: no disponibles de forma explícita; la frecuencia de control es de 50 Hz (un tick cada 20 ms) y la validación cubre 300 ticks.
- Entorno probado: Windows; en macOS el visor requiere `mjpython`. Se necesita Git, Python 3.12 y `uv` (o un entorno virtual con `pip`).

## Comparativa con modelos similares

| Modelo | Tipo | Articulaciones | Contexto / estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bluepanda/microduck-kayak | Controlador ONNX para MuJoCo | 15 servos | Memoria de 7 valores, 36 sensores | No disponible en metadatos; Apache 2.0 y CC BY-NC-SA 4.0 citadas en la model card | Hugging Face, 28 descargas, 3 likes |
| microduck_rl (Pollen Robotics) | Descripción del robot y definiciones de servo | 15 servos | No aplica | Apache 2.0 (según créditos) | GitHub |
| Escena estándar de Microduck en navegador | Escena de navegador | 15 servos | No aplica | No disponible | No disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a tipo de artefacto, articulaciones, estado interno y licencia.

## Limitaciones y advertencias

- La simulación no se ha validado en hardware; todas las medidas proceden de un entorno MuJoCo empaquetado.
- Velocidad y giro son peticiones, no garantías: el kayak puede derivar durante un pivote o una recta, y paladas individuales pueden superar una petición de giro pequeña en intervalos cortos.
- El modelo de agua es de aguas tranquilas: integra volumen desplazado del casco y estima arrastre y presión sobre los paneles sumergidos de la pala, pero omite olas, estelas, inundación y natación tras una eyección.
- El controlador no tiene pose del barco, velocidad del agua, posición de la pala, fuerza de agarre, contacto ni seguimiento externo; solo cuatro canales de IMU afectan al grafo y la orientación de la IMU es idealizada.
- Los slots de encoder se conservan por compatibilidad con otros modelos de monta, lo que puede inducir a error si se asume que todos los canales son usados por la política.
- La licencia no está declarada en los metadatos de Hugging Face; la model card indica Apache 2.0 para el código y CC BY-NC-SA 4.0 para mallas y video, lo que restringe el uso comercial de estos últimos.
- La escena estándar de Microduck en navegador no incluye el kayak, las cargas de agua ni la pala; es necesario descargar el repositorio completo para reproducir los resultados.
- El visor requiere pantalla y OpenGL, y en macOS exige `mjpython`; el modo sin ventana (`demo.py`) es la alternativa para entornos headless.
- No hay información sobre sesgos, idiomas ni alucinación porque el artefacto no es un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bluepanda/microduck-kayak
- Replay de 36 segundos: https://huggingface.co/bluepanda/microduck-kayak/blob/main/replay.mp4
- Grafo del controlador: https://huggingface.co/bluepanda/microduck-kayak/blob/main/policy.onnx
- Créditos de microduck_rl (Pollen Robotics): https://github.com/pollen-robotics/microduck_rl/tree/5cb94acc14fdaeca0e0e2b20e076b18761db0aaf
- Licencia Apache 2.0 citada: https://huggingface.co/bluepanda/microduck-kayak/blob/main/LICENSE
- Términos de mallas citados: https://huggingface.co/bluepanda/microduck-kayak/blob/main/LICENSE-MODELS.md
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Herramienta uv: https://docs.astral.sh/uv/
