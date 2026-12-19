# helen9975/pi05_telearms_v5_exp_elo_500

## Resumen

`pi05_telearms_v5_exp_elo_500` es un checkpoint de robótica basado en π₀.₅ (`lerobot/pi05_base`), un modelo de visión-lenguaje-acción (VLA) para control de robots manipuladores, desarrollado por el usuario `helen9975` en el contexto del proyecto RoboEval-telearms. Concretamente, es un fine-tune completo del modelo base sobre el dataset `mliu48/telearms-yam-cube-v5-exp-elo-500`, compuesto por 5.000 demostraciones simuladas de 10 tareas de manipulación bimanual con robots YAM (3.414.293 frames a 30 Hz, tres cámaras de 224×224, sin domain randomization).

El modelo resuelve el problema de generar acciones de control robótico a partir de observaciones visuales y una instrucción en lenguaje natural, y su relevancia radica en que forma parte de un estudio sistemático de escalado de datos (selección Random, Elo y Score a 50/100/500/1000/1500 demostraciones por tarea) con una receta de entrenamiento idéntica y un presupuesto fijo de 15,36 millones de muestras, lo que permite comparar directamente el efecto de la cantidad y calidad de datos. En la evaluación en simulación sobre las 10 tareas entrenadas alcanza un 95,0% de éxito (190/200 episodios; intervalo de Wilson al 95%: 91-97%).

El checkpoint final corresponde al paso 30.000 y tiene 4.143.404.816 parámetros según los metadatos del Hub, con un tamaño de repositorio de 9,4 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) π₀.₅; transformer con experto de acción (LLM + visión + action expert) |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica como contexto de texto; usa chunks de acción de 50 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint en bf16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (instrucciones en inglés en el dataset; no se especifican idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de π₀.₅ (`lerobot/pi05_base`), un VLA que combina un backbone de lenguaje y visión con un experto de acción que produce secuencias de acciones. El fine-tune actualiza LLM, visión y experto de acción en bf16 con gradient checkpointing. Las acciones se representan como chunks de 50 pasos durante el entrenamiento, con acciones relativas y grippers absolutos; en evaluación se usan chunks de 25 pasos. Se aplican variantes de prompt por tarea (`meta/task_prompt_variants.json`).

Datos de entrenamiento: 5.000 demostraciones simuladas bimanuales YAM de 10 tareas, 3.414.293 frames a 30 Hz, tres cámaras de 224×224, sin domain randomization. La selección ELO-500 toma las primeras 500 demostraciones por tarea en orden UUID (aleatorio) del conjunto ELO-1500, que a su vez muestrea 1.500 demostraciones por tarea del tercio superior por ELO del jugador en el momento de la grabación, dentro de las demostraciones exitosas con puntuación y ELO. Los conjuntos ELO son anidados (ELO-50 ⊂ ELO-100 ⊂ ... ⊂ ELO-1500).

Receta de entrenamiento: 8 × H100 (1 nodo), batch 64/GPU (global 512), 30.000 pasos = 15,36 millones de muestras (el checkpoint ha visto las 15,36M), AdamW (β = 0,9 / 0,95, weight decay 0,01), LR pico 1e-4 (2,5e-5 × sqrt(512/32)), 1.000 pasos de warmup y decaimiento coseno hasta 1e-5 en 30.000 pasos. Pérdida reciente de entrenamiento: 0,013. No se reservaron episodios de validación, por lo que no hay pérdida de validación. Código: `helen9975/RoboEval-telearms`, rama `PI05_training` @ `9dc9e9f` con cambios locales (protecciones NaN, corrección de logging PyAV para velocidad de carga de datos, mínimo de episodios por tarea configurable), LeRobot 0.6.1 @ `e40b58a8` con el parche del repositorio (`tools/install_lerobot_patch.py`).

## Capacidades

- Generación de acciones robóticas de manipulación bimanual a partir de observaciones visuales (tres cámaras de 224×224) y una instrucción en lenguaje natural.
- Ejecución de 10 tareas simuladas de colocación y apilado de cubos: Cube Patch Placement, Front Edge Cube Row, Front To Back Cube Line, L Cube Arrangement, Letter Face Alignment, Red Cube In Front Of Blue Cube, Red Left Of Blue Placement, Semantic Cube On Red Patch A Up, Sequential Push Block to Target y Three Cube Wall Row.
- Planificación de secuencias de acción en chunks (50 pasos en entrenamiento, 25 en evaluación), lo que implica razonamiento multi-paso sobre la tarea.
- Comprensión de instrucciones semánticas y espaciales ("red cube in front of blue cube", "red left of blue placement").
- Soporte de variantes de prompt por tarea mediante `meta/task_prompt_variants.json`.
- No se documentan capacidades de tool calling, function calling, agentes de texto, visión general, audio ni modo de razonamiento textual; el modelo está especializado en control robótico.

## Casos de uso

- Control de robots bimanuales YAM en simulación: el modelo recibe las tres cámaras de 224×224 y la instrucción de la tarea y emite chunks de acción de 25 pasos, adecuado para entornos simulados con las mismas condiciones de entrenamiento (sin domain randomization).
- Investigación sobre escalado de datos en robótica: al compartir receta y presupuesto de 15,36M muestras con las variantes Random, Elo y Score a 50/100/500/1000/1500 demostraciones por tarea, permite comparar el efecto de la selección de datos sobre el éxito en las 10 tareas.
- Evaluación reproducible de políticas VLA: el protocolo de evaluación usa semillas fijas (900000001+) y las mismas escenas para todos los modelos del experimento v5, hasta 5.400 pasos por episodio, lo que facilita la comparación entre checkpoints.
- Tareas de manipulación de cubos con restricciones espaciales: colocación relativa ("red left of blue"), alineación de caras con letras o construcción de filas y muros de cubos, útiles como banco de pruebas de precisión espacial.
- Tareas secuenciales de empuje: "Sequential Push Block to Target" requiere planificación multi-paso, para lo que el modelo genera secuencias de acciones en chunks.
- Base para fine-tuning posterior en robótica: al ser un fine-tune completo de π₀.₅ en formato safetensors y librería LeRobot, puede reutilizarse como punto de partida para nuevos datasets de manipulación bimanual.
- Referencia de línea base en benchmarks de simulación: el 95,0% de éxito (190/200) con intervalo de Wilson 91-97% sirve como cota de comparación para políticas entrenadas con menos datos o con selección distinta.

## Benchmarks y rendimiento

Evaluación en simulación con `training/evaluate_pi.py suite` sobre las 10 tareas entrenadas, 20 episodios por tarea (semillas fijas 900000001+, mismas escenas para todos los modelos del experimento v5), hasta 5.400 pasos, chunks de acción de 25 pasos, éxito si la tarea se completa en cualquier momento.

| Tarea | Éxito |
|---|---|
| Cube Patch Placement | 19/20 |
| Front Edge Cube Row | 15/20 |
| Front To Back Cube Line | 19/20 |
| L Cube Arrangement | 19/20 |
| Letter Face Alignment | 19/20 |
| Red Cube In Front Of Blue Cube | 20/20 |
| Red Left Of Blue Placement | 20/20 |
| Semantic Cube On Red Patch A Up | 19/20 |
| Sequential Push Block to Target | 20/20 |
| Three Cube Wall Row | 20/20 |
| **Total** | **190/200 = 95,0%** (IC Wilson 95%: 91-97%) |

Pérdida reciente de entrenamiento: 0,013. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es de texto general sino de control robótico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el checkpoint tiene 4.143.404.816 parámetros en bf16 (aproximadamente 8,3 GB solo de pesos) y el repositorio ocupa 9,4 GB; la VRAM real dependerá de la cuantización y del runtime.
- GPU recomendadas: no se especifican para inferencia. El entrenamiento se realizó con 8 × H100 (1 nodo), batch 64/GPU, bf16 y gradient checkpointing.
- Cabe en GPU de consumo: no disponible; no se documenta ningún despliegue en GPU consumer.
- Opciones de despliegue: librería `lerobot` (LeRobot 0.6.1 @ `e40b58a8` con el parche `tools/install_lerobot_patch.py`); el script de evaluación es `training/evaluate_pi.py suite` del repositorio `helen9975/RoboEval-telearms`, rama `PI05_training`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación permite hasta 5.400 pasos por episodio con chunks de acción de 25 pasos, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / acción | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `helen9975/pi05_telearms_v5_exp_elo_500` | 4.143.404.816 | Chunks de 50 pasos (entrenamiento) / 25 (evaluación) | 190/200 = 95,0% en 10 tareas simuladas | no disponible | Hugging Face (39 descargas, 0 likes) |
| `lerobot/pi05_base` (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado como base del fine-tune) |
| Variantes v5 Random / Elo / Score (50/100/1000/1500 demos por tarea) | misma receta y presupuesto (15,36M muestras) | mismas condiciones de evaluación | no disponible en la información proporcionada | no disponible | mismo repositorio del autor (no se listan enlaces concretos) |

El modelo base π₀.₅ y las demás variantes del experimento v5 son los comparables naturales; no se dispone de sus métricas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente en simulación y sin domain randomization: el rendimiento fuera de las condiciones de entrenamiento (robots reales, iluminación, cámaras o texturas distintas) no está evaluado y previsiblemente degradará.
- Especializado en 10 tareas concretas de cubos con robots YAM bimanuales; no es un modelo generalista de texto, visión ni robótica.
- No se reservaron episodios de validación, por lo que no hay pérdida de validación y el 95,0% procede de evaluación en simulación con escenas fijas compartidas entre modelos del experimento.
- La evaluación usa 20 episodios por tarea; el intervalo de Wilson (91-97%) refleja la incertidumbre de la muestra.
- Licencia no disponible: no puede asumirse uso comercial sin confirmación del autor.
- Idiomas no disponibles: las instrucciones del dataset están en inglés y no se documenta soporte multilingüe.
- Sesgos conocidos y riesgo de alucinación en el sentido de texto no aplican directamente, pero sí el riesgo de generalización limitada a las tareas y escenas del dataset.
- El repositorio ocupa 9,4 GB y el checkpoint tiene 4.143.404.816 parámetros, lo que exige recursos de GPU considerables; no se documentan opciones de cuantización.
- Requiere LeRobot 0.6.1 con un parche específico (`tools/install_lerobot_patch.py`) y cambios locales del autor, lo que añade fricción a la reproducibilidad.
- El modelo tiene 39 descargas y 0 likes: es un checkpoint de investigación con validación externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_elo_500
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-elo-500
- Dataset ELO-1500 (origen de la selección): https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-elo-1500
- Modelo base π₀.₅: `lerobot/pi05_base` (referenciado en la model card; no se proporciona URL directa)
- Código: `helen9975/RoboEval-telearms`, rama `PI05_training` @ `9dc9e9f` (no se proporciona URL directa)
- LeRobot 0.6.1 @ `e40b58a8` y parche `tools/install_lerobot_patch.py` (no se proporciona URL directa)
