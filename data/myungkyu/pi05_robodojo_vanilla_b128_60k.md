# Myungkyu/pi05_robodojo_vanilla_b128_60k

## Resumen

pi05_robodojo_vanilla_b128_60k es un modelo de vision-lenguaje-accion (VLA) para control robótico, desarrollado por el usuario Myungkyu y publicado en Hugging Face. Se trata de un fine-tune completo del modelo base lerobot/pi05_base sobre el conjunto de datos RoboDojo-Benchmark/RoboDojo, en su variante de simulación con co-entrenamiento de 35 tareas y 100 episodios por tarea, con dos brazos ARX X5. El modelo forma parte de la familia Pi0.5 y se distribuye a través de la librería LeRobot en su versión 0.5.2.

El modelo recibe tres vistas de cámara (cabeza y muñecas izquierda y derecha), un estado articular de 14 dimensiones y una instrucción de tarea en lenguaje natural, y produce un chunk de 50 acciones de 14 dimensiones de objetivos articulares absolutos. Con 4.143.404.816 parámetros (aproximadamente 4,14 mil millones) y un repositorio de 37,4 GB, es un modelo de tamaño medio que no cabe en GPUs de consumo convencionales en precisión completa.

Su relevancia actual radica en que se publica como baseline "vanilla" reproducible para el benchmark RoboDojo, con protocolo de evaluación detallado, configuraciones de inferencia explícitas y checkpoints intermedios. Esto lo convierte en una referencia útil para investigadores que necesitan comparar nuevos métodos de entrenamiento o de política robótica contra un punto de partida bien documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pi0.5 (vision-lenguaje-accion, transformer con flow matching) sobre LeRobot 0.5.2 |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 según la model card) |
| Idiomas soportados | no disponible (instrucciones de tarea en lenguaje natural, idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Chunk de accion | 50 pasos x 14 dimensiones |
| Entradas | 3 imagenes (480x640, redimensionadas a 224x224 con padding), estado articular 14-d, instruccion de tarea |
| Pasos de inferencia | 10 (flow matching) |
| Horizonte de ejecucion evaluado | 25 acciones por chunk |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Pi0.5, un modelo de vision-lenguaje-accion que combina un backbone transformer con un cabezal de flow matching para generar trayectorias de acción. La política procesa tres vistas de cámara (cabeza y muñecas izquierda y derecha) junto con el estado articular de 14 dimensiones y la instrucción de tarea, y emite un chunk de 50 acciones de 14 dimensiones mediante 10 pasos de flow matching. Las acciones son objetivos articulares absolutos (use_relative_actions: false) con normalización por cuantiles tanto del estado como de las acciones. La configuración referencia el backbone y el tokenizador del modelo base por su identificador de hub.

El entrenamiento consistió en un fine-tune completo de lerobot/pi05_base sobre el conjunto RoboDojo Sim en configuración de co-entrenamiento (35 tareas x 100 episodios, dos brazos ARX X5). Se usó AdamW con learning rate 2,5e-5, 1000 pasos de warm-up y decaimiento coseno hasta 2,5e-6, batch de 128 (16 por GPU en 8 GPUs), 60.000 pasos, semilla 1000, precisión bf16 y sin aumento de imagen. No se menciona el uso de RLHF ni DPO. El checkpoint final no incluye el estado del optimizador. La model card indica que la opción compile_model está activada con max-autotune, lo que provoca una compilación de varios minutos en la primera llamada.

## Capacidades

- Generación de trayectorias de acción robótica: produce chunks de 50 acciones de 14 dimensiones (objetivos articulares absolutos) para un robot bimanual de dos brazos ARX X5.
- Percepción visual multi-cámara: procesa simultáneamente imágenes de cabeza y de ambas muñecas a 480x640, redimensionadas internamente a 224x224 con padding.
- Condicionamiento por instrucción en lenguaje natural: la tarea se especifica mediante texto, lo que permite reutilizar la misma política para distintas tareas del entorno.
- Control bimanual: el estado y las acciones cubren 14 dimensiones (6 articulaciones + pinza por brazo).
- Ejecución con horizonte configurable: la política genera chunks de 50 pasos y se recomienda ejecutar los primeros 25 antes de volver a consultar.
- Inferencia en tiempo casi real: aproximadamente 0,15 s por llamada en una NVIDIA L40S.
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas, código ni audio en la información disponible.

## Casos de uso

- Baseline de investigación en manipulación bimanual: sirve como punto de partida reproducible para comparar nuevas políticas o métodos de entrenamiento contra el protocolo RoboDojo, con métricas de éxito y puntuación parcial ya publicadas.
- Evaluación de generalización visual: la división Generalization con variantes _random permite medir la robustez del modelo ante cambios de disposición de objetos; el modelo obtiene un 10,11 % de SR en estándar y un 0,78 % en _random, lo que lo convierte en una referencia para estudiar la brecha de generalización.
- Estudio de horizontes de ejecución: al comparar la ejecución de 25 frente a 50 acciones por chunk (con una diferencia de 4,0 puntos en Avg.-3), el modelo es útil para analizar el compromiso entre frecuencia de replanificación y estabilidad.
- Fine-tuning sobre dominios específicos: al ser un fine-tune completo de pi05_base con configuración y estadísticas de normalización incluidas, se puede reutilizar como inicialización para nuevas tareas robóticas con LeRobot.
- Reproducción de experimentos en simulación: el protocolo detallado (Isaac Sim 5.1, semillas 0-2, 50 episodios por tarea) y los checkpoints intermedios (pasos 15000, 30000 y 45000) permiten reproducir y auditar resultados.
- Docencia y divulgación en robótica VLA: la inclusión de código de carga, ajustes de inferencia y métricas desglosadas por grupo de capacidad facilita explicar el funcionamiento de un pipeline VLA completo.

## Benchmarks y rendimiento

Resultados del checkpoint final, horizonte de ejecución 25, media sobre semillas de evaluación 0-2, según el protocolo del leaderboard de RoboDojo Sim:

| Grupo | Score | SR (%) |
|---|---:|---:|
| Generalization, standard | 16,97 | 10,11 |
| Generalization, _random | 3,60 | 0,78 |
| Precision | 11,80 | 3,17 |
| Long-Horizon | 20,55 | 12,75 |
| Memory | 4,69 | 3,22 |
| Open | 3,39 | 3,17 |
| Avg.-3 | 16,33 | 8,39 |
| Avg. | 10,14 | 5,55 |

Avg.-3 por semilla: 17,25 / 16,18 / 15,56. Con ejecución del chunk completo (50 acciones): Avg.-3 12,37 (SR 6,36) y Avg. 8,12 (SR 4,60). Los checkpoints intermedios no fueron evaluados en RoboDojo. No se proporcionan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 4,14 mil millones de parámetros ocupan aproximadamente 8,3 GB solo en pesos; con activaciones y buffers de compilación se recomienda al menos 16-24 GB.
- GPU recomendadas: NVIDIA L40S (48 GB) es la usada en la evaluación oficial; también son adecuadas A100, H100 o RTX 4090 (24 GB) para inferencia en bf16.
- GPU de consumo: una RTX 4090 o RTX 3090 (24 GB) debería poder ejecutar el modelo en bf16; GPUs con menos de 16 GB requerirían cuantización, que no está documentada para este modelo.
- Opciones de despliegue: LeRobot (PI05Policy) con PyTorch y CUDA es la vía documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de política robótica.
- Latencia: aproximadamente 0,15 s por llamada en L40S, con una compilación inicial de varios minutos si compile_model está activado.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_robodojo_vanilla_b128_60k | 4,14 mil millones | no disponible | VLA bimanual, fine-tune RoboDojo | no disponible | Hugging Face (LeRobot) |
| lerobot/pi05_base | no disponible en la informacion | no disponible | VLA base Pi0.5 | no disponible | Hugging Face |
| Otros baselines RoboDojo | no disponible | no disponible | VLA para RoboDojo | no disponible | no disponible |

La información disponible no incluye datos de parámetros, contexto ni rendimiento de lerobot/pi05_base ni de otros baselines de RoboDojo, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Rendimiento bajo en términos absolutos: la tasa de éxito media es del 5,55 % (Avg.) y del 8,39 % (Avg.-3), lo que refleja que es un baseline y no un modelo listo para producción.
- Brecha de generalización severa: el SR cae del 10,11 % en disposición estándar al 0,78 % en la variante _random, lo que indica una fuerte sensibilidad a cambios en la disposición de los objetos.
- Dependencia del horizonte de ejecución: ejecutar el chunk completo de 50 acciones reduce el Avg.-3 en 4,0 puntos, por lo que el ajuste del horizonte es crítico.
- Dominio restringido: entrenado en simulación (Isaac Sim 5.1) con robots ARX X5; no hay evidencia de transferencia a robots físicos ni a otras morfologías.
- Idiomas no documentados: la instrucción de tarea se procesa en lenguaje natural, pero no se especifica qué idiomas soporta ni su calidad multilingüe.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de cualquier despliegue productivo.
- Riesgo de alucinación de acciones: como política generativa, puede producir trayectorias no válidas o inseguras fuera de la distribución de entrenamiento.
- Sesgos: no documentados en la información disponible; el conjunto de datos RoboDojo puede introducir sesgos propios de las tareas y entornos simulados.
- Checkpoints intermedios sin evaluar: los pasos 15000, 30000 y 45000 no tienen métricas publicadas en RoboDojo.
- Compilación inicial: con compile_model activado, la primera llamada tarda varios minutos, lo que puede afectar a despliegues con arranque en frío.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Myungkyu/pi05_robodojo_vanilla_b128_60k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset RoboDojo: https://huggingface.co/datasets/RoboDojo-Benchmark/RoboDojo
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs o demos.
