# AlgoDriveAI/Inferno-Exp-1.9-GSM8K

## Resumen

Inferno-Exp-1.9-GSM8K es un modelo de lenguaje experimental de 796 millones de parámetros desarrollado por AlgoDriveAI, entrenado desde cero y especializado en la resolución de problemas matemáticos de primaria al estilo GSM8K. Se trata de un transformer decoder-only con atención de consulta agrupada (GQA) de 32 capas y 1.280 de anchura, con una ventana de contexto de 2.048 tokens y tokenizador heredado de Mistral-7B-v0.1.

El modelo resuelve el 67,85 % de los problemas del conjunto de test de GSM8K en modo zero-shot con decodificación greedy, razonando en lenguaje natural dentro de un bloque de etiquetas think y escribiendo la respuesta final en `\boxed{}`. Su interés técnico radica en que el mismo checkpoint preentrenado fue ajustado dos veces con el mismo presupuesto: con las soluciones de referencia de GSM8K alcanzó un 44,35 %, mientras que con trazas de razonamiento más largas y explícitas escritas por un profesor subió hasta el 67,85 %, una mejora de 23,5 puntos atribuible únicamente al formato de los objetivos de entrenamiento.

Es una publicación de investigación, no un asistente general: rinde bien en problemas GSM8K dentro de su formato de prompt y flojea en casi todo lo demás. Su relevancia actual está en servir como base pequeña e inspeccionable para estudiar el efecto del SFT con trazas de razonamiento y como punto de partida para experimentos de RL sobre problemas matemáticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA (inferno_v1_gqa) |
| Parámetros totales | 796.099.840 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 32 capas con anchura de 1.280, atención de consulta agrupada con 20 cabezas de consulta y 4 cabezas KV (agrupación 5:1) y dimensión de cabeza 64. La capa feed-forward usa SwiGLU con tamaño interno de 5.120. La normalización es RMSNorm en configuración pre-norm, con QK-norm sin parámetros aplicada después de RoPE (base 10.000, convención intercalada par/impar). Los embeddings de entrada y la cabeza LM están atados. El tokenizador es el SentencePiece de Mistral-7B-v0.1, con vocabulario ampliado a 32.064 tokens y token de fin de documento `<|endoftext|>` con id 32000. El linaje original del checkpoint es *The Mathematician V1 (GQA)*, liberado dentro de la línea experimental Inferno.

El entrenamiento parte de un preentrenamiento desde cero y continúa con un ajuste fino supervisado de 3 épocas, unas 700 actualizaciones del optimizador y unos 5 minutos en una sola GPU. La comparación clave del autor es entre dos ajustes con el mismo presupuesto y el mismo checkpoint base: entrenar con las soluciones de referencia de GSM8K da un 44,35 %, mientras que entrenar con trazas de razonamiento más largas y con etiquetas think explícitas da un 67,85 %. El conjunto de trazas ronda las 7.200 muestras. No se ha aplicado RL, DPO ni verificación externa, y no hay intérprete de código ni calculadora en el bucle de inferencia.

## Capacidades

- Generación de texto en inglés con razonamiento paso a paso en lenguaje natural dentro de un bloque de etiquetas think.
- Resolución de problemas matemáticos de primaria al estilo GSM8K, con respuesta final en formato `\boxed{}`.
- Razonamiento de cadena de pensamiento (chain-of-thought) en texto plano, sin herramientas externas.
- Especialización en el formato de prompt propio del modelo; fuera de él el rendimiento cae.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso con herramientas.
- Capacidades multilingües limitadas al inglés.
- Sin capacidades de visión, audio ni modo de pensamiento configurable más allá del bloque think en texto.

## Casos de uso

- Investigación sobre razonamiento en modelos pequeños: sirve como baseline inspeccionable de 796M parámetros para comparar SFT con trazas de razonamiento frente a SFT solo con respuestas, replicando el experimento de 44,35 % frente a 67,85 %.
- Punto de partida para experimentos de RL: el modelo ya produce trazas de razonamiento en lenguaje natural y respuestas parseables en `\boxed{}`, lo que facilita definir una recompensa sobre la respuesta final sin necesidad de un verificador simbólico complejo.
- Evaluación de metodologías de ajuste fino: al estar entrenado con unas 7.200 trazas y un presupuesto de 3 épocas, permite estudiar la relación entre cantidad de datos de razonamiento y precisión en un entorno de cómputo reducido (unos 5 minutos por ajuste en una GPU).
- Generación de datos sintéticos de razonamiento matemático: puede usarse para producir soluciones paso a paso de problemas de aritmética elemental en inglés, que después se filtren por la respuesta final en `\boxed{}`.
- Docencia e investigación educativa sobre evaluación de modelos: útil para ilustrar cómo cambia la precisión según el protocolo de extracción de respuesta (estricto con `\boxed{}`, último número del texto o el extractor propio de GSM8K), con diferencias documentadas de 67,85 %, 68,23 % y 68,08 %.
- Benchmarking de infraestructura de inferencia: con 796M parámetros y 2.048 tokens de contexto es un modelo manejable para medir latencia y throughput de frameworks de despliegue en GPU de gama consumer.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test completo de GSM8K (1.319 problemas), zero-shot y decodificación greedy:

| Métrica | SFT con soluciones de referencia | SFT con trazas de razonamiento (este modelo) |
|---|---|---|
| Precisión estricta (último `\boxed{}` tras cerrar el bloque think) | 44,35 % | 67,85 % |
| Flexible (último número de la salida), diagnóstico | 44,35 % | 68,23 % |
| `extract_answer` propio de GSM8K, diagnóstico | 43,44 % | 68,08 % |
| Sin respuesta estricta encontrada | 4 | 57 |
| Alcanzó el límite de longitud de generación | 4 | 57 |
| Nunca cerró el bloque think | n/a | 41 |

El intervalo de confianza al 95 % para el 67,85 % es 65,3–70,4 %; para el 44,35 %, 41,7–47,0 %. Casi todos los fallos sin respuesta parseable son soluciones que agotaron el espacio de generación: los 57 casos sin parsear alcanzaron el límite de longitud y 41 seguían dentro del bloque de pensamiento.

Contexto comparativo publicado por el autor (protocolos distintos, no es una clasificación homogénea):

| Modelo | Parámetros | GSM8K | Configuración |
|---|---|---|---|
| Inferno-Exp-1.5-GSM8K | 76M | 8,87 % | zero-shot, greedy, razonamiento en lenguaje natural, RL ligero |
| MobileLLM-R1-140M-base | 140M | 16,3 % | modelo base (paper MobileLLM-R1) |
| Qwen3-0.6B ajustado en GSM8K (SFT comunitario) | 0,6B | 46,3 % | SFT en GSM8K; el base puntuó 21,0 % en el mismo montaje |
| Qwen3-0.6B, thinking off | 0,6B | 47,5 % | 10-shot, greedy (evaluación comunitaria) |
| Qwen3-0.6B-base | 0,6B | 60,9 % | modelo base (paper MobileLLM-R1) |
| MobileLLM-R1-950M-base | 950M | 61,6 % | modelo base (paper MobileLLM-R1) |
| Phi-GSM 125M (TinyGSM) | 125M | 63,1 % | soluciones en Python ejecutadas por intérprete; ajuste con 12,3M problemas sintéticos (1,8B tokens) |
| Inferno-Exp-1.9 | 796M | 67,85 % | zero-shot, greedy, razonamiento en lenguaje natural con etiquetas think; ~7,2K trazas, sin RL |
| Phi-1.5 1.3B ajustado en TinyGSM | 1,3B | 68,2 % | soluciones en Python ejecutadas por intérprete, sin verificador |
| Qwen3-0.6B + GRPO en GSM8K (comunitario) | 0,6B | 70,9 % | 10-shot, greedy, tras RL contra el evaluador de GSM8K |
| Phi-GSM 1.3B + verificador 1.3B | 2,6B total | 81,5 % | soluciones en Python; un verificador elige la mejor de 48 muestras |
| Qwen2.5-Math-1.5B-Instruct | 1,5B | 84,8 % | modelo matemático dedicado con preentrenamiento y postentrenamiento masivos |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,6 GB solo para pesos, más la caché KV y activaciones; en la práctica unos 2-3 GB con contexto de 2.048 tokens.
- En cuantización de 8 bits los pesos ocupan del orden de 0,8 GB; en 4 bits, del orden de 0,4 GB (estimación a partir del número de parámetros, no hay cuantizaciones publicadas por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; cabe holgadamente en RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100, H100 y aceleradores de gama de entrada.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer modernas, incluidas las de portátil con 4-6 GB.
- Opciones de despliegue: librería transformers con `trust_remote_code=True` (el modelo requiere código personalizado para la arquitectura `inferno_v1_gqa`). No se han publicado pesos GGUF ni convertidores para llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles. El autor solo documenta que un ajuste fino de 3 épocas con unas 700 actualizaciones tarda unos 5 minutos en una sola GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K (zero-shot, greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inferno-Exp-1.9-GSM8K | 796M | 2.048 | 67,85 % | Apache 2.0 | Hugging Face (transformers, custom_code) |
| MobileLLM-R1-950M-base | 950M | no disponible | 61,6 % | no disponible | modelo base publicado |
| Qwen3-0.6B-base | 0,6B | no disponible | 60,9 % | no disponible | modelo base publicado |
| Qwen2.5-Math-1.5B-Instruct | 1,5B | no disponible | 84,8 % | no disponible | modelo matemático dedicado |

Advertencia del propio autor: Qwen y MobileLLM son modelos de propósito general entrenados con billones de tokens, mientras que Inferno está especializado en GSM8K; igualarlos en esta tarea no implica igualarlos en capacidades generales. Phi-GSM muestra a dónde llega un ajuste sintético masivo con ejecución de código; Inferno resuelve cada paso en lenguaje natural dentro del modelo con unas 7.200 muestras de entrenamiento.

## Limitaciones y advertencias

- Modelo experimental de investigación: el autor lo declara explícitamente no apto para chat general, preguntas factuales, programación, tutoría de estudiantes reales sin revisar su trabajo ni para decisiones que importen.
- Riesgo de alucinación alto en dominios fuera de GSM8K: el autor indica que es débil en casi todo lo que no sea un problema matemático de primaria en su formato de prompt.
- Formato de prompt específico: el rendimiento de 67,85 % se obtiene con el formato propio del modelo (bloque think y respuesta en `\boxed{}`); fuera de ese formato el rendimiento no está garantizado.
- Límite de longitud de generación: 57 de las respuestas sin parsear agotaron el límite de generación y 41 seguían dentro del bloque de pensamiento, lo que sugiere que el presupuesto de tokens de salida debe ser amplio para problemas largos.
- Contexto limitado a 2.048 tokens, insuficiente para conversaciones largas o documentos extensos.
- Solo inglés: no hay soporte multilingüe documentado.
- Sin herramientas: no hay intérprete de código, calculadora, verificador ni votación por mayoría; todos los pasos se calculan en lenguaje natural dentro del modelo.
- Licencia Apache 2.0: permite uso comercial, pero el carácter experimental y las limitaciones de capacidad hacen desaconsejable su uso en producción fuera de tareas de investigación.
- Cero descargas y un solo like en el Hub en el momento de la consulta: ecosistema mínimo, sin cuantizaciones ni integraciones de terceros publicadas.
- Requiere `trust_remote_code=True` por el código personalizado de la arquitectura `inferno_v1_gqa`, lo que implica revisar el código remoto antes de ejecutarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlgoDriveAI/Inferno-Exp-1.9-GSM8K
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Tokenizador base Mistral-7B-v0.1: https://huggingface.co/mistralai/Mistral-7B-v0.1
