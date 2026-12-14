# alphaedge-ai/multilingual-e5-small-sot-16384

## Resumen

multilingual-e5-small-sot-16384 es un modelo de embeddings de frases (sentence embeddings) derivado de intfloat/multilingual-e5-small mediante la técnica de *trimming* de vocabulario, especializado en el idioma sesoto meridional (Southern Sotho, código ISO `st`). Lo publica el usuario alphaedge-ai en Hugging Face y su propósito es producir representaciones vectoriales densas para tareas de similitud semántica, búsqueda y recuperación de información en ese idioma concreto.

La operación de trimming reduce el vocabulario original de 250.037 tokens a solo 16.384, lo que recorta el número de parámetros de 117.653.760 a 27.931.008 (una reducción del 76,26 %) y el tamaño del repositorio a unos 0,1 GB. El resultado es un modelo BERT mucho más ligero en memoria y más rápido de desplegar, a costa de perder cobertura sobre el resto de idiomas del modelo original.

Es relevante para desarrolladores que necesiten un encoder de frases de bajo coste en sesoto meridional, por ejemplo en sistemas de búsqueda semántica o RAG en ese idioma, donde un modelo multilingüe completo sería desproporcionado en recursos. El contexto de entrenamiento no es una ventana de generación, sino la dimensionalidad del embedding (768 en la familia e5-small); el modelo no genera texto, solo vectores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, familia e5-small) |
| Parametros totales | 27.931.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings; ventana típica de e5-small de 512 tokens, dato no confirmado en la información) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no especificada en la model card) |
| Idiomas soportados | sesoto meridional (st) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | no disponible en la información (heredada de e5-small, presumiblemente 384; no confirmado) |
| Tamano del repositorio | 0,1 GB |
| Vocabulario | 16.384 tokens (original: 250.037) |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de la familia multilingual-e5-small, reutilizado mediante trimming: se conserva la arquitectura y los pesos del modelo base, pero se recorta la matriz de embeddings y la cabeza de salida al subconjunto de 16.384 tokens más relevantes para el sesoto meridional. No se ha reentrenado desde cero; el proceso consiste en seleccionar el vocabulario a partir de un corpus de minería y ajustar las dimensiones de las capas afectadas.

El vocabulario se minó sobre 83.329 textos del dataset lbourdois/fineweb-2-trimming, según indica la model card. No se documentan en la información disponible detalles sobre volumen de tokens de entrenamiento, uso de RLHF/DPO ni innovaciones de decodificación (no aplicables, al ser un modelo de embeddings y no generativo). La reducción de vocabulario implica que los tokens poco frecuentes en sesoto se han eliminado, lo que degrada la cobertura de otros idiomas.

## Capacidades

- Generación de embeddings de frases para similitud semántica (pipeline `sentence-similarity`).
- Codificación separada de consultas y documentos (`encode_query` / `encode_document`), apta para recuperación asimétrica.
- Búsqueda semántica y ranking por similitud coseno.
- Soporte multilingüe limitado: entrenado y optimizado para sesoto meridional; el resto de idiomas del modelo base pierde cobertura.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, agentes, visión ni audio: es un encoder, no un modelo generativo.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Búsqueda semántica en sesoto meridional: indexar documentos en `st` y recuperar por similitud vectorial con `encode_query`/`encode_document`, aprovechando el bajo coste del modelo recortado.
- RAG ligero para asistentes en sesoto: usar el modelo como retriever en un pipeline de generación aumentada, reduciendo VRAM frente al e5-small completo.
- Deduplicación y clustering de textos: agrupar documentos o consultas por cercanía en el espacio de embeddings para limpiar corpus en `st`.
- Moderación y clasificación de contenido: entrenar un clasificador ligero sobre los embeddings para filtrar o etiquetar textos en sesoto.
- Sistemas de recomendación de contenido textual: calcular similitud entre artículos o preguntas frecuentes en `st` para sugerir resultados relacionados.
- Despliegue en entornos con recursos limitados: al ocupar ~0,1 GB y 27,9 M de parámetros, puede servirse en CPU o GPUs de gama baja para APIs de búsqueda de bajo tráfico.
- Evaluación de similitud de pares de frases: comparar consultas de usuario con respuestas candidatas en un chatbot en sesoto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 27,9 M de parámetros y pesos en safetensors (~0,1 GB), cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, y en GPU cualquier modelo desde una GTX 1650 en adelante es suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, endpoints de Hugging Face; integrable en pipelines de búsqueda vectorial (FAISS, Qdrant, etc.).
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo pequeño se espera baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-small-sot-16384 | 27,9 M | 16.384 | sesoto meridional | MIT | no disponible |
| intfloat/multilingual-e5-small (base) | 117,7 M | 250.037 | multilingüe | MIT | no disponible |
| Otros modelos recortados por idioma de la familia e5 | no disponible | no disponible | idioma específico | MIT | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en sesoto, por lo que el rendimiento en otros idiomas puede degradarse notablemente respecto al modelo base.
- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinación no aplicable directamente (no genera texto), pero los embeddings pueden producir similitudes engañosas en dominios muy alejados del corpus de minería.
- La model card no documenta sesgos específicos; al derivar de un modelo multilingüe entrenado con datos web, puede heredar sesgos de ese corpus.
- No se especifican la longitud de contexto ni la dimensionalidad del embedding en la información disponible; conviene verificar la configuración antes de integrarlo en producción.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de minería.
- El número de descargas (32) y likes (0) es muy bajo, lo que sugiere escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-small-sot-16384
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Multilingual E5: https://arxiv.org/abs/2402.05672
