# adambuttrick/funder-set-point-retriever-e5-base

## Resumen

funder-set-point-retriever-e5-base es un modelo de recuperación densa (dense retriever) especializado en enlazar entidades financiadoras de investigación con registros del Research Organization Registry (ROR). Lo desarrolla adambuttrick y se construye mediante fine-tuning de intfloat/multilingual-e5-base, un transformer encoder de arquitectura XLM-RoBERTa con 277 millones de parámetros. Su función es la primera etapa de un pipeline de dos fases: dado un identificador de financiador (nombre, número de proyecto, país), el modelo genera un vector de 768 dimensiones que se compara por producto escalar contra los vectores precalculados de las 150.849 organizaciones de ROR v2.16.

El modelo resuelve un problema concreto de desambiguación de entidades en metadatos científicos: los identificadores FundRef y los nombres de financiadores aparecen en formas muy heterogéneas (traducciones, abreviaturas, transliteraciones) y deben mapearse a una organización canónica. Al separar la recuperación (esta etapa) de la resolución final (un modelo de conjuntos de segunda etapa), el sistema puede reducir el espacio de búsqueda a 32-48 candidatos antes de aplicar un modelo más costoso.

Es relevante para equipos que construyen pipelines de enriquecimiento de metadatos de publicaciones, agregadores de financiación o sistemas de deduplicación de registros institucionales. Su licencia MIT y la inclusión de vectores precalculados facilitan el despliegue sin necesidad de reindexar todo el corpus ROR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa) con mean pooling y normalización L2 |
| Parametros totales | 277.453.056 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 384 tokens para consultas, 128 tokens para tarjetas ROR |
| Tipos de cuantizacion | No disponible (el repo publica pesos safetensors en fp32; los vectores ROR se distribuyen en fp16) |
| Idiomas soportados | Multilingüe (heredado de multilingual-e5-base); incluye evaluación específica en escrituras no latinas |
| Licencia | MIT |
| Formato de pesos | safetensors (modelo), PyTorch .pt (vectores ROR precalculados), JSONL gzip (tarjetas ROR) |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-base, un encoder XLM-RoBERTa de 12 capas y 768 dimensiones ocultas. Sobre esa base se aplica mean pooling y normalización L2 para producir embeddings comparables por similitud coseno. El entrenamiento emplea la pérdida Multi-positive InfoNCE con temperatura 0,02, batch de 128 consultas, 3 épocas de 1.800 pasos (5.400 pasos totales) y semilla 1363. Las longitudes máximas son 384 tokens para la consulta y 128 para la tarjeta de organización.

El conjunto de entrenamiento combina 325.625 filas con un peso del 55 % sobre aserciones de financiadores alineadas y limpiadas (Layer-3) y un 45 % sobre juicios calibrados del modelo profesor StartLux-Decision-v1.1-27B-Instant, más 113.246 cadenas de financiadores en escrituras no latinas. Un pool adicional suma 117.490 filas minadas en escrituras no latinas y 24.945 filas calibradas del profesor. Las organizaciones de validación, test y 2.886 organizaciones ROR selladas como no vistas se excluyen de los positivos de entrenamiento. La innovación principal es el uso de prefijos asimétricos (`query:` y `passage:`) con longitudes distintas, más la generación de un índice vectorial precalculado que evita reindexar ROR en tiempo de inferencia.

## Capacidades

- Generación de embeddings de similitud semántica para emparejamiento consulta-documento.
- Recuperación densa de organizaciones ROR a partir de consultas de financiadores serializadas.
- Manejo de consultas en escrituras no latinas (chino, árabe, cirílico, etc.) con rendimiento evaluado.
- Búsqueda por producto escalar sobre 150.849 vectores precalculados en fp16.
- Integración con SentenceTransformers y con Text Embeddings Inference (endpoints compatibles).
- Fusión con generador léxico de candidatos aislado por modo (hasta 48 candidatos por consulta).
- No soporta tool calling, agentes, visión ni audio: es un encoder de recuperación, no un modelo generativo.

## Casos de uso

- Enriquecimiento de metadatos de publicaciones: dado el campo de financiación de un artículo (nombre del financiador, número de proyecto, país), el modelo recupera los 32 candidatos ROR más probables para que una segunda etapa resuelva el identificador canónico.
- Deduplicación de registros de financiadores: al comparar entradas heterogéneas de bases de datos de financiación, los embeddings permiten agrupar variantes del mismo financiador antes de la consolidación.
- Normalización de FundRef IDs: el pipeline puede mapear identificadores FundRef a organizaciones ROR, útil para agregadores que necesitan un identificador unificado.
- Construcción de índices de financiación institucional: con los vectores precalculados en `ror_vectors.pt` solo se codifican las consultas en tiempo de ejecución, lo que abarata el despliegue en producción.
- Procesamiento de corpus multilingües: las evaluaciones en escrituras no latinas permiten usar el modelo en conjuntos de datos con financiadores chinos, árabes o cirílicos.
- Pre-filtrado para pipelines de entity linking: al reducir de 150.849 organizaciones a 48 candidatos, se abarata el coste computacional del modelo de segunda etapa (funder-set-point-set-model-mmbert-base).

## Benchmarks y rendimiento

Resultados de recall de enlace (micro, en porcentaje) del fichero `evaluation/stage1_retrieval_eval.json`. Dense@32 usa solo el retriever; Merged@48 fusiona Dense@32 con candidatos léxicos hasta 48 por consulta.

| Split | Consultas | Dense@32 | Merged@48 |
|---|---:|---:|---:|
| val | 15.798 | 99,59 | 99,83 |
| val escritura no latina | 294 | 99,63 | 99,63 |
| test | 15.853 | 99,79 | 99,91 |
| test escritura no latina | 332 | 98,99 | 99,66 |
| unseen_organizations global | 30.180 | 99,53 | 99,82 |
| unseen_organizations 2.886 ROR selladas | 25.528 | 99,59 | 99,85 |
| unseen_organizations escritura no latina | 491 | 97,13 | 97,70 |
| benchmark_v2_16_aligned sin ponderar | 3.505 | 99,80 | 100,00 |
| benchmark_v2_16_aligned ponderado por ocurrencia | 3.505 | 99,99 | 100,00 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 para los pesos del modelo (277 M de parámetros); en fp16, unos 0,6 GB.
- Índice ROR: los 150.849 vectores fp16 de 768 dimensiones ocupan aproximadamente 232 MB en memoria; el fichero `ror_vectors.pt` completo pesa menos de 0,8 GB (tamaño total del repo).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 y H100 funcionan sin problema.
- Cabe holgadamente en GPUs de consumo (GTX 1650, RTX 2060 en adelante) e incluso puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: SentenceTransformers, Text Embeddings Inference (endpoints compatibles), integración con FAISS o búsqueda por producto escalar directo en PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada. El coste dominante en producción es la codificación de la consulta (384 tokens), no la búsqueda sobre los vectores precalculados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| funder-set-point-retriever-e5-base | 277 M | 384/128 tokens | Recuperación de financiadores a ROR | MIT | Hugging Face |
| intfloat/multilingual-e5-base (base) | 278 M | 512 tokens | Embeddings multilingües generales | MIT | Hugging Face |
| BAAI/bge-m3 | 568 M | 8.192 tokens | Embeddings multilingües generales | MIT | Hugging Face |

La comparación directa con alternativas especializadas en enlace de financiadores no está disponible: no se han identificado modelos públicos equivalentes en la información proporcionada. Frente a multilingual-e5-base, este modelo está fine-tuneado para el dominio y publica índice y evaluación específicos; frente a bge-m3, ofrece menor tamaño y contexto más corto, pero un rendimiento medido sobre la tarea concreta.

## Limitaciones y advertencias

- Modelo de recuperación, no generativo: no produce texto, no razona y no responde preguntas; solo genera embeddings.
- Sesgo de dominio: entrenado específicamente para financiadores y ROR v2.16; su rendimiento fuera de ese ámbito no está evaluado.
- Dependencia de la versión ROR: los vectores precalculados corresponden a ROR v2.16; una actualización del registro requiere reindexar.
- El rendimiento en escrituras no latinas es inferior (97,13 % en Dense@32 sobre organizaciones no vistas) frente al global (99,53 %).
- Riesgo de falsos positivos en nombres de financiadores muy genéricos o ambiguos; el modelo de segunda etapa debe desambiguar.
- Licencia MIT para los pesos, pero los metadatos ROR son CC0 y los juicios del profesor provienen de StartLux-Decision-v1.1-27B-Instant, cuyas condiciones deben verificarse por separado.
- El repositorio no declara idiomas soportados explícitamente; el multilingüismo se hereda del modelo base y de los datos de entrenamiento.
- Sin descargas ni likes en el momento de la consulta: ecosistema de validación externa limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adambuttrick/funder-set-point-retriever-e5-base
- Modelo de segunda etapa: https://huggingface.co/adambuttrick/funder-set-point-set-model-mmbert-base
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Modelo profesor: https://huggingface.co/startlux-models/StartLux-Decision-v1.1-27B-Instant
- Research Organization Registry: https://ror.org
