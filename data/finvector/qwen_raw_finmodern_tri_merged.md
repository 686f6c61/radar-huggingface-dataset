# finvector/qwen_raw_finmodern_tri_merged

## Resumen

`finvector/qwen_raw_finmodern_tri_merged` es un modelo de embeddings de frases (sentence embeddings) obtenido por ajuste fino del modelo base `Qwen/Qwen3-Embedding-0.6B` de Alibaba Qwen. Lo desarrolla el usuario finvector y está pensado para tareas de similitud semántica y extracción de características vectoriales, con un enfoque declarado en el dominio financiero (documentos tipo 10-K, informes anuales y memorias corporativas, a juzgar por los ejemplos de la model card).

Con 595.776.512 parámetros reales (aproximadamente 0,6 mil millones), se posiciona en la gama ligera de modelos de embeddings, lo que permite desplegarlo en hardware modesto manteniendo una ventana de contexto amplia heredada de la familia Qwen3. La relevancia práctica está en que ofrece una alternativa afinada y específica de dominio frente al modelo base genérico, con licencia Apache 2.0 y compatibilidad con el ecosistema sentence-transformers y text-embeddings-inference.

El modelo se entrenó sobre un conjunto de 11.687 ejemplos con la función de pérdida CachedMultipleNegativesRankingLoss, una variante de entrenamiento por tripletas que optimiza la similitud coseno entre anclas, positivos y negativos. Su adopción es todavía muy reducida (42 descargas y ninguna interacción en el momento de la consulta), por lo que debe tratarse como un artefacto experimental más que como un componente consolidado de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) adaptado a embeddings, con pooling para sentence-transformers |
| Parametros totales | 595.776.512 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-Embedding-0.6B, valor no confirmado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no declaradas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-Embedding-0.6B`, un transformer decoder-only de la familia Qwen3 reconvertido a modelo de embeddings mediante técnicas de pooling sobre las representaciones ocultas. El ajuste fino se realizó con la librería sentence-transformers y la pérdida CachedMultipleNegativesRankingLoss, que aprovecha los negativos en el propio lote (in-batch negatives) con caché para aumentar el tamaño efectivo del batch sin disparar el consumo de memoria. El conjunto de entrenamiento consta de 11.687 ejemplos, según los metadatos de la model card.

No se detalla en la información disponible la composición exacta del dataset, el número de tokens de entrenamiento, ni si hubo etapas de RLHF o DPO (poco habituales en modelos de embeddings). El nombre del repositorio sugiere una fusión de checkpoints ("merged") orientada a un dominio financiero moderno, pero no se especifican los detalles del proceso de merge ni las innovaciones técnicas adicionales más allá de la citada función de pérdida. La model card referencia los papers arXiv 1908.10084 (Sentence-BERT) y 2101.06983 como base metodológica.

## Capacidades

- Generación de embeddings de frases para similitud semántica y búsqueda vectorial.
- Extracción de características (feature-extraction) para pipelines de recuperación.
- Entrenado y evaluado en inglés; no se declaran capacidades multilingües.
- Compatible con sentence-transformers, text-embeddings-inference y endpoints compatibles.
- Orientado a texto financiero y corporativo según los ejemplos de la model card (informes anuales, notas contables, desgloses de resultados).
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Búsqueda semántica sobre informes anuales y 10-K: indexar fragmentos de memorias financieras y recuperar pasajes relevantes por similitud coseno, aprovechando el ajuste de dominio sobre texto contable.
- Deduplicación de documentos corporativos: comparar embeddings de secciones de informes para detectar contenido repetido o versiones casi idénticas entre ejercicios fiscales.
- Clasificación y agrupamiento de notas al pie contables: generar vectores de fragmentos y aplicar clustering para agrupar temáticas (impuestos, pensiones, contingencias) sin etiquetado previo.
- Motor de preguntas y respuestas sobre corpus financiero (RAG): usar el modelo como retriever en un pipeline que alimente a un LLM generador con los pasajes más similares a la consulta.
- Enrutamiento de consultas en atención al cliente financiera: calcular la similitud entre la consulta del usuario y un catálogo de intenciones predefinidas para derivar al departamento adecuado.
- Evaluación de similitud entre borradores y textos regulatorios: medir la cercanía semántica entre un texto presentado y la normativa de referencia para tareas de cumplimiento.
- Filtrado de candidatos en procesos de revisión documental: priorizar los fragmentos de un lote que más se parecen a una consulta dada antes de una revisión manual.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Triplet | triplet eval | Cosine Accuracy | 0,9956 |

No se han publicado otros resultados de benchmarks (MMLU, MTEB, etc.) en la información disponible. El valor de exactitud coseno de 0,9956 procede del propio conjunto de evaluación del autor y debe interpretarse con cautela, dado que no se especifica su composición ni su independencia respecto al conjunto de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,4 GB solo de pesos; en fp16/bf16 alrededor de 1,2 GB, más overhead de activaciones y tokenizador.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o más.
- GPU de datacenter recomendadas para alto throughput: A100, H100, L40S.
- Despliegue mediante sentence-transformers, text-embeddings-inference (TGI), vLLM (soporte de embeddings) o llama.cpp si se generan cuantizaciones GGUF (no declaradas).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| finvector/qwen_raw_finmodern_tri_merged | 595,8 M | no disponible | Apache 2.0 | Ajuste de dominio financiero sobre Qwen3-Embedding-0.6B |
| Qwen/Qwen3-Embedding-0.6B | ~0,6 B | no disponible | Apache 2.0 | Modelo base genérico, multilingüe según su model card original |
| BAAI/bge-small-en-v1.5 | ~33 M | 512 tokens | MIT | Embeddings ligeros en inglés, muy extendidos en RAG |
| intfloat/e5-small-v2 | ~33 M | 512 tokens | MIT | Embeddings ligeros en inglés con buen rendimiento en MTEB |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada; los datos de BGE y E5 corresponden a sus especificaciones públicas habituales y no a una evaluación directa frente a este checkpoint.

## Limitaciones y advertencias

- Modelo entrenado únicamente en inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- El benchmark declarado (0,9956 de exactitud coseno) procede de un conjunto de evaluación propio y no verificado; no debe tomarse como indicador de rendimiento general.
- El ajuste se realizó sobre solo 11.687 ejemplos, lo que puede provocar sobreajuste al dominio financiero concreto y degradar el rendimiento en textos generales.
- No hay información sobre sesgos demográficos, geográficos o de otro tipo; al derivar de Qwen3, puede heredar sesgos del corpus original.
- Riesgo de alucinación no aplica directamente a un modelo de embeddings, pero sí la posibilidad de recuperar pasajes semánticamente próximos pero factualmente irrelevantes en pipelines RAG.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la adopción es mínima (42 descargas) y no hay validación comunitaria.
- No se declaran cuantizaciones oficiales; generar GGUF u ONNX requeriría conversión propia y validación adicional.
- El nombre del repositorio sugiere una fusión de checkpoints sin documentación del proceso, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finvector/qwen_raw_finmodern_tri_merged
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Paper Sentence-BERT (arXiv 1908.10084): https://arxiv.org/abs/1908.10084
- Paper de referencia sobre minería de negativos (arXiv 2101.06983): https://arxiv.org/abs/2101.06983
- Librería sentence-transformers: https://www.sbert.net/
- Documentación de text-embeddings-inference: https://huggingface.co/docs/text-embeddings-inference
