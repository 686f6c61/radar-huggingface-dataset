# minishlab/blink-8M

## Resumen

blink-8M es un modelo de embeddings estáticos en inglés desarrollado por Minish (minishlab), diseñado para generar representaciones vectoriales de frases y documentos con una latencia muy inferior a la de los transformers. Se trata de un modelo sin parámetros activos: toda su capacidad reside en una única tabla de embeddings de 30.000 tokens por 256 dimensiones, lo que suma 7,68 millones de parámetros (31 MB en float32). Su función es sustituir a modelos de embeddings basados en transformers en tareas de similitud semántica, recuperación de información y clasificación, donde la velocidad y el coste de despliegue son críticos.

La relevancia de blink-8M radica en que supera en rendimiento medio a todos los modelos estáticos de su tamaño y, según la tarea, a modelos bastante más grandes. En la evaluación MTEB(eng, v2) de 41 tareas obtiene una media de 55,35, por delante de lattice-retrieval (55,24) y bekko-static-embedding-v1 (55,21), y 2,05 puntos por encima de potion-base-8M, su predecesor directo de idéntico tamaño. El modelo se distribuye bajo licencia MIT y se integra con las librerías model2vec, model2vec-rs y Sentence Transformers.

La arquitectura es puramente estática: no hay capas de atención ni cómputo por token más allá de la búsqueda en la tabla de embeddings y un mean pooling. Esto lo hace adecuado para indexación masiva de corpus, filtrado previo en pipelines RAG y aplicaciones en las que el coste por embedding debe ser mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos (model2vec), tabla de 30.000 × 256 con mean pooling |
| Parametros totales | 7.680.000 (7,7 M) |
| Parametros activos | No aplica (modelo estático, sin parámetros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en float32; 31 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

blink-8M es un modelo de embeddings estáticos construido con la metodología model2vec. No contiene bloques transformer ni mecanismos de atención: cada token se mapea directamente a un vector de 256 dimensiones mediante una tabla de 30.000 entradas, y la representación de la frase se obtiene por mean pooling de los vectores de sus tokens. Al no haber cómputo por capas, la inferencia es varios órdenes de magnitud más rápida que la de un transformer de tamaño comparable.

El entrenamiento se apoya en tres conjuntos de datos declarados en la model card: minishlab/tokenlearn-c4-en-bge-base-en-v1.5 (destilación de representaciones desde bge-base-en-v1.5 sobre C4 en inglés), lightonai/embeddings-pre-training-curated y lightonai/embeddings-fine-tuning-filtered-en. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO (no aplicables habitualmente a modelos de embeddings). La innovación principal es la propia técnica model2vec, que comprime un modelo transformer de embeddings en una tabla estática conservando buena parte de su calidad semántica.

## Capacidades

- Generación de embeddings de frases y documentos en inglés para similitud semántica y búsqueda.
- Feature extraction: representaciones vectoriales de 256 dimensiones con normalización L2.
- Recuperación de información (retrieval) y reranking, con buen rendimiento en dominios especializados (legal, financiero, sanitario y código) según RTEB.
- Clasificación de pares de frases (PairCls) y clasificación de textos (Cls).
- Clustering de documentos y detección de duplicados semánticos.
- Evaluación de similitud textual (STS) y, en menor medida, resumen (Summ).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo de embeddings, no generativo.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.

## Casos de uso

- Búsqueda semántica a gran escala: indexar millones de documentos en inglés y recuperar los más relevantes por similitud de coseno; la tabla estática permite generar embeddings en milisegundos por lote y abaratar enormemente el coste de indexación.
- Filtrado previo en pipelines RAG: usar blink-8M como primera etapa de recuperación rápida antes de un reranker transformer más costoso, reduciendo el número de candidatos que llegan al modelo grande.
- Deduplicación de corpus: comparar embeddings de artículos, tickets o registros para detectar duplicados semánticos en bases de datos grandes con un coste de cómputo mínimo.
- Clasificación de textos por similitud: asignar categorías o etiquetas comparando el embedding del documento con embeddings de prototipos por clase, útil en moderación o triaje de soporte.
- Búsqueda en dominios especializados: recuperación en corpus legales, financieros, sanitarios o de código gracias a su rendimiento en las tareas RTEB (media nDCG@10 de 30,76 en las 15 tareas públicas en inglés).
- Despliegue en entornos con recursos limitados: al ocupar 31 MB en float32, cabe en CPU, dispositivos edge y contenedores pequeños, lo que permite servir embeddings sin GPU.
- Sistemas de recomendación por contenido: calcular similitud entre ítems descritos en texto para generar recomendaciones basadas en contenido con latencia baja.

## Benchmarks y rendimiento

MTEB(eng, v2), 41 tareas, todos los modelos evaluados a 256 dimensiones (mteb 2.27.1):

| Modelo | Mean (task) | Retrieval | Reranking | PairCls | Cls | Clust | STS | Summ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **blink-8M** | **55,35** | **38,86** | **43,12** | **78,42** | 67,88 | 41,48 | 73,56 | 22,47 |
| lattice-retrieval | 55,24 | 38,01 | 42,96 | 77,51 | 68,25 | **42,11** | 73,41 | 22,56 |
| bekko-static-embedding-v1 | 55,21 | 37,62 | 42,54 | 78,32 | 68,42 | 40,77 | **74,60** | 22,24 |
| potion-base-32M | 54,02 | 31,94 | 42,52 | 77,33 | **70,48** | 41,49 | 73,17 | 24,14 |
| potion-retrieval-32M | 53,70 | 34,64 | 41,95 | 75,94 | 66,67 | 41,76 | 72,89 | 19,95 |
| potion-base-8M | 53,30 | 31,22 | 41,79 | 76,62 | 70,41 | 39,88 | 72,45 | **25,14** |
| static-retrieval-mrl-en-v1 | 52,00 | 33,87 | 41,57 | 74,68 | 63,16 | 39,98 | 71,35 | 18,95 |

En RTEB (recuperación en dominios especializados, 15 tareas públicas en inglés), blink-8M obtiene una media nDCG@10 de 30,76, la mejor de la comparativa. Por tareas individuales, en AILACasedocs (legal) logra 25,86 frente a 27,56 de lattice-retrieval; en AILAStatutes (legal) es el mejor con 25,10 frente a 22,67 de bekko.

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; el modelo ocupa 31 MB en float32 y puede ejecutarse íntegramente en CPU o en memoria RAM.
- GPU recomendadas: cualquiera, incluida una RTX 4090 o incluso GPUs integradas; el cuello de botella es el ancho de banda de memoria, no la capacidad de cómputo.
- Cabe en cualquier GPU consumer y en dispositivos edge; no hay requisito mínimo de VRAM.
- Opciones de despliegue: librería model2vec (Python), model2vec-rs (Rust) y Sentence Transformers; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: la model card afirma que los modelos estáticos son varios órdenes de magnitud más rápidos que los transformers, pero no se publican cifras concretas de latencia o throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Dimensiones | Contexto | Mean MTEB(eng, v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| blink-8M | 7,7 M | 256 | No disponible | 55,35 | MIT | Hugging Face (model2vec) |
| potion-base-8M | ~8 M | 256 | No disponible | 53,30 | No disponible en la información | Hugging Face (model2vec) |
| potion-base-32M | ~32 M | 512 (evaluado a 256) | No disponible | 54,02 | No disponible en la información | Hugging Face (model2vec) |
| bekko-static-embedding-v1 | No disponible | 1024 (evaluado a 256) | No disponible | 55,21 | No disponible en la información | Hugging Face |
| lattice-retrieval | No disponible | 1024 (evaluado a 256) | No disponible | 55,24 | No disponible en la información | Hugging Face |
| static-retrieval-mrl-en-v1 | No disponible | 1024 (evaluado a 256) | No disponible | 52,00 | No disponible en la información | Hugging Face |

blink-8M iguala o supera en media a modelos estáticos de mayor tamaño como potion-base-32M y bekko-static-embedding-v1, con la ventaja de un tamaño de pesos mucho menor (31 MB) y licencia MIT explícita.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, lo que limita su uso en aplicaciones multilingües.
- Modelo no generativo: no puede usarse para chat, razonamiento, código ni tool calling; únicamente produce embeddings.
- Sesgos: al entrenarse sobre C4 en inglés y datasets de Lighton, puede heredar sesgos de esos corpus; la información disponible no detalla análisis de sesgo.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la similitud semántica puede producir recuperaciones irrelevantes en consultas ambiguas o de dominio muy específico.
- Rendimiento inferior en clasificación y resumen frente a potion-base-8M (67,88 vs 70,41 en Cls; 22,47 vs 25,14 en Summ), por lo que conviene elegir el modelo según la tarea.
- Longitud de contexto no documentada: al ser estático, la ventana efectiva depende del truncado de tokens aplicado en el pipeline; no se especifica en la información disponible.
- Licencia MIT permite uso comercial sin restricciones conocidas, pero conviene verificar las licencias de los datasets de entrenamiento si se redistribuye el modelo derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minishlab/blink-8M
- Minish (sitio del autor): https://minish.ai
- Librería model2vec: https://github.com/MinishLab/model2vec
- Librería model2vec-rs: https://github.com/MinishLab/model2vec-rs
- Sentence Transformers: https://www.sbert.net
- potion-base-8M: https://huggingface.co/minishlab/potion-base-8M
- potion-base-32M: https://huggingface.co/minishlab/potion-base-32M
- potion-retrieval-32M: https://huggingface.co/minishlab/potion-retrieval-32M
- static-retrieval-mrl-en-v1: https://huggingface.co/sentence-transformers/static-retrieval-mrl-en-v1
- bekko-static-embedding-v1: https://huggingface.co/hotchpotch/bekko-static-embedding-v1
- lattice-retrieval: https://huggingface.co/erikkaum/lattice-retrieval
- Blog de RTEB: https://huggingface.co/blog/rteb
