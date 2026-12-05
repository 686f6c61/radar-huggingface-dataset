# harveyz1/nomic-embd-code-obfuscate-L1

## Resumen

nomic-embd-code-obfuscate-L1 es un modelo de embeddings de frases (sentence transformer) publicado por el usuario harveyz1 en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo nomic-ai/nomic-embed-code, orientado a tareas de similitud semantica y recuperacion de informacion sobre codigo, segun indican sus etiquetas de pipeline (sentence-similarity, feature-extraction) y la tarea declarada en su model-index (information-retrieval).

El modelo parte de la base nomic-embed-code y se ha entrenado con un dataset de 70.000 ejemplos, empleando funciones de perdida de la familia MultipleNegativesRankingLoss (incluida la variante CachedMultipleNegativesRankingLoss), tecnicas habituales en el entrenamiento de embeddings densos con pares y tripletas. El nombre del repositorio sugiere un enfasis en codigo ofuscado ("obfuscate"), aunque la model card no detalla la composicion exacta del dataset ni el procedimiento de ofuscacion aplicado.

Es relevante para desarrolladores que necesitan un encoder especializado en recuperacion de fragmentos de codigo (code search, deduplicacion, indexacion semantica) con un coste de inferencia bajo, dado que el repositorio ocupa solo 0,1 GB. No obstante, el acceso es restringido (gated), requiere aceptar condiciones en Hugging Face y no se especifican licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (sentence-transformers), fine-tuning de nomic-ai/nomic-embed-code |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,1 GB |
| Dimension del embedding | no disponible |
| Funcion de perdida (entrenamiento) | CachedMultipleNegativesRankingLoss, MultipleNegativesRankingLoss |
| Tamano del dataset de entrenamiento | 70.000 ejemplos |
| Acceso | restringido (gated): requiere aceptar condiciones en Hugging Face |

## Arquitectura y entrenamiento

El modelo es un sentence transformer construido sobre nomic-ai/nomic-embed-code, un encoder de la familia Nomic Embed adaptado a codigo. La arquitectura subyacente es un transformer encoder que produce embeddings densos de frases o fragmentos, pensado para similitud coseno y busqueda por vecino mas cercano. El ajuste fino se realizo con la libreria sentence-transformers y se genero con la infraestructura de entrenamiento de dicha libreria (etiqueta generated_from_trainer).

El entrenamiento empleo un dataset de 70.000 ejemplos y funciones de perdida contrastivas de la familia MultipleNegativesRankingLoss, incluida la variante con cache (CachedMultipleNegativesRankingLoss), que permite usar lotes efectivos grandes en memoria limitada. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del corpus, ni si hubo etapas de RLHF o DPO (no aplicables tipicamente a encoders de embeddings). Tampoco se detalla la innovacion asociada a la "ofuscacion" que aparece en el nombre del modelo.

## Capacidades

- Generacion de embeddings densos para similitud semantica (cosine similarity) entre fragmentos de codigo y consultas en lenguaje natural.
- Recuperacion de informacion (information retrieval) sobre codigo: busqueda de fragmentos relevantes dada una consulta.
- Extraccion de caracteristicas (feature-extraction) para pipelines de indexacion vectorial.
- Deteccion de duplicados y near-duplicates en repositorios de codigo, gracias al entrenamiento contrastivo.
- Soporte de busqueda semantica en bases de datos vectoriales (FAISS, Qdrant, Milvus, pgvector) mediante embeddings precomputados.
- Capacidad potencial de manejar codigo ofuscado segun la orientacion sugerida por el nombre del modelo (no confirmada en la documentacion).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda semantica de codigo en repositorios internos: indexar funciones y ficheros como embeddings y recuperar los fragmentos mas similares a una consulta en lenguaje natural o a un snippet, usando la similitud coseno del modelo.
- Deduplicacion de codigo en monorepos: comparar embeddings de funciones para detectar copias, forks internos o fragmentos casi identicos antes de refactorizar.
- Construccion de asistentes de documentacion: dado un fragmento de codigo, recuperar documentacion o ejemplos relacionados mediante busqueda vectorial.
- Deteccion de codigo ofuscado o plagado: si el ajuste cumple su proposito declarado en el nombre, comparar codigo ofuscado con su version legible para tareas de auditoria o analisis de malware.
- Enriquecimiento de pipelines de CI/CD: clasificar o agrupar cambios de codigo por similitud semantica para revision automatica o asignacion de revisores.
- Sistemas de recomendacion de snippets: sugerir funciones reutilizables a partir de una consulta o de un fragmento parcial escrito por el desarrollador.
- Clasificacion y clustering de issues o PRs: usar los embeddings de descripciones tecnicas y codigo asociado para agrupar incidencias relacionadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`), sobre un conjunto "heldout" de recuperacion de informacion:

| Metrica | Valor |
|---|---|
| Cosine Accuracy@1 | 0,689 |
| Cosine Accuracy@3 | 0,829 |
| Cosine Accuracy@5 | 0,879 |
| Cosine Accuracy@10 | 0,922 |
| Cosine Precision@1 | 0,689 |
| Cosine Precision@3 | 0,2763 |
| Cosine Precision@5 | 0,1758 |
| Cosine Precision@10 | 0,0922 |
| Cosine Recall@1 | 0,689 |
| Cosine Recall@3 | 0,829 |
| Cosine Recall@5 | 0,879 |
| Cosine Recall@10 | 0,922 |
| Cosine NDCG@10 | 0,8058 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el repositorio completo ocupa 0,1 GB, por lo que la inferencia en FP32 cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna sirve; para indexacion a gran escala se recomiendan A100, H100 o L40S por throughput, y RTX 4090/3090 para lotes medianos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3060, RTX 4060, etc.), e incluso en CPU para volumenes moderados.
- Opciones de despliegue: sentence-transformers (nativo), Hugging Face Inference Endpoints (etiqueta endpoints_compatible), integracion en pipelines con FAISS/Qdrant/Milvus, y exportacion a ONNX o TensorRT para aceleracion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Acceso |
|---|---|---|---|---|---|
| harveyz1/nomic-embd-code-obfuscate-L1 | no disponible (repo 0,1 GB) | no disponible | Embeddings de codigo / IR | no disponible | Restringido (gated) |
| nomic-ai/nomic-embed-code (modelo base) | no disponible | no disponible | Embeddings de codigo | no disponible en la informacion | Publico en Hugging Face |
| Alternativas de embeddings de codigo (p. ej. jina-embeddings, CodeBERT-based) | no disponible | no disponible | Embeddings de codigo | variable | variable |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo no generativo: solo produce embeddings; no sirve para generacion de texto, razonamiento ni agentes.
- Resultados de benchmarks declarados por el autor y marcados como no verificados; deben tomarse con cautela hasta una evaluacion independiente.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor o las condiciones del acceso restringido.
- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatizacion en produccion.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- Longitud de contexto y dimension del embedding no documentadas; es necesario inspeccionar la configuracion del repositorio antes de integrarlo.
- Dataset de entrenamiento de 70.000 ejemplos sin descripcion de composicion; posible sesgo hacia el dominio de codigo ofuscado y riesgo de generalizacion limitada a otros tipos de codigo.
- Riesgo de falsos positivos en deduplicacion si se usan umbrales de similitud coseno no calibrados.
- Sin garantias de mantenimiento: repositorio con 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harveyz1/nomic-embd-code-obfuscate-L1
- Modelo base: https://huggingface.co/nomic-ai/nomic-embed-code
- Paper de Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de MultipleNegativesRankingLoss / entrenamiento contrastivo (arXiv:2101.06983): https://arxiv.org/abs/2101.06983
- Paper de SimCSE (arXiv:1807.03748): https://arxiv.org/abs/1807.03748
- Libreria sentence-transformers: https://www.sbert.net/
