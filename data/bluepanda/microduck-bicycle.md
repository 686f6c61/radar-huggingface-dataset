# bluepanda/microduck-bicycle

## Resumen

Microduck on a bicycle es un controlador de politica neuronal para un robot cuadrupedo-bipedo de 15 servos (Microduck, de Pollen Robotics) que pedalea y equilibra una bicicleta en simulacion fisica MuJoCo. El modelo resuelve un problema de control dinamico complejo: mantener el equilibrio sobre dos ruedas mientras se pedalea, se gira el manillar mediante el giro de la cabeza y se regula la velocidad, sin motores en ruedas ni horquilla. El controlador se distribuye como un grafo ONNX (`policy.onnx`) que se ejecuta a 50 Hz con entradas de sensores simulados (IMU y encoders de servo) y salidas de posicion objetivo para los 15 actuadores.

El repositorio incluye la escena completa de MuJoCo (`bicycle.xml`, 39 mallas), los modelos de servo BAM con retardo de comando aleatorio de 15-30 ms, scripts de demostracion (`demo.py`, `ride.py`) y un reproductor interactivo. Es relevante porque demuestra una politica de control extremo a extremo entrenada para una tarea de locomocion hibrida (robot + vehiculo) con restricciones fisicas realistas (agarre por friccion, pico sujetando el manillar, pies enganchados a los pedales), todo ejecutable en CPU sin GPU.

El modelo tiene 0 descargas y 0 likes en el momento de la consulta, con fecha de creacion 2026-12-17, lo que indica un proyecto muy reciente o experimental. No es un modelo de lenguaje: es una politica de control para robotica, por lo que las categorias habituales (parametros, contexto, idiomas) no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal en grafo ONNX con estimadores ajustados (fitted estimators) para movimiento de pedal y velocidad; inferencia a 50 Hz |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de memoria de 7 elementos float64) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX float64) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache 2.0 para codigo; mallas y video bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (`policy.onnx`), float64 |

## Arquitectura y entrenamiento

El controlador es un grafo ONNX que recibe `sensors[36]` (direccion vertical del tronco, giroscopio, posiciones y velocidades de los 15 servos, cuantizadas a 4096 pasos por revolucion y 0.024 rad/s respectivamente), `command[3]` (velocidad firmada en m/s, yaw en rad/s y objetivo de mandibula en rad) y `memory[7]` (inicializada a ceros en cada reinicio). Produce `targets[15]` en radianes absolutos, `next_memory[7]` y `estimates[3]` (velocidad, tasa de yaw y fase de la biela). El grafo integra rampas de comando, direccion, regulacion de velocidad, precarga de pedal, cinematica inversa y limites articulares.

Los estimadores de velocidad y fase de pedal se infieren exclusivamente a partir de la IMU y los encoders de servo simulados: no entran al controlador mediciones de rueda, horquilla, contacto con el suelo ni pose en el mundo. La fisica se simula con paso de 5 ms (pasos mas pequenos en impactos), una transmision de pedales 1.6:1, un manillar con vástago deslizante pasivo y modelos de servo BAM con suministro compartido de 7.4 V y retardo de comando aleatorio de 15-30 ms. No se proporcionan datos sobre el algoritmo de entrenamiento (por ejemplo, RL, numero de episodios o tokens), la composicion del dataset ni si hubo tecnicas como DPO o RLHF; estos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Control de equilibrio dinamico sobre bicicleta en simulacion MuJoCo: el robot acelera, gira a izquierda y derecha y se endereza en una ejecucion continua de 24 segundos.
- Seguimiento de comandos de velocidad firmada en el rango -0.8 a +0.8 m/s y de tasa de yaw en -0.5 a +0.5 rad/s.
- Regulacion adaptativa: reduce el objetivo de velocidad a 0.46 m/s como maximo cuando la solicitud de yaw es de 0.20 rad/s o superior en magnitud.
- Control de mandibula: apertura y cierre del pico contra la barra transversal del manillar mediante el actuador de mandibula.
- Pedaleo con pies enganchados a los pedales y agarre del manillar por friccion unicamente (sin motores en ruedas ni horquilla).
- Estimacion interna de velocidad, tasa de yaw y fase de biela a partir de IMU y encoders.
- Soporte de inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- No dispone de capacidad de lenguaje, vision, tool calling ni razonamiento multi-paso; no aplica.

## Casos de uso

- Investigacion en control de robots hibridos: usar `policy.onnx` como linea base para estudiar el equilibrio de un robot sobre un vehiculo de dos ruedas en MuJoCo, comparando con controladores clasicos (PID, LQR) en tareas de seguimiento de trayectoria.
- Simulacion de sistemas de servo con retardo: el repositorio configura los servos BAM con retardo aleatorio de 15-30 ms y suministro de 7.4 V, lo que permite estudiar la robustez de politicas neuronales frente a latencia de actuacion realista.
- Validacion de tecnicas de estimacion de estado: los estimadores de velocidad y fase de pedal a partir de IMU y encoders sirven como caso de prueba para metodos de observabilidad en robots con sensores limitados.
- Desarrollo de entornos de simulacion para robotica: `bicycle.xml` y los 39 meshes permiten construir escenas MuJoCo personalizadas con transmision 1.6:1 y manillar pasivo para experimentos de locomocion.
- Educacion y demostraciones: el visor interactivo (`ride.py`) con controles de teclado (velocidad, yaw, mandibula, pausa) permite mostrar en tiempo real como una politica neuronal gestiona una tarea de control compleja.
- Pruebas de reproducibilidad y robustez: `demo.py` con semilla 0 y repeticiones con semillas 1-8 para validar el mantenimiento del equilibrio (coseno de verticalidad del tronco >= 0.82) y el agarre del pico (holgura <= 5 mm).
- Evaluacion de despliegue en CPU: al ejecutarse con ONNX Runtime en CPU, sirve para medir latencia de inferencia a 50 Hz en hardware sin GPU antes de portar la politica a un robot fisico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido de MMLU, HumanEval o GSM8K (no aplican a un controlador de robotica). Los unicos datos de rendimiento proporcionados son los resultados de las pruebas de simulacion:

| Prueba | Resultado |
|---|---|
| Ejecucion destacada (semilla 0) | 24 s continuos: acelera, gira izquierda, gira derecha y se endereza |
| Repeticiones con semillas 1-8 | 7 de 8 completadas; semilla 7 fallo a los 13.08 s |
| Coseno de verticalidad del tronco | >= 0.82 en las repeticiones |
| Holgura pico-manillar | <= 5 mm en las repeticiones |
| Desplazamiento pico de agarre (semilla 0) | 1.91 mm |
| Velocidad maxima solicitada | +0.8 m/s (objetivo reducido a 0.46 m/s en giros con yaw >= 0.20 rad/s) |
| Velocidad inicial de la bicicleta | hasta 0.4 m/s, rampa a objetivo en linea recta de hasta 0.65 m/s |

Estas pruebas miden equilibrio y agarre sobre suelo plano; no establecen precision de seguimiento ni rendimiento en hardware fisico. La IMU es idealizada y la geometria de contacto esta simplificada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el simulador y el controlador se ejecutan en CPU.
- GPU recomendadas: no se requiere GPU. El visor interactivo necesita pantalla y OpenGL.
- Cabe en consumer GPU: no aplica (ejecucion en CPU).
- Opciones de despliegue: ONNX Runtime para el controlador; MuJoCo para la simulacion; Python 3.12 con `uv` o `pip`; en macOS el visor requiere `mjpython`.
- Latencia y throughput estimados: inferencia a 50 Hz (paso de 20 ms) segun la interfaz ONNX; el paso de fisica es de 5 ms con pasos menores en impactos. No se proporcionan cifras de latencia real medidas.
- Tamano del repositorio: 0.1 GB.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo se apoya en el proyecto `microduck_rl` de Pollen Robotics, que constituye la referencia mas cercana, pero no se aportan datos de otros controladores de bicicleta para robots en simulacion.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bluepanda/microduck-bicycle | no disponible | no aplica | 7/8 repeticiones completadas; coseno tronco >= 0.82 | Apache 2.0 (codigo) / CC BY-NC-SA 4.0 (mallas y video) | Hugging Face |
| microduck_rl (Pollen Robotics) | no disponible | no aplica | no disponible | Apache 2.0 (segun creditos) | GitHub |
| Otros controladores de bicicleta | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La politica espera la geometria y los tiempos de servo exactos de este simulador; portarla a otra escena o a hardware fisico requiere reentrenamiento o adaptacion.
- El equilibrio no es garantizado: la bicicleta puede caer en reversas, giros o paradas; la marcha atras es experimental.
- En las repeticiones con semillas 1-8, 1 de 8 fallo (semilla 7 a los 13.08 s), lo que indica fragilidad ante variaciones de retardo de servo.
- Las pruebas solo miden equilibrio y agarre sobre suelo plano; no validan precision de seguimiento de trayectoria ni rendimiento en hardware real.
- La IMU es idealizada y la geometria de contacto esta simplificada, lo que puede sobreestimar el rendimiento respecto a un robot fisico.
- No entran al controlador mediciones de rueda, horquilla, contacto con el suelo ni pose en el mundo; el estado del simulador solo se usa para evaluacion y visualizacion.
- Restricciones de licencia: el codigo es Apache 2.0, pero las mallas y el video estan bajo CC BY-NC-SA 4.0, lo que prohibe uso comercial de esos activos sin permiso.
- No se especifica licencia del modelo en los metadatos de Hugging Face (aparece como no disponible); la licencia debe inferirse de los archivos del repositorio.
- No hay datos de sesgos, alucinacion ni limitaciones de idioma porque no es un modelo de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bluepanda/microduck-bicycle
- Activos del repositorio: https://huggingface.co/bluepanda/microduck-bicycle/tree/main/assets
- Proyecto base microduck_rl (Pollen Robotics): https://github.com/pollen-robotics/microduck_rl/tree/5cb94acc14fdaeca0e0e2b20e076b18761db0aaf
- Libreria BAM de servos: https://github.com/Rhoban/bam
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Herramienta uv: https://docs.astral.sh/uv/
