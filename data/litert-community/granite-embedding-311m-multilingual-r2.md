# litert-community/granite-embedding-311m-multilingual-r2

## Resumen

`litert-community/granite-embedding-311m-multilingual-r2` es la conversion a LiteRT (`.tflite` y `.litertlm`) del modelo bi-encoder multilingue `ibm-granite/granite-embedding-311m-multilingual-r2` de IBM, orientada a inferencia en dispositivo (movil, edge y escritorio) completamente offline. Resuelve el problema de generar embeddings de frases para recuperacion, busqueda semantica y RAG sin depender de servidores externos ni de GPU, produciendo vectores de 768 dimensiones normalizados en L2.

El modelo es relevante ahora porque combina una arquitectura ModernBERT de 311 millones de parametros con recetas de cuantizacion int8 y fp16 exportadas a un grafo estatico con formas de 64, 128, 256 y 512 tokens. El pooling CLS y la normalizacion L2 estan dentro del grafo, de modo que una sola llamada devuelve el embedding final, y los resultados son identicos bit a bit entre las distintas longitudes de firma.

La publicacion incluye ademas ficheros `.litertlm` para `litert-lm` 0.17.0 o superior, que permiten cargar el modelo mediante `EmbeddingEngine` en Python, C y Kotlin sin codigo de tokenizacion ni pooling en el host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT bi-encoder (encoder transformer) con pooling CLS y normalizacion L2 dentro del grafo |
| Parametros totales | 311 millones (segun el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en el grafo estatico (64, 128, 256 y 512 como firmas); el modelo base acepta hasta 32768 tokens |
| Tipos de cuantizacion | int8 dynamic-range (lineares y tabla de embedding) y fp16; ficheros `.litertlm` con tabla de embedding int8 y encoder int8 o fp16 |
| Idiomas soportados | multilingue (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT (`.tflite`) y LiteRT-LM (`.litertlm`); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en ModernBERT con 311 millones de parametros, derivado de `ibm-granite/granite-embedding-311m-multilingual-r2`. La exportacion de LiteRT fija formas estaticas de batch 1 y longitud 64, 128, 256 o 512 tokens, con `input_ids` y `attention_mask` en int32 y una salida `output_0` float32 de dimension `[1, 768]` que corresponde al token CLS ya normalizado en L2. El padding se realiza a la derecha y los ids de la region de padding no influyen en la salida.

No se dispone de informacion detallada sobre el corpus de entrenamiento, el numero de tokens vistos ni el uso de tecnicas de alineacion como RLHF o DPO en la informacion proporcionada. El modelo base documenta truncamiento Matryoshka (posibilidad de recortar a 256 dimensiones y renormalizar), aunque la model card indica que este extremo no fue verificado en la conversion LiteRT. El contrato de uso es texto plano sin prefijo: los campos `query` y `document` de `config_sentence_transformers.json` estan vacios, a diferencia de modelos tipo E5 que exigen prefijos.

## Capacidades

- Generacion de embeddings de frases multilingues con vectores de 768 dimensiones normalizados en L2 (similitud coseno equivalente a producto escalar).
- Recuperacion de informacion, busqueda semantica y RAG completamente offline sobre CPU.
- Coincidencia entre idiomas (cross-lingual): la model card muestra un ejemplo de consulta en ingles frente a un documento en japones.
- Pooling CLS y normalizacion L2 integrados en el grafo: una llamada devuelve el embedding final.
- Firmas estaticas de 64, 128, 256 y 512 tokens con resultados identicos bit a bit entre longitudes.
- Ejecucion en movil, escritorio y aceleradores como el NPU Hexagon de Snapdragon.
- No soporta tool calling ni agentes: es un modelo de extraccion de caracteristicas, no generativo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica offline en aplicaciones moviles: indexar y consultar documentos locales con embeddings de 768 dimensiones generados en CPU, sin conexion ni servidor, gracias a los 336 MB del fichero int8.
- RAG en dispositivos edge: fragmentar documentos en trozos de hasta 512 tokens, vectorizarlos con el grafo `.tflite` y almacenar los embeddings en un indice local para recuperacion posterior.
- Deduplicacion y agrupamiento de textos multilingues: usar la similitud coseno entre vectores para detectar duplicados o clasificar contenidos en varios idiomas sin preprocesado de prefijos.
- Integracion con `litert-lm` 0.17.0 mediante `EmbeddingEngine`: cargar los ficheros `.litertlm` en Python, C o Kotlin sin escribir tokenizacion ni pooling en el host, adecuado para apps Android.
- Aceleracion en NPU: en un Galaxy S26, el fichero fp16 se compila de forma anticipada para el NPU Hexagon y produce embeddings en 49,37 ms, valido para interfaces de busqueda en tiempo real.
- Verificacion de calidad de recuperacion: el ejemplo de la model card mide nDCG@10 de 0,836 y recall@5 de 0,900 con texto plano, util como linea base para comparar estrategias de chunking en pipelines propios.
- Clustering de petabytes en escritorio: el fichero fp16 (629 MB) permite procesar lotes en equipos sin GPU usando el modelo completo en fp16 con calculo en float.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| en-en STS17 (similitud) | 0,783 | Texto plano, sin prefijo |
| en-en STS17 con prefijo `query: ` | 0,826 | Medicion no oficial con prefijo en ambos lados |
| nDCG@10 (recuperacion) | 0,836 | Texto plano |
| nDCG@10 con prefijo `query: ` | 0,832 | Prefijo perjudica la recuperacion |
| recall@5 (recuperacion) | 0,900 | Texto plano |
| recall@5 con prefijo `query: ` | 0,860 | Prefijo perjudica la recuperacion |
| Exactitud bit a bit en iPhone 17 Pro | coseno 1,000000, diferencia maxima 0,0 | Frente a escritorio, cinco scripts y dos longitudes de firma |
| Latencia en Hexagon NPU (Galaxy S26, fp16) | 49,37 ms | Tras compilacion anticipada |
| Memoria pico en CPU/XNNPACK (int8) | 518 MiB | Todas las firmas |
| Memoria pico en CPU/XNNPACK (fp16) | 3700 MiB | Hasta 6 veces mas lento por expansion a fp32 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K, que no aplican a un modelo de embeddings. Los datos anteriores son los unicos disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM/ RAM para inferencia: el fichero int8 ocupa 336 MB y alcanza un pico de 518 MiB en CPU con XNNPACK; el fichero fp16 ocupa 629 MB y alcanza un pico de 3700 MiB en XNNPACK por la expansion a fp32 de los pesos durante el empaquetado de subgrafos.
- Ficheros `.litertlm`: 332 MB para la variante int8 (tabla de embedding int8 y encoder int8 dynamic-range) y 436 MB para la variante fp16 (tabla de embedding int8 y encoder fp16).
- GPU recomendadas: no aplica, el diseno es para CPU y aceleradores dedicados; no se indican GPU CUDA en la informacion disponible.
- Cabe en hardware consumer: si, en CPU de escritorio y moviles. En XNNPACK conviene usar int8 para evitar el pico de 3700 MiB de fp16. En un Galaxy S26, el fichero int8 no compila en ningun acelerador y el fp16 es el que funciona en el NPU Hexagon.
- Opciones de despliegue: `ai_edge_litert.interpreter` en Python, `EmbeddingEngine` de `litert-lm` 0.17.0 o superior (Python, C, Kotlin) con ficheros `.litertlm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversion.
- Latencia y throughput: 49,37 ms por embedding en NPU Hexagon de un Galaxy S26 con fp16 compilado de forma anticipada. No se proporcionan cifras de throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| `litert-community/granite-embedding-311m-multilingual-r2` | 311 M | 512 tokens en grafo estatico (base: 32768) | Apache 2.0 | `.tflite`, `.litertlm`; LiteRT en CPU y NPU | Enfocado en on-device, int8 y fp16, salida de 768 dimensiones |
| `ibm-granite/granite-embedding-311m-multilingual-r2` | 311 M | 32768 tokens | Apache 2.0 | Safetensors; sentence-transformers, PyTorch | Modelo base del anterior; mayor contexto pero sin conversion a LiteRT |
| `nvidia/Nemotron-3-Embed` | no disponible | no disponible | no disponible | no disponible | Requiere prefijos `query: ` y `passage: ` obligatorios; la model card lo cita como contraste |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los textos de mas de 512 tokens deben trocearse: el grafo estatico no admite longitudes mayores, aunque el modelo base llegue a 32768.
- Los prefijos tipo `query: ` no forman parte del contrato del modelo; la model card indica que pueden mejorar la similitud simetrica (STS17 de 0,783 a 0,826) pero empeoran la recuperacion (recall@5 de 0,900 a 0,860), por lo que para RAG debe usarse texto plano.
- No es un modelo generativo: no produce texto, respuestas ni codigo; solo vectores.
- No se documenta el conjunto de idiomas exacto soportado ni los sesgos conocidos.
- En `litert-lm`, `insert_special_tokens` debe mantenerse en `True`: el fichero declara el token de inicio de secuencia como posicion CLS y desactivar la opcion devuelve vectores incorrectos sin aviso.
- La cuantizacion int8 requiere CPU o XNNPACK: en un Galaxy S26 no compila en ningun acelerador, mientras que fp16 en XNNPACK consume hasta 3700 MiB y es hasta 6 veces mas lento.
- El truncamiento Matryoshka a 256 dimensiones esta documentado en el modelo base pero no verificado en la conversion LiteRT.
- La licencia Apache 2.0 no impone restricciones adicionales para uso comercial segun la informacion disponible, pero conviene revisar los terminos del modelo base de IBM.

## Enlaces

- Hugging Face (conversion LiteRT): https://huggingface.co/litert-community/granite-embedding-311m-multilingual-r2
- Modelo base (IBM): https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2
- Fichero `granite-embedding-311m-r2_wi8fc.litertlm`: https://huggingface.co/litert-community/granite-embedding-311m-multilingual-r2/blob/main/granite-embedding-311m-r2_wi8fc.litertlm
