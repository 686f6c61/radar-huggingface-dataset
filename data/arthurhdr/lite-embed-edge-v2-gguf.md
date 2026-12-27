# arthurhdr/lite-embed-edge-v2-GGUF

## Resumen
`arthurhdr/lite-embed-edge-v2-GGUF` es el paquete oficial de cuantizaciones en formato GGUF del modelo de embeddings `arthurhdr/lite-embed-edge-v2`, publicado por el autor arthurhdr. Se trata de un modelo de embedding de tipo `XLMRobertaModel` con 27.782.784 parámetros (unos 27,8 M) y vectores nativos de 384 dimensiones, disenado para busqueda semantica, similitud de frases y recuperacion multilingue en portugues e ingles.

Su relevancia radica en que ofrece un rendimiento paritario o superior a `intfloat/multilingual-e5-small` (68,78 en MTEB v2) con un archivo de apenas 22,2 MiB en cuantizacion Q4_K_M frente a los 470 MiB del modelo original, es decir, aproximadamente 21,2 veces menos espacio en disco. Esta combinacion de tamano reducido, licencia Apache-2.0 y soporte nativo en `llama.cpp`, Ollama y LM Studio lo convierte en candidato para despliegues de embeddings en dispositivos con recursos limites (edge AI).

El modelo soporta truncado Matryoshka (384, 256, 128 y 64 dimensiones) y se distribuye en cuatro cuantizaciones: Q4_K_M, Q4_0, Q8_0 y F16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLMRobertaModel (encoder tipo transformer) |
| Parametros totales | 27.782.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q4_0, Q8_0, F16 |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |
| Dimension nativa del embedding | 384 |
| Dimensiones MRL soportadas | 64, 128, 256, 384 |
| Pooling | mean pooling |
| Normalizacion | L2 normalizado |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento
La arquitectura subyacente es `XLMRobertaModel`, un encoder transformer basado en RoBERTa con vocabulario multilingue. El modelo emplea mean pooling sobre la salida del encoder y normalizacion L2 para producir vectores de 384 dimensiones. Se ha entrenado con tecnicas de quantization-aware training (QAT) y soporta truncado Matryoshka Representation Learning (MRL) a 64, 128, 256 y 384 dimensiones, lo que permite adaptar la dimensionalidad en inferencia segun el equilibrio necesario entre tamano de indice y precision.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (tarea atipica en modelos de embedding). El modelo declara como modelos base relacionados `arthurhdr/lite-embed-edge-v2`, `BAAI/bge-m3`, `Qwen/Qwen3-Embedding-0.6B` e `intfloat/multilingual-e5-small`. La model card indica paridad bit-exacta de token-ID (100 %) entre el tokenizer Unigram de `llama.cpp` (`sentencepiece.bpe.model`) y el `tokenizer.json` de Hugging Face, incluidos los diacriticos del portugues, y una similitud coseno media de 0,994488 (Q4_K_M) y 0,998161 (F16) frente a ONNX FP32 en 95 sondas.

## Capacidades
- Generacion de embeddings de texto para similitud semantica y busqueda vectorial.
- Recuperacion de informacion (dense retrieval) con convencion E5-style: prefijo `"query: "` para consultas y `"passage: "` para documentos.
- Similitud de frases (STS) y clasificacion basada en similitud.
- Soporte multilingue limitado a portugues e ingles, incluyendo correspondencia cruzada portugues-ingles (XL PT-EN).
- Truncado de dimensiones MRL (384 -> 256 / 128 / 64) con renormalizacion L2, para ajustar el coste de almacenamiento del indice.
- Compatibilidad nativa con la API `/v1/embeddings` de `llama-server` y con la API `/api/embed` de Ollama.
- No es un modelo generativo: no dispone de soporte de tool calling, razonamiento multi-paso ni agentes.

## Casos de uso
- Busqueda semantica en aplicaciones web con corpus en portugues e ingles: el modelo indexa documentos y consultas con vectores de 384 dimensiones (o truncados a 128) y devuelve los pasajes mas similares mediante distancia coseno.
- RAG (Retrieval-Augmented Generation) en el borde: con 22,2 MiB en Q4_K_M y 64,9 MiB de RSS HTTP, se puede ejecutar en un servidor local junto a un LLM pequeno para recuperar contexto antes de la generacion.
- Clasificacion de textos por similitud: etiquetado de tickets o correos comparando el embedding del texto con prototipos por categoria mediante coseno.
- Deduplicacion y clustering de documentos: agrupacion de articulos o registros duplicados con embeddings normalizados y algoritmos de clustering como k-means o DBSCAN.
- Sistemas de recomendacion basados en contenido: comparacion de embeddings de descripciones de productos o articulos para sugerir elementos similares sin necesidad de entrenar un recomendador especifico.
- Busqueda hibrida en dispositivos con recursos limitados: al soportar `llama.cpp` y Ollama, puede integrarse en un portatil o un dispositivo ARM junto a un indice vectorial local (FAISS, sqlite-vec), sin GPU.
- Filtrado de contenido y moderacion semantica: comparacion de mensajes con listas de referencia de contenido permitido o restringido en aplicaciones de chat en portugues.

## Benchmarks y rendimiento
La model card publica resultados sobre la leaderboard MTEB v2 con 14 subconjuntos oficiales (6 de portugues, 2 de correspondencia cruzada PT-EN, 3 de EN BEIR y 7 cortos):

| Modelo | Licencia | Disco | PT Avg (6) | XL PT-EN (2) | EN BEIR (3) | Short-7 | Overall (14) |
|---|---|---|---|---|---|---|---|
| lite-embed-edge-v2-q4_k_m.gguf (384d) | Apache-2.0 | 22,2 MiB | 71,70 | 87,27 | 46,09 | 72,80 | 68,97 |
| intfloat/multilingual-e5-small (FP32) | MIT | 470,0 MiB | 72,06 | 87,17 | 45,96 | 72,31 | 68,78 |
| arthurhdr/lite-embed-edge-v2 ONNX INT4 (384d) | Apache-2.0 | 18,6 MiB | 71,54 | 86,70 | 45,79 | 72,41 | 68,69 |
| ibm-granite/granite-embedding-107m | Apache-2.0 | 217,6 MiB | 67,96 | 88,68 | 47,01 | 69,02 | 67,26 |
| paraphrase-multilingual-MiniLM-L12-v2 | Apache-2.0 | 476,4 MiB | 66,77 | 80,84 | 29,01 | 72,90 | 62,27 |

Metricas de fidelidad frente a ONNX FP32 (95 sondas via `llama-server --embedding`):

| Cuantizacion | Disco | Coseno medio | Coseno minimo |
|---|---|---|---|
| Q4_K_M | 22,22 MiB | 0,994488 | 0,987238 |
| Q4_0 | 19,35 MiB | 0,977307 | 0,954297 |
| Q8_0 | 29,47 MiB | 0,997853 | 0,990291 |
| F16 | 54,08 MiB | 0,998161 | 0,990947 |

No se han publicado resultados de benchmarks de modelos generativos (MMLU, HumanEval, GSM8K) porque no aplican a un modelo de embedding.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB en todas las cuantizaciones; Q4_K_M ocupa 22,2 MiB en disco y alrededor de 64,9 MiB de RSS HTTP en `llama-server`.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) puede ejecutarlo sin limitaciones, aunque no es necesario para obtener rendimiento util.
- Cabe en cualquier GPU consumer, iGPU, ARM y microcontrolador con Linux y al menos 64 MiB libres de RAM.
- Opciones de despliegue: `llama.cpp` (`llama-server --embedding`), Ollama (`ollama pull hf.co/arthurhdr/lite-embed-edge-v2-GGUF:Q4_K_M`), LM Studio.
- Latencia y throughput: la model card reporta 16,7 ms de p50 en un solo hilo (1T) para Q4_K_M. No se proporcionan datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Licencia | Tamano en disco | MTEB v2 (14) | Formato |
|---|---|---|---|---|---|---|
| lite-embed-edge-v2-GGUF Q4_K_M | 27,8 M | 384 (MRL 64-384) | Apache-2.0 | 22,2 MiB | 68,97 | GGUF |
| intfloat/multilingual-e5-small | no disponible en la informacion | 384 | MIT | 470,0 MiB | 68,78 | safetensors/ONNX |
| ibm-granite/granite-embedding-107m | no disponible en la informacion | no disponible | Apache-2.0 | 217,6 MiB | 67,26 | safetensors |
| paraphrase-multilingual-MiniLM-L12-v2 | no disponible en la informacion | 384 | Apache-2.0 | 476,4 MiB | 62,27 | safetensors |

## Limitaciones y advertencias
- Solo soporta portugues e ingles; el rendimiento en otros idiomas (castellano, frances, aleman, etc.) no esta verificado en la informacion disponible.
- Requiere respetar la convencion de prefijos `"query: "` y `"passage: "` para obtener el rendimiento reportado; omitirlos degrada la precision en recuperacion y STS.
- La cuantizacion Q4_0 presenta una fidelidad notablemente menor (coseno minimo 0,954) que Q4_K_M o Q8_0; se recomienda Q4_K_M o Q8_0 en produccion.
- No es un modelo generativo ni soporta tool calling, agentes o razonamiento multi-paso.
- No se conocen sesgos especificos del modelo; como encoder multilingue hereda los sesgos de sus datos de entrenamiento, no documentados en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial con atribucion y sin restricciones de copyleft, pero se recomienda revisar la licencia de los modelos base declarados (`BAAI/bge-m3`, `Qwen/Qwen3-Embedding-0.6B`, `intfloat/multilingual-e5-small`) por si aplicasen terminos adicionales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no existe validacion independiente de la comunidad.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/arthurhdr/lite-embed-edge-v2-GGUF
- Hugging Face (modelo base ONNX): https://huggingface.co/arthurhdr/lite-embed-edge-v2
- Repositorio GitHub: https://github.com/arthurhdr/lite-embedding-agent
- Modelo base de referencia: https://huggingface.co/BAAI/bge-m3
- Modelo comparado: https://huggingface.co/intfloat/multilingual-e5-small
