# naiss-se/global-saga

## Resumen

`naiss-se/global-saga` es un modelo de embeddings de texto de 27.000 millones de parámetros desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) y publicado bajo licencia MIT. Se construye mediante un ajuste fino con LoRA sobre `microsoft/harrier-oss-v1-27b`, un transformer de la familia Gemma 3 (arquitectura `Gemma3TextModel`) con dimensión de embedding de 5376. El objetivo es doble: mejorar el rendimiento en sueco y en las lenguas nordicas (danes y noruego) sin degradar el anclaje global en ingles, un equilibrio dificil de conseguir en modelos especializados.

La relevancia del modelo radica en su estrategia de entrenamiento "Global Replay + Nordic Specialization" sobre 831.625 tripletas con licencias plenamente abiertas, filtradas por margen de reranker y descontaminadas de MTEB. Esto permite ganancias simultaneas en benchmarks nordicos y en el ancla global inglesa (`STSBenchmark` sube de 82,65 a 86,07). Es un modelo orientado a recuperacion de informacion (retrieval), similitud semantica, clustering y clasificacion, no a generacion de texto.

El modelo se distribuye en formato `safetensors` con pesos completos en `bf16` y un repositorio de 54,1 GB. Su tamano lo situa en la categoria de embeddings de "frontera", compitiendo con alternativas como `Qwen3-Embedding-8B`, al que supera en la media de retrieval sueco reportada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `Gemma3TextModel` (base `microsoft/harrier-oss-v1-27b`) |
| Parametros totales | 27.009.346.304 (27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en `bf16`; compatible con `text-embeddings-inference`) |
| Idiomas soportados | multilingual, sv (sueco), da (danes), no (noruego), en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`bf16`), libreria `sentence-transformers` |
| Dimension de embedding | 5376 (Matryoshka: 5376, 2048, 1024, 512) |
| Modelo base | `microsoft/harrier-oss-v1-27b` |
| Pipeline | sentence-similarity |
| Tamano del repositorio | 54,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/harrier-oss-v1-27b`, un transformer de la familia Gemma 3 con salida de embedding de 5376 dimensiones. Sobre esa base se aplica un ajuste fino con LoRA de rango `r=64` y `alpha=128` en precision `bf16`, ejecutado en el cluster Berzelius con GPUs NVIDIA H200. El entrenamiento emplea objetivos contrastivos con soporte Matryoshka en las dimensiones `[5376, 2048, 1024, 512]`, lo que permite truncar los embeddings a menor dimensionalidad con perdida controlada de rendimiento. Posteriormente se realiza una fusion conservadora en el espacio de pesos con `alpha=0.25`, que combina los pesos ajustados con los del modelo base para preservar capacidades globales.

El corpus de entrenamiento consta de 831.625 tripletas auditadas, con un 56,5% de contenido nordico y un 43,5% de contenido global, todas con licencias abiertas (MIT, Apache-2.0, CC0, CC-BY-4.0). La composicion incluye 220k tripletas multilingues globales filtradas por reranker (KaLM), 214,1k tripletas sinteticas suecas con control de calidad ISO 2859-1 de siete puertas, 116,9k tripletas sinteticas danesas y noruegas, 100k del dataset `NorskHelsenett/nordic-embedding-training-data-v3`, 100k de `AllNLI`, 39,5k de `MIRACL` en 14 idiomas, 36,4k de `thivy/nordic-embedding-training-data-v4` y 4,8k de QA de Wikipedia danesa. Se excluyeron libros y archivos de prensa con copyright, resoluciones judiciales suecas (`COURTS`), decisiones del Defensor del Pueblo sueco (`jo_tillsyn`), datos personales y todos los conjuntos de evaluacion de MTEB y EuroEval.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion densa (dense retrieval).
- Soporte de recuperacion multilingue y transfronteriza entre sueco, danes, noruego e ingles.
- Embeddings Matryoshka: permite truncar a 2048, 1024 o 512 dimensiones para reducir coste de almacenamiento y latencia.
- Clustering semantico y clasificacion de textos (evaluado en `SweAcademicClustering` y `SwedishSentimentClassification.v2`).
- Deteccion de paráfrasis y similitud de pares de frases (evaluado en `OpusparcusPC`).
- Recuperacion de preguntas y respuestas sobre corpus administrativos y legislativos (evaluado en `SweRiksdagQARetrieval`).
- Soporte de instrucciones en el prompt de consulta (prefijo `Instruct: ... Query: ...`).
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso. Su unica salida son vectores de embedding.

## Casos de uso

- Busqueda semantica en corpus legislativos y administrativos suecos: el modelo obtiene 90,26 de NDCG@10 en `SweRiksdagQARetrieval`, por lo que es adecuado para construir motores de busqueda sobre textos del Riksdag y normativa conexa con recuperacion densa.
- Atencion al cliente en lenguas nordicas: permite indexar FAQs y documentacion de soporte en sueco, danes y noruego y recuperar la respuesta mas relevante ante consultas de usuarios, con buen rendimiento en `SweFaqRetrieval` (84,80).
- Sistemas RAG (retrieval-augmented generation) multilingues: sirve como recuperador en pipelines donde el generador es otro modelo; su capacidad de alinear consultas en ingles con pasajes nordicos (y viceversa) facilita bases de conocimiento paneuropeas.
- Deduplicacion y clustering de documentacion tecnica: los embeddings Matryoshka permiten agrupar documentos por similitud semantica a 512 dimensiones para reducir coste de almacenamiento en bases vectoriales grandes.
- Clasificacion de sentimentos y temas en resenas o tickets: el modelo alcanza 95,34 en `SwedishSentimentClassification.v2`, por lo que puede usarse como extractor de features para clasificadores ligeros en produccion.
- Busqueda academica y bibliografica en sueco: con 80,59 de V-measure en `SweAcademicClustering`, es util para agrupar publicaciones o tesis por area tematica y para recuperacion de articulos cientificos en repositorios nordicos.
- Moderacion y filtrado de contenido por similitud: comparar mensajes entrantes contra una base de ejemplos etiquetados mediante similitud coseno, aprovechando el buen rendimiento en pares de frases (`OpusparcusPC` 97,14).

## Benchmarks y rendimiento

Resultados reportados por el autor, evaluados internamente en `bf16` sobre NVIDIA H200 con `mteb 2.28.6`. La suite sueca de 10 tareas (`NAISS-SweEmbed v1`) esta pendiente de fusion upstream (`mteb#6144`); la verificacion completa en `MTEB(Scandinavian, v1)` y `MTEB(Multilingual, v2)` esta en curso.

| Metrica | Base `harrier-oss-v1-27b` | `global-saga` | Delta |
|---|---|---|---|
| Media 10 tareas `NAISS-SweEmbed v1` | 83,15 | 84,64 | +1,49 |
| Media 4 tareas retrieval sueco | 86,65 | 90,13 | +3,48 |
| `WikipediaRetrievalMultilingual` (sv) | 83,35 | 91,17 | +7,82 |
| `BelebeleRetrieval` (swe) | 91,44 | 94,29 | +2,85 |
| `SweFaqRetrieval` | 82,56 | 84,80 | +2,24 |
| `SweRiksdagQARetrieval` (NDCG@10) | 89,23 | 90,26 | +1,03 |
| `SweAcademicClustering` (S2S / P2P / media) | 78,69 / 80,69 / 79,69 | 78,89 / 82,30 / 80,59 | +0,90 |
| `SwedishSentimentClassification.v2` | 94,04 | 95,34 | +1,30 |
| `SweRecClassification.v2` | 78,32 | 80,52 | +2,20 |
| `OpusparcusPC` (sv) | 96,63 | 97,14 | +0,51 |
| Ancla global inglesa (`STSBenchmark`) | 82,65 | 86,07 | +3,42 |

Regresiones reportadas: `SIB200ClusteringS2S` cae de 45,19 a 41,65 y `NordicLangClassification` de 91,06 a 90,67. El autor indica que la media de retrieval sueco (90,13) supera a `Qwen3-Embedding-8B` (89,36) en su evaluacion interna.

## Requisitos de hardware

- VRAM estimada para inferencia en `bf16`: aproximadamente 54 GB solo para pesos, mas overhead de activaciones; se recomienda al menos 64-80 GB de VRAM para lotes pequenos.
- GPU recomendadas: NVIDIA H100 (80 GB), H200, A100 80 GB. Para `bf16` completo no cabe en GPUs de 24 GB.
- GPUs de consumo: no cabe en `bf16` en RTX 4090 (24 GB) ni en RTX 3090. Requiere cuantizacion a 8 bits o 4 bits (no publicada oficialmente) o descarga por capas con `accelerate` para uso en CPU/offload.
- Opciones de despliegue: `sentence-transformers>=4.0,<5.0`, `text-embeddings-inference` (endpoints compatibles), vLLM con soporte de embeddings (verificar compatibilidad con `Gemma3TextModel`), y despliegue multi-GPU con `accelerate`.
- Latencia y throughput: no disponible en la informacion proporcionada. El uso de Matryoshka a 512 dimensiones reduce el coste de almacenamiento y de comparacion vectorial, pero no el coste de inferencia del encoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media retrieval sueco (reportada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naiss-se/global-saga` | 27B | no disponible | 90,13 (4 tareas) | MIT | Hugging Face |
| `Qwen/Qwen3-Embedding-8B` | 8B | no disponible | 89,36 (misma eval) | Apache-2.0 | Hugging Face |
| `microsoft/harrier-oss-v1-27b` (base) | 27B | no disponible | 86,65 (misma eval) | MIT | Hugging Face |
| `naiss-se/nordic-saga-large` | 4,0B | no disponible | no disponible | Apache-2.0 | Hugging Face |

El modelo se posiciona como la opcion de mayor calidad de la familia Saga de NAISS, por encima de las variantes compactas de 404M (`nordic-embed-saga-v2`, `sv-embed-saga-v2`) y de la variante de 4B (`nordic-saga-large`). Frente a `Qwen3-Embedding-8B`, ofrece mas parametros y una licencia MIT mas permisiva, a costa de un mayor coste de inferencia.

## Limitaciones y advertencias

- Regresiones documentadas en `SIB200ClusteringS2S` (-3,54) y `NordicLangClassification` (-0,39) respecto al modelo base; conviene validar en tareas de clustering de temas y clasificacion de idioma antes de desplegar.
- Los benchmarks son evaluaciones internas del autor sobre una suite sueca propia pendiente de fusion upstream; no hay verificacion independiente en `MTEB(Scandinavian, v1)` ni `MTEB(Multilingual, v2)` en el momento de la publicacion.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero si el riesgo de recuperar pasajes semanticamente proximos pero factualmente irrelevantes; requiere umbral de similitud y reranking en produccion.
- Cobertura limitada a sueco, danes, noruego e ingles; el rendimiento en otras lenguas no esta evaluado ni garantizado.
- Longitud de contexto no documentada en la informacion disponible; conviene verificar la configuracion del tokenizer y del modelo base antes de indexar documentos largos.
- El modelo no genera texto: no puede usarse para tareas generativas, tool calling ni razonamiento multi-paso.
- Licencia MIT permite uso comercial sin restricciones adicionales, pero los datos de entrenamiento incluyen conjuntos con licencias CC-BY-SA-4.0 (Danish Wiki-QA); conviene revisar la trazabilidad si se redistribuye el modelo en contextos con requisitos de atribucion estrictos.
- El tamano de 27B implica coste elevado de inferencia y almacenamiento (54,1 GB en `bf16`); para despliegues de baja latencia o en hardware de consumo, las variantes compactas de la familia Saga son mas adecuadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/global-saga
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-27b
- Variante compacta 404M: https://huggingface.co/naiss-se/nordic-embed-saga-v2
- Variante compacta 404M (sueco): https://huggingface.co/naiss-se/sv-embed-saga-v2
- Variante large 4B: https://huggingface.co/naiss-se/nordic-saga-large
- Dataset nordico v3: https://huggingface.co/datasets/NorskHelsenett/nordic-embedding-training-data-v3
- Dataset nordico v4: https://huggingface.co/datasets/thivy/nordic-embedding-training-data-v4
- Issue de MTEB para la suite sueca: `mteb#6144` (referencia en la model card, sin URL directa proporcionada)
