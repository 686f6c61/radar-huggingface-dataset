# alphaedge-ai/multilingual-e5-small-yor-32768

## Resumen

multilingual-e5-small-yor-32768 es un modelo de embeddings de frases (sentence-similarity) derivado de intfloat/multilingual-e5-small mediante la técnica de *trimming* de vocabulario, especializado en yoruba. Lo publica el usuario alphaedge-ai y reduce el vocabulario original de 250.037 a 32.768 tokens, lo que recorta el tamaño del modelo un 70,91 % (de 117.653.760 a 34.222.464 parámetros) y deja un repositorio de aproximadamente 0,1 GB. El objetivo es ofrecer un encoder de similitud semántica con una huella de memoria mucho menor, apto para despliegues con recursos limitados en un único idioma.

La arquitectura subyacente es BERT (la misma de la familia E5), con 12 capas y dimensión oculta de 384 en el caso de la variante small, y se distribuye en formato safetensors compatible con sentence-transformers y text-embeddings-inference. Al eliminar los tokens poco frecuentes en yoruba, el modelo pierde cobertura multilingüe: la model card advierte explícitamente de que puede rendir mal en otros idiomas.

Es relevante ahora porque el *trimming* permite reutilizar checkpoints multilingües consolidados y adaptarlos a mercados o idiomas concretos con una fracción del coste de almacenamiento y de cómputo, algo útil para sistemas de búsqueda semántica y RAG en lenguas de bajos recursos como el yoruba.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), familia E5 |
| Parámetros totales | 34.222.464 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | yoruba (yo) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-small, un encoder BERT de la familia E5 entrenado para generar embeddings de frases comparables mediante similitud coseno. Sobre ese checkpoint se aplica *trimming*: se reduce el vocabulario de 250.037 a 32.768 tokens seleccionando los más relevantes para yoruba, y se recorta en consecuencia la matriz de embeddings, que es la que concentra la mayor parte de los parámetros en modelos small. El resultado conserva la estructura del transformer y las capas entrenadas, pero con una capa de entrada mucho más pequeña.

La selección de tokens se hizo minando 67.447 textos del dataset lbourdois/fineweb-2-trimming. No se ha publicado información sobre un reentrenamiento posterior, sobre el número de tokens de entrenamiento adicionales ni sobre el uso de RLHF o DPO; la model card indica que el modelo recortado debería comportarse de forma similar al original en el idioma objetivo. La innovación técnica es, por tanto, el propio procedimiento de *trimming* documentado en el blog de Hugging Face, más que cambios en la arquitectura.

## Capacidades

- Generación de embeddings de frases para búsqueda semántica y similitud entre consultas y documentos en yoruba.
- Codificación separada de consultas y documentos mediante `encode_query` y `encode_document`, tal como muestra la model card.
- Ranking de documentos por similitud coseno a partir de los embeddings.
- Integración con sentence-transformers y con text-embeddings-inference (tag `text-embeddings-inference` y `endpoints_compatible`).
- Uso como retriever en pipelines de RAG o motores de búsqueda vectorial.
- Capacidad multilingüe: no disponible; el vocabulario recortado está orientado a yoruba y la model card advierte de un rendimiento deficiente en otros idiomas.
- Tool calling, agentes, visión, audio o modo de razonamiento: no disponible; es un modelo de embeddings, no generativo.

## Casos de uso

- Búsqueda semántica en yoruba: indexar un corpus de documentos y recuperar los fragmentos más similares a una consulta mediante `encode_document` y `encode_query`, aprovechando el reducido tamaño del modelo para mantener el índice y el encoder en memoria.
- RAG sobre documentación en yoruba: usar los embeddings como retriever en un pipeline de generación aumentada, donde el bajo coste de inferencia permite desplegar el encoder junto a un LLM sin competir por VRAM.
- Deduplicación y agrupación de textos: calcular similitudes entre pares de documentos para detectar duplicados o agrupar noticias y artículos en yoruba.
- Clasificación por similitud zero-shot: comparar embeddings de textos con embeddings de etiquetas o prototipos para clasificar contenido sin entrenar un clasificador específico.
- Moderación y filtrado de contenido: comparar mensajes entrantes con embeddings de referencia de contenido no deseado para priorizar revisiones.
- Sistemas de recomendación de contenido: generar embeddings de artículos y del historial del usuario para recomendar piezas relacionadas en yoruba.
- Despliegue en entornos con recursos limitados: al ocupar aproximadamente 0,1 GB, puede servirse en contenedores pequeños o en CPU con text-embeddings-inference para APIs de búsqueda de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de compresión (reducción del 86,89 % del vocabulario y del 70,91 % de los parámetros) y afirma que el modelo recortado debería rendir de forma similar al original en yoruba, sin cifras de MMLU, MTEB ni de recuperación.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (34,2 M de parámetros); en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU con al menos 1-2 GB libres (GTX 1050, RTX 3060, T4, A10, A100, H100) es suficiente.
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en entornos integrados.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (tag `endpoints_compatible`), y cualquier servidor compatible con modelos de embeddings de Hugging Face.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Contexto | Licencia |
|---|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-small-yor-32768 | 34,2 M | 32.768 | yoruba | no disponible | MIT |
| intfloat/multilingual-e5-small | 117,7 M | 250.037 | multilingüe | no disponible | MIT |
| intfloat/multilingual-e5-base | no disponible en la información | no disponible | multilingüe | no disponible | MIT |

Frente al modelo base, la variante recortada reduce parámetros un 70,91 % a costa de perder cobertura multilingüe; no hay datos públicos que permitan comparar la calidad de recuperación en yoruba entre ambas versiones.

## Limitaciones y advertencias

- Pérdida de multilingüismo: los tokens no frecuentes en yoruba se han eliminado, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Sesgos: no se documentan análisis de sesgo; al derivar de un corpus web (fineweb-2), puede heredar sesgos presentes en esos datos.
- Alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas en textos cortos o ambiguos.
- Longitud de contexto: no especificada; conviene validar el truncado por defecto de sentence-transformers antes de usarlo con documentos largos.
- Licencia MIT: permite uso comercial, pero no se ofrece garantía ni soporte por parte del autor.
- Madurez: modelo con muy pocas descargas y sin benchmarks publicados; no se recomienda para producción crítica sin una evaluación propia en el dominio objetivo.
- Compatibilidad: el vocabulario reducido implica que no puede intercambiarse sin más con el tokenizer del modelo base; hay que usar el tokenizer incluido en este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-small-yor-32768
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Multilingual E5: https://arxiv.org/abs/2402.05672
