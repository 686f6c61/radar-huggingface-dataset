# 16th-research-lab-ai/actum-embedding

## Resumen

Actum-embedding es un modelo de embeddings de texto desarrollado por 16th-research-lab-ai, publicado en Hugging Face bajo acceso restringido (gated). Se distribuye como modelo de similitud de frases (sentence-similarity) dentro del ecosistema sentence-transformers y está construido sobre la arquitectura de texto de Gemma 3, según indica la etiqueta `gemma3_text` del repositorio. Con 302.863.104 parámetros totales, se sitúa en la franja de embeddings de tamaño medio-grande, comparable a otros encoders derivados de modelos de lenguaje de gran escala adaptados a tareas de recuperación y representación vectorial.

El modelo está pensado para generar representaciones densas de texto utilizables en búsqueda semántica, clustering, clasificación y sistemas de recuperación aumentada (RAG). Su publicación bajo el identificador `actum` y la compatibilidad declarada con `text-embeddings-inference` y `endpoints_compatible` sugieren que está orientado a despliegue en infraestructura de inferencia de embeddings de Hugging Face y a integración en pipelines de producción.

La relevancia actual del modelo es limitada por su escasa tracción pública (0 descargas, 0 likes en el momento de la consulta) y por la ausencia de documentación técnica publicada en la información disponible. No se dispone de datos sobre el dataset de entrenamiento, la longitud de contexto soportada, los idiomas cubiertos ni los resultados de benchmarks. La ficha se completa con los datos verificables del repositorio y se marcan explícitamente como "no disponible" los parámetros que no han podido contrastarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 3 (texto), adaptado a embeddings de frases (sentence-transformers) |
| Parametros totales | 302.863.104 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente FP16/BF16) |
| Idiomas soportados | no disponible |
| Licencia | model-terms (licencia personalizada, acceso gated con aceptación de condiciones) |
| Formato de pesos | safetensors |
| Dimension de embedding | no disponible |
| Libreria | sentence-transformers |
| Tamano del repositorio | 1.3 GB |
| Acceso | Restringido (gated) en Hugging Face |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de texto de Gemma 3, según la etiqueta `gemma3_text`, y se empaqueta como modelo de sentence-transformers para producir embeddings de frases. Con 302,8 millones de parámetros, el backbone corresponde a una variante de texto de Gemma 3 de tamaño reducido, adaptada mediante técnicas de entrenamiento de embeddings (probablemente fine-tuning contrastivo sobre pares de frases, aunque este extremo no se documenta en la información disponible).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas (pooling, normalización, decodificación especulativa, atención lineal, etc.). Tampoco se detalla si el entrenamiento siguió un esquema de similitud coseno con pérdida contrastiva, ni si se aplicaron técnicas de matryoshka o cuantización durante el ajuste. Todos estos datos figuran como no disponibles.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación densa.
- Extracción de características (`feature-extraction`) para representaciones vectoriales de frases y documentos.
- Búsqueda semántica y recuperación de información en pipelines de RAG.
- Clustering y deduplicación de textos por similitud vectorial.
- Clasificación de texto y análisis de similitud entre pares de frases.
- Compatibilidad declarada con `text-embeddings-inference` y endpoints de Hugging Face.
- Soporte de tool calling: no disponible (no es un modelo generativo).
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Búsqueda semántica en bases de conocimiento: el modelo genera embeddings densos que permiten indexar documentos y recuperar los más relevantes para una consulta mediante similitud coseno, integrándose en motores vectoriales como FAISS, Qdrant o pgvector.
- Recuperación aumentada (RAG): como encoder de consultas y de fragmentos de documentos, alimenta la fase de retrieval de un pipeline RAG, aprovechando su compatibilidad con `text-embeddings-inference` para despliegue en endpoints gestionados.
- Deduplicación y clustering de corpus: agrupando textos por similitud vectorial para eliminar duplicados o descubrir temas recurrentes en grandes volúmenes de documentos.
- Clasificación de tickets y soporte: usando los embeddings como entrada a un clasificador ligero (regresión logística o MLP) para enrutar consultas de usuarios por categoría o urgencia.
- Búsqueda en documentación interna: indexación de manuales, wikis y políticas de empresa para ofrecer búsqueda semántica a empleados, con despliegue en infraestructura propia mediante sentence-transformers.
- Filtrado de contenido y moderación asistida: comparación de mensajes entrantes contra un conjunto de referencia de textos problemáticos mediante similitud de embeddings, como señal auxiliar en un sistema de moderación.
- Sistemas de recomendación basados en texto: representación de descripciones de productos o artículos para calcular similitud entre ítems y sugerir alternativas relacionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 302,8 M de parámetros, en FP16 los pesos ocupan aproximadamente 0,6 GB; en FP32, unos 1,2 GB. Sumando activaciones y overhead del runtime, se estima un consumo de VRAM de 1-2 GB en FP16 y de 2-3 GB en FP32, aunque estas cifras son estimaciones y no datos publicados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en FP16; se recomiendan NVIDIA T4, L4, A10G, RTX 3060/4060 o superiores para producción. Para alto throughput, A100 o H100 con batching.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer recientes (RTX 3060 en adelante, e incluso GPUs integradas con suficiente memoria compartida).
- Opciones de despliegue: sentence-transformers (Python), Text Embeddings Inference (TEI) de Hugging Face, endpoints de Hugging Face, y potencialmente ONNX Runtime u otras librerías compatibles con safetensors.
- Latencia y throughput estimados: no disponibles. Al tratarse de un encoder de ~300 M de parámetros, se espera un throughput alto con batching en GPU moderna, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| actum-embedding (16th-research-lab-ai) | 302,8 M | no disponible | model-terms (gated) | Restringido | Basado en Gemma 3 texto |
| EmbeddingGemma (Google) | ~308 M | no disponible en esta ficha | Gemma terms | Abierto con condiciones | Encoder de embeddings basado en Gemma 3 |
| multilingual-e5-large (Microsoft) | ~560 M | 512 tokens | MIT | Abierto | Multilingüe, ampliamente adoptado |
| bge-large-en-v1.5 (BAAI) | ~335 M | 512 tokens | MIT | Abierto | Referencia en inglés para retrieval |

La comparativa se ofrece a título orientativo: no se dispone de benchmarks del modelo actum-embedding que permitan una comparación cuantitativa con estas alternativas. Los datos de los modelos competidores corresponden a sus fichas públicas y pueden variar.

## Limitaciones y advertencias

- Acceso restringido: el modelo requiere aceptar condiciones en Hugging Face (gated), lo que puede limitar su uso automatizado o en entornos corporativos con políticas de aprovisionamiento estrictas.
- Licencia personalizada (`model-terms`): es imprescindible revisar los términos antes de un uso comercial, ya que no se trata de una licencia permisiva estándar (MIT, Apache 2.0) y puede imponer restricciones adicionales derivadas de la licencia de Gemma 3.
- Sin documentación técnica publicada: no se dispone de información sobre dataset de entrenamiento, idiomas, contexto máximo ni metodología de evaluación, lo que dificulta validar su idoneidad para producción.
- Riesgo de alucinación: al ser un modelo de embeddings y no generativo, no produce texto, pero puede generar representaciones poco fiables en dominios alejados de su distribución de entrenamiento.
- Sesgos: no documentados; al derivar de un modelo de lenguaje de gran escala, es probable que herede sesgos presentes en los datos de preentrenamiento de Gemma 3, aunque no se han publicado análisis al respecto.
- Limitaciones de contexto e idioma: desconocidas; no se declaran idiomas soportados ni longitud máxima de secuencia, por lo que conviene validar empíricamente antes de usarlo con textos largos o en idiomas distintos del inglés.
- Tracción mínima: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción ni validación independiente por parte de la comunidad.
- Sin benchmarks: la ausencia de resultados publicados impide comparar su calidad con alternativas consolidadas; se recomienda evaluar en el corpus objetivo antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/16th-research-lab-ai/actum-embedding
- Documentación de Gemma 3 (arquitectura base): https://ai.google.dev/gemma/docs
- Librería sentence-transformers: https://www.sbert.net/
- Text Embeddings Inference (TEI): https://github.com/huggingface/text-embeddings-inference
- Página de condiciones de acceso: disponible en la ficha de Hugging Face del modelo (requiere iniciar sesión)
