# litert-community/Nemotron-3-Embed-1B

## Resumen

Nemotron-3-Embed-1B es un modelo de embeddings de texto multilingue de NVIDIA, aqui distribuido por la comunidad litert-community en formato LiteRT (`.tflite` y `.litertlm`) para inferencia en dispositivo (on-device) sobre CPU. Deriva del modelo base `nvidia/Nemotron-3-Embed-1B-BF16` y produce vectores de 2048 dimensiones L2-normalizados, orientados a recuperacion de informacion y pipelines RAG. El pooling y la normalizacion estan integrados dentro del grafo, de modo que una llamada devuelve un embedding listo para usar.

La relevancia de esta version radica en que traslada un modelo de embeddings de ~1B de parametros a un formato ejecutable sin conexion en telefonos y equipos de escritorio, con ficheros int8 de aproximadamente 1,1 GB y un pico de RAM de 1,9 GiB en la variante recomendada para moviles. NVIDIA evaluo el modelo base en 34 idiomas. Es un modelo E5-style: exige prefijos obligatorios (`query: ` y `passage: `) para no degradar la calidad de forma severa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo de embeddings, base E5-style); no disponible el detalle de capas y dimensiones internas |
| Parametros totales | ~1B (segun el nombre del modelo; no se detalla el desglose exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en los grafos LiteRT estaticos (64, 128, 256, 512 segun fichero). El modelo base upstream acepta hasta 32768 tokens |
| Tipos de cuantizacion | int8 dynamic-range (encoder) y fp16 (pesos fp16, computo float); tablas de embedding int8 en los `.litertlm` |
| Idiomas soportados | Multilingue; NVIDIA evaluo el modelo base en 34 idiomas |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | `.tflite` (LiteRT) y `.litertlm` (LiteRT-LM EmbeddingEngine, litert-lm >= 0.17.0) |

Ficheros disponibles:

| Fichero | Receta | Firmas | Tamano | Pico de RAM al cargar | Notas |
|---|---|---|---|---|---|
| `Nemotron-3-Embed-1B_wi8fc_128_512.tflite` | int8 dynamic-range | 128, 512 | 1155 MB | 1.9 GiB | Recomendado para telefonos |
| `Nemotron-3-Embed-1B_wi8fc.tflite` | int8 dynamic-range | 64, 128, 256, 512 | 1167 MB | 3.6 GiB | Escritorio o apps con margen de memoria |
| `Nemotron-3-Embed-1B_fp16.tflite` | fp16 pesos, computo float | 64, 128, 256, 512 | 2286 MB | No disponible | Escritorio |
| `Nemotron-3-Embed-1B_wi8fc.litertlm` | Tabla de embedding int8 + encoder int8 dynamic-range | 64/128/256/512 | 1166 MB | No disponible | LiteRT-LM EmbeddingEngine |
| `Nemotron-3-Embed-1B_fp16.litertlm` | Tabla de embedding int8 + encoder fp16 | No disponible | 2020 MB | No disponible | LiteRT-LM EmbeddingEngine |

## Arquitectura y entrenamiento

El modelo es un encoder de texto de aproximadamente 1B de parametros que genera embeddings de 2048 dimensiones mediante mean pooling sobre las posiciones validas y normalizacion L2, ambas operaciones incluidas dentro del grafo LiteRT. Las firmas son de batch 1 con formas estaticas y padding a la derecha: `input_ids` int32 `[1, S]` y `attention_mask` int32 `[1, S]`. El padding queda totalmente enmascarado dentro del grafo, por lo que el resultado es independiente de la firma utilizada: el mismo texto procesado por `embed_64`, `embed_128`, `embed_256` o `embed_512` devuelve vectores identicos bit a bit.

El modelo base es de estilo E5: solo vio prefijos durante el entrenamiento, por lo que requiere `query: ` antes de las consultas y `passage: ` antes de los documentos. Para tareas simetricas (similitud semantica, clustering, deduplicacion) se usa `query: ` en ambos lados. El `config_sentence_transformers.json` upstream fija `default_prompt_name: null`, de modo que una llamada estandar a `SentenceTransformer.encode()` envia texto sin prefijo y cae en el regimen fuera de distribucion. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. NVIDIA documenta truncamiento estilo Matryoshka en el modelo base (recortar las primeras 1024 o 512 dimensiones y renormalizar), aunque no verificado de forma independiente en esta distribucion.

## Capacidades

- Generacion de embeddings de texto de 2048 dimensiones, L2-normalizados (la similitud coseno equivale a un producto escalar).
- Recuperacion de informacion y RAG multilingue, evaluado por NVIDIA en 34 idiomas.
- Procesamiento totalmente offline en CPU, sin dependencia de red.
- Firmas estaticas para longitudes de 64, 128, 256 y 512 tokens (segun el fichero; la variante para telefonos solo incluye 128 y 512).
- Resultados identicos bit a bit entre las tres variantes de cuantizacion y entre firmas de distinta longitud.
- Compatibilidad con LiteRT-LM `EmbeddingEngine` (Python, C y Kotlin) desde litert-lm 0.17.0, sin tokenizacion ni pooling en el host.
- Soporte de truncamiento Matryoshka en el modelo base (no verificado en esta distribucion).
- No dispone de tool calling, modo thinking, vision ni audio; es un modelo exclusivamente de extraccion de caracteristicas.

## Casos de uso

- Busqueda semantica en aplicaciones moviles sin conexion: el fichero int8 de 128/512 tokens cabe en 1,9 GiB de RAM y permite indexar y consultar documentos localmente en un telefono, con la ventaja de que no se envia texto a servidores externos.
- Pipelines RAG en el borde: se generan embeddings de fragmentos de documentos con `passage: ` y de la consulta del usuario con `query: `, y se recuperan los fragmentos mas relevantes antes de pasarlos a un LLM local o remoto.
- Deduplicacion y clustering de textos: para tareas simetricas se aplica `query: ` en ambos lados; el modelo alcanza 0,865 en STS17 en-en con prefijo frente a 0,636 sin el, lo que lo hace adecuado para agrupar articulos, tickets o registros duplicados.
- Clasificacion y enrutamiento de tickets de soporte: los embeddings permiten asignar incidencias a categorias o equipos mediante similitud con prototipos, con coste de inferencia bajo en CPU.
- Recuperacion cross-lingual: con 0,803 en es-en y 0,724 en en-ar en STS17 con prefijo, es util para buscar documentos en un idioma con consultas en otro, por ejemplo atencion al cliente en Europa con contenido en varios idiomas.
- Moderacion y deteccion de contenido similar: la similitud coseno entre embeddings permite marcar mensajes cercanos a patrones conocidos de abuso o spam en un dispositivo sin infraestructura de servidor.
- Indexacion offline de notas personales o correo: la independencia del resultado respecto a la firma elegida simplifica el troceado en fragmentos de hasta 512 tokens y su almacenamiento en un indice vectorial local.

## Benchmarks y rendimiento

Datos medidos en STS17 (100 pares, fichero int8):

| Tarea | Sin prefijo | Con `query: ` en ambos lados |
|---|---|---|
| en-en | 0.636 | 0.865 |
| es-en (cross-lingual) | 0.064 | 0.803 |
| en-ar (cross-lingual) | -0.029 | 0.724 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, MTEB u otros) para esta distribucion LiteRT. Los ficheros int8 estan verificados como bit-exactos frente a escritorio en un iPhone 17 Pro. Los vectores de las variantes `.litertlm` son identicos a los de `.tflite` (coseno 1.000000 en el conjunto de comprobacion).

## Requisitos de hardware

- VRAM/RAM de inferencia: 1,9 GiB de pico al cargar el fichero `wi8fc_128_512.tflite` (recomendado para telefonos); 3,6 GiB para `wi8fc.tflite`; no disponible para la variante fp16.
- GPU: no se requiere GPU; la inferencia es sobre CPU. No se documentan GPU recomendadas.
- Cabe en cualquier telefono moderno con al menos 2 GiB de memoria libre para la variante de 128/512 tokens; en escritorio, cualquier equipo con 4 GiB de RAM libre puede ejecutar la variante de cuatro firmas.
- Despliegue: LiteRT (`ai_edge_litert.interpreter.Interpreter` con `get_signature_runner`), LiteRT-LM `EmbeddingEngine` (>= 0.17.0, Python, C y Kotlin). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Tokenizador: se usa el de `nvidia/Nemotron-3-Embed-1B-BF16` con `PAD_ID = 11` en el ejemplo de Python.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension del embedding | Licencia | Formato on-device |
|---|---|---|---|---|---|
| Nemotron-3-Embed-1B (LiteRT) | ~1B | 512 en LiteRT (32768 upstream) | 2048 | openmdw-1.1 | `.tflite`, `.litertlm` |
| Nemotron-3-Embed-1B-BF16 (NVIDIA) | ~1B | 32768 | 2048 | openmdw-1.1 | safetensors/BF16, no on-device |

No se dispone en la informacion proporcionada de datos sobre otros modelos comparables de la misma categoria (mismo tamano o misma tarea) en formato LiteRT.

## Limitaciones y advertencias

- El prefijo es obligatorio: sin `query: ` o `passage: ` el rendimiento cae de forma severa (de 0,865 a 0,636 en STS17 en-en y de 0,803 a 0,064 en es-en). Una llamada estandar a `SentenceTransformer.encode()` no anade prefijo, por lo que hay que usar `encode_query`/`encode_document` o pasar el prefijo manualmente.
- Los grafos LiteRT estan limitados a 512 tokens; los textos mas largos deben trocearse y combinarse (por ejemplo, media o maximo por fragmentos). El modelo base admite 32768 tokens, pero no es practico en un grafo estatico on-device.
- El truncamiento Matryoshka (recorte a 1024 o 512 dimensiones) esta documentado para el modelo base, pero no verificado de forma independiente en esta distribucion.
- No se dispone de informacion sobre sesgos conocidos ni sobre el riesgo de alucinacion especifico del modelo; al ser un modelo de embeddings, no genera texto, pero los vectores pueden heredar sesgos del corpus de entrenamiento del modelo base.
- La licencia openmdw-1.1 se etiqueta como "other" en Hugging Face; conviene revisar el fichero `LICENSE` antes de un uso comercial.
- El modelo no usa tokens especiales; `insert_special_tokens` no tiene efecto en la ruta LiteRT-LM.
- El tamano del repositorio es de 11,0 GB, aunque cada fichero individual pesa entre 1,1 y 2,3 GB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/Nemotron-3-Embed-1B
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16
- Licencia (fichero LICENSE del repositorio): https://huggingface.co/litert-community/Nemotron-3-Embed-1B/blob/main/LICENSE
