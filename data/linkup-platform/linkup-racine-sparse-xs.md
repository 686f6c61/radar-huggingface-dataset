# Linkup-Platform/linkup-racine-sparse-xs

## Resumen

Linkup-racine-sparse-xs es un modelo de recuperación léxica dispersa (sparse retrieval) en inglés desarrollado por Linkup Research, la división de investigación de Linkup, empresa especializada en APIs de búsqueda web para IA. Se trata de un encoder de 17 millones de parámetros (4,0 millones sin contar los embeddings) entrenado desde cero sobre la arquitectura ModernBERT y afinado para producir representaciones dispersas tipo SPLADE, es decir, vectores de términos ponderados que funcionan como una extensión aprendida de BM25.

El modelo resuelve el problema de la recuperación de documentos por coincidencia léxica: a diferencia de los retrievers densos, que dependen de embeddings semánticos y de un índice vectorial, Racine-sparse-xs genera representaciones que se pueden indexar en un motor de búsqueda invertido clásico (Lucene, Elasticsearch, OpenSearch) manteniendo la interpretabilidad de los términos. Su relevancia actual radica en que demuestra que un encoder muy pequeño, con normalización de texto BM25 integrada en el entrenamiento, puede superar a modelos de 23 millones de parámetros en el benchmark BEIR-15 (53,1 frente a un baseline de opensearch-sparse-v2-mini), con 2,7 veces menos parámetros de transformer y el doble de velocidad de codificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), salida dispersa tipo SPLADE |
| Parametros totales | 16.964.484 (17M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Parametros no-embedding | 4,0M |
| Libreria | sentence-transformers (custom_code) |
| Pipeline | feature-extraction |
| Modelo base | Linkup-Platform/linkup-racine-sparse-pretrain-xs |
| Dataset de ajuste | Linkup-Platform/racine-fine-tuning-filtered |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura ModernBERT, un encoder transformer moderno con atención optimizada, y pertenece a la familia Racine de Linkup, entrenada desde cero con normalización de texto BM25 como parte del proceso. El checkpoint publicado es un ajuste fino (finetune) del modelo base Linkup-Platform/linkup-racine-sparse-pretrain-xs sobre el dataset Linkup-Platform/racine-fine-tuning-filtered.

La innovación técnica principal es la combinación de un backbone muy reducido (4,0M de parámetros no-embedding) con una cabeza de expansión dispersa tipo SPLADE, que proyecta las representaciones del encoder sobre el vocabulario para producir pesos por término. El entrenamiento incorpora normalización BM25, lo que permite que las representaciones generadas se comporten de forma compatible con los esquemas clásicos de puntuación léxica. Según la model card, el resultado es una codificación 2 veces más rápida que los baselines de 23M de parámetros. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de representaciones dispersas (sparse embeddings) para recuperación léxica de documentos en inglés.
- Expansión de términos aprendida: el modelo pondera términos del vocabulario más allá de la coincidencia exacta, al estilo SPLADE.
- Compatibilidad con motores de búsqueda invertidos (BM25, Lucene, OpenSearch) gracias a la normalización BM25 integrada.
- Extracción de características (feature-extraction) mediante sentence-transformers con código personalizado.
- Codificación rápida y de bajo coste computacional, adecuada para indexación a gran escala.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni tool calling: es un modelo exclusivamente de recuperación.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Búsqueda léxica en producción sobre motores invertidos: el modelo genera pesos por término que se pueden indexar directamente en Lucene u OpenSearch, sustituyendo o complementando BM25 con expansión semántica aprendida sin necesidad de un índice vectorial adicional.
- Recuperación en pipelines RAG: al ser un retriever disperso, se puede usar como primera etapa de recuperación en sistemas de generación aumentada por recuperación, con la ventaja de que los índices son interpretables y fáciles de mantener.
- Indexación a gran escala con presupuesto de cómputo limitado: con 4,0M de parámetros no-embedding y el doble de velocidad de codificación que baselines de 23M, es adecuado para corpus masivos donde el coste de encoding es crítico.
- Búsqueda en catálogos y documentación técnica en inglés: la combinación de coincidencia exacta de términos y expansión aprendida funciona bien en dominios con vocabulario específico (documentación de software, fichas de producto, papers).
- Sistemas de búsqueda híbrida: puede combinarse con un retriever denso para cubrir tanto consultas por palabras clave como consultas semánticas, aprovechando su naturaleza léxica como complemento.
- Evaluación e investigación en recuperación: al ser un modelo pequeño, entrenado desde cero y con licencia Apache 2.0, sirve como baseline reproducible para experimentos sobre retrievers dispersos y normalización BM25.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparativa |
|---|---|---|
| BEIR-15 | 53,1 | +5,0 frente a opensearch-sparse-v2-mini (23M) |

Según la model card, el modelo alcanza 53,1 en BEIR-15 y codifica 2 veces más rápido que los baselines de 23M de parámetros, con 2,7 veces menos parámetros de transformer. No se han publicado en la información disponible resultados desglosados por dataset ni otros benchmarks adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa aproximadamente 0,1 GB en el repositorio; con 17M de parámetros en fp32 son unos 68 MB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100 ni H100. Funciona en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en cualquier RTX o incluso en iGPU con memoria suficiente.
- Opciones de despliegue: sentence-transformers (librería principal), text-embeddings-inference (el tag endpoints_compatible indica compatibilidad con TEI), y despliegue en Hugging Face Endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card solo indica que la codificación es 2 veces más rápida que baselines de 23M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BEIR-15 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Linkup-racine-sparse-xs | 17M (4,0M no-emb) | no disponible | 53,1 | Apache 2.0 | Hugging Face |
| opensearch-sparse-v2-mini | 23M | no disponible | 48,1 (inferido del +5,0) | no disponible | Hugging Face |
| SPLADE (variantes clásicas) | 110M+ (BERT-base) | 512 tokens | no disponible | no disponible | Hugging Face |

La comparativa directa disponible en la model card es con opensearch-sparse-v2-mini (23M), sobre el que Racine-sparse-xs obtiene +5,0 puntos en BEIR-15 con menos parámetros. No se dispone de datos comparativos con otras familias de retrievers dispersos en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado exclusivamente en inglés; su uso en otros idiomas no está soportado.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la expansión de términos puede introducir términos no presentes en la consulta que degraden la precisión en dominios muy específicos.
- Sesgos: no se documentan sesgos conocidos en la información disponible; al entrenarse sobre datos filtrados de Linkup, puede heredar sesgos de ese corpus.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones relevantes, pero conviene revisar el código personalizado (custom_code) incluido en el repositorio.
- Longitud de contexto no documentada: no se especifica la ventana máxima de tokens, lo que dificulta planificar el truncado de documentos largos.
- Modelo de nicho: no es un modelo generativo ni un LLM; no debe usarse para tareas fuera de la recuperación léxica dispersa.
- Requiere código personalizado: la carga con sentence-transformers depende de custom_code, por lo que hay que confiar en el código del repositorio o auditar su implementación.

## Enlaces

- Hugging Face: https://huggingface.co/Linkup-Platform/linkup-racine-sparse-xs
- Modelo base: https://huggingface.co/Linkup-Platform/linkup-racine-sparse-pretrain-xs
- Dataset de ajuste: https://huggingface.co/datasets/Linkup-Platform/racine-fine-tuning-filtered
- Web de Linkup: https://www.linkup.so/
- LinkedIn de Linkup: https://www.linkedin.com/company/linkup-platform/
- X de Linkup: https://x.com/Linkup_platform
- arXiv referenciado en los tags (2612.31336): no disponible como enlace verificado en la información proporcionada
