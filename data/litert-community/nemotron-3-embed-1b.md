# litert-community/Nemotron-3-Embed-1B

## Resumen

Nemotron-3-Embed-1B es un modelo de embeddings de texto multilingue desarrollado originalmente por NVIDIA, distribuido aqui en su variante LiteRT por la comunidad litert-community. Resuelve el problema de generar representaciones vectoriales densas para tareas de recuperacion de informacion, RAG y similitud semantica, pero con un enfoque diferencial: la inferencia se ejecuta integramente en el dispositivo (CPU, sin GPU ni conexion de red), empaquetada como ficheros `.tflite` y `.litertlm`.

El modelo base produce vectores de 2048 dimensiones L2-normalizados y fue evaluado por NVIDIA en 34 idiomas. La conversion a LiteRT integra el pooling y la normalizacion dentro del grafo, de modo que una unica llamada devuelve el embedding final listo para usar, sin codigo de postprocesado en el host. Es relevante ahora porque permite desplegar busqueda semantica y RAG en telefonos y dispositivos edge con un fichero de aproximadamente 1,1 GB en int8 y un pico de RAM de 1,9 GiB en la variante optimizada para moviles.

La distribucion incluye tres variantes de cuantizacion (int8 dynamic-range con dos conjuntos de firmas, y fp16) y dos formatos de empaquetado (`.tflite` para el interprete de ai-edge-litert y `.litertlm` para el runtime litert-lm a partir de la version 0.17.0). La licencia es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para embeddings (modelo base NVIDIA Nemotron-3-Embed-1B), convertido a LiteRT |
| Parametros totales | no disponible (el nombre indica 1B; el modelo base es de aproximadamente 1.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32768 tokens en el modelo base; en los grafos on-device las firmas estaticas soportan 64, 128, 256 y 512 tokens |
| Tipos de cuantizacion | int8 dynamic-range (wi8fc) y fp16 con computo en float |
| Idiomas soportados | multilingue, evaluado por NVIDIA en 34 idiomas (lista concreta no disponible) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | `.tflite` (ai-edge-litert) y `.litertlm` (litert-lm >= 0.17.0) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer orientado a feature-extraction que genera embeddings de frase mediante mean pooling sobre las posiciones validas y normalizacion L2, ambas operaciones embebidas en el grafo LiteRT. La salida es un tensor float32 de forma `[1, 2048]`. Las firmas son estaticas y de batch 1, con `input_ids` y `attention_mask` en int32; el padding queda completamente enmascarado dentro del grafo, de forma que el resultado es independiente de la firma por la que se enrute la entrada y los token ids de la region de padding no pueden influir en la salida.

El modelo sigue el esquema E5: solo vio prefijos durante el entrenamiento, con `query: ` para consultas y `passage: ` para documentos. Para tareas simetricas (similitud semantica, clustering, deduplicacion) debe usarse `query: ` en ambos lados. El `config_sentence_transformers.json` upstream fija `default_prompt_name: null`, por lo que una llamada estandar a `SentenceTransformer.encode()` envia texto sin prefijo y cae fuera de distribucion. NVIDIA documenta ademas truncamiento estilo Matryoshka sobre el modelo base: cortar las primeras 1024 o 512 dimensiones y renormalizar, aunque la comunidad no lo ha verificado de forma independiente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de texto de 2048 dimensiones, L2-normalizados, aptos para similitud por producto escalar.
- Recuperacion densa (dense retrieval) y busqueda semantica multilingue.
- Soporte de RAG (retrieval-augmented generation) como codificador de consultas y de documentos.
- Similitud semantica simetrica, clustering y deduplicacion con el prefijo `query: ` en ambos lados.
- Capacidad multilingue: evaluado por NVIDIA en 34 idiomas, con rendimiento cruzado entre idiomas (verificado en pares es-en y en-ar).
- Truncamiento Matryoshka documentado por NVIDIA (1024 o 512 dimensiones) sobre el modelo base.
- Inferencia completamente offline en CPU, sin GPU ni red.
- Integracion con el runtime litert-lm `EmbeddingEngine` (Python, C y Kotlin) sin tokenizacion ni pooling en el host.
- No soporta tool calling, agentes, vision ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en aplicaciones moviles: empaquetar el fichero int8 de 128/512 tokens y ejecutar la codificacion de consultas y documentos en el propio telefono, con 1,9 GiB de pico de RAM y sin enviar texto del usuario a un servidor.
- RAG en el dispositivo para asistentes offline: indexar notas, correos o documentacion local y recuperar fragmentos relevantes con el prefijo `passage: ` antes de pasarlos a un LLM pequeno que corra en el mismo dispositivo.
- Deduplicacion y clustering de contenido multilingue: usar el prefijo `query: ` en ambos lados y agrupar por producto escalar de los vectores normalizados, aprovechando el rendimiento cruzado entre idiomas.
- Moderacion y clasificacion de tickets de soporte: comparar el embedding de un ticket entrante contra un conjunto de embeddings de referencia de categorias conocidas para enrutarlo, con latencia de CPU y sin dependencia de servicios externos.
- Deteccion de parafrasis y plagio entre idiomas: la diferencia medida en STS17 entre usar prefijo y no usarlo (0,803 frente a 0,064 en es-en) muestra que, con el prefijo correcto, el modelo es util para comparar textos en lenguas distintas.
- Filtrado previo en pipelines de datos: codificar grandes volumenes de documentos en lotes con la firma de 512 tokens y descartar duplicados o contenido irrelevante antes de un procesamiento mas costoso.
- Aplicaciones de escritorio con memoria holgada: usar la variante fp16 de 2,2 GB o el fichero `.litertlm` de 2020 MB cuando se requiera maxima fidelidad numerica y no haya restriccion de RAM.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las puntuaciones de similitud en STS17 (100 pares, fichero int8) que ilustran el efecto del prefijo:

| Configuracion | en-en | es-en (cross-lingual) | en-ar (cross-lingual) |
|---|---|---|---|
| Sin prefijo | 0,636 | 0,064 | -0,029 |
| Con `query: ` en ambos lados | 0,865 | 0,803 | 0,724 |

No se han publicado resultados de benchmarks adicionales (MMLU, MTEB u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia exclusivamente en CPU; no requiere GPU.
- Variante `Nemotron-3-Embed-1B_wi8fc_128_512.tflite`: 1155 MB en disco, 1,9 GiB de pico de RAM al cargar; recomendada para telefonos.
- Variante `Nemotron-3-Embed-1B_wi8fc.tflite`: 1167 MB en disco, 3,6 GiB de pico de RAM; para escritorio o aplicaciones con margen de memoria.
- Variante `Nemotron-3-Embed-1B_fp16.tflite`: 2286 MB en disco; para escritorio.
- Variantes `.litertlm`: 1166 MB (int8) y 2020 MB (fp16), requieren litert-lm >= 0.17.0.
- Cabe en GPU de consumo solo como referencia de memoria; el modelo esta pensado para CPU y no se documenta soporte de aceleracion por GPU.
- Despliegue mediante `ai_edge_litert.interpreter.Interpreter` (Python) o el runtime `litert-lm` con `EmbeddingEngine` (Python, C, Kotlin).
- El ejemplo oficial usa `num_threads=8`; no se publican cifras de latencia ni throughput.
- Los textos de mas de 512 tokens deben trocearse y combinar los vectores por media o maximo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension del embedding | Formato on-device | Licencia |
|---|---|---|---|---|---|
| Nemotron-3-Embed-1B (LiteRT) | aprox. 1B | 32768 en base; 512 en grafo | 2048 | `.tflite`, `.litertlm` | OpenMDW 1.1 |
| Nemotron-3-Embed-1B-BF16 (NVIDIA) | aprox. 1B | 32768 | 2048 | safetensors/BF16 | OpenMDW 1.1 |
| Alternativas de embeddings multilingues de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de embeddings en la informacion proporcionada.

## Limitaciones y advertencias

- El prefijo es obligatorio: sin `query: ` o `passage: ` el modelo opera fuera de distribucion y el rendimiento cae drasticamente, sobre todo en recuperacion cross-lingual (0,064 frente a 0,803 en es-en).
- Una llamada estandar a `SentenceTransformer.encode()` no aplica prefijo por defecto (`default_prompt_name: null`); hay que usar `encode_query`/`encode_document` o pasar el prefijo manualmente.
- Los grafos on-device estan limitados a 512 tokens por firma; textos mas largos requieren troceado y agregacion, con la perdida de contexto que ello implica.
- Las firmas son de batch 1 y formas estaticas, lo que limita el throughput en comparacion con un servidor con batching dinamico.
- El truncamiento Matryoshka a 1024 o 512 dimensiones esta documentado por NVIDIA pero no verificado de forma independiente en esta conversion.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero los vectores pueden producir recuperaciones irrelevantes si el texto se trocea de forma agresiva o se mezclan dominios muy distintos.
- No se dispone de informacion sobre sesgos especificos del modelo ni sobre la lista completa de los 34 idiomas evaluados.
- La licencia OpenMDW 1.1 debe revisarse antes de uso comercial; la model card la etiqueta como `license: other` con nombre `openmdw-1.1`.
- Solo se ha verificado la equivalencia bit a bit de los ficheros int8 frente a escritorio en un iPhone 17 Pro; otros dispositivos pueden presentar diferencias de rendimiento no documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Nemotron-3-Embed-1B
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16
