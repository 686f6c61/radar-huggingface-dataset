# dilab-cau-llm/KRong-Embedding-v1

## Resumen

KRong Embedding v1 es un modelo de embeddings de texto orientado a recuperación documental y similitud semántica, desarrollado por el equipo `dilab-cau-llm`. Se trata de un encoder bidireccional de 106,5 millones de parámetros que procesa consultas y documentos con el mismo encoder y produce un vector L2-normalizado de 768 dimensiones por texto, sin necesidad de prefijos ni instrucciones en la entrada. Está entrenado y optimizado específicamente para coreano, con soporte secundario de inglés.

El modelo aborda un problema concreto del coreano: el orden de las palabras puede cambiar sin alterar el significado de un evento, mientras que un cambio de partícula puede invertir la dirección de la acción. KRong se entrena con información morfológica y contexto para distinguir si dos oraciones transmiten el mismo contenido. En su evaluación propia sobre las 20 tareas completas de MTEB v2 en coreano obtiene una media de 67,34 puntos, y 69,62 en el subconjunto de 17 tareas donde no se usaron directamente conjuntos de entrenamiento en coreano durante el contrastive learning y el fine-tuning.

La licencia es `krong-research-only-no-claude`, de tipo "other", lo que restringe el uso a investigación y excluye explícitamente determinados usos. El repositorio ocupa 0,4 GB y los pesos están en `safetensors` con código personalizado (`trust_remote_code=True`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional de 6 capas, 8 cabezas de atención por capa |
| Parametros totales | 106.506.699 (metadatos del Hub: 106.559.798) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por defecto, máximo 2.048 tokens (incluyendo tokens especiales) |
| Tipos de cuantizacion | No disponible (evaluado en CPU FP32; no se documentan cuantizaciones) |
| Idiomas soportados | Coreano (principal), inglés |
| Licencia | krong-research-only-no-claude (tipo "other", solo investigación) |
| Formato de pesos | safetensors, con código Python personalizado (`modeling_krong.py`) |
| Dimension de salida | 768 (L2-normalizado) |
| Pipeline | sentence-similarity / feature-extraction |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer bidireccional de 6 capas con 8 cabezas de atención por capa, que procesa consulta y documento con el mismo encoder y devuelve un único vector de 768 dimensiones por texto. La salida se L2-normaliza, de modo que el producto escalar entre dos vectores equivale a la similitud coseno. El modelo no requiere prefijos ni instrucciones: la entrada se pasa tal cual.

El entrenamiento se basa en contrastive learning seguido de fine-tuning. Según la model card, en 17 de las 20 tareas de MTEB v2 en coreano no se utilizaron directamente conjuntos de entrenamiento en coreano; sí se emplearon datos de entrenamiento para MIRACL (retrieval y reranking) y Mr. TyDi, así como parte de los datos originales en inglés de KorSTS y KorNLI. La evaluación de desarrollo se usó para seleccionar checkpoints, por lo que el autor advierte que el 85 % (17/20) es un recuento propio y no una cifra oficial de zero-shot ni un ranking de leaderboard. La model card no detalla el número total de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de embeddings de texto para recuperación documental (retrieval) y reranking.
- Similitud semántica entre oraciones y pares de textos (sentence similarity).
- Clasificación de pares (pair classification) y NLI.
- Clustering de textos (evaluado en tareas KLUE de clustering).
- Recuperación multilingüe limitada a coreano e inglés.
- Funciona sin prefijos ni instrucciones de tarea en la entrada.
- Salida en NumPy por defecto; opción `convert_to_tensor=True` para obtener tensores PyTorch.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda documental en coreano: se precalculan los embeddings de los documentos y, en consulta, solo se codifica la pregunta; el ranking se obtiene por producto escalar. El modelo está entrenado para distinguir matices de partículas y orden de palabras, relevantes en coreano.
- Reranking de resultados de un buscador: dado un conjunto de candidatos recuperados por un sistema léxico o híbrido, KRong puntúa la relevancia consulta-documento mediante similitud coseno. La model card reporta 61,10 nDCG@10 en MIRACLReranking.
- Sistemas de preguntas y respuestas sobre base documental (RAG): el modelo actúa como retriever en pipelines de RAG para corpus coreanos; en SQuADKorV1Retrieval obtiene 92,11 nDCG@10.
- Deduplicación y agrupación de contenidos: el clustering de embeddings permite agrupar noticias, reseñas o tickets por temática; se evaluó en tareas KLUE de clustering con V-measure de 80,97 y 75,38 en dos subtareas.
- Detección de similitud y paráfrasis: para moderación de duplicados, comparación de versiones de documentos o verificación de consistencia entre textos; en KLUE-STS alcanza 82,43 de Spearman.
- Recuperación sobre dominios especializados en coreano: la model card incluye resultados en LawIRKo (60,38 nDCG@10) y PublicHealthQA (79,45 nDCG@10), lo que indica uso viable en corpus legales y sanitarios.
- Filtrado semántico en inglés: con 84,60 de Spearman en STS Benchmark y 60,82 nDCG@10 en NanoMSMARCO, puede usarse como retriever secundario en corpus ingleses, aunque el modelo está optimizado para coreano.

## Benchmarks y rendimiento

Evaluación propia del autor sobre MTEB v2 en coreano (20 tareas completas; entrada limitada a 512 tokens; CPU FP32):

| Modelo | Parametros | Dimension | Total 20 | Comun 17 | Retrieval 9 | NLI 2 | STS 3 | PAWS-X |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| KRong Embedding v1 | 106,5M | 768 | 67,34 | 69,62 | 65,92 | 72,89 | 80,50 | 50,24 |
| Multilingual E5-small | 117,7M | 384 | 65,22 | 66,14 | 66,05 | 62,89 | 77,23 | 47,71 |
| E5-small-ko-v2 | 117,7M | 384 | 67,12 | 68,36 | 69,84 | 63,45 | 79,58 | 48,38 |
| Bekko-v1-a25m | 123,2M | 384 | 66,80 | 68,36 | 68,61 | 67,16 | 82,02 | 48,19 |
| KURE-v1 | 567,8M | 1.024 | 70,57 | 71,50 | 73,54 | 71,22 | 83,65 | 50,09 |
| Qwen3-Embedding-0,6B | 595,8M | 1.024 | 64,67 | 65,99 | 68,72 | 62,79 | 77,31 | 52,29 |

Subconjunto "comun 17": media excluyendo las tres tareas de retrieval presentes en todos los modelos; el bloque de retrieval de 9 tareas no incluye reranking. Con los dos problemas de clustering KLUE recalculados a 30 clusters, la media de 20 tareas de KRong baja a 66,94 y la de 17 sube a 69,14 (Bekko 68,73; E5-small-ko-v2 68,34). Excluyendo ambas tareas de clustering, en 15 tareas Bekko obtiene 68,57 y KRong 68,48.

Resultados en inglés:

| Tarea | Evaluacion | Metrica | Puntuacion |
|---|---|---|---:|
| STS Benchmark | 1.379 pares de oraciones | Spearman rho x 100 | 84,60 |
| NanoMSMARCO | 50 consultas, 5.043 documentos | nDCG@10 x 100 | 60,82 |

Evaluación propia de relaciones semánticas en coreano (SIKO, derivado de KLUE-NLI, comparando implicación y contradicción frente al texto original):

| Modelo | Parametros | Original | Orden alterado | Ambos correctos |
|---|---:|---:|---:|---:|
| KRong Embedding v1 | 106,5M | 80,67 % | 81,08 % | 78,58 % |
| Multilingual E5-small | 117,7M | 70,00 % | No disponible | No disponible |

Nota: la model card advierte que el 85 % de tareas sin datos coreanos de entrenamiento es un recuento propio, no una cifra oficial de zero-shot, y que se usaron puntuaciones de desarrollo para seleccionar checkpoints.

## Requisitos de hardware

- 106,5M de parámetros: en FP32 ocupa aproximadamente 0,43 GB de pesos; en FP16/BF16, unos 0,21 GB; en cuantización de 8 bits, unos 0,11 GB; en 4 bits, unos 0,06 GB (estimaciones a partir del número de parámetros, no publicadas en la model card).
- Cabe sin problema en GPU de consumo: RTX 3060, RTX 4070, RTX 4090 y similares, con margen amplio incluso para lotes grandes.
- En GPU de datacenter (A100, H100) el cuello de botella no será el modelo sino el volumen de indexación y la memoria del índice vectorial.
- La model card reporta ejecución en CPU FP32 con resultados coherentes (por ejemplo, 0,6446 como puntuación top-1 en un ejemplo de retrieval y 0,7835 en un par de similitud).
- Opciones de despliegue: el modelo se carga con `transformers` (`AutoModel.from_pretrained` con `trust_remote_code=True`). No hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI, ya que requiere código personalizado (`modeling_krong.py`).
- Almacenamiento de vectores: 1 millón de documentos en FP32 requiere aproximadamente 3,07 GB, sin contar índice ni metadatos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto maximo | Media MTEB v2 coreano (20) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| KRong Embedding v1 | 106,5M | 768 | 2.048 | 67,34 | krong-research-only-no-claude (solo investigación) | Hugging Face, `trust_remote_code` |
| Multilingual E5-small | 117,7M | 384 | No disponible | 65,22 | MIT (según el repo de intfloat, no confirmado en esta ficha) | Hugging Face |
| E5-small-ko-v2 | 117,7M | 384 | No disponible | 67,12 | No disponible | Hugging Face |
| Bekko-v1-a25m | 123,2M | 384 | No disponible | 66,80 | No disponible | Hugging Face |
| KURE-v1 | 567,8M | 1.024 | No disponible | 70,57 | No disponible | Hugging Face |
| Qwen3-Embedding-0,6B | 595,8M | 1.024 | No disponible | 64,67 | No disponible | Hugging Face |

KRong destaca en el subconjunto de 17 tareas (69,62), por delante de Bekko (68,36) y E5-small-ko-v2 (68,36). En el total de 20 tareas, sin embargo, KURE-v1 (567,8M) y E5-small-ko-v2 quedan por encima. El modelo de KRong es el único de la comparativa con una licencia explícitamente restringida a investigación.

## Limitaciones y advertencias

- Licencia `krong-research-only-no-claude`: restringida a uso de investigación; no se autoriza uso comercial. Revisar el archivo `LICENSE` del repositorio antes de cualquier despliegue.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar código Python del repositorio; el autor recomienda revisar el código y fijar un `revision` concreto para reproducibilidad.
- El 85 % de tareas sin datos coreanos de entrenamiento es un recuento propio del autor, no una cifra oficial de zero-shot; se usaron puntuaciones de desarrollo para seleccionar checkpoints, lo que puede introducir sesgo de selección.
- Cobertura lingüística limitada a coreano e inglés; no se han evaluado otros idiomas.
- En inglés solo se han publicado dos tareas (STS Benchmark y NanoMSMARCO), ambas con datos de entrenamiento relacionados, por lo que el rendimiento en inglés fuera de esos dominios es incierto.
- Puntuación baja en MultiLongDocRetrieval (23,78 nDCG@10), lo que sugiere debilidad en recuperación sobre documentos largos o múltiples documentos largos.
- PAWS-X con 50,24 indica margen de mejora en clasificación de paráfrasis adversariales.
- El modelo no es generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinación no aplica en sentido generativo, pero la similitud coseno no representa probabilidad de corrección; la model card lo advierte explícitamente.
- No se documentan sesgos específicos ni datos sobre composición del dataset de entrenamiento.
- No hay información sobre cuantizaciones soportadas ni sobre integración con servidores de inferencia estándar (vLLM, TGI, llama.cpp).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dilab-cau-llm/KRong-Embedding-v1
- README en inglés: https://huggingface.co/dilab-cau-llm/KRong-Embedding-v1/blob/main/README.en.md
- Resultados completos: https://huggingface.co/dilab-cau-llm/KRong-Embedding-v1/blob/main/RESULTS.md
- CSV de puntuaciones: https://huggingface.co/dilab-cau-llm/KRong-Embedding-v1/blob/main/results.csv
- Licencia: https://huggingface.co/dilab-cau-llm/KRong-Embedding-v1/blob/main/LICENSE
- Dataset SIKO: https://huggingface.co/datasets/grayapple/SIKO
- Multilingual E5-small: https://huggingface.co/intfloat/multilingual-e5-small
- E5-small-ko-v2: https://huggingface.co/dragonkue/multilingual-e5-small-ko-v2
- Bekko-v1-a25m: https://huggingface.co/hotchpotch/bekko-embedding-v1-a25m
- KURE-v1: https://huggingface.co/nlpai-lab/KURE-v1
- Qwen3-Embedding-0,6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
