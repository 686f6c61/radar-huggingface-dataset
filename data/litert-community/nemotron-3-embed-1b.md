# litert-community/Nemotron-3-Embed-1B

## Resumen

Nemotron-3-Embed-1B es un modelo de embeddings de texto multilingue de 1.000 millones de parametros desarrollado por NVIDIA y convertido a LiteRT (`.tflite` y `.litertlm`) por la comunidad `litert-community`. Su proposito es generar representaciones vectoriales de 2048 dimensiones, L2-normalizadas, para tareas de recuperacion de informacion, busqueda semantica y pipelines RAG, con ejecucion completamente offline sobre CPU.

La relevancia de esta version radica en que traslada un modelo de embeddings pensado para servidor a entornos de borde: telefonos, portatiles y dispositivos sin GPU. Incluye tambien versiones empaquetadas como ficheros `LiteRT-LM EmbeddingEngine` (`.litertlm`) a partir de `litert-lm 0.17.0`, que eliminan la necesidad de tokenizacion y pooling en el host. NVIDIA evalua el modelo base en 34 idiomas.

Una advertencia critica del autor: el modelo es de estilo E5 y requiere prefijos obligatorios (`query: ` y `passage: `) durante la inferencia. Sin ellos, el rendimiento cae drasticamente, especialmente en tareas cross-linguales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivada de Nemotron-3-Embed-1B) para extraccion de caracteristicas; pooling y normalizacion integrados en el grafo |
| Parametros totales | 1.000 millones (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens en el modelo base; grafos LiteRT estaticos limitados a 64/128/256/512 tokens segun fichero |
| Tipos de cuantizacion | int8 dynamic-range (wi8fc), fp16 |
| Idiomas soportados | 34 idiomas (evaluado por NVIDIA en el modelo base); lista detallada no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | `.tflite`, `.litertlm` (LiteRT / TensorFlow Lite) |

Ficheros disponibles:

| Fichero | Receta | Firmas | Tamano | RAM pico al cargar |
|---|---|---|---|---|
| `Nemotron-3-Embed-1B_wi8fc_128_512.tflite` | int8 dynamic-range | 128, 512 | 1155 MB | 1.9 GiB (recomendado para moviles) |
| `Nemotron-3-Embed-1B_wi8fc.tflite` | int8 dynamic-range | 64, 128, 256, 512 | 1167 MB | 3.6 GiB (escritorio) |
| `Nemotron-3-Embed-1B_fp16.tflite` | fp16, computo float | 64, 128, 256, 512 | 2286 MB | no disponible (escritorio) |
| `Nemotron-3-Embed-1B_wi8fc.litertlm` | int8 tabla + int8 encoder | 64/128/256/512 | 1166 MB | no disponible |
| `Nemotron-3-Embed-1B_fp16.litertlm` | int8 tabla + fp16 encoder | 64/128/256/512 | 2020 MB | no disponible |

## Arquitectura y entrenamiento

El modelo base es `nvidia/Nemotron-3-Embed-1B-BF16`, un encoder transformer de 1.000 millones de parametros optimizado para generar embeddings de 2048 dimensiones. Las conversiones a LiteRT integran en el propio grafo el pooling por media sobre posiciones validas (segun `attention_mask`) y la normalizacion L2, de modo que una llamada devuelve directamente un vector listo para usar con similitud coseno (producto escalar, al estar normalizado).

NVIDIA documenta la posibilidad de truncamiento tipo Matryoshka: recortar los primeros 1024 o 512 componentes y re-normalizar. Esta propiedad no ha sido verificada de forma independiente por el autor de la conversion. Las entradas se pasan como `input_ids` int32 `[1, S]` y `attention_mask` int32 `[1, S]` con formas estaticas batch-1 y padding a la derecha; las tres variantes `.tflite` producen embeddings identicos bit a bit, y las dos int8 estan verificadas bit-exactas frente a escritorio en un iPhone 17 Pro. No se dispone de informacion detallada sobre composicion del dataset de entrenamiento, tecnicas de RLHF/DPO (no aplicables en un modelo de embeddings) ni datos concretos de tokens vistos.

## Capacidades

- Generacion de embeddings de texto de 2048 dimensiones, L2-normalizadas, para similitud coseno directa via producto escalar.
- Recuperacion de informacion y busqueda semantica (denso retrieval, RAG).
- Similitud semantica simetrica (clustering, deduplicacion) usando `query: ` en ambos lados.
- Similitud cross-lingual entre 34 idiomas.
- Inferencia totalmente offline sobre CPU, sin GPU ni servicios externos.
- Integracion nativa con `litert-lm >= 0.17.0` via `EmbeddingEngine` (Python, C y Kotlin), sin tokenizacion ni pooling en el host.
- Compatibilidad con `sentence-transformers` a traves del modelo base (`encode_query` / `encode_document`), aunque los ficheros `.tflite`/`.litertlm` se usan con el interprete de LiteRT.
- Truncamiento Matryoshka segun documentacion de NVIDIA (no verificado aqui).
- No ofrece generacion de texto, tool calling, agentes ni capacidades de vision o audio: es un modelo de extraccion de caracteristicas (`feature-extraction`).

## Casos de uso

- Busqueda semantica en aplicaciones moviles: el fichero int8 de 128/512 tokens cabe en 1,9 GiB de RAM pico, permitiendo indexar y consultar documentos locales en un telefono sin conexion, con prefijos `query: ` y `passage: `.
- Pipelines RAG en el borde: como retriever offline para asistentes que no pueden enviar texto a la nube, chunkando documentos >512 tokens y promediando los embeddings resultantes.
- Deduplicacion y clustering de documentos: similitud simetrica con `query: ` en ambos lados (medido en STS17 en-en: 0,865 frente a 0,636 sin prefijo), util para agrupar tickets, noticias o registros duplicados.
- Atencion al cliente con base de conocimiento: recuperar FAQs o historial interno en servidores modestos o en el dispositivo, aprovechando la evaluacion en 34 idiomas.
- Deteccion de duplicados cross-lingual: por ejemplo, detectar que una consulta en castellano coincide con una ficha en ingles o arabe (STS17 es-en: 0,803; en-ar: 0,724 con prefijo correcto).
- Re-ranking ligero en motores de busqueda: generar embeddings de consultas y pasajes cortos (<=512 tokens) en CPU con `Nemotron-3-Embed-1B_wi8fc.tflite` para reordenar los top-k de un indice tradicional.
- Clasificacion y filtrado de contenido: usar la similitud coseno con representaciones de prototipos para etiquetar o moderar texto en dispositivos con poca memoria.

## Benchmarks y rendimiento

Medicion publicada por el autor de la conversion en STS17 (100 pares, fichero int8):

| Tarea | Sin prefijo | Con `query: ` en ambos lados |
|---|---|---|
| en-en | 0,636 | 0,865 |
| es-en (cross-lingual) | 0,064 | 0,803 |
| en-ar (cross-lingual) | -0,029 | 0,724 |

Sin prefijo, el rendimiento cross-lingual colapsa practicamente a ruido. No se han publicado resultados de benchmarks (MMLU, MTEB u otros) en la informacion disponible. La conversacion indica ademas que las dos variantes int8 producen salidas bit-exactas frente a escritorio en un iPhone 17 Pro, y que las cuatro firmas de longitud (`embed_64/128/256/512`) devuelven vectores identicos bit a bit para el mismo texto.

## Requisitos de hardware

- VRAM/RAM para inferencia: no requiere GPU; los ficheros `.tflite` int8 cargan con 1,9 GiB (variante 128/512) o 3,6 GiB (variante 64/128/256/512) de RAM pico. Las versiones fp16 (~2,3 GB de pesos) estan orientadas a escritorio.
- GPU recomendadas: ninguna especifica; el uso previsto es CPU en moviles, portatiles y servidores modestos.
- Consumer GPU: no aplica en sentido estricto (no hay kernels CUDA documentados); en escritorio puede ejecutarse sobre CPU con 4 GiB de RAM libres.
- Opciones de despliegue: interprete de LiteRT (`ai_edge_litert.interpreter.Interpreter`) en Python, `EmbeddingEngine` de `litert-lm >= 0.17.0` en Python, C o Kotlin, y lectura de ficheros `.tflite` o `.litertlm`. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el modelo acepta `num_threads` configurable (ejemplo con 8 hilos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Nemotron-3-Embed-1B (LiteRT) | 1B | 32768 en base; 512 en grafos LiteRT | 2048 | openmdw-1.1 | `.tflite`, `.litertlm`, CPU |
| nvidia/Nemotron-3-Embed-1B-BF16 | 1B | 32768 | 2048 | openmdw-1.1 (segun modelo base) | safetensors / sentence-transformers |
| Alternativas de embeddings de tamano similar (E5, BGE, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la informacion proporcionada para comparar con otros modelos de embeddings concretos (no se ofrece informacion sobre E5, BGE, GTE u otros). La unica comparacion interna es entre las versiones `.tflite` y `.litertlm`, cuyas salidas son identicas (coseno 1,000000 en el conjunto de verificacion).

## Limitaciones y advertencias

- Prefijos obligatorios: el modelo es de tipo E5 y necesita `query: ` en consultas y `passage: ` en documentos; para tareas simetricas, `query: ` en ambos lados. Sin prefijo, el rendimiento cross-lingual colapsa a valores negativos o casi nulos.
- Trampa por defecto en sentence-transformers: el `default_prompt_name` es `null` en el `config_sentence_transformers.json` ascendente, por lo que un `SentenceTransformer.encode()` estandar envia texto bruto y degrada los resultados. Hay que usar `encode_query` / `encode_document` o pasar el prefijo manualmente.
- Longitud efectiva: aunque el modelo base acepta 32768 tokens, los grafos LiteRT solo cubren hasta 512 tokens; textos mas largos deben trocearse y combinarse (promedio o maximo por chunk).
- Dependencia de firmas: solo estan disponibles las longitudes incluidas en cada fichero (`128/512` o `64/128/256/512`); hay que enrutar cada entrada a la firma mas pequena que la contenga.
- Licencia `openmdw-1.1` (otra): deben revisarse los terminos exactos para uso comercial, redistribucion y atribucion antes de produccion.
- Uso exclusivamente de extraccion de caracteristicas: no genera texto, no hace tool calling, no razona ni gestiona agentes.
- Alucinacion: no aplica directamente (es un modelo de embeddings), pero los vectores pueden producir falsos positivos en recuperacion si no se aplican umbrales de similitud.
- Idiomas: se declara soporte en 34 idiomas segun NVIDIA, pero la lista completa no se proporciona; el rendimiento puede variar por idioma.
- Canalizacion de datos: la cuantizacion int8 esta verificada bit-exacta en un iPhone 17 Pro, pero no se documentan evaluaciones exhaustivas por hardware ni tareas de produccion.
- Truncamiento Matryoshka (1024/512) es una capacidad del modelo base segun NVIDIA, no verificada de forma independiente por el autor de la conversion.

## Enlaces

- Pagina de Hugging Face: https://huggingface.co/litert-community/Nemotron-3-Embed-1B
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16
- Fichero principal recomendado para CPU: https://huggingface.co/litert-community/Nemotron-3-Embed-1B/blob/main/Nemotron-3-Embed-1B_wi8fc.litertlm
- Fichero int8 recomendado para moviles: https://huggingface.co/litert-community/Nemotron-3-Embed-1B/blob/main/Nemotron-3-Embed-1B_wi8fc_128_512.tflite
- Licencia: https://huggingface.co/litert-community/Nemotron-3-Embed-1B/blob/main/LICENSE
- Otros enlaces (papers, blogs, repositorios, demos): no disponibles en la informacion proporcionada.
