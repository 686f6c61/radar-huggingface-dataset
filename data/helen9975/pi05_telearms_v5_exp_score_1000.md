# helen9975/pi05_telearms_v5_exp_score_1000

## Resumen

pi05_telearms_v5_exp_score_1000 es un checkpoint de robótica basado en π₀.₅ (`lerobot/pi05_base`), un modelo de política visuomotora para control de brazos robóticos, ajustado en su totalidad por el usuario helen9975 sobre el conjunto de datos `mliu48/telearms-yam-cube-v5-exp-score-1000`. El modelo resuelve tareas de manipulación bimanual con el robot YAM en simulación: 10 tareas de colocación y empuje de cubos, con tres cámaras de 224×224 píxeles como entrada y generación de acciones en bloques de 50 pasos.

El checkpoint corresponde al paso 30.000 de una campaña de escalado de datos (una de las ejecuciones v5, con selección por puntuación de demostración a 1.000 demostraciones por tarea), entrenada con un presupuesto fijo de 15,36 millones de muestras para permitir comparaciones controladas entre estrategias de selección de datos (Random, Elo y Score). Es relevante porque publica una evaluación reproducible en simulación con 200 episodios y una tasa de éxito del 95,0 %, además de documentar de forma detallada el recetario de entrenamiento (8×H100, batch global 512, AdamW, LR pico 1e-4).

El modelo tiene 4.143.404.816 parámetros según los metadatos del Hub y un tamaño de repositorio de 9,4 GB. No es un modelo de lenguaje: es una política de acción (visión + LLM + experto de acción) empaquetada en formato LeRobot, por lo que sus capacidades se miden en éxito de tarea robótica, no en benchmarks de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π₀.₅ (pi05): política visuomotora con LLM, codificador visual y experto de acción; inferencia vía LeRobot |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrada: 3 cámaras de 224×224; acciones en bloques de 50 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint en bf16 según el recetario de entrenamiento) |
| Idiomas soportados | no disponible (modelo de robótica; usa variantes de prompt por tarea) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `pretrained_model/` de LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y se somete a un ajuste completo (full fine-tune) de sus tres componentes: el LLM, el codificador de visión y el experto de acción. La entrada son tres cámaras de 224×224 píxeles y un prompt de tarea (con variantes por tarea definidas en `meta/task_prompt_variants.json`); la salida son bloques de 50 acciones, con acciones relativas y pinzas absolutas. El entrenamiento se realizó en bf16 con gradient checkpointing, sobre 8 GPU H100 en un nodo, con batch de 64 por GPU (global 512), durante 30.000 pasos, lo que equivale a 15,36 millones de muestras vistas por este checkpoint.

El optimizador fue AdamW (β = 0,9 y 0,95, weight decay 0,01), con LR pico de 1e-4 (calculado como 2,5e-5 × sqrt(512/32)), 1.000 pasos de warmup y decaimiento coseno hasta 1e-5 a lo largo de 30.000 pasos. La pérdida de entrenamiento reciente fue de 0,013. El conjunto de datos contiene 10.000 demostraciones simuladas bimanuales del robot YAM para 10 tareas, con 6.071.017 fotogramas a 30 Hz, tres cámaras de 224×224 y sin domain randomization; la selección Score-1000 toma las primeras 1.000 demostraciones por tarea en orden UUID (aleatorio) de un conjunto Score-1500 anidado, construido a partir de demostraciones con puntuación alta de proficiencia y ELO de jugador valorado. No se reservaron episodios de validación, por lo que no existe pérdida de validación. El código de entrenamiento corresponde a la rama `PI05_training` de `helen9975/RoboEval-telearms` (commit `9dc9e9f`) con cambios locales (protecciones frente a NaN, corrección de logging con PyAV para acelerar la carga de datos, mínimo configurable de episodios por tarea), sobre LeRobot 0.6.1 (commit `e40b58a8`) con el parche del repositorio (`tools/install_lerobot_patch.py`).

## Capacidades

- Manipulación robótica bimanual en simulación con el robot YAM: colocación, alineación, apilado y empuje de cubos.
- 10 tareas entrenadas: Cube Patch Placement, Front Edge Cube Row, Front To Back Cube Line, L Cube Arrangement, Letter Face Alignment, Red Cube In Front Of Blue Cube, Red Left Of Blue Placement, Semantic Cube On Red Patch A Up, Sequential Push Block to Target y Three Cube Wall Row.
- Percepción visual multi-cámara: tres cámaras de 224×224 píxeles como entrada.
- Generación de acciones en bloques de 50 pasos, con acciones relativas y pinzas absolutas.
- Condicionamiento por prompt de tarea, con variantes por tarea definidas en el repositorio.
- No dispone de generación de texto, tool calling, capacidades multilingües ni modo de razonamiento explícito: es una política de acción, no un asistente conversacional.

## Casos de uso

- Evaluación comparativa de selección de datos: este checkpoint forma parte de las ejecuciones v5 (Random, Elo y Score a 50/100/500/1000/1500 demostraciones por tarea) entrenadas con el mismo recetario y presupuesto de 15,36 millones de muestras; se usa para comparar el efecto de la estrategia de selección sobre el éxito en las 10 tareas.
- Punto de partida para ajuste fino en manipulación bimanual: al derivar de `lerobot/pi05_base` con ajuste completo, sirve como base para nuevas tareas con el robot YAM o para transferir el recetario a otros conjuntos de demostraciones.
- Validación de pipelines de robótica en simulación: el script `training/evaluate_pi.py suite` permite reproducir la evaluación (20 episodios por tarea, semillas fijas 900000001+, hasta 5.400 pasos, bloques de 25 acciones) antes de desplegar en hardware.
- Investigación en escalado de datos de imitación: con 10.000 demostraciones y 6.071.017 fotogramas a 30 Hz sin domain randomization, el modelo permite estudiar cuántas demostraciones por tarea son necesarias para alcanzar saturación de rendimiento.
- Desarrollo de tareas de precisión espacial: tareas como Letter Face Alignment (20/20) o Semantic Cube On Red Patch A Up (19/20) sirven como referencia para tareas de colocación con restricciones semánticas y de orientación.
- Generación de datos sintéticos y análisis de fallos: los episodios fallidos (por ejemplo, Front Edge Cube Row con 16/20) permiten estudiar modos de fallo en tareas de alineación de filas de cubos.

## Benchmarks y rendimiento

Evaluación en simulación con `training/evaluate_pi.py suite` sobre las 10 tareas entrenadas, 20 episodios por tarea, semillas fijas 900000001+ (las mismas escenas para todos los modelos de los experimentos v5), hasta 5.400 pasos, bloques de 25 acciones y éxito definido como completar la tarea en cualquier momento. Resultado global: 190/200 = 95,0 % (intervalo de Wilson al 95 %: 91-97 %).

| Tarea | Éxito |
|---|---|
| Cube Patch Placement | 20/20 |
| Front Edge Cube Row | 16/20 |
| Front To Back Cube Line | 18/20 |
| L Cube Arrangement | 19/20 |
| Letter Face Alignment | 20/20 |
| Red Cube In Front Of Blue Cube | 20/20 |
| Red Left Of Blue Placement | 18/20 |
| Semantic Cube On Red Patch A Up | 19/20 |
| Sequential Push Block to Target | 20/20 |
| Three Cube Wall Row | 20/20 |

No se han publicado resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) ni comparativas numéricas con otros checkpoints en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.143.404.816 parámetros en bf16, los pesos ocupan aproximadamente 8,3 GB, a lo que hay que sumar el estado de inferencia de LeRobot y los búferes de las tres cámaras de 224×224.
- GPU recomendadas: el entrenamiento se realizó en 8×H100 (1 nodo); para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: no confirmado en la información disponible; el tamaño de pesos en bf16 (≈8,3 GB) es compatible con GPU de 16 GB o más, pero no se documenta una configuración de referencia.
- Opciones de despliegue: LeRobot 0.6.1 (commit `e40b58a8`) con el parche `tools/install_lerobot_patch.py`; el checkpoint se distribuye como carpeta `pretrained_model/` de LeRobot. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación usa bloques de 25 acciones y hasta 5.400 pasos por episodio, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_telearms_v5_exp_score_1000 | 4.143.404.816 | 3 cámaras 224×224; acciones en bloques de 50 | 95,0 % (190/200) en 10 tareas simuladas | no disponible | Hugging Face (36 descargas, 0 likes) |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base de LeRobot) |
| Otros checkpoints v5 (Random, Elo, Score a 50/100/500/1500 por tarea) | mismo recetario y presupuesto de 15,36M muestras | mismas escenas y semillas de evaluación | no disponible en esta ficha | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado únicamente en simulación y sin domain randomization: no hay evidencia de transferencia a hardware real ni a condiciones visuales distintas de las de entrenamiento.
- Evaluación restringida a las 10 tareas entrenadas y a 20 episodios por tarea con semillas fijas; el intervalo de Wilson del 95 % (91-97 %) indica una incertidumbre no despreciable en el éxito global.
- No se reservaron episodios de validación, por lo que no existe pérdida de validación ni medida de generalización fuera de las escenas de evaluación.
- La tarea con peor rendimiento es Front Edge Cube Row (16/20 = 80 %), seguida de Front To Back Cube Line y Red Left Of Blue Placement (18/20 = 90 %); las tareas de alineación de filas son las más frágiles.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- El modelo depende de prompts de tarea y de variantes definidas en `meta/task_prompt_variants.json`; un prompt fuera de ese conjunto no está validado.
- El repositorio ocupa 9,4 GB y requiere LeRobot 0.6.1 con un parche específico; versiones distintas de LeRobot pueden no cargar el checkpoint correctamente.
- Es una política de acción: no debe esperarse generación de texto, razonamiento simbólico ni soporte multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_score_1000
- Conjunto de datos: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-score-1000
- Conjunto de datos Score-1500: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-score-1500
- Modelo base: `lerobot/pi05_base` (referenciado en la model card; sin URL explícita en la información disponible)
- Código de entrenamiento: `helen9975/RoboEval-telearms`, rama `PI05_training`, commit `9dc9e9f` (sin URL explícita en la información disponible)
