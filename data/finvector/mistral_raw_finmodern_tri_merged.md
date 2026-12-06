# finvector/mistral_raw_finmodern_tri_merged

## Resumen

`finvector/mistral_raw_finmodern_tri_merged` es un modelo de embeddings de frases (sentence embeddings) construido a partir de `intfloat/e5-mistral-7b-instruct`, un transformer decoder-only de Mistral AI con 7.110.660.096 parámetros. Lo desarrolla el usuario finvector y está publicado bajo licencia Apache 2.0. Su función no es generar texto, sino producir representaciones vectoriales densas de fragmentos de texto para tareas de similitud semántica, recuperación de información y extracción de características.

El modelo se ha afinado con la librería sentence-transformers empleando la pérdida `CachedMultipleNegativesRankingLoss` sobre un conjunto de datos de 11.687 ejemplos en formato de tripletas. El autor lo presenta como un modelo especializado en el dominio financiero, a juzgar por los ejemplos de la model card (fragmentos de informes anuales, notas contables y memorias de resultados), aunque la model card no documenta explícitamente la composición del corpus de entrenamiento.

Es relevante porque aplica el paradigma de embeddings basados en LLM (E5-Mistral) a un dominio vertical concreto, y porque declara una precisión de coseno de 0,9952 en una evaluación de tripletas propia. El contexto heredado del modelo base es de 32.768 tokens, lo que permite codificar documentos financieros largos sin truncado agresivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral), adaptado a embeddings de frases |
| Parametros totales | 7.110.660.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base e5-mistral-7b-instruct) |
| Tipos de cuantizacion | no disponible en la model card; el formato safetensors permite cuantizacion posterior a 8 y 4 bits con herramientas estandar |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Dimension de embedding | no disponible en la informacion proporcionada |
| Funcion de perdida | CachedMultipleNegativesRankingLoss |
| Tamano del dataset de entrenamiento | 11.687 ejemplos |
| Tamano del repositorio | 71,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/e5-mistral-7b-instruct`, que a su vez es un Mistral-7B ajustado para generar embeddings de instruccion. La arquitectura subyacente es un transformer decoder-only con atención causal, normalización RMSNorm, activaciones SwiGLU y atención con ventana deslizante en algunas capas. Para producir embeddings de frases se emplea el esquema habitual de E5: se concatena una instrucción de tarea con el texto de entrada y se toma el estado oculto del último token como vector de representación.

El ajuste se realizó con sentence-transformers y la pérdida `CachedMultipleNegativesRankingLoss`, una variante de contrastive learning con negativos en batch que cachea los embeddings de los negativos para reducir el coste de memoria. El conjunto de entrenamiento contiene 11.687 ejemplos en formato de tripletas (ancla, positivo, negativo), presumiblemente derivadas de documentos financieros según los ejemplos de la model card, aunque el autor no detalla la procedencia ni el proceso de minado de negativos. No se documenta el uso de RLHF, DPO ni una fase adicional de instrucción; el ajuste es exclusivamente de similitud.

El sufijo "tri_merged" sugiere una fusión de tres variantes del modelo (posiblemente checkpoints de distintas épocas o configuraciones), pero la model card no describe el método de merge ni los pesos relativos aplicados.

## Capacidades

- Generación de embeddings densos para similitud semántica entre pares de frases y documentos.
- Recuperación de información (retrieval) en corpus financieros: estados financieros, notas al pie, memorias anuales y comunicados de resultados.
- Extracción de características (feature extraction) para pipelines de clasificación, clustering y deduplicación de documentos.
- Codificación de documentos largos gracias a la ventana de 32.768 tokens del modelo base, útil para fragmentos extensos de informes sin truncado.
- Soporte de instrucciones de tarea al estilo E5 (prefijo de query frente a prefijo de passage), aunque la model card no especifica los prefijos exactos empleados.
- Integración con Text Embeddings Inference (TEI) y endpoints compatibles, según los tags del repositorio.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- No soporta tool calling, agentes, visión ni audio: es un modelo de embeddings, no un modelo generativo de propósito general.

## Casos de uso

- Búsqueda semántica sobre informes anuales: indexar los fragmentos de un 10-K o memoria anual con el modelo y recuperar los pasajes relevantes ante consultas en lenguaje natural, aprovechando la ventana de 32.768 tokens para codificar secciones completas sin fragmentar en exceso.
- Deduplicación de notas al pie y cláusulas contractuales: calcular la similitud de coseno entre pares de fragmentos para detectar texto repetido o casi idéntico en corpus de documentos regulatorios.
- Clustering de comunicados de resultados: agrupar notas de prensa financieras por temática (recompras, guidance, contingencias) a partir de los embeddings generados, sin necesidad de etiquetas previas.
- Motor de recomendación de documentos similares: dado un informe, recuperar los informes históricos más parecidos de la base documental mediante búsqueda vectorial en FAISS o Qdrant.
- Clasificación de riesgos en informes: usar los embeddings como entrada a un clasificador ligero que distinga entre riesgo de crédito, riesgo operativo y litigios, a partir de los fragmentos codificados.
- Evaluación de similitud entre borradores: comparar versiones de un mismo documento financiero para medir cuánto ha cambiado el contenido semántico entre revisiones.
- Enriquecimiento de pipelines RAG: servir como codificador de recuperación en un sistema de preguntas y respuestas sobre documentación financiera, con el generador como segunda etapa.

## Benchmarks y rendimiento

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| mistral (finvector/mistral_raw_finmodern_tri_merged) | Triplet | triplet eval | Cosine Accuracy | 0,9952 |

El autor declara un único resultado: precisión de coseno de 0,9952 sobre una evaluación de tripletas propia. No se especifica el tamaño del conjunto de evaluación, el proceso de construcción de las tripletas ni el protocolo de medida, y el resultado figura como no verificado (`verified: false`) en el model-index. No se han publicado resultados en benchmarks estandarizados como MTEB, MMLU o HumanEval en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 14,2 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, entre 16 y 20 GB según la longitud de los textos codificados.
- VRAM estimada en cuantización de 8 bits: en torno a 7-8 GB; en 4 bits, alrededor de 4-5 GB, aunque la model card no documenta cuantizaciones oficiales.
- GPU recomendadas: A100 40 GB o H100 para servir en FP16 con batches grandes y contexto largo; L40S o A10G para despliegues de producción con batches moderados.
- GPU de consumo: cabe en una RTX 4090 (24 GB) en FP16 con batches pequeños, y en RTX 3090 o 4080 con cuantización a 8 bits.
- Opciones de despliegue: Text Embeddings Inference (TEI) es la vía recomendada por los tags del repositorio; también es compatible con sentence-transformers, vLLM en modo embedding y servidores compatibles con la API de Hugging Face Endpoints. llama.cpp y Ollama no están documentados para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finvector/mistral_raw_finmodern_tri_merged | 7,11 B | 32.768 | Embeddings de frases (financiero) | Apache 2.0 | Hugging Face, 79 descargas |
| intfloat/e5-mistral-7b-instruct | 7,11 B | 32.768 | Embeddings de frases (general) | MIT | Hugging Face, ampliamente usado |
| BAAI/bge-large-en-v1.5 | 0,335 B | 512 | Embeddings de frases (general) | MIT | Hugging Face, muy extendido |
| jinaai/jina-embeddings-v2-base-en | 0,137 B | 8.192 | Embeddings de frases (general) | Apache 2.0 | Hugging Face |

Frente a `e5-mistral-7b-instruct`, este modelo comparte arquitectura y contexto pero añade un ajuste específico de dominio financiero con tripletas; a cambio, pierde la validación en MTEB que sí tiene el modelo base. Frente a `bge-large-en-v1.5` y `jina-embeddings-v2-base-en`, ofrece un contexto mucho mayor y más parámetros, con el coste de inferencia asociado. No se dispone de comparaciones directas de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; su uso con textos en castellano no está validado y probablemente degrade la calidad de los embeddings.
- El único benchmark es una evaluación de tripletas propia del autor, sin protocolo documentado ni verificación independiente; no debe tomarse como evidencia de calidad en MTEB ni en dominios distintos del financiero.
- Riesgo de sesgo heredado del corpus de entrenamiento del modelo base y de las 11.687 tripletas, cuya composición y procedencia no se detallan.
- La fusión de tres variantes ("tri_merged") no está documentada: se desconoce el método de merge y su impacto en la estabilidad de los embeddings.
- El repositorio ocupa 71,1 GB, muy por encima de los ~14 GB de los pesos en FP16, lo que sugiere la presencia de múltiples checkpoints o artefactos adicionales; conviene revisar los archivos antes de descargar.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo con obligaciones de atribución conviene conservar los avisos de copyright del modelo base.
- No es un modelo generativo: no debe emplearse para responder preguntas ni redactar texto, solo para producir representaciones vectoriales.
- Para producción en dominios distintos del financiero se recomienda validar con un conjunto de evaluación propio antes de sustituir un codificador generalista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finvector/mistral_raw_finmodern_tri_merged
- Modelo base: https://huggingface.co/intfloat/e5-mistral-7b-instruct
- Paper de Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de Multiple Negatives Ranking (arXiv:2101.06983): https://arxiv.org/abs/2101.06983
- Librería sentence-transformers: https://www.sbert.net
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
