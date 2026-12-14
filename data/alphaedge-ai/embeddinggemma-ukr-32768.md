# alphaedge-ai/embeddinggemma-ukr-32768

## Resumen

embeddinggemma-ukr-32768 es un modelo de embeddings de texto derivado de google/embeddinggemma-300m, publicado por alphaedge-ai y optimizado específicamente para ucraniano mediante reducción de vocabulario (trimming). El vocabulario se recorta de 262.144 a 32.768 tokens, lo que reduce el número de parámetros de 307.581.696 a 131.420.928 (un 57,27 % menos) y el tamaño del repositorio a 0,5 GB.

El modelo conserva la arquitectura gemma3_text del original y se distribuye en formato safetensors bajo la librería sentence-transformers, con pipeline sentence-similarity. Su propósito es generar representaciones vectoriales de consultas y documentos en ucraniano para tareas de búsqueda semántica y recuperación de información, con un coste de almacenamiento e inferencia sensiblemente menor que el modelo base.

Es relevante porque demuestra una técnica práctica de compresión de embeddings multilingües: recortar el vocabulario a los tokens realmente usados en un idioma concreto mantiene la funcionalidad de similitud semántica mientras reduce el tamaño del modelo a la mitad, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer encoder para embeddings de texto) |
| Parámetros totales | 131.420.928 (metadatos del Hub: 126.702.336) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un modelo de embeddings basado en la arquitectura gemma3_text. La modificación principal es el trimming del vocabulario: se reduce de 262.144 a 32.768 tokens, lo que elimina el 87,50 % de las entradas del vocabulario y reduce el total de parámetros en un 57,27 %. El vocabulario recortado se seleccionó mediante minería sobre 200.000 textos del conjunto de datos lbourdois/fineweb-2-trimming, orientado al idioma ucraniano.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento original ni si hubo etapas de ajuste con RLHF o DPO. La model card no detalla innovaciones técnicas adicionales más allá del procedimiento de trimming descrito en el blog de Hugging Face sobre trimming.

## Capacidades

- Generación de embeddings de texto para similitud semántica y búsqueda.
- Codificación separada de consultas y documentos mediante encode_query y encode_document.
- Cálculo de similitudes entre embeddings para ranking de resultados.
- Soporte de pipeline sentence-similarity en sentence-transformers.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Especialización en ucraniano (uk) como único idioma declarado.
- No se declaran capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.

## Casos de uso

- Búsqueda semántica en ucraniano: el modelo genera embeddings de consultas y documentos para recuperar los fragmentos más relevantes de una base documental, con un tamaño de modelo reducido que abarata el almacenamiento de vectores.
- Sistemas de recuperación aumentada (RAG) para aplicaciones en ucraniano: se usa como codificador de consultas y chunks para alimentar un pipeline RAG, aprovechando la reducción de parámetros para desplegar en infraestructura modesta.
- Clasificación y agrupamiento de documentos: los embeddings permiten agrupar noticias, informes o tickets en ucraniano por similitud semántica sin necesidad de etiquetas.
- Deduplicación de contenido: comparar embeddings de documentos para detectar duplicados o near-duplicates en corpus ucranianos, con menor coste de memoria que el modelo base.
- Recomendación de contenido: calcular similitud entre el perfil o historial de un usuario y artículos en ucraniano para sugerir lecturas relacionadas.
- Moderación y filtrado semántico: comparar mensajes entrantes con embeddings de referencia para detectar contenido similar a patrones conocidos, usando el modelo como componente de un clasificador ligero.
- Indexación de bajo coste: al ocupar 0,5 GB el repositorio, es viable indexar grandes volúmenes de documentos ucranianos en entornos con GPU de gama media o incluso CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 131,4 M de parámetros en fp32 serían aproximadamente 0,5 GB de pesos, y en fp16 alrededor de 0,26 GB, más el overhead de activaciones y del tokenizador.
- GPU recomendadas: no se especifican; por tamaño, el modelo cabe en GPUs consumer (RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problemas.
- Cabe en GPU consumer: sí, con amplio margen dado el tamaño reducido.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference y endpoints compatibles con la API de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-ukr-32768 | 131.420.928 | 32.768 | no disponible | gemma | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | no disponible | gemma | Hugging Face |
| Otros modelos de embeddings en ucraniano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa es con el modelo base google/embeddinggemma-300m: el modelo recortado reduce parámetros en un 57,27 % y vocabulario en un 87,50 %, a costa de perder cobertura léxica fuera del ucraniano. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- El vocabulario recortado a 32.768 tokens está optimizado para ucraniano; el rendimiento en otros idiomas puede degradarse respecto al modelo base.
- No se han publicado benchmarks que verifiquen la calidad de los embeddings tras el trimming.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la calidad de la recuperación depende de la representación semántica y puede fallar en dominios especializados.
- La licencia gemma (Gemma Terms of Use) impone restricciones de uso; es necesario revisar los términos antes de un despliegue comercial.
- El modelo no está afiliado ni respaldado por Google, según indica la model card.
- No se especifica la longitud de contexto soportada, lo que limita la planificación de chunking en producción.
- El número de descargas (32) y likes (0) es bajo, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-ukr-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
