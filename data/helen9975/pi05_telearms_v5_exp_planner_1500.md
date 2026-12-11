# helen9975/pi05_telearms_v5_exp_planner_1500

## Resumen

pi05_telearms_v5_exp_planner_1500 es un modelo de política robótica (vision-language-action, VLA) obtenido mediante fine-tuning completo de π₀.₅ (`lerobot/pi05_base`) sobre un conjunto de demostraciones simuladas de manipulación bimanual con robots YAM. Lo publica el usuario helen9975 en Hugging Face y se enmarca en una serie de experimentos de diversidad de datos (Planner-1500, Planner-Rand-1500 y Random-1500) destinados a comparar el efecto del tipo de demostrador sobre el rendimiento final de la política.

El modelo resuelve el problema de ejecutar diez tareas de manipulación bimanual (colocación de cubos, alineaciones, empujes secuenciales) a partir de observaciones visuales de tres cámaras de 224×224 y una instrucción en lenguaje natural. Con 4.143.404.816 parámetros (aproximadamente 4,1 mil millones) y un checkpoint final en el paso 30.000, está pensado para evaluación en simulación más que para despliegue comercial directo.

Es relevante ahora porque forma parte de la ola de modelos VLA de código abierto basados en π₀.₅ y LeRobot, y porque documenta de forma explícita una receta de entrenamiento reproducible (8 × H100, batch global 512, 15,36 millones de muestras) con resultados de éxito del 98,5 % en las diez tareas entrenadas. No obstante, se trata de un artefacto de investigación con muy poca tracción (18 descargas, 0 likes) y sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de π₀.₅; transformer con experto de acción, fine-tuning completo de LLM, visión y experto de acción |
| Parametros totales | 4.143.404.816 (4,1 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, entrenamiento en bf16) |
| Idiomas soportados | no disponible (las instrucciones de tarea son prompts de texto; el dataset define variantes por tarea) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `pretrained_model/` del checkpoint LeRobot) |
| Libreria | lerobot 0.6.1 (con parche del repositorio) |
| Tamano del repositorio | 9,4 GB |
| Frecuencia de control | 30 Hz (dataset); chunks de acción de 50 pasos en entrenamiento y 25 en evaluación |
| Camaras | 3 × 224×224 |

## Arquitectura y entrenamiento

El modelo parte de π₀.₅ (`lerobot/pi05_base`), una política VLA que combina un modelo de lenguaje y visión con un experto de acción que genera secuencias de acciones (chunks) condicionadas por la observación visual y el prompt de tarea. El fine-tuning es completo (LLM, torre de visión y experto de acción), en bf16 con gradient checkpointing, sobre 8 GPU H100 en un solo nodo, batch de 64 por GPU (global 512) y 30.000 pasos, lo que equivale a 15,36 millones de muestras. Se usa AdamW (β = 0,9 y 0,95, weight decay 0,01), LR pico de 1e-4 (2,5e-5 × sqrt(512/32)), 1.000 pasos de warmup y decaimiento coseno hasta 1e-5. Las acciones son relativas con pinzas absolutas y chunks de 50 pasos.

Los datos provienen del dataset `mliu48/telearms-yam-cube-v5-exp-planner-1500` (revisión `0a4ccf2e`): 14.927 demostraciones simuladas bimanuales YAM de 10 tareas, 9.293.241 frames a 30 Hz, tres cámaras de 224×224 y sin domain randomization. El demostrador es un planificador de movimiento scriptado con un programa fijo de habilidades por tarea, inspirado en el motor de datos de ToyBlocks. El prompt de tarea se varía por episodio según `meta/task_prompt_variants.json`. No se reservaron episodios de validación, por lo que no existe pérdida de validación; la pérdida de entrenamiento reciente reportada es 0,004. El código de entrenamiento corresponde a `helen9975/RoboEval-telearms`, rama `PI05_training` en `9dc9e9f`, con cambios locales (protecciones contra NaN, corrección de logging con PyAV para acelerar la carga de datos y mínimo configurable de episodios por tarea).

## Capacidades

- Generación de acciones robóticas bimanuales a partir de observaciones de tres cámaras y un prompt de tarea en texto.
- Ejecución de diez tareas de manipulación de cubos: colocación de parches, filas y líneas de cubos, disposición en L, alineación de caras de letras, relaciones espaciales (rojo delante/izquierda de azul), empuje secuencial a objetivo y muro de tres cubos.
- Control a 30 Hz con chunks de acción de 50 pasos (25 en evaluación).
- Condicionamiento por variantes de prompt por tarea (prompts múltiples por habilidad).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito; es una política de acción, no un asistente conversacional.
- Capacidades multilingües: no disponibles; los prompts del dataset están definidos por el autor y no se especifica su idioma ni cobertura.

## Casos de uso

- Evaluación comparativa de estrategias de generación de datos: sirve como brazo "Planner-1500" en experimentos que comparan demostradores scriptados frente a demostraciones humanas (`pi05_telearms_v5_exp_random_1500`) con la misma receta y presupuesto de 15,36 millones de muestras.
- Investigación en manipulación bimanual simulada: reproduce tareas de disposición espacial de cubos con dos brazos YAM, útil para estudiar generalización dentro de un mismo conjunto de layouts iniciales.
- Replicación de recetas de fine-tuning VLA: la model card detalla hiperparámetros, hardware y código, lo que permite reproducir el entrenamiento sobre π₀.₅ con LeRobot 0.6.1 y el parche del repositorio.
- Benchmark interno de políticas robóticas: el protocolo de evaluación (20 episodios por tarea, semillas fijas 900000001+, hasta 5.400 pasos) puede reutilizarse como referencia para comparar otros checkpoints de la serie v5.
- Estudio del efecto del prompt de tarea: al incluir variantes de prompt por tarea, permite analizar sensibilidad de la política a la formulación de la instrucción.
- Base para transferencia a otras tareas de cubos: al ser un fine-tune completo sobre π₀.₅, puede servir de punto de partida para nuevos fine-tunes en dominios de manipulación similares, siempre que la licencia lo permita (actualmente no disponible).

## Benchmarks y rendimiento

Evaluación en simulación con `training/evaluate_pi.py suite` sobre las 10 tareas entrenadas, 20 episodios por tarea, semillas fijas 900000001+ (las mismas escenas para todos los modelos del experimento v5), hasta 5.400 pasos, chunks de acción de 25 pasos y éxito si la tarea se completa en cualquier momento.

| Tarea | Éxito |
|---|---|
| Cube Patch Placement | 20/20 |
| Front Edge Cube Row | 20/20 |
| Front To Back Cube Line | 20/20 |
| L Cube Arrangement | 20/20 |
| Letter Face Alignment | 20/20 |
| Red Cube In Front Of Blue Cube | 20/20 |
| Red Left Of Blue Placement | 19/20 |
| Semantic Cube On Red Patch A Up | 18/20 |
| Sequential Push Block to Target | 20/20 |
| Three Cube Wall Row | 20/20 |
| **Total** | **197/200 = 98,5 %** (intervalo de Wilson al 95 %: 96-99 %) |

No se han publicado en la información disponible resultados de benchmarks estándar de VLA (por ejemplo, LIBERO, CALVIN o Meta-World) ni comparaciones numéricas directas con otros checkpoints de la serie más allá de la mención cualitativa a Planner-Rand-1500 y Random-1500.

## Requisitos de hardware

- Entrenamiento: 8 × H100 en un nodo, bf16 con gradient checkpointing, batch 64/GPU (global 512), 30.000 pasos. No se dispone de datos de VRAM por GPU.
- Inferencia: no se publica VRAM estimada. Con 4,1 mil millones de parámetros, en bf16 los pesos ocupan aproximadamente 8,3 GB; en fp32, unos 16,6 GB; en cuantizaciones de 8 y 4 bits, aproximadamente 4,1 y 2,1 GB respectivamente (estimaciones a partir del recuento de parámetros, no confirmadas por el autor).
- GPU recomendadas: no disponible en la información; por tamaño, cabría esperar ejecución en GPU de consumo con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB en bf16), pero no está verificado por el autor.
- Despliegue: librería LeRobot 0.6.1 con el parche del repositorio; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_telearms_v5_exp_planner_1500 | 4,1 B | no disponible | 98,5 % en 10 tareas simuladas (197/200) | no disponible | Hugging Face, 18 descargas |
| pi05_telearms_v5_exp_random_1500 | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face (mismo autor) |
| lerobot/pi05_base (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (LeRobot) |

La comparación cuantitativa con Planner-Rand-1500 y con el modelo base no está disponible en la información proporcionada; la model card solo indica que comparten receta y presupuesto de 15,36 millones de muestras.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Entrenado exclusivamente en simulación con un planificador scriptado y sin domain randomization; la transferencia a robots reales YAM no está validada.
- El conjunto de evaluación usa las mismas escenas y semillas para todos los modelos v5 y no se reservaron episodios de validación, por lo que el 98,5 % refleja ajuste a tareas y layouts entrenados, no generalización fuera de distribución.
- El éxito se define como completar la tarea en cualquier momento durante hasta 5.400 pasos, criterio laxo que puede sobreestimar la robustez frente a un criterio de éxito sostenido.
- Solo cubre diez tareas de cubos con tres cámaras de 224×224; no se documentan capacidades de lenguaje general, tool calling ni agentes.
- Riesgo de alucinación y sesgos: no evaluados; al ser una política de acción, el riesgo se traduce en acciones incorrectas o inseguras en entornos físicos.
- Idiomas y cobertura multilingüe de los prompts: no disponibles.
- Artefacto de investigación con muy poca adopción (18 descargas, 0 likes) y sin resultados en benchmarks estándar de VLA.
- La evaluación se realizó con chunks de 25 pasos aunque el entrenamiento usó 50; conviene replicar el protocolo exacto antes de comparar cifras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_planner_1500
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-planner-1500
- Modelo comparativo (demostraciones humanas): https://huggingface.co/helen9975/pi05_telearms_v5_exp_random_1500
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Código de entrenamiento y evaluación: `helen9975/RoboEval-telearms`, rama `PI05_training` en `9dc9e9f` (repositorio no enlazado en la model card)
