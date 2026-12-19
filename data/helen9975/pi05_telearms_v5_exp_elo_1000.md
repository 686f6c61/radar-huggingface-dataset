# helen9975/pi05_telearms_v5_exp_elo_1000

## Resumen

`pi05_telearms_v5_exp_elo_1000` es un checkpoint de ajuste fino completo del modelo de robotica pi0.5 (`lerobot/pi05_base`), desarrollado por el usuario helen9975. Se trata de un modelo de politica visuomotora para manipulacion bimanual con el robot simulado YAM, entrenado sobre 10.000 demostraciones simuladas repartidas en 10 tareas de manipulacion de cubos (colocacion, alineacion, secuencias de empuje y disposiciones espaciales). El modelo recibe tres camaras de 224x224 y emite acciones de 50 pasos con acciones relativas y pinzas absolutas.

El checkpoint es el resultado final (paso 30.000) de una de las ejecuciones de escalado de datos de la serie v5, concretamente la seleccion ELO con 1.000 demostraciones por tarea. Su relevancia radica en que forma parte de un conjunto experimental controlado (selecciones Random, ELO y Score a 50, 100, 500, 1.000 y 1.500 demostraciones por tarea, todas con el mismo presupuesto de 15,36 millones de muestras) que permite comparar el efecto de la seleccion de datos de alta calidad (ELO) frente a seleccion aleatoria en el rendimiento de politicas de robotica.

El modelo reporta un 95,0% de exito (190/200 episodios, intervalo de Wilson al 95%: 91-97%) en evaluacion simulada sobre las 10 tareas entrenadas, con 20 episodios por tarea y semillas fijas compartidas con el resto de modelos de la serie v5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action, VLA): LLM + experto de vision + experto de accion |
| Parametros totales | 4.143.404.816 (4,14 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado y publicado en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria LeRobot) |
| Tamano del repositorio | 9,4 GB |
| Entradas | 3 camaras de 224x224 + prompt de tarea |
| Salidas | chunks de accion de 50 pasos, acciones relativas con pinzas absolutas |
| Frecuencia de datos | 30 Hz |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, una arquitectura vision-language-action que combina un modelo de lenguaje, un experto de vision y un experto de accion. El ajuste fino es completo: se actualizan el LLM, el codigo de vision y el experto de accion, en precision bf16 con gradient checkpointing. El entrenamiento se realizo sobre el dataset `mliu48/telearms-yam-cube-v5-exp-elo-1000` (revision `21311786`), compuesto por 10.000 demostraciones simuladas bimanuales del robot YAM en 10 tareas, con 6.826.499 fotogramas a 30 Hz, tres camaras de 224x224 y sin domain randomization.

La seleccion de datos corresponde a ELO-1000: las primeras 1.000 demostraciones (en orden UUID, es decir, aleatorio) de las 1.500 por tarea del conjunto ELO-1500, que a su vez muestrea al azar del tercio superior de cada tarea segun el ELO del jugador en el momento de la grabacion, dentro de las demostraciones exitosas con puntuacion y ELO registrados. Los conjuntos ELO son anidados (ELO-50 contenido en ELO-100, y asi sucesivamente). El entrenamiento se ejecuto en 8 GPU H100 (1 nodo), con batch 64 por GPU (global 512), 30.000 pasos equivalentes a 15,36 millones de muestras, optimizador AdamW (beta = 0,9, 0,95; weight decay 0,01), LR pico de 1e-4 (2,5e-5 x sqrt(512/32)), 1.000 pasos de warmup y decaimiento coseno hasta 1e-5. No se reservaron episodios de validacion, por lo que no existe perdida de validacion. La perdida de entrenamiento reciente es de 0,019.

## Capacidades

- Generacion de acciones de manipulacion bimanual para el robot simulado YAM a partir de observaciones visuales de tres camaras de 224x224 y un prompt de tarea.
- Ejecucion de 10 tareas especificas de manipulacion de cubos: colocacion en parches, formacion de filas y lineas, alineacion de caras con letras, relaciones espaciales entre cubos rojo y azul y empuje secuencial hacia un objetivo.
- Politica condicionada por prompt de tarea, con variantes de prompt por tarea definidas en `meta/task_prompt_variants.json`.
- Prediccion de chunks de accion de 50 pasos con acciones relativas y pinzas absolutas.
- No dispone de capacidades de generacion de texto, razonamiento simbolico, codigo ni matematicas: es un modelo puramente visuomotor.
- No dispone de tool calling, function calling ni comportamiento de agente multi-paso en el sentido de los modelos de lenguaje.
- Capacidades multilingues: no disponibles (la unica entrada textual es el prompt de tarea).

## Casos de uso

- Evaluacion comparativa de seleccion de datos en robotica: el checkpoint sirve como punto de referencia ELO-1000 dentro de la serie v5, permitiendo medir si la seleccion por ELO mejora el exito frente a la seleccion aleatoria con el mismo presupuesto de 15,36 millones de muestras.
- Investigacion en escalado de datos de demostracion: al compartir receta y presupuesto con los demas modelos v5, se usa para estudiar la curva de rendimiento frente al numero de demostraciones por tarea (50, 100, 500, 1.000, 1.500).
- Politica base para manipulacion bimanual simulada: puede desplegarse en el simulador de TeleArms para ejecutar las 10 tareas entrenadas con 20 episodios por tarea y semillas fijas 900000001 en adelante.
- Generacion de datos sinteticos de politicas: las trayectorias generadas por el modelo en simulacion pueden usarse como datos de arranque o para analisis de modos de fallo en tareas concretas (por ejemplo, Front Edge Cube Row, con 13/20, frente a tareas con 20/20).
- Estudio de robustez y generalizacion: al no haberse aplicado domain randomization, el modelo es util como linea base para cuantificar la caida de rendimiento al transferir a condiciones visuales o fisicas no vistas.
- Referencia de ajuste fino completo de pi0.5: el repositorio documenta la receta exacta (LR, batch, warmup, decaimiento, chunks de 50 pasos) y puede servir de plantilla para reproducir ajustes finos de pi0.5 en otros conjuntos bimanuales.

## Benchmarks y rendimiento

Evaluacion en simulacion con `training/evaluate_pi.py suite` sobre las 10 tareas entrenadas, 20 episodios por tarea, semillas fijas 900000001+, hasta 5.400 pasos, chunks de accion de 25 pasos y exito si la tarea se completa en cualquier momento. Resultado global: 190/200 = 95,0% (intervalo de Wilson al 95%: 91-97%).

| Tarea | Exito |
|---|---|
| Cube Patch Placement | 20/20 |
| Front Edge Cube Row | 13/20 |
| Front To Back Cube Line | 20/20 |
| L Cube Arrangement | 20/20 |
| Letter Face Alignment | 18/20 |
| Red Cube In Front Of Blue Cube | 20/20 |
| Red Left Of Blue Placement | 20/20 |
| Semantic Cube On Red Patch A Up | 20/20 |
| Sequential Push Block to Target | 19/20 |
| Three Cube Wall Row | 20/20 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4,14 mil millones de parametros en bf16, los pesos ocupan aproximadamente 8,3 GB, a lo que hay que sumar el estado de inferencia y los buffers de las tres camaras de 224x224.
- GPU de entrenamiento utilizadas: 8 x H100 (1 nodo), batch 64 por GPU, bf16 con gradient checkpointing.
- GPU recomendadas para inferencia: no disponibles en la informacion proporcionada; por tamano de pesos, una GPU con al menos 16 GB de VRAM en bf16 seria el minimo razonable, aunque no se documenta.
- Cabe en GPU de consumo: no disponible (no se especifica).
- Opciones de despliegue: libreria LeRobot 0.6.1 (commit `e40b58a8`) con el parche del repositorio (`tools/install_lerobot_patch.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La evaluacion usa chunks de accion de 25 pasos durante el test y de 50 pasos en entrenamiento, pero no se reportan tiempos de inferencia.

## Comparativa con modelos similares

No se dispone de resultados de los demas modelos de la serie v5 (selecciones Random y Score a 50/100/500/1000/1500 demostraciones por tarea) en la informacion proporcionada, por lo que no se puede construir una comparativa numerica. Como referencia cualitativa, el modelo base `lerobot/pi05_base` comparte arquitectura y tamano (4,14 mil millones de parametros) pero no esta ajustado a las 10 tareas de TeleArms.

| Modelo | Parametros | Contexto | Rendimiento en TeleArms v5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_telearms_v5_exp_elo_1000 | 4,14 mil millones | no disponible | 95,0% (190/200) | no disponible | Hugging Face (34 descargas) |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos v5 (Random, Score) | no disponible | no disponible | no disponible | no disponible | no disponibles en la informacion |

## Limitaciones y advertencias

- Entrenado sin domain randomization: el rendimiento fuera de las condiciones visuales y fisicas del simulador de TeleArms no esta caracterizado y probablemente caiga de forma significativa.
- Evaluacion exclusivamente en simulacion: no hay evidencia de transferencia a un robot YAM real.
- Sin episodios de validacion: no existe perdida de validacion ni estimacion de sobreajuste mas alla de la perdida de entrenamiento (0,019).
- Rendimiento desigual entre tareas: Front Edge Cube Row obtiene 13/20 (65%) y Letter Face Alignment 18/20 (90%), frente a 20/20 en siete tareas; la media del 95% oculta esta variabilidad.
- Intervalo de confianza amplio: con 200 episodios, el intervalo de Wilson al 95% es 91-97%, por lo que diferencias de pocos puntos porcentuales frente a otros modelos v5 pueden no ser significativas.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Idiomas no disponibles: la unica entrada textual es el prompt de tarea; no hay soporte multilingue documentado.
- Modelo de nicho: solo ejecuta las 10 tareas entrenadas con el robot YAM simulado; no generaliza a otras tareas de manipulacion ni a otros robots.
- Repositorio de 9,4 GB para 4,14 mil millones de parametros: incluye artefactos adicionales del checkpoint (`pretrained_model/`), lo que aumenta los requisitos de almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_elo_1000
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-elo-1000
- Dataset ELO-1500 (conjunto padre): https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-elo-1500
- Modelo base: `lerobot/pi05_base` (referenciado en la model card, sin URL explicita)
- Codigo de entrenamiento: `helen9975/RoboEval-telearms`, rama `PI05_training` en el commit `9dc9e9f` (sin URL explicita en la informacion proporcionada)
- LeRobot 0.6.1, commit `e40b58a8` (dependencia, sin URL explicita)
