# bluepanda/microduck-tricycle

## Resumen

`bluepanda/microduck-tricycle` es un controlador de robotica basado en una politica neuronal exportada a ONNX que permite a un robot bípedo de tipo pato (Microduck, de Pollen Robotics) pedalear un triciclo y dirigirlo girando la cabeza mientras sostiene el manillar con el pico. El autor es el usuario `bluepanda` y el artefacto se publica en Hugging Face con pipeline `robotics`, librería `microduck` y un tamaño de repositorio de 0,1 GB.

El modelo no es un LLM ni un modelo de visión-lenguaje: es una politica de control en tiempo real que recibe lecturas de sensores (IMU y encoders de 15 servos) y comandos de alto nivel (velocidad, guiñada y apertura de mandíbula) y devuelve consignas de posición para los 15 actuadores. Su relevancia radica en que demuestra control de cuerpo completo con contacto físico (pedales, silla, pico sobre el manillar) en simulación MuJoCo, con un grafo ONNX autocontenido y reproducible en CPU.

La ficha se basa exclusivamente en la model card y los metadatos disponibles; no se han publicado datos de arquitectura interna de la red, número de parámetros ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control neuronal exportada a ONNX (topologia interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (control en tiempo real a 50 Hz con memoria recurrente de 7 elementos) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX en precision float64) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 para el codigo; mallas y video bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red neuronal (capas, tipo de bloque, número de parámetros) ni el procedimiento de entrenamiento (algoritmo de RL, número de pasos, recompensas). Lo que sí se documenta es la interfaz del grafo ONNX: entrada `sensors[36]` (dirección "up" del tronco, giroscopio, posiciones de 15 servos redondeadas a 4096 pasos por revolución y velocidades redondeadas a 0,024 rad/s), entrada `command[3]` (velocidad con signo en m/s, velocidad de guiñada en rad/s y objetivo de mandíbula en rad) y estado `memory[7]` que debe inicializarse a ceros y realimentarse en cada tick. Las salidas son `targets[15]` en radianes absolutos, `next_memory[7]` y `estimates[3]` (velocidad, tasa de guiñada y fase de pedalada).

El grafo incluye rampas de comandos, regulación de velocidad, precarga de pedales, cinemática inversa y límites articulares, y estimadores ajustados que infieren el movimiento de los pedales y la velocidad usando solo la IMU y los encoders simulados. No entran al controlador mediciones de rueda, horquilla, contacto con el suelo ni pose global. La ejecución es a 50 Hz con vectores float64, y el entorno simulado usa paso físico de 5 ms con subpasos en impactos, modelos de servo BAM con alimentación compartida de 7,4 V y retardos de comando aleatorios de 15 a 30 ms.

## Capacidades

- Control de equilibrio y pedalada de un robot Microduck de 15 servos sobre un triciclo en MuJoCo.
- Seguimiento de comandos de velocidad entre −0,8 y +0,8 m/s y de guiñada entre −1,2 y +1,2 rad/s.
- Control de la mandíbula (apertura y cierre del pico) para sujetar el manillar contra la barra transversal.
- Estimación interna de velocidad, tasa de guiñada y fase del cigüeñal a partir de IMU y encoders.
- Gestión de cinemática inversa, límites articulares, precarga de pedales y rampas de comando dentro del propio grafo ONNX.
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Simulación de control de cuerpo completo en robótica: usar el repositorio como escena MuJoCo reproducible (39 mallas, transmisión de pedales 1,6:1, potencia pasiva deslizante del manillar) para estudiar control con contactos múltiples y restricciones de fricción.
- Integración de politicas ONNX en bucles de control a 50 Hz: el grafo sirve como referencia de interfaz (sensores, comando, memoria recurrente) para desplegar controladores en otros robots o simuladores compatibles.
- Validación de robustez frente a latencia de actuadores: los scripts permiten repetir la secuencia con distintas semillas de retardo de servo (15–30 ms) y comprobar métricas de equilibrio y agarre.
- Investigación en locomoción con contacto: el caso del pato que pedalea y gira con la cabeza permite estudiar acoplamiento entre locomoción y manipulación pasiva.
- Docencia y demostración de robótica: el visor interactivo (`ride.py`) con teclas para cambiar velocidad, guiñada y apertura del pico facilita experimentos guiados en aula o laboratorio.
- Generación de datos sintéticos y videos de evaluación: `demo.py --save ride.npy` y `render.py` permiten regenerar la secuencia de 24 segundos con telemetría superpuesta para análisis o publicación.
- Prototipado de controladores para hardware real: la interfaz de 15 consignas en radianes y la memoria recurrente son un punto de partida para trasladar la politica a un Microduck físico, aunque la model card advierte que los tests no establecen rendimiento en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card sí reporta resultados de prueba cualitativos: la secuencia destacada (semilla 0) dura 24 segundos e incluye avance, marcha atrás, giro a la izquierda, giro a la derecha y frenado; el coseno de verticalidad del tronco se mantuvo en al menos 0,82 y la holgura entre pico y manillar dentro de 5 mm en 8 repeticiones adicionales con semillas de retardo 1–8. El desplazamiento máximo de agarre en la ejecución destacada fue de 0,83 mm. Estas pruebas miden equilibrio y agarre en suelo plano y no establecen precisión de seguimiento ni rendimiento en hardware.

## Requisitos de hardware

- Inferencia en CPU: el simulador y el grafo ONNX están diseñados para ejecutarse en CPU; no se requiere GPU para el controlador.
- GPU: no disponible; no se documenta ningún requisito de aceleración gráfica para la politica.
- Visor interactivo: requiere pantalla y OpenGL; en macOS se usa `mjpython`.
- Entorno: Python 3.12, Git, dependencias de `requirements.txt` (MuJoCo, ONNX Runtime, BAM, entre otras); el renderizado del video requiere Pillow 13.0.0 e imageio-ffmpeg 0.8.2.
- Despliegue: ejecución local con `uv` o `pip`; no se documentan opciones de servidor como vLLM, TGI, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el bucle de control opera a 50 Hz y la simulación a paso de 5 ms.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El repositorio cita como antecedente `microduck_rl` de Pollen Robotics, del que procede la descripción del robot, las mallas STL y la integración con servos BAM, pero no se ofrecen métricas para comparar ambos controladores.

## Limitaciones y advertencias

- La model card no describe la arquitectura interna ni el entrenamiento, por lo que no es posible auditar el comportamiento del controlador a nivel de red.
- Las pruebas de robustez se limitan a suelo plano y a las semillas 1–8 de retardo de servo; no se establece precisión de seguimiento de trayectoria.
- La IMU está idealizada y la geometría de contacto está simplificada; los resultados no garantizan rendimiento en hardware real.
- El controlador espera la geometría y los tiempos de servo exactos de este simulador; trasladarlo a otra plataforma requiere recalibración.
- El triciclo solo tracciona una rueda trasera y la dirección requiere movimiento: un comando de guiñada en reposo no puede girar el vehículo en el sitio.
- La licencia del código es Apache 2.0, pero las mallas y el video renderizado están bajo CC BY-NC-SA 4.0, lo que restringe su uso comercial.
- El repositorio no declara licencia a nivel de metadatos de Hugging Face ("no disponible"), por lo que conviene consultar `LICENSE` y `LICENSE-MODELS.md` antes de reutilizarlo.
- El simulador de navegador estándar no incluye esta escena ni el actuador de mandíbula; es necesario descargar el repositorio completo.
- No hay datos sobre sesgos, alucinación o cobertura idiomática porque no es un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bluepanda/microduck-tricycle
- Video de vista previa: https://huggingface.co/bluepanda/microduck-tricycle/blob/main/replay.mp4
- Assets del escenario: https://huggingface.co/bluepanda/microduck-tricycle/tree/main/assets
- Repositorio `microduck_rl` de Pollen Robotics: https://github.com/pollen-robotics/microduck_rl/tree/5cb94acc14fdaeca0e0e2b20e076b18761db0aaf
- Modelos de servo BAM: https://github.com/Rhoban/bam
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Herramienta `uv`: https://docs.astral.sh/uv/
