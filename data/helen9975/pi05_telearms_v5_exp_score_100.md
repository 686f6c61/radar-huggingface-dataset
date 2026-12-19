# helen9975/pi05_telearms_v5_exp_score_100

## Resumen

`pi05_telearms_v5_exp_score_100` es un checkpoint de robótica basado en π₀.₅ (`lerobot/pi05_base`), un modelo de visión-lenguaje-acción (VLA) desarrollado originalmente por Physical Intelligence y difundido aquí por la usuaria `helen9975` como ajuste fino completo sobre el conjunto de datos `mliu48/telearms-yam-cube-v5-exp-score-100`. El modelo resuelve tareas de manipulación bimanual en simulación con un robot YAM de dos brazos, generando fragmentos de acción (action chunks) de 50 pasos a partir de tres cámaras de 224×224 y una instrucción de tarea en lenguaje natural.

Forma parte de una familia de experimentos de escalado de datos (v5) en la que se comparan selecciones de demostraciones por azar, por ELO y por puntuación de calidad (Score), con presupuestos de entrenamiento idénticos de 15,36 millones de muestras. Este checkpoint concreto corresponde a la selección Score-100 (100 demostraciones por tarea, 1.000 en total) tras 30.000 pasos de entrenamiento y alcanza un 77,0 % de éxito (154/200) en las 10 tareas evaluadas.

El interés actual radica en que ejemplifica el flujo de trabajo de ajuste fino de modelos VLA de código abierto con LeRobot, y sirve como referencia reproducible para estudiar cómo la selección de datos de alta calidad (frente a cantidad bruta) afecta al rendimiento en manipulación robótica. Los pesos ocupan 9,4 GB en el repositorio y suman 4.143.404.816 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de vision-lenguaje-accion (VLA) π₀.₅, con modelo de lenguaje, codificador visual y experto de acciones |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en bf16) |
| Idiomas soportados | no disponible (instrucciones de tarea en ingles en el dataset) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `pretrained_model/` del checkpoint) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, un VLA de tipo π₀.₅ que combina un modelo de lenguaje preentrenado, un codificador visual y un experto de acciones que produce fragmentos de acción de 50 pasos con acciones relativas y pinzas (grippers) absolutas. Se realizó un ajuste fino completo de todos los componentes (LLM, visión y experto de acciones) en precisión bf16 con gradient checkpointing, usando variantes de prompt por tarea definidas en `meta/task_prompt_variants.json`.

El entrenamiento se ejecutó sobre 8 GPU H100 (un nodo), con batch de 64 por GPU (512 global), durante 30.000 pasos equivalentes a 15,36 millones de muestras. Se usó AdamW (β = 0,9 y 0,95, weight decay 0,01), LR pico de 1e-4 (calculado como 2,5e-5 × sqrt(512/32)), 1.000 pasos de warmup y decaimiento coseno hasta 1e-5. La pérdida reciente de entrenamiento fue de 0,004. El conjunto de datos contiene 1.000 demostraciones simuladas bimanuales de 10 tareas, 610.411 frames a 30 Hz, tres cámaras de 224×224 y sin aleatorización de dominio. No se reservaron episodios de validación, por lo que no existe pérdida de validación. El código procede de `helen9975/RoboEval-telearms` (rama `PI05_training`, commit `9dc9e9f`) con cambios locales (protecciones contra NaN, corrección de registro con PyAV para acelerar la carga de datos, mínimo de episodios por tarea configurable) y LeRobot 0.6.1 (`e40b58a8`) con el parche del repositorio.

## Capacidades

- Generación de acciones robóticas en fragmentos de 50 pasos para control de un robot bimanual YAM en simulación.
- Condicionamiento por instrucción de tarea en lenguaje natural (10 tareas entrenadas, con variantes de prompt por tarea).
- Percepción multimodal a partir de tres cámaras de 224×224 píxeles.
- Manipulación bimanual coordinada en tareas de colocación, alineación, apilado y empuje de cubos.
- Acciones relativas con control absoluto de pinzas.
- Evaluación en bucle cerrado en simulación con `training/evaluate_pi.py suite`.
- No disponible: soporte de tool calling, capacidades de agente multi-paso, capacidades multilingües, modo de razonamiento explícito, visión general fuera del dominio de manipulación, audio.

## Casos de uso

- Evaluación comparativa de selección de datos: este checkpoint sirve como punto de referencia (Score-100) frente a las demás variantes v5 (Random, Elo y Score a 50/100/500/1000/1500 demostraciones) para medir el efecto de la calidad de datos con presupuesto fijo de 15,36 millones de muestras.
- Investigación en manipulación bimanual simulada: reproduce experimentos de colocación, alineación y apilado de cubos sobre el robot YAM con escenas fijas (semillas 900000001+) y métricas de éxito comparables.
- Ajuste fino adicional sobre tareas nuevas: al ser un fine-tune completo de `lerobot/pi05_base` con receta documentada (AdamW, LR, chunks de 50 pasos), puede reutilizarse como inicialización para otras tareas de manipulación con datos propios.
- Desarrollo de pipelines de entrenamiento con LeRobot: el repositorio `RoboEval-telearms` y el parche de LeRobot 0.6.1 permiten reproducir el flujo completo de carga de datos, entrenamiento y evaluación.
- Estudio de currículos y prompts por tarea: las variantes de prompt en `meta/task_prompt_variants.json` permiten analizar la sensibilidad del modelo a la formulación de instrucciones.
- Validación de infraestructura de entrenamiento distribuido: la configuración de 8×H100 con batch global 512 y gradient checkpointing sirve como plantilla para escalar ajustes finos de VLA.
- Análisis de fallos por tarea: con tasas de éxito que van de 6/20 (Semantic Cube On Red Patch A Up) a 20/20 (Red Left Of Blue Placement), el checkpoint es útil para identificar tareas donde la selección Score-100 es insuficiente.

## Benchmarks y rendimiento

Evaluación en simulación sobre las 10 tareas entrenadas, 20 episodios por tarea con semillas fijas (900000001+), hasta 5.400 pasos, fragmentos de acción de 25 pasos y éxito si la tarea se completa en cualquier momento. Resultado global: 154/200 = 77,0 % (intervalo de Wilson al 95 %: 71-82 %).

| Tarea | Exito |
|---|---|
| Cube Patch Placement | 19/20 |
| Front Edge Cube Row | 12/20 |
| Front To Back Cube Line | 19/20 |
| L Cube Arrangement | 10/20 |
| Letter Face Alignment | 14/20 |
| Red Cube In Front Of Blue Cube | 19/20 |
| Red Left Of Blue Placement | 20/20 |
| Semantic Cube On Red Patch A Up | 6/20 |
| Sequential Push Block to Target | 16/20 |
| Three Cube Wall Row | 19/20 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.143.404.816 parámetros en bf16, los pesos ocupan aproximadamente 8,3 GB, por lo que se necesita al menos ese espacio más memoria para activaciones y búferes de visión.
- GPU recomendadas para entrenamiento: 8×H100 (1 nodo), según la receta documentada.
- GPU para inferencia: no se especifican; por tamaño de pesos, cabría en GPUs de consumo con 16 GB o más en bf16 (por ejemplo, RTX 4090 de 24 GB) o en GPUs con 12 GB mediante cuantización, aunque no hay datos publicados de cuantización.
- Opciones de despliegue: LeRobot 0.6.1 (con el parche del repositorio) y `training/evaluate_pi.py suite` del repositorio `RoboEval-telearms`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_telearms_v5_exp_score_100 | 4.143.404.816 | no disponible | 77,0 % (154/200) en 10 tareas simuladas | no disponible | Hugging Face (41 descargas) |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otras variantes v5 (Random, Elo, Score 50/500/1000/1500) | mismo presupuesto de entrenamiento | no disponible | no disponible en esta ficha | no disponible | misma familia de experimentos |

No se dispone de datos suficientes para comparar con alternativas de otros autores (por ejemplo, otros VLA de código abierto) en parámetros, contexto o rendimiento dentro de la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulación y sin aleatorización de dominio; el rendimiento en el mundo real no está caracterizado.
- Solo cubre 10 tareas concretas de manipulación de cubos con el robot YAM; fuera de ese dominio no hay garantías.
- No se reservaron episodios de validación, por lo que no existe pérdida de validación y el riesgo de sobreajuste al conjunto de entrenamiento no está cuantificado.
- La evaluación usa escenas fijas (semillas 900000001+) compartidas por todos los modelos v5, lo que limita la generalización de las métricas a escenas nuevas.
- Gran variabilidad por tarea: de 6/20 a 20/20, con tareas semánticas (Semantic Cube On Red Patch A Up) claramente por debajo de la media.
- Licencia no disponible: no puede asumirse uso comercial sin verificar los términos del modelo base `lerobot/pi05_base` y del dataset.
- Idiomas no disponibles; las instrucciones del dataset están en inglés.
- Riesgo de alucinación no aplicable en el sentido habitual (no es un modelo de chat), pero sí existe riesgo de acciones incorrectas o inestables en bucle cerrado.
- Repositorio con 41 descargas y 0 likes: ecosistema de soporte limitado y sin garantías de mantenimiento.
- El checkpoint requiere código y parche específicos (LeRobot 0.6.1 con `tools/install_lerobot_patch.py`), lo que añade fricción de reproducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_score_100
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-score-100
- Dataset Score-1500 (referenciado): https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-score-1500
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Repositorio de código: `helen9975/RoboEval-telearms`, rama `PI05_training`, commit `9dc9e9f` (no se proporciona URL directa)
- LeRobot 0.6.1, commit `e40b58a8` (no se proporciona URL directa)
