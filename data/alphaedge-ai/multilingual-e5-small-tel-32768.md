# alphaedge-ai/multilingual-e5-small-tel-32768

## Resumen

multilingual-e5-small-tel-32768 es un modelo de embeddings de frases (sentence-transformers) derivado de intfloat/multilingual-e5-small mediante la técnica de *trimming* de vocabulario, especializado en telugu. Lo publica el usuario alphaedge-ai y reduce el vocabulario original de 250.037 tokens a 32.768, lo que recorta el tamaño del modelo un 70,91 % (de 117.653.760 a 34.222.464 parámetros) y disminuye drásticamente su huella de memoria.

El modelo conserva la arquitectura BERT del original y la funcionalidad de generación de embeddings para similitud semántica y recuperación de información (pipeline sentence-similarity), pero pierde cobertura multilingüe: los tokens poco frecuentes en telugu se eliminan del vocabulario, por lo que su rendimiento en otros idiomas puede degradarse. Está pensado para escenarios donde solo se necesita búsqueda semántica o RAG en telugu y el ahorro de memoria y latencia es prioritario.

Es relevante ahora porque el trimming permite desplegar un modelo de embeddings de calidad en entornos con recursos limitados (CPU, GPUs de gama baja, edge) manteniendo el comportamiento del modelo original en el idioma objetivo. La licencia MIT facilita su uso comercial y su integración en pipelines de recuperación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, base de intfloat/multilingual-e5-small) |
| Parámetros totales | 34.222.464 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo original e5-small admite hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización estándar de sentence-transformers) |
| Idiomas soportados | telugu (te) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una versión recortada de intfloat/multilingual-e5-small, un encoder transformer tipo BERT entrenado originalmente con el objetivo de embeddings de frases multilingües (Multilingual E5, Wang et al., 2024). El proceso de trimming no reentrena el modelo desde cero: reduce el vocabulario del tokenizador a 32.768 tokens seleccionados a partir de 200.000 textos en telugu del dataset lbourdois/fineweb-2-trimming, y ajusta las matrices de embeddings de entrada y de salida en consecuencia. El resto de pesos se conserva del modelo base.

La reducción de vocabulario elimina el 86,89 % de los tokens y el 70,91 % de los parámetros totales. No se documentan en la model card detalles sobre datos de entrenamiento adicionales, RLHF/DPO ni innovaciones de atención; el modelo hereda las características del e5-small original. La técnica de trimming está descrita en el blog "Introduction to Trimming" de Hugging Face (Bourdois et al., 2026).

## Capacidades

- Generación de embeddings de frases para similitud semántica y ranking de documentos en telugu.
- Recuperación de información (retrieval) y búsqueda semántica sobre corpus en telugu.
- Soporte de los métodos `encode_query` y `encode_document` de sentence-transformers, con prefijos de consulta y documento propios de la familia E5.
- Compatible con Text Embeddings Inference (TEI) y con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- Capacidad multilingüe limitada: solo telugu de forma fiable; otros idiomas pueden degradarse por la reducción de vocabulario.
- Sin modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica en telugu: indexar un corpus de documentos en telugu y recuperar los fragmentos más relevantes para una consulta, usando `encode_document` para el índice y `encode_query` para la consulta.
- RAG (retrieval-augmented generation) en telugu: servir como retriever en un pipeline que alimente a un LLM generativo, con bajo consumo de memoria gracias a los 34 M de parámetros.
- Deduplicación y clustering de textos: calcular embeddings de grandes volúmenes de textos en telugu y agrupar por similitud para eliminar duplicados o clasificar contenido.
- Moderación y filtrado de contenido: comparar mensajes entrantes con una lista de referencia de textos problemáticos en telugu mediante similitud coseno.
- Búsqueda en atención al cliente: motor de búsqueda sobre base de conocimiento en telugu para sugerir respuestas a agentes o a un chatbot.
- Despliegue en edge o CPU: al ocupar aproximadamente 0,1 GB en safetensors, puede ejecutarse en servidores sin GPU o en dispositivos con memoria limitada para tareas de similitud en tiempo real.
- Sistemas de recomendación de contenido: generar embeddings de artículos o productos en telugu y recomendar por similitud semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de tamaño (vocabulario y parámetros) y afirma que el modelo recortado "debería rendir de forma similar al original" en telugu, sin cifras de MMLU, MTEB ni otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (34 M de parámetros, ~137 MB de pesos) y unos 0,1 GB en el repo; en fp16 aproximadamente 70 MB.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Funciona bien en RTX 4090, RTX 3060, T4 o incluso en CPU.
- Cabe en cualquier GPU consumer e integrada; también en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers (Python), Text Embeddings Inference (TEI), endpoints de Hugging Face; también es convertible a ONNX para inferencia en CPU.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño reducido se espera baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-small-tel-32768 | 34.222.464 | 32.768 | telugu | MIT | no disponible |
| intfloat/multilingual-e5-small (base) | 117.653.760 | 250.037 | multilingüe | MIT | no disponible |
| intfloat/multilingual-e5-base | no disponible | no disponible | multilingüe | MIT | no disponible |

El modelo recortado ofrece una reducción del 70,91 % en parámetros frente a su base a costa de perder cobertura multilingüe. Frente a alternativas multilingües como e5-base, es mucho más ligero pero no comparable en cobertura de idiomas. No se dispone de datos de rendimiento comparativo (MTEB u otros) en la información proporcionada.

## Limitaciones y advertencias

- Solo está optimizado para telugu; el rendimiento en otros idiomas puede degradarse notablemente porque se eliminaron tokens no frecuentes en telugu.
- Riesgo de alucinación no aplica directamente (no es generativo), pero los embeddings pueden producir similitudes engañosas en dominios muy especializados.
- Sesgos: al derivar del e5-small original y del corpus fineweb-2, puede heredar sesgos presentes en esos datos; no se documentan evaluaciones de sesgo.
- La model card no especifica la longitud máxima de contexto; conviene verificar la configuración del tokenizador antes de usarlo con textos largos.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de trimming.
- El proceso de trimming no reentrena el modelo; la calidad en telugu puede diferir del original y no hay benchmarks que lo cuantifiquen.
- El modelo tiene muy pocas descargas (31) y ningún like, por lo que su validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-small-tel-32768
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Multilingual E5: https://arxiv.org/abs/2402.05672
