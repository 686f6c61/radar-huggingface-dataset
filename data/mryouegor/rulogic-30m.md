# mryouegor/RuLogic-30M

## Resumen

RuLogic-30M es un modelo de lenguaje de 30,29 millones de parámetros entrenado desde cero por el desarrollador independiente mryouegor, orientado exclusivamente al ruso y especializado en matemáticas y lógica deductiva. Se distribuye en la versión v2.1, construida sobre una base preentrenada (RuLogic-30M-Base, tras 1,2 mil millones de pasos con `val_ppl = 7,53`) y posteriormente refinada con GRPO, la técnica de optimización por preferencias empleada en la familia DeepSeek.

Su relevancia radica en dos factores: por un lado, demuestra que es posible entrenar un modelo razonador funcional en una única GPU de consumo (una NVIDIA RTX 5070 de 12 GB); por otro, compite con modelos mucho mayores en pruebas de razonamiento en ruso. Según los datos del autor, supera ligeramente a ruGPT2-125M de Sber (4,1 veces más grande) en la media de seis pruebas de opción múltiple de MERA, con un 41,4 % frente al 42,6 % de este último, aunque pierde en varias tareas individuales.

El modelo incorpora un modo "AUTO" que decide cuándo responder de forma directa y cuándo activar un razonamiento paso a paso delimitado por etiquetas think, con la respuesta final encapsulada en `\boxed{}`. Está pensado como pieza educativa y de investigación sobre entrenamiento desde cero de modelos pequeños con capacidades emergentes de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, SwiGLU y QK-Norm (estilo DeepSeek) |
| Parametros totales | 30.292.352 (30,29 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16; el repo ocupa 0,1 GB) |
| Idiomas soportados | Ruso (100 %); sin soporte de programación declarado |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16), con código de modelado propio (`modeling_rulogic.py`) y tokenizer.json |
| Libreria | PyTorch |
| Pipeline | text-generation |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 30,29 M de parámetros entrenado íntegramente desde cero, sin destilación ni inicialización a partir de un modelo previo. Incorpora tres decisiones arquitectónicas propias de modelos modernos de mayor escala: atención con query grouping (GQA), activación SwiGLU en las capas feed-forward y normalización QK-Norm sobre las consultas y claves de atención. El tokenizador se distribuye como `tokenizer.json` y el código de inferencia se carga dinámicamente desde el repositorio (`modeling_rulogic.py`), lo que implica que no es compatible de forma nativa con `transformers` sin ese fichero.

El entrenamiento se divide en dos fases. La primera es un preentrenamiento de 1,2 mil millones de pasos que da lugar al modelo base (RuLogic-30M-Base), con una perplejidad de validación de 7,53. La segunda es un ajuste con GRPO (Group Relative Policy Optimization), la técnica de RL sin crítico popularizada por DeepSeek, que dota al modelo del modo AUTO: la capacidad de decidir cuándo responder directamente y cuándo emitir una cadena de razonamiento entre etiquetas think antes de dar la respuesta en `\boxed{}`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del corpus ni los detalles del conjunto de preferencias usado en GRPO.

## Capacidades

- Generación de texto en ruso con registro conversacional y explicativo.
- Razonamiento matemático y lógico de tipo escolar, con modo de razonamiento paso a paso activable automáticamente.
- Modo AUTO: el modelo decide por sí mismo si responde de forma directa o si activa el razonamiento extendido con etiquetas think.
- Respuesta final estructurada en `\boxed{}` para problemas matemáticos y lógicos.
- Comprensión lectora y respuesta a preguntas de sí/no en ruso (BoolQ-RU).
- Sentido común y relaciones causa-efecto a nivel básico (PARus, HellaSwag-RU).
- Conocimiento de ciencia escolar en ruso (RuWorldTree).
- Sin capacidades de programación (declarado explícitamente como 0 %).
- No se documentan tool calling, function calling, capacidades de agente, visión ni audio.

## Casos de uso

- Investigación educativa sobre entrenamiento desde cero: sirve como caso reproducible de un modelo de 30 M entrenado en una sola GPU de consumo, útil para estudiar cómo emergen capacidades de razonamiento en modelos pequeños con GRPO.
- Experimentación con modos de razonamiento adaptativo: el modo AUTO permite estudiar políticas de activación de cadena de pensamiento y compararlas con modelos que siempre razonan o que nunca lo hacen.
- Tutor de matemáticas escolares en ruso: puede resolver ecuaciones y problemas aritméticos sencillos mostrando el paso a paso, adecuado para prototipos de asistentes educativos de bajo coste.
- Clasificación y respuesta a preguntas de comprensión lectora: su 63,5 % en BoolQ-RU lo hace utilizable en tareas de verificación de afirmaciones sobre un texto en ruso, con revisión humana.
- Evaluación comparativa de modelos pequeños en MERA: sirve como línea base ligera (0,1 GB) para benchmarking de razonamiento en ruso frente a modelos de mayor tamaño.
- Despliegue en entornos con recursos mínimos: al ocupar unos 60 MB en BF16, puede ejecutarse en CPU o en GPUs integradas para demos interactivas y pruebas de integración continua.
- Filtrado y generación de preguntas de opción múltiple: puede emplearse para generar variantes de preguntas de lógica y matemáticas en ruso dentro de pipelines de aumento de datos, con validación posterior.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente). La columna "azar" indica la precisión esperada por respuesta aleatoria.

| Benchmark | Azar | ruGPT2-125M (125,2 M) | RuLogic-30M Base (30,3 M) | RuLogic-30M v2.1 (30,3 M) |
|---|---:|---:|---:|---:|
| MERA / MathLogicQA | 25 % | 24,0 % | 28,5 % | 29,0 % |
| MERA / SimpleAr | 0 % | 0,0 % | 2,5 % | 1,7 % |
| GSM8K-RU (test) | 0 % | 3,8 % | 0,0 % | 3,8 % |
| MERA / RuWorldTree | 25 % | 27,8 % | 24,3 % | 26,1 % |
| BoolQ-RU | 50 % | 63,5 % | 63,5 % | 63,5 % |
| MERA / RWSD | 50 % | 44,6 % | 44,6 % | 44,6 % |
| MERA / PARus | 50 % | 57,0 % | 50,0 % | 52,0 % |
| HellaSwag-RU | 25 % | 39,0 % | 35,5 % | 33,5 % |
| Media (6 pruebas de opción múltiple) | 37,5 % | 42,6 % | 41,1 % | 41,4 % |
| Media (8 pruebas) | 28,1 % | 32,5 % | 31,1 % | 31,8 % |

Lectura de los datos: el modelo supera a ruGPT2-125M en MathLogicQA (+5,0 puntos) y en SimpleAr, empata en BoolQ-RU y GSM8K-RU, y queda por debajo en RuWorldTree, PARus y HellaSwag-RU. El ajuste con GRPO mejora MathLogicQA y PARus respecto a la base, pero degrada SimpleAr y HellaSwag-RU. En GSM8K-RU, el 3,8 % coincide con el de ruGPT2-125M y está muy lejos de un uso fiable en problemas de varios pasos.

## Requisitos de hardware

- VRAM para inferencia: unos 60 MB en BF16 para los pesos; con overhead de activaciones y caché KV, cabe holgadamente en cualquier GPU con 1 GB o más.
- GPU recomendadas: cualquier GPU moderna; el autor lo entrenó en una NVIDIA RTX 5070 de 12 GB. Funciona igualmente en RTX 4090, A100, H100 o GPUs integradas.
- GPU de consumo: sí, en todas las gamas actuales, incluidas GTX 16xx y superiores; también en CPU (con `torch.float32`).
- Opciones de despliegue: al requerir `modeling_rulogic.py` cargado desde el repositorio, no es compatible de forma directa con vLLM, TGI, llama.cpp u Ollama sin conversión previa. El despliegue documentado es PyTorch nativo con `transformers`-style `from_pretrained` sobre el directorio descargado.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño, se espera latencia de milisegundos por token en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MERA MathLogicQA | MERA PARus | BoolQ-RU | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| RuLogic-30M v2.1 | 30,3 M | No disponible | 29,0 % | 52,0 % | 63,5 % | MIT | Hugging Face |
| ruGPT2-125M (Sber) | 125,2 M | No disponible | 24,0 % | 57,0 % | 63,5 % | No disponible en la información | Hugging Face |
| RuLogic-30M Base | 30,3 M | No disponible | 28,5 % | 50,0 % | 63,5 % | MIT | Hugging Face |

La comparación se limita a los modelos incluidos en la model card. No se dispone de datos de otros modelos pequeños en ruso (por ejemplo, de la familia ruAdapt o de variantes de TinyLlama ajustadas a ruso) en la información proporcionada, por lo que no se incluyen.

## Limitaciones y advertencias

- Rendimiento muy bajo en GSM8K-RU (3,8 %) y SimpleAr (1,7 %): no es fiable para problemas matemáticos de varios pasos ni para aritmética generativa.
- En varias pruebas queda por debajo del azar o cerca de él (RWSD con 44,6 % frente al 50 % esperado por azar), lo que indica que no resuelve tareas de correferencia tipo Winograd.
- Riesgo elevado de alucinación y de razonamientos plausibles pero incorrectos, especialmente fuera del dominio de matemáticas escolares.
- Modelo monolingüe en ruso: no se ha entrenado para castellano ni para otros idiomas; su uso fuera del ruso no está soportado.
- Sin capacidades de programación declaradas; no debe emplearse para generación de código.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- La licencia MIT permite uso comercial, pero el modelo no incluye garantías de calidad para producción; conviene revisión humana en cualquier aplicación sensible.
- Requiere cargar código personalizado (`modeling_rulogic.py`) desde el repositorio, lo que implica revisar el código antes de ejecutarlo en entornos de producción.
- No se documentan sesgos específicos, pero al entrenarse desde cero con un corpus no detallado, pueden aparecer sesgos propios del corpus ruso utilizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mryouegor/RuLogic-30M
- Modelo base: https://huggingface.co/mryouegor/RuLogic-30M-Base
- Repositorio GitHub del proyecto: https://github.com/JaverHEyGG/RuLogic-30M
- Benchmark MERA: https://github.com/MERA-evaluation/MERA
- Dataset BoolQ-RU: https://huggingface.co/datasets/d0rj/boolq-ru
- Dataset GSM8K-RU: https://huggingface.co/datasets/d0rj/gsm8k-ru
