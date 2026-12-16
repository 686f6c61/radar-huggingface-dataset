# helen9975/pi05_telearms_v5_exp_elo_50

## Resumen

pi05_telearms_v5_exp_elo_50 es un checkpoint de ajuste fino completo del modelo de política robótica π₀.₅ (`lerobot/pi05_base`) desarrollado por el usuario helen9975. Está entrenado sobre el conjunto de datos `mliu48/telearms-yam-cube-v5-exp-elo-50`, compuesto por 500 demostraciones simuladas de robótica bimanual YAM repartidas en 10 tareas, con 338.908 fotogramas a 30 Hz y tres cámaras de 224×224 píxeles. El modelo resuelve el problema de generar políticas de acción visuomotoras para manipulación bimanual en simulación a partir de observaciones visuales y consignas de tarea.

Forma parte de una serie de experimentos de escalado de datos (selecciones Random, Elo y Score con 50, 100, 500, 1000 y 1500 demostraciones por tarea), todos entrenados con la misma receta y el mismo presupuesto de 15,36 millones de muestras para permitir comparaciones controladas. El checkpoint final corresponde al paso 30.000 y pesa 9,4 GB en el repositorio, con 4.143.404.816 parámetros en los pesos. Es relevante porque documenta una receta reproducible de ajuste fino completo (LLM, visión y experto en acciones) sobre π₀.₅ con selección de datos basada en ELO de jugador, un enfoque poco habitual en robótica simulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visuomotora π₀.₅ (LLM + codificador de visión + experto en acciones), librería LeRobot |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible (modelo de robótica, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Dataset de entrenamiento | mliu48/telearms-yam-cube-v5-exp-elo-50 (revisión 38eef78d) |
| Checkpoint | paso 30.000 (15,36M muestras vistas) |
| Frecuencia de control | 30 Hz, chunks de acción de 50 pasos |
| Cámaras | 3 × 224×224 |

## Arquitectura y entrenamiento

El modelo se basa en π₀.₅ (`lerobot/pi05_base`), una política visuomotora que combina un modelo de lenguaje, un codificador de visión y un experto en acciones que produce chunks de 50 pasos a 30 Hz. Las acciones son relativas con pinzas absolutas. El ajuste fino es completo (LLM, visión y experto en acciones) en bf16 con gradient checkpointing, sobre 8 × H100 en un nodo, con batch 64 por GPU (global 512) durante 30.000 pasos, equivalentes a 15,36 millones de muestras.

El optimizador es AdamW (β = 0,9 y 0,95, weight decay 0,01), con LR máximo de 1e-4 (2,5e-5 × sqrt(512/32)), 1.000 pasos de warmup y decaimiento coseno hasta 1e-5 en 30.000 pasos. La pérdida reciente de entrenamiento es 0,005. Los datos consisten en 500 demostraciones simuladas de 10 tareas (50 por tarea), seleccionadas como las primeras 50 en orden UUID (aleatorio) del conjunto ELO-1500, que a su vez muestrea 1.500 demostraciones por tarea del tercio superior por ELO del jugador en el momento de la grabación. No hay episodios reservados para validación, por lo que no existe pérdida de validación. Se usan variantes de prompt por tarea (`meta/task_prompt_variants.json`) y no hay domain randomization.

## Capacidades

- Generación de políticas de acción visuomotoras para manipulación bimanual en simulación (robots YAM).
- Procesamiento de tres cámaras de 224×224 píxeles como entrada visual.
- Ejecución de 10 tareas distintas definidas en el dataset de entrenamiento, con prompts específicos por tarea.
- Producción de chunks de acción de 50 pasos a 30 Hz con acciones relativas y pinzas absolutas.
- Ajuste fino completo sobre π₀.₅, lo que permite reutilizar la receta de entrenamiento en otros datasets.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo; es un modelo de robótica, no de texto conversacional.

## Casos de uso

- Evaluación comparativa de escalado de datos: el checkpoint sirve para medir el efecto de seleccionar 50 demostraciones por tarea según ELO frente a selecciones Random o Score, dentro de la serie de experimentos v5 con el mismo presupuesto de 15,36M muestras.
- Investigación en selección de datos por calidad: permite estudiar si filtrar demostraciones por ELO del jugador mejora la política frente a muestreo aleatorio en tareas de manipulación bimanual.
- Replicación de recetas de ajuste fino de π₀.₅: el repositorio documenta hiperparámetros, parches de LeRobot 0.6.1 y correcciones (NaN guards, PyAV logging) que pueden reutilizarse en otros entrenamientos.
- Manipulación bimanual simulada de cubos: el dataset se denomina telearms-yam-cube, por lo que el modelo está orientado a tareas de agarre y manipulación de cubos con dos brazos YAM.
- Base para ajuste fino posterior: al ser un checkpoint completo de π₀.₅, puede servir como inicialización para datasets con más demostraciones (ELO-100, ELO-500, ELO-1500) o con domain randomization.
- Análisis de pérdida y convergencia: con pérdida reciente de 0,005 y sin validación, es útil para estudiar sobreajuste en regímenes de pocos datos por tarea (50 demostraciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el modelo aún no ha sido evaluado en simulación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 4.143.404.816 parámetros en bf16, el peso ronda los 8,3 GB, por lo que se requiere al menos una GPU con más de 10 GB de VRAM para cargar los pesos, sin contar activaciones ni búferes de visión.
- GPU recomendadas: el entrenamiento se realizó en 8 × H100 (un nodo); para inferencia no se especifican GPU recomendadas.
- Cabe en GPU consumer: no confirmado, pero por tamaño de pesos (≈8,3 GB en bf16) sería viable en GPUs con 12 GB o más, como RTX 3060 12 GB, RTX 4070 o RTX 4090, siempre que el runtime de LeRobot lo soporte.
- Opciones de despliegue: LeRobot 0.6.1 (con el parche del repositorio `tools/install_lerobot_patch.py`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_telearms_v5_exp_elo_50 | 4.143.404.816 | no disponible | no evaluado en simulación | no disponible | Hugging Face (helen9975) |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (lerobot) |
| Otros checkpoints v5 (Random, Score; 50/100/500/1000/1500 demos/tarea) | misma receta | no disponible | no disponible | no disponible | Hugging Face (helen9975) |

La comparativa directa más relevante es con `lerobot/pi05_base`, del que este modelo es un ajuste fino completo, y con los demás checkpoints de la serie v5 entrenados con el mismo presupuesto de 15,36M muestras pero distinta selección de datos. No se dispone de datos de rendimiento para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- No evaluado en simulación: la model card indica explícitamente que falta la evaluación, por lo que no hay evidencia de rendimiento en tareas.
- Sin conjunto de validación: no se reservaron episodios, así que no existe pérdida de validación y el riesgo de sobreajuste con 50 demostraciones por tarea no está cuantificado.
- Sin domain randomization: el entrenamiento usa 500 demostraciones simuladas sin aleatorización de dominio, lo que limita la transferencia a condiciones visuales o físicas distintas.
- Licencia no disponible: no se especifica licencia, lo que impide confirmar si el uso comercial está permitido.
- Alcance restringido: el modelo está especializado en 10 tareas de manipulación bimanual YAM en simulación; no es un modelo de propósito general ni de texto.
- Idiomas no disponibles: no aplica como modelo de lenguaje, pero no se documenta ningún soporte multilingüe.
- Dependencia de parches: requiere LeRobot 0.6.1 con el parche del repositorio y cambios locales (NaN guards, corrección de logging PyAV), lo que añade fricción a la reproducción.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_elo_50
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-elo-50
- Dataset ELO-1500: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-elo-1500
- Modelo base: `lerobot/pi05_base` (referenciado en la model card, sin URL explícita)
- Código: `helen9975/RoboEval-telearms`, rama `PI05_training` @ `9dc9e9f` (referenciado en la model card, sin URL explícita)
- LeRobot 0.6.1 @ `e40b58a8` con parche `tools/install_lerobot_patch.py` (referenciado en la model card, sin URL explícita)
