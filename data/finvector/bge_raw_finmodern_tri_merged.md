# finvector/bge_raw_finmodern_tri_merged

## Resumen

`finvector/bge_raw_finmodern_tri_merged` es un modelo de embeddings de frases (sentence embeddings) desarrollado por finvector, obtenido mediante fine-tuning del conocido `BAAI/bge-m3`. Su propósito es transformar textos en vectores densos que permitan tareas de similitud semántica, recuperación de información y clustering. El modelo se ha entrenado sobre un conjunto de datos de 11.687 ejemplos con la función de pérdida `CachedMultipleNegativesRankingLoss`, una variante eficiente de contrastive learning para pares de frases.

Arquitectura basada en XLM-RoBERTa con 567.754.752 parámetros totales, heredada directamente del modelo base bge-m3, lo que le confiere una ventana de contexto de hasta 8.192 tokens y capacidad multilingüe (aunque la model card solo declara inglés). El modelo se distribuye en formato safetensors con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia radica en que ofrece un ajuste específico orientado a dominios financieros (el nombre "finmodern" sugiere entrenamiento sobre corpus financiero moderno), lo que puede mejorar la precisión en tareas de recuperación semántica dentro de ese vertical frente al modelo base genérico. Con 44 descargas y 0 likes en el momento de la consulta, es un modelo de nicho, reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) |
| Parametros totales | 567.754.752 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredada de bge-m3) |
| Tipos de cuantizacion | no disponible (safetensors en fp32/fp16; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | en (declarado); el modelo base bge-m3 soporta multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en XLM-RoBERTa, la misma arquitectura que `BAAI/bge-m3`, del que hereda todos los pesos como punto de partida. Se ha realizado un fine-tuning supervisado sobre 11.687 ejemplos utilizando `CachedMultipleNegativesRankingLoss`, una pérdida contrastiva que aprovecha negativos en batch y cachea embeddings para reducir el coste computacional. El entrenamiento se ha realizado con la librería `sentence-transformers` y el modelo se etiqueta como `generated_from_trainer`.

No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO (poco habituales en modelos de embeddings). El nombre del modelo y los ejemplos del widget (fragmentos de informes anuales, estados financieros, notas contables) sugieren un corpus de dominio financiero. El proceso de "merge" en el nombre podría indicar una fusión de checkpoints o de adaptadores, aunque no se detalla la técnica.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica.
- Recuperación de información densa (dense retrieval) en corpus textuales.
- Clustering y deduplicación semántica de documentos.
- Búsqueda semántica multi-idioma (heredada del modelo base, aunque solo se declara inglés).
- Extracción de features (`feature-extraction`) para pipelines de NLP downstream.
- Soporte de similitud asimétrica consulta-documento (query-passage).
- Compatible con `text-embeddings-inference` y endpoints de Hugging Face.
- No soporta tool calling, agentes ni generación de texto: es un modelo exclusivamente de representación.

## Casos de uso

- Búsqueda semántica en corpus financiero: indexar informes anuales, 10-K y notas contables para recuperar pasajes relevantes ante consultas en lenguaje natural, aprovechando el ajuste sobre dominio financiero.
- Deduplicación de documentos en repositorios legales o regulatorios: generar embeddings de cada documento y agrupar por similitud coseno para eliminar duplicados.
- Clasificación zero-shot de textos financieros: usar los embeddings como features para un clasificador ligero (SVM, regresión logística) en tareas de categorización de noticias o informes.
- Motor de recomendación de contenido: calcular similitud entre artículos, papers o informes para sugerir lecturas relacionadas.
- RAG (Retrieval-Augmented Generation): servir como retriever en pipelines que alimentan a un LLM generativo, aprovechando la ventana de 8.192 tokens para fragmentos largos.
- Análisis de similitud entre cláusulas contractuales: comparar fragmentos de contratos para detectar cláusulas equivalentes o contradictorias.
- Moderación y agrupación de feedback de usuarios: agrupar tickets o comentarios por temática usando clustering sobre embeddings.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Triplet | triplet eval | Cosine Accuracy | 0,9980 |

El valor declarado por el autor (0,998 de accuracy coseno sobre un conjunto de evaluación de tripletas) es muy alto y debe interpretarse con cautela: no se especifica el tamaño ni la composición del conjunto de evaluación, y el campo `verified` está a `false`. No se han publicado resultados en benchmarks estándar como MMLU, MTEB, BEIR o HumanEval en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~2,3 GB (567M parámetros × 4 bytes).
- VRAM estimada en fp16: ~1,1 GB; en int8: ~0,6 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060 (12 GB), RTX 4060, RTX 4090, e incluso en GPUs con 4 GB o menos.
- También ejecutable en CPU para cargas moderadas, con latencia mayor.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (TGI), `vLLM` (soporte de embeddings), `Ollama` (mediante conversión a GGUF), `FastEmbed`.
- Throughput estimado: no disponible en la información proporcionada; para un encoder de 567M parámetros se esperan varios cientos de frases por segundo en una A100 y decenas en una RTX 4090, pero no hay medición oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| finvector/bge_raw_finmodern_tri_merged | 567M | 8.192 | en (declarado) | Apache 2.0 | Fine-tuning financiero sobre bge-m3 |
| BAAI/bge-m3 | 567M | 8.192 | multilingue (100+) | MIT | Modelo base; multilingue y multi-funcional (dense, sparse, ColBERT) |
| intfloat/multilingual-e5-large | 560M | 512 | multilingue | MIT | Alternativa multilingue consolidada, contexto más corto |
| sentence-transformers/all-MiniLM-L6-v2 | 22M | 256 | en | Apache 2.0 | Mucho más pequeño y rápido, menor calidad en dominios especializados |

El modelo se posiciona como una especialización vertical de bge-m3; frente a este, pierde la declaración multilingüe explícita y las capacidades multi-funcionales (sparse y ColBERT), pero gana un ajuste específico sobre corpus financiero. No hay datos de benchmarks comparativos publicados que permitan cuantificar la mejora.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el uso en otros idiomas no está garantizado pese a heredar la arquitectura multilingüe de bge-m3.
- El benchmark declarado (0,998 de cosine accuracy) no está verificado y se desconoce el conjunto de evaluación; no debe tomarse como indicador de rendimiento general.
- Riesgo de sobreajuste al dominio financiero: el rendimiento en otros dominios puede degradarse respecto al modelo base.
- No es un modelo generativo: no produce texto, solo embeddings; no soporta tool calling ni razonamiento multi-paso.
- Con solo 44 descargas y 0 likes, la validación por parte de la comunidad es prácticamente nula; úsese con cautela en producción sin evaluación propia previa.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base bge-m3 (MIT) y de los datos de entrenamiento, no detallados.
- La información sobre el dataset de entrenamiento es mínima (solo tamaño: 11.687 ejemplos); se desconoce su procedencia, sesgos y cobertura.

## Enlaces

- Hugging Face: https://huggingface.co/finvector/bge_raw_finmodern_tri_merged
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Paper de Sentence-BERT (arxiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de bge-m3 (arxiv:2101.06983 referenciado en tags): https://arxiv.org/abs/2101.06983
- Librería sentence-transformers: https://www.sbert.net/
- Documentación de text-embeddings-inference: https://huggingface.co/docs/text-embeddings-inference
