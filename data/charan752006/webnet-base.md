# charan752006/WebNet-Base

## Resumen

WebNet-Base es un pipeline experimental de recuperación y reranking de pasajes en inglés desarrollado por el usuario charan752006. Combina seis componentes propios en PyTorch: búsqueda léxica (BM25), embeddings densos, un cross-encoder, un ranker condicionado por consulta denominado AMRA, análisis de consulta y estimación de confianza. El objetivo es devolver pasajes relevantes de un corpus indexado, evaluando cada etapa por separado.

El resultado más destacado es un MRR@10 de 0.8764 en 600 consultas de reranking, frente a 0.8718 de BM25 sobre los mismos candidatos. La diferencia es pequeña y el autor no establece significancia estadística. En recuperación de primera etapa, BM25 supera ampliamente a la búsqueda densa (MRR@10 de 0.8684 frente a 0.1471). El repositorio ocupa 0.1 GB y se distribuye bajo licencia Apache 2.0.

Es relevante como referencia metodológica para quienes construyen pipelines híbridos de retrieval, pero no como modelo listo para producción: los checkpoints se entrenaron brevemente en CPU con SQuAD 2.0 y están pensados para pruebas de pipeline e investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: BM25 + embeddings densos + cross-encoder + ranker AMRA (query-conditioned), con análisis de consulta y estimación de confianza |
| Parametros totales | no disponible (el repo incluye cinco carpetas de encoder con pesos y configuración; tamaños en benchmarks/model_sizes.csv) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors/PyTorch) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

WebNet no es un transformer único, sino un pipeline de seis componentes con código PyTorch propio incluido en el repositorio. La primera etapa combina recuperación léxica BM25 con búsqueda densa y fusión de rankings (reciprocal rank fusion e híbrida). La segunda etapa aplica reranking sobre la unión de los top 20 resultados de BM25 y los top 20 densos, usando un cross-encoder y un ranker condicionado por consulta llamado AMRA, que combina señales con pesos aprendidos. Se añaden módulos de análisis de consulta (extracción de palabras clave) y estimación de confianza.

El entrenamiento se realizó con el dataset rajpurkar/squad_v2. Las configuraciones mini se entrenaron brevemente en CPU. AMRA se entrenó con 600 consultas de validación separadas y su puntuación reportada promedia tres semillas (desviación estándar de MRR@10 de 0.000108); las líneas base usan una sola ejecución. No se especifican número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Recuperación de pasajes en inglés sobre corpus indexados.
- Búsqueda léxica BM25 y búsqueda densa con embeddings.
- Fusión de rankings (reciprocal rank fusion y esquema híbrido).
- Reranking con cross-encoder y ranker condicionado por consulta (AMRA).
- Análisis de consulta: extracción de palabras clave (0.8134 keyword F1 sobre etiquetas débiles).
- Estimación de confianza (0.8587 macro F1 sobre corrupciones sintéticas).
- Extracción de evidencia (47.03 F1 global, 1.21 F1 en preguntas respondibles; el modelo tiende a abstenerse).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Búsqueda documental interna: indexar manuales o documentación con `webnet index docs` y recuperar pasajes relevantes mediante `webnet search`, aprovechando la combinación de BM25 y densa para consultas con términos exactos y parafraseadas.
- Evaluación de pipelines de retrieval en investigación: el repositorio incluye benchmarks y ablaciones por componente, útil para comparar estrategias de fusión y reranking sobre SQuAD 2.0.
- Reranking de candidatos en un sistema existente: usar el cross-encoder o AMRA para reordenar los top 20 resultados de un buscador léxico o denso previo.
- Extracción de palabras clave de consultas: emplear el módulo de análisis de consulta para normalizar o enriquecer búsquedas antes de la etapa de recuperación.
- Filtrado por confianza: aplicar el estimador de confianza para descartar pasajes con baja fiabilidad antes de mostrarlos al usuario.
- Prototipado en CPU: el pipeline corre en dos hilos x86-64 con 1.82 ms mediana por embedding de consulta y 147.92 ms para rerankear 20 pares, adecuado para entornos sin GPU.

## Benchmarks y rendimiento

Recuperación de primera etapa (5.928 preguntas, corpus de 1.204 párrafos de 35 artículos de SQuAD 2.0 dev):

| Retriever | MRR@10 | nDCG@10 | Recall@10 |
|---|---:|---:|---:|
| BM25 | 0.8684 | 0.8916 | 0.9620 |
| Dense | 0.1471 | 0.1851 | 0.3090 |
| Reciprocal rank fusion | 0.4528 | 0.5283 | 0.7736 |
| Hybrid | 0.7053 | 0.7634 | 0.9406 |

Reranking (600 preguntas, unión de top 20 BM25 y top 20 densos):

| Ranker | MRR@10 | nDCG@10 | Recall@1 |
|---|---:|---:|---:|
| AMRA | 0.8764 | 0.8997 | 0.8167 |
| Cross-encoder | 0.8749 | 0.8986 | 0.8133 |
| BM25 | 0.8718 | 0.8965 | 0.8100 |
| Uniform signal weights | 0.8563 | 0.8838 | 0.7850 |

Resultados por componente: análisis de consulta 0.8134 keyword F1; estimación de confianza 0.8587 macro F1; extracción de evidencia 47.03 F1 global y 1.21 F1 en preguntas respondibles (escala 0-100).

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.1 GB y el autor reporta mediciones en CPU.
- GPU recomendadas: no disponible; no se han publicado requisitos de GPU.
- Cabe en GPU de consumo: no disponible; el pipeline está diseñado para ejecutarse en CPU (dos hilos x86-64).
- Despliegue: instalación vía `pip install .` y uso con la CLI `webnet` o la API Python `WebNet.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 1.82 ms mediana por embedding de consulta y 147.92 ms mediana para rerankear 20 pares en dos hilos x86-64, excluyendo acceso a red. Throughput no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. El propio benchmark interno compara variantes del mismo pipeline (BM25, densa, RRF, híbrida, cross-encoder, AMRA y pesos uniformes), cuyos resultados figuran en la sección de benchmarks.

## Limitaciones y advertencias

- Los checkpoints son experimentales y se entrenaron brevemente en CPU con SQuAD 2.0; están pensados para pruebas de pipeline e investigación.
- No se han evaluado en búsqueda web en vivo, comercio electrónico, recuperación multilingüe ni tráfico de producción.
- La mejora de AMRA sobre BM25 en reranking (0.8764 frente a 0.8718) es pequeña y el autor no establece significancia estadística.
- La búsqueda densa rinde muy por debajo de BM25 en primera etapa (MRR@10 de 0.1471 frente a 0.8684).
- El estimador de confianza no verifica hechos ni credibilidad de fuentes; solo se evaluó sobre corrupciones sintéticas.
- La extracción de evidencia tiene un F1 de 1.21 en preguntas respondibles y tiende a abstenerse; hay que comprobar los pasajes originales antes de usar cualquier respuesta extraída.
- Solo soporta inglés.
- Las mediciones de latencia son específicas del hardware y excluyen acceso a red.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el estado experimental desaconseja su uso en producción sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/charan752006/WebNet-Base
- Benchmark de SQuAD: benchmarks/squad_benchmark.json (incluido en el repositorio)
- Ablaciones de AMRA: benchmarks/amra_ablation.csv
- Resultados de recuperación: benchmarks/retrieval_first_stage.csv
- Tamaños de modelo: benchmarks/model_sizes.csv
- Mediciones de latencia: benchmarks/latency.csv
- Notas de datasets: docs/datasets.md
- Licencia: LICENSE (Apache 2.0)
