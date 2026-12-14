# alphaedge-ai/embeddinggemma-fin-16384

## Resumen

`embeddinggemma-fin-16384` es un modelo de embeddings de frases en finés derivado de `google/embeddinggemma-300m` mediante la técnica de *trimming* de vocabulario. Lo publica el usuario `alphaedge-ai` y reduce el vocabulario original de 262.144 tokens a 16.384 (un 93,75 % menos), lo que rebaja el tamaño del modelo de 307.581.696 a 118.838.016 parámetros (un 61,36 % menor). Está pensado para tareas de similitud semántica y recuperación de información (RAG, búsqueda semántica, clustering) en finés.

La arquitectura subyacente es `gemma3_text`, un transformer de tipo encoder adaptado para generar representaciones vectoriales de texto. El modelo se distribuye en formato `safetensors` para la librería `sentence-transformers` y es compatible con `text-embeddings-inference` y con endpoints de Hugging Face. Su relevancia radica en que permite desplegar un modelo de embeddings multilingüe de la familia Gemma en entornos con recursos limitados, especializándolo para un idioma concreto sin perder la estructura del modelo original.

El recorte de vocabulario se realizó minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El modelo conserva la licencia Gemma del modelo base y no está afiliado ni respaldado por Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (`gemma3_text`) |
| Parametros totales | 118.838.016 (metadatos del Hub: 114.119.424) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finés (`fi`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un transformer de tipo encoder de la familia Gemma 3 orientado a la generación de embeddings de texto. La intervención realizada consiste en un *trimming* de vocabulario: se identifican los 16.384 tokens más relevantes para el finés a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming` y se recorta la matriz de embeddings y la capa de salida del vocabulario original de 262.144 tokens. Esto elimina el 93,75 % de las entradas del vocabulario y reduce el número total de parámetros en un 61,36 %, pasando de 307.581.696 a 118.838.016 parámetros.

No se especifica en la información disponible si hubo un proceso de reentrenamiento posterior al recorte, ni detalles sobre el número de tokens de entrenamiento, composición del dataset o técnicas de ajuste como RLHF o DPO. La técnica de trimming se documenta en el blog de Hugging Face "Introduction to Trimming" (2026), y el modelo base se describe en el paper arXiv:2509.20354 ("EmbeddingGemma: Powerful and Lightweight Text Representations").

## Capacidades

- Generación de embeddings de frases y documentos en finés para tareas de similitud semántica.
- Recuperación de información y ranking de documentos mediante similitud coseno (el ejemplo de uso emplea `model.similarity`).
- Soporte de API diferenciada para consultas (`encode_query`) y documentos (`encode_document`), lo que permite optimizar la representación según el rol del texto.
- Compatible con la librería `sentence-transformers`.
- Compatible con `text-embeddings-inference` y con endpoints de Hugging Face.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento (etiquetas think), al tratarse de un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en corpus en finés: el modelo genera embeddings de consultas y documentos que permiten recuperar los fragmentos más relevantes por similitud, adecuado por su especialización en finés y su reducido tamaño.
- Pipelines de RAG (generación aumentada por recuperación): se usa como componente de recuperación para indexar y consultar bases de conocimiento en finés antes de pasar los resultados a un modelo generativo.
- Clustering y deduplicación de documentos: los embeddings permiten agrupar textos similares o detectar duplicados en grandes colecciones en finés.
- Sistemas de recomendación de contenido: se pueden calcular similitudes entre ítems textuales (noticias, productos, artículos) para sugerir contenido relacionado.
- Moderación y clasificación semántica: comparar textos contra un conjunto de referencias etiquetadas para clasificar contenido por proximidad semántica.
- Despliegue en entornos con recursos limitados: al ser un 61,36 % más pequeño que el modelo base, cabe en infraestructura modesta y se puede servir con `text-embeddings-inference` o endpoints de Hugging Face.
- Indexación de motores de búsqueda vectoriales: integración en bases vectoriales para búsqueda por similitud en aplicaciones en finés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 118.838.016 parámetros en precisión completa (fp32) serían aproximadamente 0,48 GB de pesos, y en fp16 aproximadamente 0,24 GB, sin contar overhead de activaciones y tokenizador.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo (aproximadamente 0,5 GB de repositorio), aunque no se especifican modelos concretos.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` y endpoints de Hugging Face (según los tags del Hub).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-fin-16384` | 118.838.016 | 16.384 | finés | Gemma Terms of Use | Hugging Face |
| `google/embeddinggemma-300m` | 307.581.696 | 262.144 | multilingüe (no detallado) | Gemma Terms of Use | Hugging Face |

No se dispone de información sobre otros modelos comparables de embeddings especializados en finés en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en finés (`language: fi`); su rendimiento en otros idiomas no está garantizado tras el recorte de vocabulario.
- El recorte de vocabulario a 16.384 tokens puede degradar la cobertura de términos poco frecuentes, nombres propios o dominios técnicos específicos.
- No se han publicado benchmarks que permitan verificar la calidad de los embeddings frente al modelo base.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero los resultados de similitud pueden ser engañosos si el texto contiene términos fuera del vocabulario recortado.
- Restricciones de licencia: el uso está sujeto a los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial.
- El modelo no está afiliado ni respaldado por Google, aunque deriva de `google/embeddinggemma-300m`.
- No se documenta la longitud máxima de contexto soportada, lo que limita el diseño de pipelines que requieran textos largos.
- El número de descargas (25) y likes (0) es bajo, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-fin-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv:2509.20354): https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
