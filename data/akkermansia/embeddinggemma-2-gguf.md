# Akkermansia/embeddinggemma-2-gguf

## Resumen

EmbeddingGemma 2 es un modelo de embeddings de texto desarrollado originalmente por Google DeepMind, disenado para tareas de recuperacion de informacion, similitud semantica y busqueda vectorial. Esta ficha cubre la conversion a formato GGUF publicada por el usuario Akkermansia, que empaqueta el backbone de texto de 271 millones de parametros para su uso con llama.cpp bajo la arquitectura `gemma-embedding2`. La conversion excluye los codificadores de vision y audio del modelo original, por lo que el artefacto resultante es estrictamente textual.

El modelo genera embeddings nativos de 768 dimensiones con normalizacion L2 y soporta truncamiento Matryoshka a 512, 256 y 128 dimensiones, lo que permite ajustar el coste de almacenamiento y la latencia de busqueda segun la aplicacion. La ventana de contexto alcanza los 8.192 tokens, un valor elevado para un modelo de embeddings de este tamano, lo que lo hace util para indexar documentos largos sin fragmentacion agresiva.

La relevancia de esta publicacion radica en la disponibilidad de cuantizaciones ligeras (desde 186 MB en Q4_K_M) que permiten ejecutar el modelo en CPU o en GPUs de consumo, manteniendo una fidelidad alta respecto al modelo original en float32. El autor documenta una evaluacion de recuperacion sobre un corpus biomedico de PubMed, lo que aporta evidencia empirica sobre la degradacion introducida por cada nivel de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (arquitectura `gemma-embedding2` en llama.cpp), backbone de texto de EmbeddingGemma 2 |
| Parametros totales | 271.002.648 (backbone de texto, 413 tensores); los proyectores de vision anaden ~170M parametros adicionales |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | F32, F16, Q8_0, Q4_K_M (texto); F32, F16, Q8_0 (proyector de vision) |
| Idiomas soportados | multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base original se distribuye en safetensors |

## Arquitectura y entrenamiento

El artefacto es una conversion a GGUF del backbone de texto de `google/embeddinggemma-2`, un modelo de embeddings basado en transformer encoder con 24 capas y 271 millones de parametros. La conversion conserva 413 tensores del backbone textual y descarta explicitamente los 752 tensores del codificador de audio y los correspondientes a vision del modelo original. El modelo produce representaciones densas de 768 dimensiones normalizadas en L2, con soporte de truncamiento Matryoshka a 512, 256 y 128 dimensiones.

No se dispone de informacion en la documentacion proporcionada sobre el volumen de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste contrastivo especifico. El autor de la conversion si documenta un perfilado de activaciones sobre las 24 capas, con una magnitud maxima de aproximadamente 1.858,5, muy por debajo del limite de fp16 (65.504), lo que justifica que no sea necesario reescalar activaciones y que la cuantizacion F16 sea practicamente sin perdida. La evaluacion de fidelidad se realizo sobre una Tesla T4 (sm_75) comparando contra la implementacion float32 de SentenceTransformer en el modelo original.

## Capacidades

- Generacion de embeddings de texto de 768 dimensiones con normalizacion L2, aptos para busqueda semantica y similitud por coseno.
- Truncamiento Matryoshka a 512, 256 y 128 dimensiones, permitiendo reducir el coste de almacenamiento e indexacion.
- Procesamiento de documentos largos gracias a una ventana de contexto de 8.192 tokens.
- Soporte multilingue declarado en la model card.
- Uso de prefijos de tarea especificos (`title:` y `text:` para documentos; `task: search result | query:` para consultas) que guian al modelo hacia el modo de recuperacion adecuado.
- Capacidad multimodal parcial: los proyectores `mmproj` permiten embeddings de vision emparejados con el backbone de texto, aunque el codificador de audio ha sido eliminado.
- Integracion con llama.cpp mediante `llama-embedding`, con salida en formato JSON.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es un modelo exclusivamente de extraccion de caracteristicas.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar manuales o articulos con el prefijo `title: ... | text: ...` y consultar con el prefijo de tarea; el contexto de 8.192 tokens permite indexar secciones completas sin trocear en exceso.
- Recuperacion aumentada (RAG) en entornos sin GPU dedicada: la cuantizacion Q4_K_M de 186 MB permite ejecutar el modelo en CPU y generar embeddings en pipelines de ingestion de bajo coste.
- Busqueda biomedica y literatura cientifica: el autor evaluo la fidelidad sobre abstracts de PubMed, lo que respalda su uso en recuperacion de articulos y preguntas clinicas.
- Deduplicacion y agrupamiento de documentos: los embeddings normalizados permiten calcular similitud por coseno para detectar duplicados o agrupar contenido tematicamente similar.
- Sistemas de recomendacion basados en contenido: representar items textuales (descripciones, resenas) como vectores para calcular afinidad con el perfil del usuario.
- Clasificacion zero-shot mediante similitud: comparar el embedding de un texto contra embeddings de etiquetas descriptivas para asignar categorias sin entrenamiento adicional.
- Busqueda multimodal ligera: emparejando el backbone de texto con el `mmproj` de vision (F16, 351 MB) se pueden generar embeddings de imagenes para busqueda imagen-texto, aunque sin soporte de audio.

## Benchmarks y rendimiento

El autor publica una evaluacion de fidelidad y recuperacion sobre un corpus de 3.000 abstracts biomedicales de PubMed con 200 consultas reservadas, comparando cada cuantizacion contra el modelo original en float32:

| Fichero | Cuantizacion | Tamano | NaNs en T4 | Coseno medio vs. FP32 | Recall@10 | Recall@100 | GT10-in-Top100 |
|---|---|---|---|---|---|---|---|
| `embeddinggemma-2-f32.gguf` | F32 | 1,1 GB | No | 1,000000 | 1,0000 | 0,9994 | 1,0000 |
| `embeddinggemma-2-f16.gguf` | F16 | 533 MB | No | 0,999999 | 0,9985 | 0,9966 | 1,0000 |
| `embeddinggemma-2-q8_0.gguf` | Q8_0 | 308 MB | No | 0,999885 | 0,9750 | 0,9823 | 1,0000 |
| `embeddinggemma-2-q4_k_m.gguf` | Q4_K_M | 186 MB | No | 0,992853 | 0,8385 | 0,8842 | 1,0000 |

No se han publicado resultados de benchmarks estandar (MMLU, MTEB u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en F32, 533 MB en F16, 308 MB en Q8_0 y 186 MB en Q4_K_M para el backbone de texto. El proyector de vision anade entre 216 MB (Q8_0) y 640 MB (F32).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre es suficiente; el autor valido el modelo en una NVIDIA Tesla T4 (sm_75). Tambien es viable en A100 y H100, aunque el modelo no aprovecha su capacidad.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp mediante el binario `llama-embedding` (soporte nativo de la arquitectura `gemma-embedding2`); el formato GGUF tambien es compatible con Ollama y otros runners basados en llama.cpp. No se documenta soporte para vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El modelo es de 271M de parametros, por lo que se espera una latencia baja en GPU moderna, pero no se aportan mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Formato |
|---|---|---|---|---|---|
| EmbeddingGemma 2 (esta conversion GGUF) | 271M (texto) | 8.192 | 768 (Matryoshka a 512/256/128) | Apache 2.0 | GGUF |
| Modelos de embeddings de la familia BGE (p. ej. bge-base) | ~110M | no disponible en esta ficha | 768 | MIT | safetensors, GGUF |
| Modelos de embeddings de la familia E5 (p. ej. e5-base) | ~110M | 512 | 768 | MIT | safetensors, GGUF |
| Modelos de embeddings de la familia GTE (p. ej. gte-base) | ~110M | 512 | 768 | Apache 2.0 | safetensors, GGUF |

No se dispone de datos de rendimiento comparativo (MTEB u otros) en la informacion proporcionada para establecer una comparacion cuantitativa con estas alternativas. La ventaja diferencial de esta publicacion es el contexto de 8.192 tokens y el soporte Matryoshka, frente a ventanas de 512 tokens habituales en modelos de tamano similar.

## Limitaciones y advertencias

- El artefacto contiene unicamente el backbone de texto: no incluye el codificador de audio y el codificador de vision solo esta disponible como `mmproj` separado. No es un modelo multimodal completo.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento; su unica salida son embeddings.
- La cuantizacion Q4_K_M degrada notablemente la recuperacion (Recall@10 de 0,8385 frente a 1,0000 en F32); para aplicaciones sensibles a la precision se recomienda F16 o Q8_0.
- La evaluacion de fidelidad se limita a un corpus biomedico (PubMed) y a una unica GPU (T4); el comportamiento en otros dominios o hardware puede diferir.
- Riesgo de sesgos y alucinacion: no se documentan analisis de sesgo en la informacion disponible; como modelo de embeddings, el riesgo de alucinacion se traduce en recuperaciones irrelevantes o falsos positivos en similitud.
- El rendimiento multilingue se declara de forma generica, sin lista de idiomas ni evaluaciones por idioma.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original de Google antes de desplegarlo en produccion.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que carece de validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face de la conversion: https://huggingface.co/Akkermansia/embeddinggemma-2-gguf
- Modelo base original: https://huggingface.co/google/embeddinggemma-2
- llama.cpp (runtime compatible): https://github.com/ggml-org/llama.cpp
