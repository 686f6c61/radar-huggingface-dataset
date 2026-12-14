# alphaedge-ai/granite-embedding-107m-kor-16384

## Resumen

`granite-embedding-107m-kor-16384` es un modelo de embeddings de frases (sentence embedding) derivado de `ibm-granite/granite-embedding-107m-multilingual` mediante la técnica de *trimming* de vocabulario, especializado en coreano. Lo publica el usuario `alphaedge-ai` sobre la base desarrollada por IBM Research. Resuelve el problema del coste de almacenamiento y memoria de los modelos de embeddings multilingües cuando solo se necesita un idioma: reduce el vocabulario de 250.002 a 16.384 tokens y el número de parámetros de 106.994.304 a 17.284.992, es decir, un 83,84% menos de parámetros.

La arquitectura subyacente es XLM-RoBERTa (encoder transformer de tipo BERT), adaptada por IBM para tareas de similitud semántica con pooling y entrenamiento contrastivo. El resultado es un modelo mucho más ligero que mantiene el comportamiento esperado del original en coreano, pero que degrada su rendimiento en otros idiomas porque se han eliminado los tokens de vocabulario poco frecuentes en coreano.

Es relevante para equipos que despliegan búsqueda semántica o RAG en coreano y necesitan reducir el consumo de VRAM, el tamaño del índice vectorial y la latencia de inferencia sin renunciar a la calidad del modelo original. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer tipo BERT) |
| Parametros totales | 17.284.992 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-embedding-107m-multilingual`, un encoder XLM-RoBERTa entrenado por IBM con objetivos contrastivos para generar embeddings de frases (con métodos `encode_query` y `encode_document` en sentence-transformers). Sobre esa base, `alphaedge-ai` aplica la técnica de *trimming* descrita en el blog de Hugging Face: se seleccionan los tokens del vocabulario más relevantes para el coreano y se recorta la matriz de embeddings y la capa de salida en consecuencia.

El proceso de selección de tokens se realizó *minando* 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se ha realizado un reentrenamiento completo del modelo según la información disponible; el trimming conserva los pesos de las capas internas y solo recorta el vocabulario, por lo que el comportamiento en coreano debería aproximarse al del original. No se documentan detalles sobre RLHF, DPO ni número de tokens de entrenamiento adicionales.

## Capacidades

- Generación de embeddings de frases para similitud semántica y búsqueda.
- Codificación separada de consultas (`encode_query`) y documentos (`encode_document`), útil en pipelines de recuperación.
- Búsqueda semántica y recuperación de información (IR) en coreano.
- Clustering y deduplicación de textos en coreano.
- Detección de paráfrasis y similitud entre pares de frases.
- Integración con `sentence-transformers` y con Text Embeddings Inference (TEI) para despliegue en servidor.
- No soporta tool calling, agentes, visión ni audio: es un modelo puramente de embeddings.

## Casos de uso

- Búsqueda semántica en coreano: indexar documentos coreanos y recuperar los más relevantes para una consulta mediante similitud coseno, con un índice vectorial mucho más pequeño que el del modelo multilingüe original.
- RAG sobre documentación en coreano: usar el modelo como retriever en un pipeline de generación aumentada, aprovechando su bajo consumo de memoria para convivir con el LLM generador en la misma GPU.
- Deduplicación de corpus coreanos: calcular embeddings de grandes colecciones de textos y agrupar duplicados o casi duplicados por similitud.
- Clasificación de tickets de soporte en coreano: agrupar consultas de clientes por temática mediante clustering de embeddings antes de enrutarlas.
- Moderación y filtrado de contenido: comparar mensajes entrantes con una lista de referencia de textos problemáticos en coreano.
- Búsqueda en bases de conocimiento internas: desplegar el modelo con TEI para servir embeddings a baja latencia en una aplicación de búsqueda corporativa en coreano.
- Sistemas de recomendación de contenido: representar artículos o productos coreanos como vectores y recomendar por similitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (17,3 M de parámetros, unos 70 MB de pesos) más el overhead del runtime; en fp16 o int8 el peso es aún menor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para cargas moderadas.
- Cabe holgadamente en GPU consumer y en entornos con poca VRAM.
- Opciones de despliegue: `sentence-transformers` (Python), Text Embeddings Inference (TEI) para servidor HTTP, y cualquier runtime compatible con safetensors.
- Latencia y throughput estimados: no disponibles; el tamaño reducido sugiere latencias muy bajas y alto throughput por lote, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| granite-embedding-107m-kor-16384 (este) | 17,3 M | 16.384 | coreano | Apache 2.0 | no disponible |
| ibm-granite/granite-embedding-107m-multilingual | 107 M | 250.002 | multilingüe | Apache 2.0 | no disponible |
| Modelos de embeddings coreanos especializados (p. ej. variantes de KoBERT/KoSimCSE) | variable | variable | coreano | variable | no disponible |

El modelo original multilingüe es la referencia directa: este recorta un 83,84% de parámetros y un 93,45% de vocabulario a cambio de perder cobertura en otros idiomas. Frente a modelos coreanos nativos, no hay datos de benchmarks que permitan comparar calidad.

## Limitaciones y advertencias

- Solo está optimizado para coreano; el rendimiento en otros idiomas puede degradarse notablemente porque se han eliminado tokens de vocabulario.
- Al ser un derivado por trimming, puede perder matices frente al modelo original en dominios con vocabulario poco frecuente (jerga, nombres propios, código).
- No se han publicado benchmarks que verifiquen la calidad en tareas downstream; conviene evaluarlo en el dominio concreto antes de producción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de recuperaciones irrelevantes si el corpus no está bien representado.
- La longitud máxima de contexto no está documentada en la información disponible; verificar la configuración del tokenizer antes de indexar documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base de IBM por si hubiera condiciones adicionales.
- Autoría de terceros (`alphaedge-ai`) sobre un modelo de IBM: no hay garantía de mantenimiento ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-kor-16384
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
