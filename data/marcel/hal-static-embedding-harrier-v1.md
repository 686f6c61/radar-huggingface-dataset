# marcel/hal-static-embedding-harrier-v1

## Resumen

`hal-static-embedding-harrier-v1` es un modelo de embeddings estáticos de texto en inglés desarrollado por el usuario de Hugging Face "marcel". Pertenece a la familia HAL (Hashed Additive Lookup) y se construye sobre una destilación PCA-448 del modelo `microsoft/harrier-oss-v1-27b`, seguida de entrenamiento contrastivo a gran escala para recuperación. El modelo convierte texto UTF-8 en vectores densos de 448 dimensiones mediante una tabla de búsqueda hasheada con cuantización int8, sin tokenizador ni vocabulario.

Su relevancia radica en que combina calidad de recuperación competitiva con una velocidad de inferencia en CPU muy superior a la de otros modelos estáticos. Según la model card, alcanza 55.31 de media en MTEB(eng, v2) y 1.054.420 consultas por segundo en GooAQ en Rust compilado, lo que lo sitúa como candidato para búsqueda y deduplicación a gran escala en entornos con recursos limitados. El repositorio ocupa 0.4 GB y expone 442.368.448 parámetros en safetensors.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hashed Additive Lookup (HAL): tabla de búsqueda hasheada con acumulación ponderada por TF-IDF; sin transformer ni tokenizador |
| Parametros totales | 442.368.448 (metadatos del Hub); se corresponden con la tabla de búsqueda cuantizada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 por fila con escalas (`row_scales`); metadatos del Hub indican 8-bit |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo procesa texto UTF-8 sin tokenizador: extrae cortes de bytes de palabras normalizadas (ASCII en minúsculas, UTF-8 no ASCII preservado, etiquetas HTML eliminadas) y hashea cinco flujos en tablas de buckets con potencia de dos (983.040 buckets en total) usando FNV-1a de 64 bits y SplitMix64. Los flujos son: 1-gramas de palabra (262.144 buckets), 2-gramas (262.144), 3-gramas (131.072), 4-gramas (65.536, enmascarados a 0.0) y 3-5-gramas de bytes/caracteres delimitados por palabra (262.144). Cada bucket activo se pondera con TF sublineal (`1 + ln(tf)`) multiplicado por un `idf_scale` aprendido, se normaliza L2 el vector disperso y se acumulan las filas int8 correspondientes escaladas con `row_scales`. Finalmente se suma `mean_offset` y se normaliza L2 el embedding resultante de 448 dimensiones.

El entrenamiento parte de una destilación PCA-448 del modelo `microsoft/harrier-oss-v1-27b` ya centrado, seguida de entrenamiento contrastivo de recuperación a gran escala con baja temperatura (41,7 millones de pares zero-BEIR con IDF aprendido), destilación KL con negativos duros de un cross-encoder y una combinación de pesos en tres vías (3-way weight souping). No se menciona uso de RLHF ni DPO.

## Capacidades

- Extracción de características y generación de embeddings de frases en inglés.
- Similitud semántica entre frases y pasajes.
- Recuperación de información (retrieval) densa sobre corpus en inglés.
- Reranking ligero mediante similitud de embeddings.
- Clasificación de pares de frases y tareas de clasificación de texto mediante embeddings.
- Funcionamiento sin tokenizador ni archivo de vocabulario, evitando tokens desconocidos sobre UTF-8 crudo.
- Inferencia en CPU a muy alta velocidad: 1.054.420 consultas/segundo en GooAQ y más de 660.000 frases/segundo en STS-B según la model card.
- Aceleración adicional mediante implementación en Rust sin dependencias (`std` únicamente) y un codificador Python de biblioteca estándar con `mmap` (`hal_stdlib.py`).
- Soporte de despliegue mediante `sentence-transformers`.

## Casos de uso

- Búsqueda semántica sobre grandes bases documentales: el modelo genera embeddings de 448 dimensiones a más de un millón de consultas por segundo en CPU, por lo que permite indexar y recuperar documentos en inglés a escala masiva sin depender de GPU.
- Deduplicación de catálogos: la similitud de embeddings permite detectar registros duplicados o casi duplicados en corpus de texto de forma rápida y económica.
- Atención al cliente basada en recuperación: para sistemas de FAQ o base de conocimiento en inglés, ofrece una latencia mínima en CPU y calidad de recuperación destacada según MTEB Retrieval (39.84).
- Clasificación y enrutado de tickets: al servir de extractor de características, se puede entrenar un clasificador sencillo sobre los embeddings para asignar categorías o prioridades sin cargar un modelo generativo.
- Reranking en pipelines de búsqueda: utilizable como segunda fase de ordenación de resultados por similitud semántica cuando se busca un equilibrio entre coste y precisión.
- Detección de contenido duplicado en ingesta de datos de entrenamiento: la velocidad de procesamiento permite revisar millones de pares de frases en pocos minutos.
- Búsqueda en tiempo real en dispositivos con recursos limitados: la ausencia de tokenizador y el formato int8 sin dependencias permiten integrarlo en servicios o aplicaciones embebidas en CPU, tanto en Rust como en Python estándar.

## Benchmarks y rendimiento

La model card reporta evaluaciones en MTEB(eng, v2), BEIR descontaminado y NanoBEIR. Se muestran los resultados principales:

| Modelo | MTEB(eng, v2) (41) | Retrieval | PairClassification | Summarization | BEIR nDCG@10 | BEIR R@100 | NanoBEIR | Velocidad CPU (GooAQ) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `hal-static-embedding-harrier-v1` (448-d) | 55.31 | 39.84 | 78.73 | 25.96 | 45.96 | 65.14 | 53.32 | 1.054k q/s |
| `minishlab/blink-8M` (256-d) | 55.35 | 38.86 | 78.42 | 22.47 | 46.71 | 64.95 | 51.80 | 234k q/s |
| `lattice-retrieval` (256-d) | 55.24 | 38.01 | 77.51 | 22.56 | 46.26 | 64.71 | — | — |
| `bekko-static-embedding-v1` (256-d) | 55.21 | 37.62 | 78.32 | 22.24 | 45.47 | 64.48 | — | — |
| `potion-base-32M` (256-d) | 54.02 | 31.94 | 77.33 | 24.14 | 40.35 | 60.54 | — | — |
| `potion-retrieval-32M` (256-d) | 53.70 | 34.64 | 75.94 | 19.95 | 43.68 | 63.68 | — | — |
| `static-retrieval-mrl-en-v1` (256-d/1024-d) | 52.00 | 33.87 | 74.68 | 18.95 | 42.14 | 62.29 | 50.35 | 156k q/s |

También se detalla el desglose por conjunto en BEIR descontaminado (12 conjuntos), con una media de nDCG@10 de 45.96 y Recall@100 de 65.14, y un desglose por tarea en NanoBEIR (13 conjuntos), con una media de NDCG@10 de 0.5332. La model card destaca que el modelo supera a `static-retrieval-mrl-en-v1` y se sitúa ligeramente por debajo de `blink-8M` en NanoBEIR y BEIR, pero muy por encima en velocidad (4,5 veces más rápido que `blink-8M` en GooAQ).

## Requisitos de hardware

- Inferencia en CPU es el escenario principal: la model card reporta más de un millón de consultas por segundo en GooAQ con Rust compilado y hogar de consultas, y más de 660k frases/segundo en STS-B.
- El repositorio ocupa 0.4 GB, con tabla int8 por fila; la memoria necesaria es principalmente la tabla de búsqueda, adecuada para ejecución en servidores CPU sin GPU.
- No se especifican requisitos de VRAM para GPU en la información disponible; el formato y el diseño están orientados a CPU.
- GPU recomendadas: no disponible.
- Opciones de despliegue: `sentence-transformers`, implementación Rust sin dependencias y codificador Python estándar con `mmap` (`hal_stdlib.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.054.420 q/s en GooAQ y más de 660k frases/s en STS-B según la model card, medidos en la misma máquina que los modelos comparados.

## Comparativa con modelos similares

| Modelo | Dimensión | MTEB(eng, v2) | BEIR nDCG@10 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `hal-static-embedding-harrier-v1` | 448 | 55.31 | 45.96 | Apache 2.0 | Hugging Face, repositorio 0.4 GB |
| `minishlab/blink-8M` | 256 | 55.35 | 46.71 | No disponible en la información | Hugging Face |
| `static-retrieval-mrl-en-v1` | 256/1024 | 52.00 | 42.14 | No disponible en la información | Hugging Face |
| `lattice-retrieval` | 256 | 55.24 | 46.26 | No disponible en la información | Hugging Face |
| `bekko-static-embedding-v1` | 256 | 55.21 | 45.47 | No disponible en la información | Hugging Face |

El modelo HAL se posiciona como el más rápido de la categoría (4,5 veces más rápido que `blink-8M` y 6,8 veces más rápido que `static-retrieval-mrl-en-v1`), con calidad MTEB(eng, v2) muy cercana a la cabeza y mejor Recall@100 que sus comparables en BEIR (65.14 frente a 64.95 de `blink-8M`). En dimensión de salida, 448 frente a 256 de la mayoría de alternativas.

## Limitaciones y advertencias

- Solo soporta inglés; no se han reportado capacidades multilingües.
- No dispone de longitud de contexto en el sentido de modelos basados en transformer: el procesamiento es por hashing de n-gramas, por lo que el comportamiento con textos largos no está detallado en la información disponible.
- Al ser un modelo de embeddings estáticos, no realiza generación de texto, razonamiento ni tool calling; únicamente produce vectores de similitud.
- Riesgo de colisiones por hashing: al usar tablas de buckets fijas, textos distintos pueden compartir buckets, lo que puede degradar la precisión en dominios muy específicos.
- La calidad en tareas fuera de inglés o en lenguajes no ASCII queda sin evaluar.
- La model card indica que se usan datos de entrenamiento de 41,7 millones de pares zero-BEIR; no se detalla composición ni posibles sesgos de esos datos.
- Con respecto a la licencia Apache 2.0 del modelo no se reportan restricciones adicionales; sin embargo, la información sobre licencias de los modelos base y comparativos no está disponible.
- El número de descargas (59) y likes (0) en el momento de la consulta indican adopción temprana y limitada validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marcel/hal-static-embedding-harrier-v1
- Modelo base citado: https://huggingface.co/microsoft/harrier-oss-v1-27b
- Referencia comparativa `blink-8M`: https://huggingface.co/minishlab/blink-8M
- Repositorio de evaluación de BEIR descontaminado mencionado: `lightonai/*-decontaminated` (no se proporciona URL directa en la información disponible)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la búsqueda web proporcionada.
