# helen9975/pi05_telearms_v5_exp_planner_rand_1500

## Resumen

pi05_telearms_v5_exp_planner_rand_1500 es un checkpoint de robótica derivado de π₀.₅ (Pi-Zero-Five), el modelo vision-language-action (VLA) de Physical Intelligence, publicado por el usuario helen9975. Se trata de un ajuste fino completo del modelo base `lerobot/pi05_base` sobre un conjunto de 14.893 demostraciones bimanuales simuladas del robot YAM, generadas por un planificador de movimiento scriptado (no por un operador humano). El modelo resuelve manipulación bimanual de bloques y cubos en simulación a partir de instrucciones en lenguaje natural e imágenes de tres cámaras.

El interés de este checkpoint es metodológico: forma parte de una familia de experimentos de diversidad (Planner-1500 y Planner-Rand-1500 frente a Random-1500) que comparten receta de entrenamiento y presupuesto de muestras (15,36 millones), lo que permite aislar el efecto de la fuente de datos (planificador determinista frente a planificador aleatorizado frente a demostraciones humanas) sobre el rendimiento final. Con 4.143.404.816 parámetros y un repositorio de 9,4 GB, es un modelo de investigación con licencia no declarada y sin validación fuera de simulación.

Es relevante ahora porque ejemplifica el flujo actual de fine-tuning de VLAs sobre LeRobot 0.6.1 con GPUs H100 y porque reporta una tasa de éxito del 99,5 % (199/200) en las diez tareas entrenadas, un dato útil para quien compare estrategias de generación de datos sintéticos en robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π₀.₅: transformer con LLM, torre de visión y action expert |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (condicionado por prompt de tarea e imágenes de 3 cámaras a 224×224) |
| Tipos de cuantizacion | no disponible (pesos en bf16 durante el entrenamiento) |
| Idiomas soportados | no disponible (prompts de tarea en el dataset, presumiblemente inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `pretrained_model/` del checkpoint) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π₀.₅ de Physical Intelligence: un backbone de lenguaje y visión acoplado a un "action expert" que genera chunks de acciones de 50 pasos. El ajuste fino es completo (LLM, visión y action expert), en bf16 con gradient checkpointing, sobre 8 × H100 en un nodo, batch de 64 por GPU (global 512) y 30.000 pasos, lo que equivale a 15,36 millones de muestras. Se usó AdamW (β = 0,9 y 0,95, weight decay 0,01), LR pico de 1e-4 (2,5e-5 × sqrt(512/32)), 1.000 pasos de warmup y decaimiento coseno hasta 1e-5. Las acciones son relativas con pinzas absolutas, y se emplean variantes de prompt por tarea definidas en `meta/task_prompt_variants.json`.

Los datos proceden del dataset `mliu48/telearms-yam-cube-v5-exp-planner-rand-1500` (revisión `e5545aa2`): 14.893 demostraciones bimanuales simuladas de 10 tareas, 10.010.143 fotogramas a 30 Hz, tres cámaras de 224×224 y sin domain randomization. El demostrador es un planificador de movimiento scriptado inspirado en el motor de datos de ToyBlocks, con un programa fijo de habilidades por tarea. No se reservaron episodios de validación, por lo que no existe validation loss; la pérdida de entrenamiento reciente reportada es 0,009. El código de entrenamiento es `helen9975/RoboEval-telearms` (rama `PI05_training`, commit `9dc9e9f`) con parches locales (protecciones NaN, corrección de logging PyAV, mínimo configurable de episodios por tarea) sobre LeRobot 0.6.1 (`e40b58a8`).

## Capacidades

- Manipulación bimanual simulada del robot YAM: colocación de cubos y bloques en disposiciones espaciales concretas.
- Condicionamiento por instrucción en lenguaje natural mediante variantes de prompt por tarea.
- Percepción multimodal: tres cámaras de 224×224 integradas en la torre de visión.
- Generación de chunks de acciones de 50 pasos (25 pasos en evaluación) con acciones relativas y pinzas absolutas.
- Ejecución de 10 tareas entrenadas: Cube Patch Placement, Front Edge Cube Row, Front To Back Cube Line, L Cube Arrangement, Letter Face Alignment, Red Cube In Front Of Blue Cube, Red Left Of Blue Placement, Semantic Cube On Red Patch A Up, Sequential Push Block to Target y Three Cube Wall Row.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación comparativa de estrategias de generación de datos: el checkpoint sirve como referencia Planner-Rand-1500 frente a `pi05_telearms_v5_exp_random_1500` (demostraciones humanas) y Planner-1500, con idéntica receta y presupuesto, para medir el impacto de la fuente de datos en la tasa de éxito.
- Investigación en imitación bimanual: permite reproducir el pipeline de fine-tuning completo sobre LeRobot 0.6.1 y analizar la pérdida y la convergencia con 15,36 millones de muestras.
- Prototipado de políticas VLA en simulación: útil para validar arquitecturas de action chunking (50 pasos) y acción relativa con pinzas absolutas antes de trasladar el diseño a un robot físico.
- Generación de datos sintéticos con planificadores scriptados: el modelo entrenado con planificador aleatorizado sirve para estudiar la diversidad de trayectorias y su efecto en la robustez de la política.
- Benchmark interno de tareas de manipulación de cubos: las 10 tareas con semillas fijas (900000001+) y 20 episodios por tarea permiten comparaciones reproducibles entre checkpoints.
- Estudio de sobreajuste a escenas fijas: al no haber domain randomization ni episodios de validación, el modelo es adecuado para analizar hasta qué punto una política memoriza layouts de inicio concretos.

## Benchmarks y rendimiento

Evaluación en simulación con `training/evaluate_pi.py suite` sobre las 10 tareas entrenadas, 20 episodios por tarea con semillas fijas (900000001+), hasta 5.400 pasos y chunks de 25 acciones; éxito si la tarea se completa en cualquier momento.

| Tarea | Éxito |
|---|---|
| Cube Patch Placement | 20/20 |
| Front Edge Cube Row | 19/20 |
| Front To Back Cube Line | 20/20 |
| L Cube Arrangement | 20/20 |
| Letter Face Alignment | 20/20 |
| Red Cube In Front Of Blue Cube | 20/20 |
| Red Left Of Blue Placement | 20/20 |
| Semantic Cube On Red Patch A Up | 20/20 |
| Sequential Push Block to Target | 20/20 |
| Three Cube Wall Row | 20/20 |
| **Total** | **199/200 = 99,5 %** (intervalo de Wilson al 95 %: 97-100 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un modelo VLA de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.143.404.816 parámetros en bf16 se requieren aproximadamente 8,3 GB solo para pesos; sumando activaciones y buffers de visión, un entorno cómodo parte de 16-24 GB.
- GPU recomendadas: H100 o A100 para entrenamiento y evaluación a escala; RTX 4090 (24 GB) viable para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 y potencialmente en RTX 3090 (24 GB); en GPUs de 16 GB requeriría cuantización, no documentada por el autor.
- Opciones de despliegue: LeRobot 0.6.1 con el parche del repositorio (`tools/install_lerobot_patch.py`) y el script `training/evaluate_pi.py`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_telearms_v5_exp_planner_rand_1500 | 4,14 B | no disponible | 99,5 % en 10 tareas simuladas | no disponible | Hugging Face (19 descargas) |
| pi05_telearms_v5_exp_random_1500 | no disponible | no disponible | no disponible | no disponible | Hugging Face, mismo autor |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

La comparación cuantitativa con el checkpoint Random-1500 y con el modelo base no está publicada en la información disponible; solo se indica que comparten receta y presupuesto de 15,36 millones de muestras.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulación sobre el robot YAM; no hay evidencia de transferencia a hardware físico.
- Sin domain randomization y sin episodios de validación: el 99,5 % puede reflejar memorización de los layouts de inicio y no generalización.
- Evaluación con las mismas escenas para todos los modelos de la familia v5 y semillas fijas, lo que limita la interpretación estadística (intervalo de Wilson 97-100 % con solo 200 episodios).
- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor.
- Idiomas soportados no documentados; los prompts de tarea proceden del dataset y probablemente estén en inglés.
- Riesgo de alucinación en la interpretación de instrucciones fuera de las 10 tareas entrenadas; el modelo no está diseñado como asistente general.
- Sin datos de cuantización ni de despliegue en entornos de producción; requiere LeRobot 0.6.1 con parches específicos.
- Repositorio de 9,4 GB y solo 19 descargas: ecosistema de validación muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_planner_rand_1500
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-planner-rand-1500
- Checkpoint comparativo (demostraciones humanas): https://huggingface.co/helen9975/pi05_telearms_v5_exp_random_1500
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Repositorio de código: `helen9975/RoboEval-telearms`, rama `PI05_training`, commit `9dc9e9f`
