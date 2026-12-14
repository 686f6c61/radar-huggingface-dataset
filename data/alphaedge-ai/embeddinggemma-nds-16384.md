# alphaedge-ai/embeddinggemma-nds-16384

## Resumen

`embeddinggemma-nds-16384` es una version reducida del modelo de embeddings `google/embeddinggemma-300m` de Google, desarrollada por `alphaedge-ai` y optimizada para el bajo aleman (bajo sajon, codigo `nds`). El modelo aplica la tecnica de *trimming* (recorte de vocabulario) para reducir el tamano del vocabulario de 262.144 a 16.384 tokens, lo que supone una reduccion del 93,75% en vocabulario y del 61,36% en el numero total de parametros.

El resultado es un modelo de representaciones de texto de 118.838.016 parametros (frente a los 307.581.696 del original) que conserva la arquitectura `gemma3_text` de EmbeddingGemma y se distribuye en formato `safetensors` bajo la libreria `sentence-transformers`. Su proposito es ofrecer un encoder de frases y documentos ligero y especifico para bajo aleman, reduciendo costes de almacenamiento y computo en tareas de similitud semantica y busqueda.

Es relevante porque demuestra un patron practico de adaptacion de modelos de embeddings multilingues a idiomas de bajos recursos: en lugar de reentrenar desde cero, se recorta el vocabulario a los tokens relevantes para el idioma objetivo usando un corpus de mineria especifico, manteniendo la funcionalidad de similitud de frases con una huella mucho menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer encoder de EmbeddingGemma) |
| Parametros totales | 118.838.016 (metadatos Hub: 114.119.424) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bajo aleman (`nds`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un encoder de texto disenado para generar representaciones densas de frases y documentos, y le aplica la tecnica de *trimming* documentada por Hugging Face. El proceso consiste en reducir el vocabulario del tokenizador de 262.144 a 16.384 tokens, eliminando las filas correspondientes de la matriz de embeddings y ajustando el modelo para el idioma objetivo. El corpus de mineria empleado para seleccionar los tokens relevantes fue `lbourdois/fineweb-2-trimming`, con 64.948 textos de bajo aleman.

La reduccion pasa los parametros de 307.581.696 a 118.838.016 (61,36% menos) y el vocabulario de 262.144 a 16.384 tokens (93,75% menos). No se dispone de informacion sobre el numero de tokens de entrenamiento adicional, la composicion detallada del dataset de mineria ni si hubo etapas de ajuste fino, RLHF o DPO especificas para el modelo recortado. La model card no documenta innovaciones tecnicas adicionales mas alla del propio procedimiento de trimming.

## Capacidades

- Generacion de embeddings de frases y documentos para tareas de similitud semantica (`pipeline: sentence-similarity`).
- Codificacion diferenciada de consultas y documentos mediante `encode_query` y `encode_document` de `sentence-transformers`.
- Calculo de similitudes y rankings entre consultas y documentos con `model.similarity`.
- Soporte de inferencia en `text-embeddings-inference` y compatibilidad con endpoints.
- Especializacion en bajo aleman (`nds`); no se documenta soporte multilingue mas alla del idioma objetivo.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision, al tratarse de un modelo de embeddings.

## Casos de uso

- Busqueda semantica en bajo aleman: indexar documentos en bajo aleman y recuperar los mas relevantes para una consulta mediante similitud de embeddings, aprovechando que el vocabulario recortado reduce el coste de almacenamiento de los vectores y del modelo.
- Clasificacion y agrupamiento de textos: generar embeddings de un corpus en bajo aleman y aplicar clustering o clasificacion por vecino mas cercano para organizar contenidos sin etiquetas.
- Sistemas de recomendacion de contenido: comparar embeddings de articulos o fichas en bajo aleman para sugerir elementos similares en un catalogo.
- Deduplicacion de documentos: detectar textos duplicados o casi duplicados en un corpus en bajo aleman calculando la similitud coseno entre embeddings.
- RAG ligero para bajo aleman: usar el modelo como recuperador en un pipeline de generacion aumentada por recuperacion, con un encoder pequeno que cabe en entornos con recursos limitados.
- Moderacion y filtrado de contenido: comparar mensajes entrantes con embeddings de referencia para detectar temas o categorias en una plataforma en bajo aleman.
- Investigacion en idiomas de bajos recursos: servir como base para experimentos de adaptacion por trimming a otros idiomas o variantes dialectales, replicando el procedimiento documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 118,8 millones de parametros, en precision completa (fp32) el modelo ocupa aproximadamente 0,48 GB de pesos, y en fp16/bf16 alrededor de 0,24 GB, a lo que hay que sumar el overhead de activaciones y el tokenizador.
- GPU recomendadas: no disponible; por tamano, el modelo es apto para GPUs consumer de gama media y baja, aunque la model card no especifica modelos concretos.
- Cabe en GPU consumer: si, por el tamano de pesos (inferior a 0,5 GB en fp32); no se detallan modelos concretos.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` y endpoints compatibles, segun los tags del repositorio. No se mencionan `vLLM`, `llama.cpp`, `Ollama` ni `TGI`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-nds-16384` | 118.838.016 | 16.384 | no disponible | Gemma | Hugging Face |
| `google/embeddinggemma-300m` | 307.581.696 | 262.144 | no disponible | Gemma | Hugging Face |
| Otros modelos de embeddings para bajo aleman | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con el modelo base `google/embeddinggemma-300m`, del que este modelo deriva por trimming: reduce parametros un 61,36% y vocabulario un 93,75%, a cambio de especializarse exclusivamente en bajo aleman. No se dispone de datos de rendimiento comparativo ni de otros modelos equivalentes para bajo aleman en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estricta en bajo aleman (`nds`): el vocabulario recortado a 16.384 tokens puede degradar el rendimiento en otros idiomas o en textos con mezcla de idiomas.
- Riesgo de perdida de calidad frente al modelo original: el trimming reduce cobertura del vocabulario; no se han publicado benchmarks que cuantifiquen la degradacion.
- Licencia Gemma Terms of Use: el uso comercial y la redistribucion estan sujetos a dichos terminos; el modelo no esta afiliado ni respaldado por Google.
- Modelo de embeddings, no generativo: no debe usarse para generacion de texto, razonamiento ni tareas conversacionales.
- Longitud de contexto no documentada en la informacion disponible: conviene verificar el limite efectivo antes de procesar documentos largos.
- Popularidad muy baja en el Hub (6 descargas, 0 likes en el momento de la consulta): no hay evidencia de uso en produccion ni de validacion comunitaria.
- Posible sesgo heredado del modelo base y del corpus de mineria (`fineweb-2-trimming`), no evaluado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-nds-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
