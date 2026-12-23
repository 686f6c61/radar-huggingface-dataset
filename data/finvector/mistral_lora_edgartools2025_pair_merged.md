# finvector/mistral_lora_edgartools2025_pair_merged

## Resumen

`finvector/mistral_lora_edgartools2025_pair_merged` es un modelo de embeddings de frases (feature-extraction) publicado por el usuario `finvector` en Hugging Face. Consiste en un ajuste mediante LoRA sobre una base Mistral de 7B, con los adaptadores fusionados en los pesos finales (de ahi el sufijo `pair_merged`), y se distribuye en formato compatible con la libreria `sentence-transformers`. El identificador y la model card lo asocian a `e5-mistral-7b-instruct`, un encoder de texto derivado de Mistral-7B orientado a recuperacion y similitud semantica.

El modelo resuelve la tarea de generar representaciones vectoriales de textos para busqueda semantica, clustering, clasificacion y reranking. En los metadatos del Hub figuran 7.110.660.096 parametros completos y un tamano de repositorio de 14,2 GB en formato `safetensors`, con licencia MIT y declaracion de idioma `en`.

Su relevancia es limitada pero concreta: se trata de una variante muy reciente (creada en diciembre de 2026), sin descargas ni Likes registrados, y con resultados de evaluacion declarados por el autor pero no verificados. Debe evaluarse como un experimento de ajuste fino de dominio (edgartools) sobre un embedding de 7B, no como un modelo de proposito general listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral) adaptado a embeddings; ajuste LoRA fusionado |
| Parametros totales | 7.110.660.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/4-bit no declaradas) |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es Mistral-7B en configuracion decoder-only, utilizada aqui como modelo de embeddings por pooling de la salida (patron habitual en `sentence-transformers` y en la familia `e5-mistral-7b-instruct`). Sobre esa base se aplica un ajuste con LoRA, que luego se fusiona con los pesos originales para producir un checkpoint unico y estandar; de ahi que el repositorio tenga el tamano completo de un 7B (14,2 GB en `safetensors`) en lugar del de un adaptador.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF, DPO o entrenamiento contrastivo supervisado. El nombre del repositorio sugiere un ajuste especifico sobre datos relacionados con `edgartools` (herramienta de acceso a filings de la SEC), pero la model card no documenta el corpus, la receta de entrenamiento ni los hiperparametros del LoRA. Los resultados de `model-index` aparecen bajo el nombre `e5-mistral-7b-instruct` y con marcas `verified: false`, lo que apunta a una evaluacion generada con el runner de MTEB sobre el checkpoint y no verificada por un tercero.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion (pipeline `feature-extraction`).
- Compatible con `sentence-transformers` y con `text-embeddings-inference` (segun tags del Hub).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Evaluado en tareas MTEB de tipo STS, Classification y Retrieval.
- Soporte de tool calling: no disponible (el modelo se distribuye como encoder de embeddings, no como chat).
- Razonamiento multi-paso y agentes: no disponible en la informacion proporcionada.
- Capacidad multilingue declarada: solo `en` en los metadatos del Hub, aunque en MTEB aparecen configuraciones de evaluacion en de, es, fr, ja y zh, probablemente por evaluacion cruzada de un modelo base multilingue.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Busqueda semantica en documentacion financiera: el modelo puede indexar documentos y consultas en un espacio vectorial comun para recuperar secciones relevantes sin coincidencia exacta de palabras clave.
- Clustering de textos y clasificacion zero-shot: los embeddings permiten agrupar documentos por tema o entrenar clasificadores ligeros sobre las representaciones.
- Reranking en pipelines RAG: al ser un modelo de 7B con buena capacidad representacional, puede usarse como reranker semantico sobre los candidatos devueltos por un retriever mas ligero.
- Deduplicacion de documentos: comparar embeddings por similitud coseno para detectar textos casi identicos en grandes volumenes.
- Analisis de resenas y opinion: los benchmarks declarados en MTEB sobre AmazonPolarity y AmazonReviews muestran que el checkpoint discrimina sentimiento de forma utilizable.
- Filtrado de datos para entrenamiento: usar los embeddings para curar y deduplicar corpus antes de entrenar otros modelos.
- Motores de recomendacion basados en contenido: representar articulos o documentos y encontrar vecinos semanticos para sugerencias.

## Benchmarks y rendimiento

Los datos siguientes proceden del `model-index` declarado por el autor (`verified: false`). Se muestran los resultados mas relevantes de la informacion proporcionada; el bloque esta truncado en la fuente, por lo que no se listan todas las tareas.

| Tarea | Dataset / config | Metrica | Valor |
|---|---|---|---|
| STS | MTEB AFQMC (validation) | cos_sim_spearman | 38,987 |
| STS | MTEB AFQMC (validation) | cos_sim_pearson | 37,863 |
| STS | MTEB ATEC (test) | cos_sim_spearman | 42,843 |
| STS | MTEB ATEC (test) | euclidean_pearson | 45,627 |
| Classification | AmazonCounterfactual (en) | accuracy | 78,687 |
| Classification | AmazonCounterfactual (en) | f1 | 72,372 |
| Classification | AmazonCounterfactual (de) | accuracy | 74,047 |
| Classification | AmazonCounterfactual (en-ext) | accuracy | 77,931 |
| Classification | AmazonCounterfactual (ja) | accuracy | 77,216 |
| Classification | AmazonPolarity | accuracy | 95,907 |
| Classification | AmazonReviews (en) | accuracy | 55,786 |
| Classification | AmazonReviews (es) | accuracy | 50,330 |
| Classification | AmazonReviews (de) | accuracy | 53,260 |
| Classification | AmazonReviews (fr) | accuracy | 49,300 |
| Classification | AmazonReviews (ja) | accuracy | 48,686 |
| Classification | AmazonReviews (zh) | accuracy | 46,238 |
| Retrieval | ArguAna | ndcg_at_10 | 61,882 |
| Retrieval | ArguAna | map_at_10 | 53,076 |
| Retrieval | ArguAna | mrr_at_10 | 53,335 |

No se comparan estos numeros con modelos alternativos porque no hay datos de comparacion en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia en precision completa (FP16/BF16): aproximadamente 14-16 GB solo para pesos, mas activaciones; en la practica se recomienda GPU con 24 GB o mas.
- Cuantizacion a 8 bits: alrededor de 8 GB de VRAM, cabiendo en una RTX 3090/4090 con margen.
- Cuantizacion a 4 bits (si se aplica posteriormente con herramientas tipo bitsandbytes): aproximadamente 5-6 GB, viable en GPUs consumer de 8-12 GB.
- GPU recomendadas: A100 40GB, H100, L40S; para uso consumer, RTX 4090 24GB o RTX 3090 24GB sin cuantizar; RTX 4070/4080 con cuantizacion.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (tag declarado), `transformers`; despliegue en GGUF via `llama.cpp` no esta documentado pero es posible convertirlo.
- Latencia y throughput: no disponible en la informacion proporcionada. Para un encoder de 7B, el throughput tipico esta en el orden de cientos a miles de embeddings por segundo en una GPU dedicada, pero no se confirma dato concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Datos comparativos |
|---|---|---|---|---|---|
| finvector/mistral_lora_edgartools2025_pair_merged | 7,1B | no disponible | MIT | Hub publico, 0 descargas | Resultados MTEB declarados (no verificados) |
| e5-mistral-7b-instruct | 7B | no disponible | MIT | Hub publico, ampliamente utilizado | Modelo base de referencia del `model-index` |
| Mistral-7B-v0.1 (base) | 7,2B | no disponible | Apache 2.0 | Hub publico | No es un encoder de embeddings por defecto |

No se dispone de benchmarks comparativos verificados en la informacion proporcionada; la comparacion debe hacerse con datos propios, ejecutando el mismo conjunto de evaluacion sobre cada candidato.

## Limitaciones y advertencias

- Resultados de benchmark declarados por el autor y marcados como `verified: false`: no son datos certificados; conviene reproducirlos en el propio entorno.
- Cero descargas y cero Likes en el Hub en el momento de la consulta: no hay evidencia publica de uso ni de robustez.
- Idioma declarado como `en` en los metadatos, pese a evaluaciones en de, es, fr, ja y zh; el comportamiento en espanol no esta documentado de forma especifica.
- Longitud de contexto no documentada: impide planificar chunking e indexacion de documentos largos con precision.
- Sesgos: no hay analisis de sesgos en la informacion disponible; cualquier uso en dominios sensibles (credito, contratacion) requiere evaluacion propia.
- Riesgo de alucinacion: al tratarse de un encoder de embeddings no genera texto libre, pero las representaciones pueden degradarse en dominios fuera de la distribucion de entrenamiento.
- Licencia MIT: permite uso comercial y modificaciones con atribucion; no obstante, conviene revisar las condiciones de la base Mistral que el autor haya podido aplicar al derivado.
- Modelo derivado con LoRA fusionado: la receta exacta no esta documentada, por lo que la trazabilidad del entrenamiento es limitada.
- Para produccion, la ausencia de cuantizaciones publicadas y de datos de latencia recomendacion: convertir y medir antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/finvector/mistral_lora_edgartools2025_pair_merged
- Tag de papers citados en el modelo: arxiv:2401.00368, arxiv:2104.08663, arxiv:2210.07316, arxiv:2212.03533
