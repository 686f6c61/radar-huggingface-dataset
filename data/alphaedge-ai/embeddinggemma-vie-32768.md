# alphaedge-ai/embeddinggemma-vie-32768

## Resumen

`alphaedge-ai/embeddinggemma-vie-32768` es un modelo de embeddings de texto derivado de `google/embeddinggemma-300m`, especializado en vietnamita y obtenido mediante la técnica de *trimming* de vocabulario. El autor, alphaedge-ai, ha reducido el vocabulario original de 262.144 tokens a 32.768 tokens, lo que se traduce en una reducción del 87,50 % en el tamaño del vocabulario y del 57,27 % en el número de parámetros del modelo (de 307.581.696 a 131.420.928 parámetros según la model card; los metadatos del Hub reportan 126.702.336 parámetros de pesos).

El modelo conserva la arquitectura `gemma3_text` del original y se distribuye en formato `safetensors` bajo la librería `sentence-transformers`, con pipeline de `sentence-similarity`. Su propósito es generar representaciones vectoriales de textos en vietnamita para tareas de búsqueda semántica, recuperación de información y clustering, con un coste de almacenamiento e inferencia notablemente inferior al del modelo base.

La relevancia de esta variante radica en que demuestra cómo el *trimming* de vocabulario permite adaptar un modelo multilingüe grande a un idioma concreto reduciendo drásticamente el tamaño sin cambiar la arquitectura, lo que facilita su despliegue en entornos con recursos limitados. El modelo se publicó el 4 de diciembre de 2025 y se actualizó el 14 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer) |
| Parametros totales | 126.702.336 (metadatos Hub); 131.420.928 según model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un modelo de embeddings de texto basado en la arquitectura `gemma3_text`. La modificación principal consiste en el *trimming* del vocabulario: se reduce el vocabulario de 262.144 a 32.768 tokens, eliminando los tokens menos relevantes para el vietnamita. Este proceso se realizó minando 200.000 textos del conjunto de datos `lbourdois/fineweb-2-trimming`, según indica la model card.

La reducción afecta tanto a la matriz de embeddings de entrada como a la capa de salida, lo que explica la disminución del 57,27 % en el número total de parámetros. No se detalla en la información disponible si hubo un reentrenamiento posterior de los pesos restantes, ni el número de tokens de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO. La relación con el modelo base se etiqueta como `quantized` en los metadatos del Hub.

## Capacidades

- Generación de embeddings de texto para similitud semántica en vietnamita.
- Codificación separada de consultas y documentos mediante `encode_query` y `encode_document`.
- Cálculo de similitudes y ranking entre consultas y documentos.
- Soporte de la librería `sentence-transformers`.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles según los tags del Hub.
- Capacidad multilingüe limitada al vietnamita (idioma declarado: `vi`).
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes, al tratarse de un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en vietnamita: el modelo genera embeddings de consultas y documentos para recuperar los fragmentos más relevantes en un motor de búsqueda vectorial, aprovechando su especialización en el idioma.
- Sistemas de preguntas y respuestas sobre documentación: se indexan pasajes en vietnamita y se recuperan los más similares a la pregunta del usuario antes de pasarlos a un modelo generativo.
- Clustering y deduplicación de textos: los embeddings permiten agrupar documentos similares o detectar duplicados en corpus vietnamitas.
- Recomendación de contenido: se calculan similitudes entre ítems textuales para sugerir artículos, noticias o productos relacionados.
- Clasificación de textos por similitud: se comparan embeddings de documentos con prototipos de cada categoría para asignar etiquetas.
- Filtrado de spam o contenido irrelevante: se mide la distancia semántica frente a ejemplos de referencia para descartar textos no deseados.
- Despliegue en entornos con recursos limitados: al ser un 57,27 % más pequeño que el modelo base, es adecuado para servicios de embeddings en contenedores con poca memoria o en infraestructura de borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 126,7 millones de parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 0,5 GB, y en fp16 alrededor de 0,25 GB, sin contar el overhead de activaciones.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería poder ejecutarlo.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM libre, aunque no se confirma en la documentación.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` y endpoints compatibles (según los tags del Hub). No se mencionan `vLLM`, `llama.cpp`, `Ollama` ni `TGI`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-vie-32768 | 126.702.336 (Hub) / 131.420.928 (model card) | no disponible | vietnamita | gemma | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | no disponible | multilingüe | gemma | Hugging Face |
| Otros modelos de embeddings para vietnamita | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación principal es con el modelo base `google/embeddinggemma-300m`, del que esta variante reduce el vocabulario un 87,50 % y los parámetros un 57,27 %. No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado únicamente en vietnamita; su rendimiento en otros idiomas no está documentado y previsiblemente será degradado tras el *trimming*.
- El *trimming* del vocabulario puede degradar la calidad de los embeddings frente al modelo base; no se han publicado métricas que cuantifiquen esta pérdida.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la calidad de la recuperación depende de la representación vectorial.
- La licencia `gemma` (Gemma Terms of Use) impone restricciones de uso; es necesario revisar los términos antes de un uso comercial.
- El modelo no está afiliado ni respaldado por Google, según indica la model card.
- No se dispone de información sobre la longitud de contexto soportada ni sobre cuantizaciones disponibles.
- El número de descargas (25) y likes (0) es muy bajo, por lo que no hay evidencia comunitaria de su robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-vie-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
