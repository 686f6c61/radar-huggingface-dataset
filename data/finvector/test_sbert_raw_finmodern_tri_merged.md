# finvector/Test_sbert_raw_finmodern_tri_merged

## Resumen

Test_sbert_raw_finmodern_tri_merged es un modelo de embeddings de frases (sentence-transformers) desarrollado por finvector, construido a partir de sentence-transformers/bert-base-nli-mean-tokens mediante fine-tuning. Su propósito es generar representaciones vectoriales densas de oraciones y pasajes para tareas de similitud semántica y recuperación de información, con un enfoque aparente en texto financiero (documentos tipo 10-K, notas contables y extractos de informes anuales, a juzgar por los ejemplos de la model card).

Se trata de un BERT base con 109.482.240 parámetros totales (aproximadamente 110 millones), lo que lo sitúa en la categoría de modelos ligeros de embeddings, adecuados para despliegue en CPU y GPU de consumo. El repositorio ocupa 0,4 GB en formato safetensors y la librería de referencia es sentence-transformers.

El modelo se entrenó con un conjunto de datos muy reducido (dataset_size: 70) usando la pérdida CachedMultipleNegativesRankingLoss, lo que sugiere un ajuste fino específico sobre un dominio concreto más que un modelo de propósito general. Su relevancia práctica está en la búsqueda semántica y el reranking sobre corpus financieros, aunque el tamaño del dataset de entrenamiento limita la generalización esperada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), sentence-transformers con pooling mean |
| Parametros totales | 109.482.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (arquitectura BERT base, típicamente 512 tokens; no confirmado en la información) |
| Tipos de cuantizacion | no disponible (compatible con cuantización estándar de sentence-transformers, no especificado por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder tipo BERT base, adaptado como modelo de embeddings de frases mediante sentence-transformers. El pooling es de tipo mean (heredado del modelo base bert-base-nli-mean-tokens), de modo que el vector de embedding se obtiene promediando las representaciones de los tokens de la secuencia. El modelo base ya había sido entrenado para inferencia de similitud textual (NLI), y este ajuste fino lo especializa adicionalmente.

El entrenamiento se realizó con la pérdida CachedMultipleNegativesRankingLoss, una variante de contrastive learning que usa negativos en batch y cachea los embeddings para reducir el coste de memoria. El dataset de entrenamiento consta de solo 70 ejemplos (dataset_size: 70), lo que indica un ajuste fino muy ligero, probablemente orientado a un dominio financiero concreto. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de embeddings). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de embeddings de frases y pasajes para similitud semántica y búsqueda densa.
- Extracción de features (feature-extraction) a partir de texto en inglés.
- Recuperación de información (retrieval) mediante comparación de vectores por similitud coseno.
- Reranking de candidatos en pipelines de búsqueda.
- Clustering y deduplicación semántica de documentos.
- Clasificación de textos por similitud a prototipos.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: orientación aparente a dominio financiero; no dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica sobre informes financieros: indexar fragmentos de 10-K y consultar por lenguaje natural, usando los embeddings para recuperar los pasajes más próximos por similitud coseno; el modelo está ajustado sobre ejemplos de este dominio.
- Reranking en pipelines RAG: emplear el modelo como reordenador de candidatos recuperados por un retriever de primera etapa, comparando la similitud entre la consulta y cada pasaje.
- Deduplicación de cláusulas y notas contables: agrupar fragmentos casi idénticos en grandes corpus regulatorios mediante clustering sobre los embeddings.
- Clasificación de disclosures por similitud: asignar etiquetas comparando cada pasaje con embeddings prototipo de cada categoría (por ejemplo, riesgos, goodwill, deterioro de activos).
- Motor de preguntas frecuentes sobre documentación corporativa: emparejar preguntas de usuarios con respuestas preexistentes en inglés mediante similitud semántica.
- Detección de pasajes relevantes en due diligence: localizar secciones de contratos o informes que traten un tema concreto comparando contra una consulta de referencia.
- Filtrado previo en pipelines de anotación: reducir el volumen de texto a revisar manualmente seleccionando los fragmentos más similares a un conjunto semilla.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Triplet | triplet eval | Cosine Accuracy | 0,9333 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar de LLM, dado que se trata de un modelo de embeddings y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,4-0,5 GB en fp32 para los pesos (110 M de parámetros); aproximadamente 0,25 GB en fp16 y menos de 0,15 GB en int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; modelos como T4, RTX 3060, RTX 4090, A100 o H100 son sobradamente suficientes.
- Cabe en cualquier GPU de consumo actual e incluso en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers (Python), Hugging Face Text Embeddings Inference (el tag text-embeddings-inference está presente), endpoints compatibles de Hugging Face, y exportación a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| finvector/Test_sbert_raw_finmodern_tri_merged | 109,5 M | no disponible | apache-2.0 | Fine-tuning sobre 70 ejemplos, dominio financiero |
| sentence-transformers/bert-base-nli-mean-tokens (modelo base) | ~110 M | 512 tokens (BERT base) | apache-2.0 | Entrenado en NLI, propósito general en inglés |
| sentence-transformers/all-MiniLM-L6-v2 | ~22 M | 256-512 tokens | apache-2.0 | Más ligero y rápido, menor calidad en dominios específicos |
| BAAI/bge-base-en-v1.5 | ~109 M | 512 tokens | MIT | Referencia habitual en retrieval en inglés, con instrucciones de consulta |

La comparación de rendimiento entre estos modelos no está disponible en la información proporcionada; el único dato numérico es la Cosine Accuracy de 0,9333 sobre el conjunto de evaluación triplet del propio autor, que no es directamente comparable con benchmarks públicos de terceros.

## Limitaciones y advertencias

- El dataset de entrenamiento es extremadamente pequeño (70 ejemplos), por lo que el ajuste fino puede no generalizar fuera del dominio financiero representado.
- El modelo solo declara soporte de inglés; su uso con otros idiomas no está garantizado.
- La métrica de 0,9333 procede de una evaluación propia del autor marcada como no verificada y sobre un conjunto no descrito; no debe interpretarse como rendimiento en benchmarks públicos.
- Al ser un modelo de embeddings, no genera texto ni razona; no es adecuado para tareas generativas, tool calling ni agentes.
- Riesgo de sesgos heredados del modelo base y del corpus de entrenamiento (textos corporativos estadounidenses), con posible infrarrepresentación de otros registros.
- La longitud de contexto efectiva no está documentada; conviene truncar las entradas según la configuración del tokenizador BERT base.
- Licencia apache-2.0, que permite uso comercial con atribución; aun así, conviene revisar las condiciones del modelo base y de los datos de entrenamiento.
- Para producción se recomienda validar el modelo sobre un conjunto propio antes de sustituir un embedding de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finvector/Test_sbert_raw_finmodern_tri_merged
- Modelo base: https://huggingface.co/sentence-transformers/bert-base-nli-mean-tokens
- Paper de Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de Multiple Negatives Ranking (arXiv:2101.06983): https://arxiv.org/abs/2101.06983
- Librería sentence-transformers: https://www.sbert.net/
- Documentación de Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
