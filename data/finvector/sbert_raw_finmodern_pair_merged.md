# finvector/sbert_raw_finmodern_pair_merged

## Resumen

`sbert_raw_finmodern_pair_merged` es un modelo de embeddings de frases (sentence embeddings) desarrollado por el usuario finvector, especializado en similitud semantica y recuperacion de informacion sobre texto financiero en ingles. Se construye como un fine-tuning de `sentence-transformers/bert-base-nli-mean-tokens`, un BERT base de 109.482.240 parametros, sobre un conjunto de datos de 44.709 pares, empleando la funcion de perdida `CachedMultipleNegativesRankingLoss`, una variante eficiente en memoria de Multiple Negatives Ranking Loss para entrenamiento contrastivo.

El modelo resuelve el problema de la busqueda semantica en documentos financieros: informes anuales (10-K), notas contables, comunicados de resultados y disclosures regulatorios. A diferencia de un modelo generativo, produce vectores densos que permiten indexar y recuperar pasajes relevantes ante preguntas de negocio, lo que lo hace util en pipelines RAG (retrieval-augmented generation) sobre corpus financieros. Su relevancia actual radica en que los embeddings genericos no capturan bien la terminologia contable y legal especifica del dominio financiero.

Con 92 descargas y 0 likes en el momento de la consulta, es un modelo de nicho, publicado bajo licencia Apache 2.0 y compatible con Text Embeddings Inference (TEI) y endpoints de Hugging Face. Su tamano compacto (0,7 GB de repositorio) permite desplegarlo en hardware modesto, aunque su ventana de contexto efectiva queda limitada por la arquitectura BERT subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT base (encoder), pooling de media (mean tokens) |
| Parametros totales | 109.482.240 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (arquitectura BERT base, tipicamente 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors; admite cuantizacion posterior a int8/GGUF mediante herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | sentence-transformers/bert-base-nli-mean-tokens |
| Funcion de perdida | CachedMultipleNegativesRankingLoss |
| Tamano del dataset de entrenamiento | 44.709 pares |
| Dimension del embedding | no disponible (BERT base, tipicamente 768) |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estandar de sentence-transformers sobre un encoder BERT base: el texto se tokeniza, pasa por las 12 capas del transformer y se agrega mediante mean pooling sobre los tokens para producir un unico vector de frase. Esta configuracion es la descrita en el paper de Sentence-BERT (arXiv:1908.10084) y en el de Multiple Negatives Ranking Loss (arXiv:2101.06983), ambos referenciados en los tags del repositorio.

El entrenamiento parte de `sentence-transformers/bert-base-nli-mean-tokens` y se realiza sobre 44.709 pares de frases con la perdida `CachedMultipleNegativesRankingLoss`. Esta variante cachea los embeddings de los negativos para reducir el consumo de memoria, permitiendo lotes efectivos grandes sin multiplicar el coste de GPU. No se especifica en la informacion disponible el numero de pasos, la composicion exacta del dataset ni si hubo etapas adicionales de RLHF o DPO; al tratarse de un modelo de embeddings, no aplica el alineamiento generativo. El nombre del modelo sugiere pares extraidos de texto financiero moderno, coherente con los ejemplos de la model card (fragmentos de 10-K sobre riesgos geopoliticos, garantias de alquiler y resultados contables).

## Capacidades

- Generacion de embeddings de frases para similitud semantica y busqueda densa.
- Recuperacion de informacion (information retrieval) sobre pasajes financieros.
- Extraccion de caracteristicas (feature extraction) para clasificacion y clustering de texto.
- Ranking de candidatos por similitud coseno, con soporte de metricas Accuracy@k, Precision@k, Recall@k y nDCG.
- Capacidad multilingue limitada: solo ingles declarado.
- No soporta tool calling ni function calling (no es un modelo generativo).
- No soporta razonamiento multi-paso ni modo thinking (no aplica a un encoder).
- No soporta vision ni audio.
- Compatible con Text Embeddings Inference (TEI) y endpoints de Hugging Face para servir embeddings en produccion.

## Casos de uso

- Busqueda semantica en informes 10-K: indexar los pasajes del informe y recuperar los fragmentos que responden a preguntas de analistas sobre riesgos, garantias o resultados, aprovechando que el modelo fue ajustado sobre pares de este dominio.
- Pipeline RAG para asistentes financieros: usar el modelo como retriever que alimenta a un LLM generativo con los pasajes recuperados, reduciendo alucinaciones al fundamentar la respuesta en el texto original del documento.
- Deduplicacion de disclosures regulatorios: agrupar notas al pie y secciones repetidas entre ejercicios comparando la similitud coseno de sus embeddings, lo que acelera la revision manual en equipos de compliance.
- Clasificacion de clausulas contractuales: generar embeddings de clausulas y entrenar un clasificador ligero encima para etiquetar tipos de clausula (garantias, indemnizaciones, cambios de control) en grandes volumenes de contratos.
- Motor de preguntas frecuentes internas: indexar la base de conocimiento financiera de la empresa y devolver las respuestas mas cercanas semanticamente a la consulta del empleado.
- Deteccion de cambios materiales entre ejercicios: comparar embeddings de las mismas secciones de dos 10-K consecutivos para localizar parrafos con mayor divergencia semantica y priorizar su revision.
- Filtrado de candidatos en un pipeline de extraccion: reducir el conjunto de pasajes candidatos antes de aplicar un modelo de extraccion o un LLM, mejorando la latencia y el coste del sistema completo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el dataset "finance eval" (no verificados):

| Metrica | Valor |
|---|---|
| Cosine Accuracy@1 | 0,6376 |
| Cosine Accuracy@3 | 0,7946 |
| Cosine Accuracy@5 | 0,8436 |
| Cosine Accuracy@10 | 0,8886 |
| Cosine Precision@1 | 0,6376 |
| Cosine Precision@3 | 0,2649 |
| Cosine Precision@5 | 0,1687 |
| Cosine Precision@10 | 0,0889 |
| Cosine Recall@1 | 0,6376 |
| Cosine Recall@3 | 0,7946 |
| Cosine Recall@5 | 0,8436 |
| Cosine Recall@10 | 0,8886 |

No se han publicado resultados de nDCG completos ni comparaciones con otros modelos en la informacion disponible. Los valores de Precision@k caen con k porque el conjunto de relevantes por consulta es pequeno, comportamiento esperado en tareas de recuperacion.

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 0,45 GB de pesos (109 millones de parametros), mas overhead de activaciones y tokenizacion; en la practica cabe en cualquier GPU con 2 GB o mas.
- VRAM en fp16: aproximadamente 0,22 GB de pesos.
- GPU recomendadas para produccion: T4, L4, A10G o A100 para alto throughput; una RTX 4090 o RTX 3090 ofrece margen de sobra.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas (GTX 1650, RTX 3060, etc.).
- Tambien puede ejecutarse en CPU para volumenes moderados, con latencia mayor.
- Opciones de despliegue: Text Embeddings Inference (TEI), sentence-transformers, Hugging Face Inference Endpoints, ONNX Runtime y FastEmbed.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un BERT base, el throughput tipico en GPU moderna es de miles de frases por segundo con lotes grandes, pero no se confirma con datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| finvector/sbert_raw_finmodern_pair_merged | 109,5 M | no disponible | Apache 2.0 | Embeddings financieros en ingles |
| sentence-transformers/bert-base-nli-mean-tokens | 109,5 M | no disponible | Apache 2.0 | Embeddings genericos (modelo base) |
| BAAI/bge-base-en-v1.5 | 109 M | 512 tokens | MIT | Embeddings genericos de alto rendimiento |
| intfloat/e5-base-v2 | 109 M | 512 tokens | MIT | Embeddings genericos |

No se dispone de resultados comparativos de benchmarks entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, contexto y licencia. El modelo de finvector se diferencia por su ajuste especifico al dominio financiero, mientras que bge-base y e5-base son alternativas genericas con mayor adopcion y, previsiblemente, mejor rendimiento fuera del dominio financiero.

## Limitaciones y advertencias

- Solo soporta ingles; su uso con texto en castellano u otros idiomas degradara la calidad de los embeddings.
- La longitud de contexto no se declara; al derivar de BERT base, es probable que este limitada a 512 tokens, insuficiente para pasajes largos sin troceado previo.
- Riesgo de sesgo heredado del corpus de entrenamiento: los informes financieros estadounidenses pueden sobrerrepresentar determinados sectores y practicas contables.
- Los benchmarks declarados no estan verificados (`verified: false`) y proceden del propio autor; deben interpretarse con cautela.
- El dataset de evaluacion "finance eval" no se describe en detalle, por lo que la comparabilidad con otros modelos es limitada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas.
- No es un modelo generativo: no produce respuestas, solo vectores; cualquier sistema de respuesta requiere un LLM adicional.
- El modelo tiene muy poca adopcion (92 descargas, 0 likes), lo que reduce la probabilidad de que sus fallos hayan sido detectados por la comunidad.
- No se documenta el proceso de limpieza del dataset ni posibles duplicados entre entrenamiento y evaluacion, lo que podria inflar las metricas reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finvector/sbert_raw_finmodern_pair_merged
- Modelo base: https://huggingface.co/sentence-transformers/bert-base-nli-mean-tokens
- Paper Sentence-BERT: https://arxiv.org/abs/1908.10084
- Paper Multiple Negatives Ranking Loss: https://arxiv.org/abs/2101.06983
- Documentacion de sentence-transformers: https://www.sbert.net/
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
