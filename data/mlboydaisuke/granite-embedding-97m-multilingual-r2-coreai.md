# mlboydaisuke/Granite-Embedding-97M-Multilingual-R2-CoreAI

## Resumen

Granite-Embedding-97M-Multilingual-R2-CoreAI es la exportación a Core AI del modelo de embeddings de IBM `granite-embedding-97m-multilingual-r2`, realizada por el usuario `mlboydaisuke`. Core AI es el runtime de ML en dispositivo de Apple para iOS 27 y macOS 27, sucesor de Core ML, que ejecuta modelos exportados con `coreai-torch` como bundles `.aimodel` sobre GPU o Neural Engine. El resultado es un encoder estático de 97 millones de parámetros que produce vectores unitarios de 384 dimensiones, pensado para búsqueda semántica y recuperación de información totalmente en dispositivo.

El modelo base es un ModernBERT de 12 capas con atención global en las capas 0, 3, 6 y 9 y atención local con ventana deslizante de radio 64 en las otras ocho, vocabulario de 180.000 tokens y pooling CLS seguido de normalización L2 dentro del grafo. Es el embedder más pequeño del catálogo Core AI citado en la model card (390 MB en fp32, frente a 1,2 GB de EmbeddingGemma-300m y 1,1 GB de Qwen3-Embedding-0.6B) y el primero con arquitectura de encoder pura, ya que el resto son decoders causales usados como encoder.

Su relevancia radica en que permite búsqueda semántica multilingüe (japonés e inglés entre sus idiomas) en iPhone y Mac sin conexión, con latencias medidas de 5,54 ms por consulta en ventana de 128 tokens sobre un iPhone 17 Pro. La licencia Apache-2.0 del modelo base facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder), 12 capas, hidden 384, 12 cabezas de 32, MLP GLU 1536 con SiLU |
| Parametros totales | 97M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 o 512 tokens segun variante exportada (S = 128 o 512) |
| Tipos de cuantizacion | fp32 y w8 con tabla fp32 (pesos de 8 bits, tabla de cuantizacion en fp32) |
| Idiomas soportados | multilingue, con japones e ingles confirmados |
| Licencia | Apache-2.0 |
| Formato de pesos | bundles `.aimodel` de Core AI (exportados desde safetensors del modelo base) |

Datos adicionales de arquitectura: vocabulario de 180.000 tokens, atencion global en capas 0, 3, 6 y 9 con RoPE θ 150.000, atencion local con radio inclusivo 64 (129 claves por consulta interior) y RoPE θ 160.000, todo sin sesgos (atencion, MLP y LayerNorm con ε 1e-5). La capa 0 no tiene pre-norm de atencion. El pooling es CLS y la normalizacion L2 se aplica en el grafo.

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 97M de parametros. La combinacion de atencion global en cuatro capas y atencion local con ventana deslizante en las ocho restantes reduce el coste cuadratico del mecanismo de atencion manteniendo alcance global en puntos clave de la red. El vocabulario de 180.000 tokens y el uso de RoPE con dos valores de theta distintos (150.000 en capas globales, 160.000 en locales) son caracteristicas del checkpoint base de IBM.

La exportación a Core AI es estática: una sola pasada forward sobre una rejilla con padding a la derecha devuelve un vector unitario de 384 dimensiones. No hay bucle autorregresivo, ni caché KV, ni cabeza de lenguaje; se ejecuta como un `.aimodel` plano mediante `AIModel.run`, no a través del motor de Apple para modelos de lenguaje. El contrato del grafo fija entrada `input_ids` int32 de forma [1, S], `attention_mask` int32 de forma [1, S] con 1 sobre tokens reales y 0 sobre padding, y salida `embedding` fp32 de forma [1, 384]. El batch es 1.

El proceso de tokenizacion es parte crítica del contrato: sin prefijo, sin stripping y sin normalizacion; se tokeniza con el `tokenizer.json` del checkpoint (regex `Split(Isolated)` → `ByteLevel` sin espacio de prefijo → byte BPE con `ignore_merges = true`), se trunca el cuerpo a S−2 y se envuelve con `[CLS 179934]` y `[SEP 179938]`, rellenando con `PAD 179935` y máscara 0. La similitud se calcula como producto escalar de vectores unitarios. No se ha publicado información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO en la información disponible.

## Capacidades

- Generacion de embeddings de texto: una pasada forward devuelve un vector unitario de 384 dimensiones con pooling CLS y normalizacion L2.
- Similitud semantica: la similitud entre textos se obtiene como producto escalar de los vectores unitarios.
- Recuperacion de informacion y busqueda semantica: el pipeline declarado es `sentence-similarity`, con uso previsto en búsqueda por significado sobre notas y documentos.
- Capacidades multilingues: el modelo base es multilingüe, con japonés e inglés confirmados entre sus idiomas.
- Ejecucion en dispositivo en Apple Silicon: bundles `.aimodel` para macOS 27 e iOS 27, con variantes compiladas para iPhone 17 Pro y ejecución sobre GPU (plan MPSGraph/Metal) o Neural Engine.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.

## Casos de uso

- Busqueda semantica en notas personales en iPhone: la app de ejemplo CoreAISearchiOS descarga la variante `ios/fp32-s128` y busca por significado en las notas del usuario, con 16,5 ms por consulta en un iPhone 18 Pro. Es adecuado por su tamaño reducido (390 MB en fp32) y su latencia de milisegundos de un dígito en la variante de 128 tokens.
- Recuperacion aumentada en aplicaciones moviles sin conexion: indexar documentos locales en japonés e inglés y recuperar fragmentos relevantes antes de pasarlos a un LLM en dispositivo o remoto, aprovechando que el encoder no necesita red ni servicio externo.
- Clasificacion y agrupamiento de textos: generar embeddings de tickets, correos o reseñas y aplicar clustering o clasificación por vecino más cercano, con la ventaja de que el modelo cabe en memoria junto al resto de la app (640 MB de huella pico del proceso en la medición de iPhone 17 Pro).
- Deduplicacion y deteccion de near-duplicates en corpus multilingues: comparar embeddings por producto escalar para identificar documentos casi idénticos en pipelines de ingesta, con coste de inferencia de 5,54 ms por texto en S=128.
- Filtrado semantico previo a generacion: en un pipeline de agentes en dispositivo, usar el embedder para seleccionar los fragmentos de contexto relevantes y reducir la ventana que se pasa al modelo generativo, lo que ahorra memoria y latencia.
- Busqueda en aplicaciones de escritorio en macOS 27: ejecutar el bundle en Mac con GPU o Neural Engine para búsqueda semántica local en correo, archivos o bases de conocimiento, sin enviar datos a servidores.
- Sistemas de recomendacion por contenido: calcular embeddings de ítems y usuarios a partir de descripciones textuales y puntuar por similitud, con la ventaja de que el modelo es pequeño y determinista.

## Benchmarks y rendimiento

La model card incluye mediciones de rendimiento en iPhone 17 Pro (iPhone18,1), iOS 27.0 build 24A437, con bundles `h18p` cargados por el loader nativo `AIModel`, GPU preferida (plan MPSGraph/Metal). Cada fila usa 35 textos de Hugging Face, 105 muestras en caliente y estado térmico fair antes y después. La huella pico es la del proceso completo, incluyendo tokenizador y hashing de archivos. Medido el 2026-09-19.

| Variante | S | Gate | Min coseno vs HF | Max abs err | Carga | Primera tras carga | Mediana en caliente | Huella pico |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| fp32 | 128 | 35/35 | 0,999999999999407 | 1,97e-7 | 81 ms | 23,1 ms | 5,54 ms | 640 MB |
| fp32 | 512 | 35/35 | 0,999999999999486 | 2,38e-7 | 586 ms | 39,9 ms | 20,99 ms | 640 MB |
| w8 / tabla fp32 | 128 | 35/35 | 0,999410 | 5,67e-3 | 61 ms | 25,3 ms | 6,64 ms | 555 MB |

La model card señala que la calidad de recuperación relativa a EmbeddingGemma-300m y Qwen3-Embedding-0.6B no se midió; el conjunto de prueba (35 textos, 4 consultas, 12 documentos) es un instrumento de paridad, no un benchmark. No se han publicado resultados de benchmarks de recuperación (MTEB u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 390 MB para el modelo en fp32 según la model card; huella pico del proceso de 640 MB en iPhone 17 Pro con la variante fp32 y 555 MB con w8 en S=128.
- GPU recomendadas: Apple Silicon con Core AI (macOS 27 e iOS 27). Se han medido bundles compilados para iPhone 17 Pro (`h18p`) y una app de ejemplo medida en iPhone 18 Pro.
- Cabe en hardware de consumo: si, en iPhone 17 Pro y superiores y en Mac con Apple Silicon; no aplica a GPUs NVIDIA o AMD porque el formato `.aimodel` es específico de Core AI.
- Opciones de despliegue: runtime Core AI de Apple mediante `AIModel.run` con bundles `.aimodel`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con este formato.
- Latencia y throughput: mediana en caliente de 5,54 ms por consulta en S=128 fp32, 20,99 ms en S=512 fp32, 6,64 ms en S=128 w8; primera inferencia tras carga de 23,1 ms (S=128 fp32) y 39,9 ms (S=512 fp32); carga del bundle de 81 ms (S=128 fp32) y 586 ms (S=512 fp32). En la app de ejemplo, 16,5 ms por consulta en iPhone 18 Pro (mediana de 10 consultas en un lanzamiento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite-Embedding-97M-Multilingual-R2-CoreAI | 97M | 128 o 512 (segun variante) | ModernBERT encoder | Apache-2.0 | Hugging Face, formato `.aimodel` |
| EmbeddingGemma-300m | 300M | no disponible | no disponible | no disponible | citado en la model card con 1,2 GB en fp32 |
| Qwen3-Embedding-0.6B | 0,6B | no disponible | decoder causal usado como encoder | no disponible | citado en la model card con 1,1 GB en fp32 |

La model card indica que el modelo es el embedder más pequeño del catálogo Core AI (390 MB fp32 frente a 1,2 GB de EmbeddingGemma-300m y 1,1 GB de Qwen3-Embedding-0.6B) y el primero con arquitectura de encoder pura, ya que los otros dos son decoders causales ejecutados como encoder. No se ha medido la calidad de recuperación frente a esos modelos en la información disponible.

## Limitaciones y advertencias

- Es un encoder, no un generador: no produce texto, no soporta tool calling ni razonamiento multi-paso. Cualquier expectativa de uso como LLM es incorrecta.
- La calidad de recuperación no está medida frente a alternativas: la model card advierte explícitamente que el conjunto de prueba es un instrumento de paridad y no un benchmark.
- La tokenizacion es parte crítica del contrato: usar `sentence-transformers` (que hace stripping) o un BPE que ignore `ignore_merges` produce resultados distintos; truncar después de añadir los tokens especiales pierde el SEP y rellenar con 0 usa un token distinto. Todos estos errores son silenciosos.
- Longitud máxima limitada a 128 o 512 tokens según la variante exportada; no hay truncado de dimensión disponible en este modelo.
- Batch fijo a 1 en el contrato del grafo; no se documenta soporte para lotes mayores.
- Dependencia de plataforma: los bundles `.aimodel` solo se ejecutan en Core AI (iOS 27 y macOS 27); no son portables a otros runtimes.
- Idiomas: aunque el modelo base es multilingüe, solo japonés e inglés están confirmados explícitamente en la información disponible; el rendimiento en otros idiomas no está documentado.
- Sesgos y alucinación: no hay información sobre sesgos del modelo base en la información disponible; al ser un encoder, no genera texto y por tanto no alucina en el sentido generativo, pero la similitud puede reflejar sesgos del corpus de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las condiciones del runtime Core AI de Apple son independientes de la licencia del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Granite-Embedding-97M-Multilingual-R2-CoreAI
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
- Ficha del modelo en el zoo Core AI: https://github.com/john-rocky/coreai-model-zoo/blob/main/models/granite-embedding-97m/README.md
- App de ejemplo CoreAISearchiOS: https://github.com/john-rocky/coreai-samples/tree/main/CoreAISearchiOS
- Tokenizador de referencia en Python: https://github.com/john-rocky/coreai-model-zoo/blob/main/conversion/granite_embedding/_granite_tokenizer.py
- Benchmark de LLMs en Apple Silicon: https://github.com/john-rocky/apple-silicon-llm-bench
- Leaderboard DeviceMark: https://devicemark.github.io/
