# litert-community/LFM2.5-Embedding-350M

## Resumen

LFM2.5-Embedding-350M (LiteRT) es la conversión a LiteRT (`.tflite` y `.litertlm`) del modelo de embeddings multilingüe LiquidAI/LFM2.5-Embedding-350M, publicada por la comunidad litert-community. Se trata de un bi-encoder denso de 350 millones de parámetros construido sobre la columna vertebral híbrida LFM2 (convoluciones cortas con compuertas y atención con grouped-query attention) que produce un único vector de 1024 dimensiones, normalizado L2, por cada texto. Su propósito es la extracción de características y la similitud semántica: búsqueda semántica, recuperación de información y RAG ejecutados íntegramente sin conexión en CPU.

La relevancia de esta ficha radica en que permite desplegar un modelo de embeddings de calidad en dispositivos móviles y equipos de escritorio sin GPU ni servicios en la nube. El modelo base soporta 11 idiomas (inglés, español, alemán, francés, italiano, portugués, árabe, sueco, noruego, japonés y coreano) y una longitud máxima de contexto de 512 tokens. LiteRT es el runtime on-device de Google, el nuevo nombre de TensorFlow Lite, y esta publicación incluye además ficheros `.litertlm` compatibles con el EmbeddingEngine de litert-lm a partir de la versión 0.17.0, lo que elimina la necesidad de tokenización y pooling en el host.

El repo ocupa 5,6 GB e incluye varias recetas de cuantización: int8 dynamic-range (371 MB en `.tflite`), fp16 (712 MB) y sus equivalentes `.litertlm` (370 MB y 647 MB). Con unas 302 descargas y 3 likes en el momento de la consulta, es una opción orientada a desarrolladores que necesitan inferencia local en Android, iOS o Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bi-encoder denso sobre backbone híbrido LFM2 (convoluciones cortas con compuertas + grouped-query attention) |
| Parametros totales | 350M (aproximadamente, según el nombre del modelo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (máximo) |
| Tipos de cuantizacion | int8 dynamic-range (lineales + embedding, convoluciones en float) y fp16 |
| Idiomas soportados | en, es, de, fr, it, pt, ar, sv, no, ja, ko (11 idiomas) |
| Licencia | lfm1.0 (licencia "other", enlazada en LICENSE) |
| Formato de pesos | `.tflite` y `.litertlm` (LiteRT / TensorFlow Lite) |
| Dimension del embedding | 1024 (CLS, L2-normalizado en el propio grafo) |
| Firmas de entrada | `embed_64`, `embed_128`, `embed_256`, `embed_512`; `input_ids` y `attention_mask` int32 `[1, S]` |
| Pooling | CLS (posición 0), ya normalizado L2 dentro del grafo |
| Modelo base | LiquidAI/LFM2.5-Embedding-350M |
| Libreria | litert |

## Arquitectura y entrenamiento

El modelo es un bi-encoder denso basado en el backbone LFM2 de LiquidAI, una arquitectura híbrida que combina convoluciones cortas con compuertas (gated short-convolutions) y atención con grouped-query attention. Cada texto se procesa con batch 1 y formas estáticas con padding a la derecha, y la salida es el vector del token CLS en la posición 0, L2-normalizado en el propio grafo. El modelo genera un embedding de similitud coseno a partir de un producto escalar (no requiere re-normalización ni pooling adicional).

Una propiedad técnica destacable es la invariancia respecto a la firma elegida: el padding se pone a cero dentro del grafo antes de la convolución corta y se enmascara en la atención, de modo que un mismo texto procesado con `embed_64` y con `embed_512` devuelve un vector idéntico bit a bit (verificado en Mac y en dispositivo). El modelo requiere prompts asimétricos con espacio final: prefijo `query: ` para consultas y `document: ` para pasajes, exactamente como se almacena en el `config_sentence_transformers.json` del repo base.

La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO; estos datos figuran como no disponibles. La cuantización int8 dynamic-range convierte lineales y tabla de embeddings a int8 mientras mantiene las convoluciones en float, y la variante fp16 mantiene los pesos en fp16 con cómputo float.

## Capacidades

- Generación de embeddings de texto de 1024 dimensiones, L2-normalizados, para similitud semántica y recuperación.
- Extracción de características y similitud de frases (pipeline `sentence-similarity` / `feature-extraction`).
- Búsqueda semántica y RAG completamente offline en CPU, sin GPU.
- Soporte multilingüe en 11 idiomas: inglés, español, alemán, francés, italiano, portugués, árabe, sueco, noruego, japonés y coreano.
- Prompts asimétricos con prefijos `query: ` y `document: ` para distinguir consultas de pasajes.
- Firmas de longitud variable (64, 128, 256 y 512 tokens) con resultado invariante bit a bit entre firmas.
- Compatibilidad con el EmbeddingEngine de litert-lm (Python, C y Kotlin) para inferencia sin tokenización ni pooling en el host.
- No es un modelo generativo: no produce texto, ni tool calling, ni razonamiento multi-paso, ni visión, audio o modo thinking.

## Casos de uso

- Búsqueda semántica en aplicaciones móviles offline: la app Android o iOS calcula en local el embedding de la consulta y lo compara por producto escalar con embeddings de documentos precalculados en el dispositivo, sin conexión ni servidor.
- RAG en el borde con documentación privada: se indexan pasajes con el prefijo `document: ` y se recuperan fragmentos relevantes con `query: ` en CPU, adecuado cuando los datos no pueden salir del dispositivo (sanidad, banca, uso militar o gubernamental).
- Búsqueda multilingüe: con 11 idiomas soportados, el mismo índice vectorial permite consultas en castellano que recuperan documentos en inglés, alemán o japonés, útil para bases de conocimiento corporativas uniformes.
- Deduplicación y agrupación de contenidos: extracción de embeddings por lotes con `compute_embedding_batch` para detectar noticias duplicadas, tickets repetidos o respuestas de soporte semejantes en backends de bajo coste.
- Clasificación y enrutado por similitud: comparar el embedding de una consulta de clientes con centros prototípicos precalculados para enrutar a departamentos o etiquetas sin modelo clasificador dedicado.
- Detección de desviaciones semánticas en pipelines de calidad: comparar el embedding de una respuesta generada con el de la referencia y alertar cuando la similitud coseno cae por debajo de un umbral.
- Recuperación de código o documentación técnica en herramientas de IDE: índice local de archivos Markdown o comentarios, con búsqueda semántica en Mac/Linux por debajo de 20–30 ms por texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta verificaciones de calidad frente a la referencia en PyTorch fp32 (`Lfm2BidirectionalModel` + CLS + normalize) y eficiencia de inferencia: en un Galaxy S26 con litertlm-android 0.17.0 (CPU, texto único, conjunto de 10 textos de 6–70 tokens, mediana) el init tarda 1,86 s y cada texto 22–33 ms; en un Mac M4 Max con litert-lm 0.17.0 en Python, el init tarda 0,3 s y cada texto 19 ms (wi8fc) o 28 ms (fp16). La conversión con `litert_torch.convert` se verificó frente al original con una diferencia de 4e-7 en un Galaxy S26.

## Requisitos de hardware

- VRAM estimada: no se especifica VRAM de GPU. La variante `wi8fc.tflite` (int8 dynamic-range) ocupa 371 MB en disco y alcanza un pico de memoria de 1,2 GiB en iPhone; la `fp16.tflite` ocupa 712 MB y necesita un pico de 5,8 GiB, cargando en iPhone de 12 GB pero con coste elevado.
- Consumo en CPU: modelo diseñado para CPU, tanto en móvil como en escritorio. El fichero recomendado para CPU es `LFM2.5-Embedding-350M_wi8fc.litertlm` (0,37 GB).
- GPU: no se requiere GPU. No hay datos de rendimiento en GPU en la información disponible.
- Cabida en GPU de consumo: no aplica (modelo orientado a CPU y edge).
- Opciones de despliegue: LiteRT / TensorFlow Lite (Android con `com.google.ai.edge.litert:litert`), LiteRT-LM EmbeddingEngine en Python, C y Kotlin (litert-lm ≥ 0.17.0; LiteRT-LM 0.21.0 requiere Python ≥ 3.11 y Kotlin 2.4), y conversión con `litert_torch`.
- Latencia y throughput estimados: 19–33 ms por texto en configuraciones CPU probadas (Mac M4 Max y Galaxy S26); no hay datos de throughput por lotes en la información disponible.
- Backends: `Backend.CPU()` en el ejemplo oficial; no se documentan backends acelerados por GPU/NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM2.5-Embedding-350M (LiteRT) | 350M | 512 | 11 | lfm1.0 | `.tflite`, `.litertlm` (CPU on-device) | Hugging Face, litert-community |
| LiquidAI/LFM2.5-Embedding-350M (original) | 350M | 512 | 11 | lfm1.0 | PyTorch / safetensors | Hugging Face, LiquidAI |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible solo permite comparar el modelo con su versión original de LiquidAI en PyTorch: misma arquitectura, mismos parámetros y misma licencia, pero sin el empaquetado LiteRT para inferencia on-device sin dependencias de PyTorch. No se dispone de datos para comparar con alternativas de la misma categoría (por ejemplo, otros bi-encoders multilingües de tamaño similar).

## Limitaciones y advertencias

- Sesgos: no se documentan; en un modelo multilingüe entrenado por LiquidAI, cabe esperar los sesgos propios de los datos de entrenamiento, pero no hay información proporcionada sobre la composición del dataset.
- Riesgo de alucinación: el modelo no genera texto; su "alucinación" se manifiesta como recuperación semántica imprecisa cuando la similitud coseno de un pasaje irrelevante supera un umbral.
- Longitud de contexto: máximo 512 tokens. Las entradas más largas producen error por defecto en el EmbeddingEngine; hay que usar `InputOverflowStrategy.TRUNCATE` o `CHUNK_AND_AVERAGE` de forma explícita.
- Contrato estricto: si se omiten los prefijos `query: ` y `document: ` (con espacio final), los resultados se degradan silenciosamente. Además, no se debe aplicar pooling ni normalización adicional porque el vector ya viene L2-normalizado desde el grafo.
- Tokenización en `.litertlm`: hay que mantener `insert_special_tokens` en su valor por defecto (`True`), ya que el fichero declara `<|startoftext|>` como token leído para el CLS y desactivarlo devuelve vectores incorrectos de forma silenciosa.
- Idiomas: no se incluyen idiomas como catalán, gallego, euskera, ruso o chino; consultas en esos idiomas pueden degradar la calidad de recuperación.
- Licencia lfm1.0: es una licencia de tipo "other" con condiciones específicas que deben revisarse antes de uso comercial; no es una licencia permisiva tipo Apache/MIT.
- Hardware: la variante fp16 tiene un pico de 5,8 GiB y no es apta para la mayoría de móviles; solo la wi8fc de 1,2 GiB de pico es adecuada para uso generalizado en dispositivo.
- Repo: 5,6 GB de tamaño total por contener múltiples variantes; conviene descargar solo el fichero específico.
- Compatibilidad de runtime: las firmas `.tflite` son de tipo batch 1 y formas estáticas con padding a la derecha; no se documenta soporte de batching mayor en `.tflite`.

## Enlaces

- [Ficha en Hugging Face (litert-community/LFM2.5-Embedding-350M)](https://huggingface.co/litert-community/LFM2.5-Embedding-350M)
- [Modelo base en Hugging Face (LiquidAI/LFM2.5-Embedding-350M)](https://huggingface.co/LiquidAI/LFM2.5-Embedding-350M)
- [Fichero LFM2.5-Embedding-350M_wi8fc.litertlm](https://huggingface.co/litert-community/LFM2.5-Embedding-350M/blob/main/LFM2.5-Embedding-350M_wi8fc.litertlm)
- [Licencia LFM 1.0 (LICENSE en el repositorio)](https://huggingface.co/litert-community/LFM2.5-Embedding-350M/blob/main/LICENSE)
- [Benchmark en Apple Silicon y Android (john-rocky/apple-silicon-llm-bench)](https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md)
