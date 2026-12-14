# alphaedge-ai/embeddinggemma-nno-16384

## Resumen

embeddinggemma-nno-16384 es un modelo de embeddings de frases derivado de google/embeddinggemma-300m, publicado por alphaedge-ai y especializado en noruego nynorsk (código de idioma `nn`). Se ha obtenido mediante la técnica de trimming, que reduce el vocabulario original de 262.144 tokens a 16.384 tokens (un 93,75% menos) y recorta el modelo de 307.581.696 a 118.838.016 parámetros (un 61,36% menos), manteniendo la arquitectura gemma3_text del modelo base.

El modelo resuelve la tarea de similitud semántica y recuperación de información (pipeline sentence-similarity) en un idioma de recursos limitados como el nynorsk, con una huella mucho menor que el original. Es relevante para despliegues en producción con restricciones de memoria o latencia, ya que el repositorio ocupa 0,5 GB y el modelo puede ejecutarse con sentence-transformers en infraestructura modesta. Al estar derivado de EmbeddingGemma, hereda su diseño de representaciones de texto ligeras y su soporte para text-embeddings-inference y endpoints compatibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer de codificador de texto, base google/embeddinggemma-300m) |
| Parámetros totales | 118.838.016 (según model card); 114.119.424 según metadatos del Hub |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el modelo base se distribuye en safetensors; relación `quantized` respecto al base) |
| Idiomas soportados | noruego nynorsk (`nn`) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un modelo de embeddings de texto de la familia Gemma 3 (gemma3_text) orientado a representaciones de frases. Sobre esa base se aplica trimming: se reduce el vocabulario de 262.144 a 16.384 tokens y se recortan las filas correspondientes de la matriz de embeddings, lo que elimina el 93,75% de los tokens y reduce el total de parámetros en un 61,36%. El vocabulario resultante se selecciona mediante minería sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming, adaptado al nynorsk.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento original ni si hubo etapas de ajuste con RLHF o DPO. La innovación técnica destacable es precisamente el procedimiento de trimming, documentado en el blog de Hugging Face "Introduction to Trimming", que permite especializar un modelo multilingüe grande a un idioma concreto con una fracción del coste computacional y de almacenamiento.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación de información (pipeline sentence-similarity).
- Codificación separada de consultas y documentos mediante `encode_query` y `encode_document` de sentence-transformers.
- Cálculo de similitudes y ranking entre consultas y fragmentos de texto.
- Especialización en noruego nynorsk (`nn`).
- Compatible con text-embeddings-inference y endpoints compatibles del Hub.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo thinking; el modelo está orientado exclusivamente a embeddings.

## Casos de uso

- Búsqueda semántica en corpus en nynorsk: indexar documentos con `encode_document` y consultar con `encode_query` para recuperar los fragmentos más relevantes mediante similitud coseno, aprovechando el modelo reducido para servir búsquedas con baja latencia.
- Motor de recuperación aumentada (RAG) para asistentes en nynorsk: generar embeddings de chunks y consultas para alimentar un pipeline RAG con un modelo de generación independiente, con un coste de almacenamiento de vectores reducido al usar un modelo de 0,5 GB.
- Deduplicación y agrupamiento de textos: calcular embeddings de un conjunto de documentos en nynorsk y agrupar por similitud para detectar duplicados o temas recurrentes en datasets y archivos.
- Clasificación y enrutamiento de consultas: comparar la consulta del usuario contra descripciones de categorías o intenciones precalculadas para dirigirla al servicio adecuado.
- Sistemas de recomendación de contenido: representar artículos o entradas en nynorsk y recomendar elementos similares según la similitud de sus embeddings.
- Moderación y detección de contenido similar: comparar mensajes entrantes contra una base de ejemplos conocidos (spam, abuso) para priorizar revisiones.
- Despliegue en entornos con recursos limitados: al ocupar 0,5 GB y contar con 118,8 M de parámetros, puede servirse en CPU o GPU de gama baja para tareas de similitud en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 118,8 M de parámetros en safetensors (aproximadamente 0,5 GB en fp32/bf16 según el repo), la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente, incluidas RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, por el tamaño reducido del modelo (0,5 GB de repositorio).
- Opciones de despliegue: sentence-transformers (librería declarada), text-embeddings-inference y endpoints compatibles del Hub. No se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-nno-16384 | 118.838.016 | 16.384 | nn | gemma | no disponible |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | multilingüe (no detallado) | gemma | no disponible |
| Otros modelos de embeddings para nynorsk | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con el modelo base google/embeddinggemma-300m: el modelo recortado reduce parámetros un 61,36% y vocabulario un 93,75%, a cambio de perder cobertura multilingüe y quedarse en nynorsk. No se dispone de información sobre otros modelos comparables en la misma categoría.

## Limitaciones y advertencias

- El modelo está especializado únicamente en noruego nynorsk (`nn`); su rendimiento en otros idiomas no está documentado y previsiblemente será deficiente tras el recorte de vocabulario.
- Al reducir el vocabulario a 16.384 tokens, los textos con caracteres, términos o dominios fuera de la distribución minada pueden tokenizarse de forma subóptima.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa del impacto del trimming en la calidad de los embeddings.
- Riesgo de sesgos heredados del modelo base y del dataset de minería (fineweb-2-trimming); no se documentan análisis de sesgo.
- La licencia es Gemma Terms of Use, con restricciones de uso comercial y obligaciones de cumplimiento; el modelo no está afiliado ni respaldado por Google.
- El número de parámetros difiere entre la model card (118.838.016) y los metadatos del Hub (114.119.424); conviene verificar los pesos reales antes de planificar recursos.
- No se documenta la longitud de contexto máxima soportada, dato relevante para el troceado de documentos en RAG.
- El modelo tiene pocas descargas (24) y ningún like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-nno-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv:2509.20354): https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
