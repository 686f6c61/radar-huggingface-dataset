# alphaedge-ai/embeddinggemma-asm-32768

## Resumen

`embeddinggemma-asm-32768` es un modelo de embeddings de frases derivado de `google/embeddinggemma-300m`, especializado en el idioma asamés (código ISO `as`). Lo publica el usuario `alphaedge-ai` y se obtiene aplicando la técnica de *trimming* de vocabulario: se reduce el vocabulario original de 262.144 tokens a 32.768 tokens, lo que disminuye el número de parámetros de 307.581.696 a 131.420.928 (una reducción del 57,27 %) y el tamaño del vocabulario en un 87,50 %.

El modelo conserva la arquitectura `gemma3_text` del modelo base y se distribuye en formato `safetensors` bajo la librería `sentence-transformers`, con pipeline `sentence-similarity`. Está pensado para tareas de búsqueda semántica, recuperación de información y clustering de texto en asamés, donde un vocabulario reducido y adaptado al idioma permite obtener representaciones más eficientes en memoria y almacenamiento sin necesidad de mantener los 262.144 tokens del vocabulario multilingüe original.

Su relevancia radica en que demuestra un patrón práctico de adaptación de modelos de embeddings multilingües a idiomas de bajos recursos: en lugar de reentrenar desde cero, se recorta el vocabulario a los tokens relevantes para el idioma objetivo, reduciendo el coste de despliegue. El modelo cuenta con 19 descargas y 0 likes en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer, derivado de google/embeddinggemma-300m) |
| Parametros totales | 131.420.928 (metadatos del Hub: 126.702.336) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base es cuantizado según `base_model_relation: quantized`) |
| Idiomas soportados | asamés (`as`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un modelo de embeddings de texto de la familia Gemma 3 con arquitectura `gemma3_text`. La modificación aplicada es el *trimming* de vocabulario: se seleccionan los 32.768 tokens más relevantes para el asamés a partir de un corpus de minería de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Con ello, la matriz de embeddings de entrada se reduce drásticamente y el total de parámetros pasa de 307.581.696 a 131.420.928.

No se detalla en la información disponible si hubo un reentrenamiento posterior al recorte, cuántos tokens de entrenamiento se usaron, ni si se aplicaron técnicas de ajuste como contrastive learning o destilación. Tampoco se especifica la longitud de contexto máxima del modelo ni la dimensión de los embeddings generados. La model card únicamente documenta las estadísticas de vocabulario y parámetros, el dataset de minería y el método de trimming, remitiendo al blog de Hugging Face sobre trimming y al paper de EmbeddingGemma para los detalles técnicos.

## Capacidades

- Generación de embeddings de frases y documentos en asamés para tareas de similitud semántica.
- Codificación separada de consultas (`encode_query`) y documentos (`encode_document`), lo que permite construir índices de recuperación.
- Cálculo de similitudes entre embeddings (`model.similarity`) para ranking de documentos.
- Integración con la librería `sentence-transformers`.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles según los tags del Hub.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en asamés: indexar un corpus de documentos en asamés con `encode_document` y recuperar los más relevantes ante una consulta con `encode_query`, usando la similitud coseno para el ranking. El vocabulario reducido a 32.768 tokens reduce el coste de almacenamiento del índice.
- Motor de recuperación para RAG en asamés: servir como componente de retrieval en un pipeline de generación aumentada por recuperación para un LLM, aprovechando que el modelo está optimizado para el idioma y es ligero (131 millones de parámetros).
- Clustering y deduplicación de textos en asamés: agrupar noticias, reseñas o documentos similares calculando embeddings y aplicando clustering sobre las representaciones.
- Sistemas de recomendación de contenido en asamés: representar ítems y perfiles de usuario como vectores y calcular similitudes para sugerir contenido.
- Moderación y clasificación semántica: comparar textos entrantes con embeddings de referencia de categorías para clasificar o filtrar contenido en asamés.
- Evaluación de calidad de traducción: medir la similitud semántica entre una traducción al asamés y su referencia para detectar desviaciones de significado.
- Detección de duplicados en bases de datos documentales: generar embeddings de registros y buscar pares con alta similitud para consolidar entradas repetidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 131 millones de parámetros en safetensors, la inferencia en precisión completa requiere aproximadamente 0,5 GB de pesos; en cuantización de 8 bits o 4 bits el consumo sería aún menor (estimación basada en el tamaño de parámetros, no confirmada en la model card).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el modelo cabe holgadamente en GPUs consumer como RTX 3060, RTX 4060 o superiores, e incluso en CPU para volúmenes moderados.
- Cabe en consumer GPU: sí, en la práctica totalidad de GPUs consumer actuales.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (según los tags del Hub) y endpoints compatibles; no se documentan otros backends como llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-asm-32768 | 131.420.928 | 32.768 | asamés | Gemma Terms of Use | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | multilingüe | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings para asamés | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base `google/embeddinggemma-300m`: el modelo recortado tiene un 57,27 % menos de parámetros y un 87,50 % menos de vocabulario, a cambio de perder cobertura multilingüe y quedar restringido al asamés. No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en asamés (`as`); su rendimiento en otros idiomas no está documentado y previsiblemente será degradado tras el recorte de vocabulario.
- No se han publicado benchmarks ni evaluaciones de calidad en la información disponible, por lo que no hay evidencia cuantitativa del rendimiento tras el trimming.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero los resultados de similitud pueden ser poco fiables en dominios o registros no representados en los 200.000 textos de minería.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de cumplimiento; el modelo no está afiliado ni respaldado por Google.
- El modelo base tiene `base_model_relation: quantized`, lo que sugiere que los pesos derivan de una versión cuantizada; no se detalla el esquema de cuantización ni su impacto en la precisión.
- La longitud de contexto máxima y la dimensión de los embeddings no están documentadas, lo que dificulta planificar el despliegue en producción.
- El repositorio tiene un tamaño de 0,5 GB y muy pocas descargas (19), lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-asm-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Blog de introducción a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de EmbeddingGemma (arXiv): https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Imagen ilustrativa del proceso de trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/embeddingemma-32768.png
