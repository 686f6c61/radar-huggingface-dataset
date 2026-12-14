# EroEroz/zalo-legal-e5small-distill

## Resumen

zalo-legal-e5small-distill es un modelo de embeddings para recuperación de información (retrieval) especializado en texto legal vietnamita. Lo desarrolla el usuario EroEroz como parte de un proyecto capstone (FA26AI48), tomando como base el modelo multilingüe `intfloat/multilingual-e5-small` de 118 millones de parámetros y 384 dimensiones, y afinándolo sobre el conjunto de datos del Zalo AI 2021 Legal Text Retrieval. El resultado es un codificador bi-encoder que transforma preguntas y artículos legales en vectores densos comparables mediante similitud coseno.

El modelo resuelve un problema concreto: la búsqueda semántica de artículos legales vietnamitas en un corpus de 61.425 documentos. Para ello combina dos estrategias de entrenamiento: fine-tuning supervisado con negativos duros (hard negatives) y destilación de conocimiento desde un modelo profesor de mayor tamaño, `AITeamVN/Vietnamese_Embedding`. La destilación aporta entre 0,05 y 0,06 puntos de nDCG@10 sobre el fine-tuning simple, lo que justifica su inclusión en el pipeline.

Su relevancia práctica reside en el equilibrio entre calidad y coste: con 118 millones de parámetros y vectores de 384 dimensiones, ofrece latencias de 12,6 ms en GPU y 21-29 ms en CPU, con un índice de solo 64 MB en FP16, frente a los 120 MB del profesor. La licencia MIT y el formato compatible con sentence-transformers facilitan su integración en sistemas de recuperación en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bi-encoder (sentence-transformers) |
| Parametros totales | 118 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | FP32, FP16, int8 (evaluados en la model card) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con sentence-transformers) |
| Dimension del embedding | 384 |
| Prefijos requeridos | `query: ` para preguntas, `passage: ` para articulos |
| Estrategia de lectura de articulos | MaxP 512 (ventanas de 512 tokens con solapamiento del 50 %) |
| Modelo base | intfloat/multilingual-e5-small (revision 614241f622f53c4eeff9890bdc4f31cfecc418b3) |
| Modelo profesor | AITeamVN/Vietnamese_Embedding |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en la arquitectura Transformer del `multilingual-e5-small`, con 118 millones de parámetros y una dimensión de salida de 384. Cada carpeta de semilla (`s42/`, `s43/`, `s44/`) contiene un checkpoint independiente entrenado con idéntica receta pero distinta semilla de inicialización. Los artículos se procesan con la estrategia MaxP 512: se divide cada artículo en ventanas de 512 tokens con solapamiento del 50 %, se codifica cada ventana y se puntúa el artículo por su mejor ventana.

El entrenamiento combina dos funciones de pérdida. Por un lado, `CachedMultipleNegativesRankingLoss` sobre tuplas de (pregunta, ventana dorada, 4 negativos duros), donde los negativos duros se obtienen del top-30 del profesor excluyendo el artículo dorado y copias de texto idénticas, con skip-top 2. Por otro, `DistillKLDivLoss` con peso 2 sobre (dorado, 7 negativos ordenados por el profesor), usando logits calculados como 20 × coseno. Los hiperparámetros son: learning rate 5e-5, batch global 64, warmup del 10 %, max_len 512, precisión fp16 y early stopping sobre nDCG@10 de validación (paciencia 1, máximo 5 épocas). La época elegida fue la 3 en las tres semillas. El conjunto de datos es la copia GreenNode del Zalo Legal (revisión 12d76d4d), con 61.425 artículos de corpus y particiones de 2.153 preguntas de entrenamiento, 240 de validación y 788 de test, con separación por artículo (article-disjoint split) y test abierto una sola vez.

## Capacidades

- Generación de embeddings densos de 384 dimensiones para similitud semántica entre preguntas y pasajes legales en vietnamita.
- Recuperación de información (retrieval) sobre corpus legales: dado un query, devuelve los artículos más relevantes por similitud coseno.
- Procesamiento de pasajes largos mediante MaxP 512, que permite manejar artículos que exceden la ventana de 512 tokens.
- Soporte de búsqueda asimétrica pregunta-artículo mediante prefijos obligatorios (`query: ` y `passage: `).
- Cuantización a int8 con pérdida mínima de latencia (21 ms en CPU frente a 29 ms en FP32).
- No soporta tool calling, function calling, agentes, razonamiento multi-step, visión ni audio: es exclusivamente un modelo de embeddings.
- Capacidad monolingüe: únicamente vietnamita, pese a partir de un modelo multilingüe.

## Casos de uso

- Búsqueda semántica en bases de conocimiento legales: el modelo indexa los 61.425 artículos del corpus Zalo Legal y recupera los más relevantes para una consulta en vietnamita, con nDCG@10 de 0,786 en test. Adecuado por su especialización en vocabulario jurídico vietnamita y su bajo coste de indexación (64 MB en FP16).
- Asistente de consultas legales para ciudadanos: dado un pregunta como "Không đội mũ bảo hiểm bị phạt bao nhiêu?", el sistema recupera el artículo sancionador correspondiente y lo pasa a un LLM generativo para redactar la respuesta. El modelo actúa como etapa de retrieval de un pipeline RAG.
- Deduplicación y clustering de documentos legales: al codificar cada artículo en un vector de 384 dimensiones, permite agrupar documentos por similitud semántica para detectar duplicados o normativa relacionada en corpus de gran tamaño.
- Enrutamiento de consultas a departamentos jurídicos: clasificar consultas entrantes por área temática (tráfico, laboral, fiscal) comparando el embedding de la consulta con centroides de cada área, usando la misma representación vectorial.
- Sistemas de recomendación de normativa: sugerir artículos relacionados a partir de un artículo de referencia, calculando vecinos más cercanos en el espacio de embeddings.
- Despliegue en entornos con recursos limitados: al caber en CPU con latencias de 21-29 ms por consulta y un índice de 64 MB, es viable en servidores sin GPU o en dispositivos edge para aplicaciones de consulta legal offline.
- Evaluación de calidad de recuperación en pipelines RAG: sirve como retriever ligero y reproducible (tres semillas con resultados estables) para experimentar con estrategias de chunking y negativos antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados de nDCG@10 publicados en la model card:

| Modelo | dev (240) | test (788) |
|---|---|---|
| zalo-legal-e5small-distill s42 | 0,802 | 0,786 |
| zalo-legal-e5small-distill s43 | 0,802 | 0,792 |
| zalo-legal-e5small-distill s44 | 0,805 | 0,785 |
| Mismo estudiante, solo fine-tuning (sin destilación) | 0,772 / 0,776 / 0,774 | 0,735 / 0,731 / 0,733 |
| AITeamVN/Vietnamese_Embedding, 512 tokens | 0,784 | 0,832 |
| Profesor (AITeamVN, MaxP 512) | 0,834 | 0,854 |

En test, el estudiante queda 0,040-0,046 por debajo de AITeamVN a 512 tokens (diferencia significativa en las tres semillas), mientras que la destilación aporta +0,05-0,06 sobre el fine-tuning simple.

Métricas de velocidad (codificación de pregunta + búsqueda, una pregunta a la vez):

| Entorno | zalo-legal-e5small-distill | AITeamVN/Vietnamese_Embedding |
|---|---|---|
| CPU FP32 | 29 ms | 226 ms |
| CPU int8 | 21 ms | 60 ms |
| GPU (Colab L4) | 12,6 ms | 22,9 ms |
| Tamano del indice FP16 | 64 MB | 120 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 para los 118 millones de parámetros; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (RTX 3060, RTX 4090, A100, H100). La model card reporta 12,6 ms por consulta en una Colab L4.
- Cabe en GPU consumer: sí, en todas las GPU modernas, e incluso en CPU con latencias de 21-29 ms por consulta.
- Opciones de despliegue: sentence-transformers (librería nativa), Hugging Face Inference Endpoints (tag `endpoints_compatible`), y cualquier framework que cargue safetensors. No se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput: 29 ms en CPU FP32, 21 ms en CPU int8 y 12,6 ms en GPU L4 por pregunta (codificación + búsqueda). El índice FP16 ocupa 64 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zalo-legal-e5small-distill | 118 M | 512 | 0,786-0,792 | MIT | Hugging Face |
| AITeamVN/Vietnamese_Embedding | no disponible | 512 | 0,832 | no disponible | Hugging Face |
| intfloat/multilingual-e5-small (base) | 118 M | 512 | no disponible en esta tarea | MIT | Hugging Face |

El modelo se posiciona como una alternativa ligera y de licencia permisiva frente al profesor AITeamVN, que obtiene mejor nDCG@10 en test (0,832 frente a 0,786-0,792) a costa de mayor latencia (226 ms en CPU frente a 29 ms) y un índice casi el doble de grande. No se dispone de datos de benchmarks de `multilingual-e5-small` sin fine-tuning sobre este corpus en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta vietnamita; el prefijo y el vocabulario legal están ajustados a ese idioma, y no se garantiza un rendimiento aceptable en otras lenguas pese a partir de un modelo multilingüe.
- Los prefijos `query: ` y `passage: ` son obligatorios; omitirlos degrada la calidad de la recuperación.
- Los artículos deben procesarse con la estrategia MaxP 512 (ventanas de 512 tokens con solapamiento del 50 %) para reproducir los resultados publicados; un truncado simple a 512 tokens no equivale al protocolo evaluado.
- En test queda por debajo del profesor AITeamVN (0,786-0,792 frente a 0,832), por lo que si la prioridad es la máxima calidad de recuperación y no la latencia, el profesor es preferible.
- Riesgo de alucinación no aplicable directamente (no genera texto), pero la recuperación puede devolver artículos semánticamente próximos pero jurídicamente no pertinentes; conviene validar con un re-ranking o con umbrales de similitud.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni validación externa.
- La licencia MIT permite uso comercial, pero el corpus de entrenamiento (Zalo AI 2021 Legal Text Retrieval) puede tener condiciones propias que conviene revisar antes de un despliegue comercial.
- El repositorio contiene tres checkpoints (s42, s43, s44); hay que seleccionar explícitamente una carpeta al cargar el modelo, y los resultados varían ligeramente entre semillas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EroEroz/zalo-legal-e5small-distill
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo profesor: https://huggingface.co/AITeamVN/Vietnamese_Embedding
- Dataset Zalo AI 2021 Legal Text Retrieval (copia GreenNode, revisión 12d76d4d): no disponible como enlace directo en la información proporcionada
- Repositorio de código y protocolo completo (rama `huy/zalo-rq2-embedding`, ruta `artifacts/zalo-legal/rq2/`): no disponible como enlace directo en la información proporcionada
