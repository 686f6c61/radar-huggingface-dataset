# botdevhq/DeepSeek-V4.1-Flash-1214-MLX-256GB

## Resumen

DeepSeek-V4.1-Flash-1214-MLX-256GB es una cuantización comunitaria del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214` publicada por botdevhq (bot.dev), optimizada para ejecutarse en un único Mac Studio con Apple Silicon M5 Ultra y 256 GB de memoria unificada. El modelo base es un transformer MoE de 40 capas decodificadoras con 384 expertos enrutados por capa (top-6) y tres etapas de decodificación especulativa MTP denominadas DSpark. La cuantización emplea formato MLX affine con precisión mixta de 2, 3 y 4 bits exclusivamente en los expertos enrutados, dejando el resto de componentes (spine, torre de visión, embeddings, routers, LM head) en formatos de mayor precisión como MXFP8, MXFP4, BF16 o F32.

El objetivo de esta variante es hacer viable la inferencia de un modelo de gran tamaño en hardware de consumo profesional con memoria unificada, manteniendo una ventana de contexto de 262 144 tokens y cuatro slots concurrentes dentro del límite de 224 GiB de GPU wired de Apple Silicon. Según la model card, el resultado ocupa 204,5 GiB en GPU en reposo y 209,4 GiB en pico, con 0,00 GiB de swap.

La relevancia actual radica en que demuestra que es posible servir modelos MoE de frontera en un solo equipo de escritorio con cuantización selectiva por capas guiada por sensibilidad Hessiana, sin binarios personalizados: usa cuantización MLX estándar y carga en `mlx-serve` v26.12.4 de upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas decodificadoras, 384 expertos enrutados por capa, top-6), con decodificación especulativa MTP DSpark de 3 etapas y torre de visión |
| Parametros totales | No disponible (el recuento del repo no está verificado y la model card no lo indica) |
| Parametros activos | No disponible (top-6 de 384 expertos por capa, sin cifra total publicada) |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | MLX affine 2/3/4-bit con group size 128 en expertos enrutados; MXFP8 en spine; MXFP4 en DSpark MTP; BF16 en visión, embeddings, norms, routers, HC weights y LM head; int8row en tablas Engram |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), con tablas Engram int8row transmitidas desde disco |
| Tamaño del repositorio | 419,4 GB |
| Librería | mlx |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas decodificadoras, cada una con 384 expertos enrutados y selección top-6. Cada experto contiene tres proyecciones de igual tamaño: `gate`, `up` y `down`. Adicionalmente, el modelo incorpora un spine con atención, expertos compartidos, `wq_a`, `wkv`, indexer y capas densas; una torre de visión; tres etapas de decodificación especulativa MTP llamadas DSpark; y tablas Engram de búsqueda externa.

La cuantización aplicada por botdevhq es selectiva por capas y guiada por un ranking de traza Hessiana calculado sobre un conjunto de calibración multi-dominio de 31 005 tokens (código, documentación técnica, matemáticas, prosa y llamadas a herramientas). Las capas 0 a 22 usan 2 bits en `gate`/`up` y 3 bits en `down`; las capas 23 a 37 usan 3 bits en ambas proyecciones; y las capas 38 y 39 usan 3 bits en `gate`/`up` y 4 bits en `down` para evitar bucles de repetición autorregresiva. El coste nominal de los expertos enrutados es de 2,63 bits por peso antes de escalas y aproximadamente 2,88 bits incluyendo escala y sesgo BF16 por grupo de 128 pesos.

El método de cuantización no usa min/max ingenuo: para cada grupo de 128 pesos ejecuta en GPU una búsqueda de rango óptimo con 8 candidatos de recorte y, a continuación, mínimos cuadrados alternantes para resolver escala y sesgo en forma cerrada, redondeando a BF16 y recodificando en dos pasadas. Según la model card, esto reduce el MSE de cuantización un 39,2 % a 2 bits y un 41,4 % a 3 bits en los expertos enrutados de la capa 0 frente a min/max. No se dispone de información sobre el entrenamiento original del modelo base (tokens, composición del dataset, RLHF o DPO).

## Capacidades

- Generación de texto y conversación multi-turno con ventana de 262 144 tokens.
- Razonamiento y matemáticas (capacidad inferida del modelo base; sin benchmarks publicados en la información disponible).
- Generación y refactorización de código, con rendimiento medido de 96,4 a 127,6 tok/s en codegen y 109,9 tok/s en refactorización de código.
- Llamadas a herramientas en formato JSON, con 127,0 tok/s medidos en tool calls.
- Decodificación especulativa mediante DSpark MTP, con 76,4 tok/s en prosa frente a 67,4 tok/s sin MTP.
- Capacidades de visión mediante la torre de visión en BF16 (heredada del modelo base).
- Concurrencia de 4 a 8 slots con ventana compartida y recuperación de aguja en contexto largo (4/4 y 8/8 needles en las pruebas de la model card).
- Recuperación externa mediante tablas Engram transmitidas desde disco (189,13 GiB en disco).
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local para un único desarrollador: el modelo mantiene 262 144 tokens de contexto y alcanza 96,4 a 127,6 tok/s en codegen sobre M5 Ultra, lo que permite cargar repositorios completos o varios ficheros en la ventana y refactorizar sin salir del equipo.
- Automatización de agentes con tool calling: los 127,0 tok/s en llamadas JSON y la protección de las capas 38 y 39 con 4 bits en `down_proj` reducen los bucles de repetición típicos de agentes, lo que lo hace adecuado para pipelines de herramientas encadenadas.
- Atención al cliente automatizada: la model card reporta un 81,9 % de precisión factual y un 66,7 % de respuestas listas para cliente en una evaluación propia de 72 casos reales de soporte (`chat-ai-v3`), con concurrencia de 4 a 8 slots para atender varias conversaciones simultáneas.
- Procesamiento de documentos largos con recuperación de aguja: el modelo mantiene 4 905 tok/s de prefill a 244K de contexto con acierto exacto de aguja y 94,5 tok/s de decode, adecuado para análisis de contratos, informes o bases de conocimiento extensas.
- Servidor de inferencia multi-cliente en un solo equipo: con 8 slots y 16K de contexto compartido alcanza 276,5 tok/s agregados sostenidos (8/8 needles, 207,0 GiB wired, 0,00 GiB swap), suficiente para un equipo pequeño o un entorno de desarrollo compartido.
- Análisis de imágenes con contexto textual largo: la torre de visión en BF16 permite combinar entrada visual con ventanas de contexto de hasta 262K tokens, útil para revisión de capturas, documentación escaneada o interfaces.
- Evaluación de modelos y prototipado de investigación: al ser una cuantización MLX estándar que carga en `mlx-serve` upstream sin binarios personalizados, sirve para comparar el impacto de la cuantización selectiva frente al modelo base en tareas concretas.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye métricas de rendimiento y una evaluación propia de soporte:

| Metrica | Valor |
|---|---|
| Decode plano (`--no-mtp`) | 67,4 tok/s (851 GB/s de ancho de banda efectivo de pesos) |
| Decode en prosa con `--dspark` | 76,4 tok/s |
| Codegen | 96,4 a 127,6 tok/s |
| Refactorización de código | 109,9 tok/s |
| Tool calls JSON | 127,0 tok/s |
| Prefill a 70K | 6 329 tok/s |
| Prefill a 162K | 6 005 tok/s |
| Prefill a 244K | 4 905 tok/s (needle hit exacto, 94,5 tok/s decode, 208,5 GiB wired, 0,00 GiB swap) |
| Concurrencia c=4 en coding | 184,3 tok/s agregados (46,1 tok/s por slot) |
| Concurrencia c=8 con KB compartida de 8K | 228,2 tok/s agregados (28,5 tok/s por slot) |
| Concurrencia 4x32K | 140,9 tok/s agregados (4/4 needles) |
| Concurrencia 8x16K | 276,5 tok/s agregados (8/8 needles, 207,0 GiB wired) |
| Evaluación de soporte `chat-ai-v3` (72 casos) | 81,9 % factual (59/72), 66,7 % listas para cliente (48/72) |
| Comparación con build 1017 FITQ 256 GB | 54,2 % listas para cliente |
| Comparación con DeepSeek-V4.1-Flash en cloud (1017) | 58,3 % listas para cliente |
| Comparación con 1214 lossless | 79,2 % factual, 59,7 % listas para cliente |

## Requisitos de hardware

- Memoria unificada: 204,5 GiB GPU wired en reposo y 209,4 GiB en pico, dentro del límite de 224 GiB de Apple Silicon; 189,13 GiB adicionales en disco para las tablas Engram.
- Equipo objetivo: Apple Mac Studio con M5 Ultra y 256 GB de memoria unificada (SSD interno).
- GPU recomendadas: Apple M5 Ultra 256 GB es el único hardware validado en la model card. No se han publicado requisitos para NVIDIA (A100, H100, RTX 4090) ni para otras configuraciones de Apple Silicon.
- Cabe en GPU de consumo: no en el sentido habitual (RTX 4090 con 24 GB); requiere un equipo Apple Silicon de 256 GB de memoria unificada.
- Opciones de despliegue: `mlx-serve` v26.12.4 de upstream (https://github.com/ddalcu/mlx-serve), con `--prefill-chunk 8192` y `--dspark` para decodificación especulativa. Al ser MLX affine estándar, cualquier runtime MLX puede leer los pesos.
- Latencia y throughput: ver la tabla de benchmarks; el throughput agregado sostenido oscila entre 140,9 y 276,5 tok/s según el escenario de concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 MLX 256 GB (esta ficha) | No disponible (40 capas, 384 expertos, top-6) | 262 144 tokens | 66,7 % listas para cliente en `chat-ai-v3`; 67,4 a 127,0 tok/s en M5 Ultra | MIT | Hugging Face (botdevhq) |
| DeepSeek-V4.1-Flash-1214 lossless | No disponible | No disponible | 79,2 % factual, 59,7 % listas para cliente en `chat-ai-v3` | No disponible | Hugging Face (deepseek-ai) |
| Build 1017 FITQ 256 GB | No disponible | No disponible | 54,2 % listas para cliente en `chat-ai-v3` | No disponible | No disponible |
| DeepSeek-V4.1-Flash en cloud (1017) | No disponible | No disponible | 58,3 % listas para cliente en `chat-ai-v3` | No disponible | Servicio cloud |

## Limitaciones y advertencias

- La cuantización de 2 bits en `gate`/`up` de las capas 0 a 22 introduce pérdida de precisión; aunque la model card reporta una reducción del MSE del 39,2 % frente a min/max, no hay benchmarks estándar que cuantifiquen la degradación frente al modelo lossless.
- El modelo requiere 256 GB de memoria unificada en Apple Silicon; no es desplegable en GPUs NVIDIA convencionales ni en equipos Apple con menos memoria.
- La evaluación de calidad se limita a un conjunto propio de 72 casos de soporte (`chat-ai-v3`), sin benchmarks públicos independientes (MMLU, HumanEval, GSM8K).
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- La licencia MIT del repositorio de cuantización no implica necesariamente que el modelo base tenga la misma licencia; debe verificarse en `deepseek-ai/DeepSeek-V4.1-Flash-1214`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente (creada el 14 de diciembre de 2026) sin validación comunitaria extensa.
- Las tablas Engram se transmiten desde disco (189,13 GiB), por lo que el rendimiento depende de la velocidad del SSD interno.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/botdevhq/DeepSeek-V4.1-Flash-1214-MLX-256GB
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime `mlx-serve`: https://github.com/ddalcu/mlx-serve
- Autor: https://bot.dev
