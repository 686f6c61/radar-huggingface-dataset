# alphaedge-ai/embeddinggemma-uig-32768

## Resumen

`embeddinggemma-uig-32768` es un modelo de embeddings de frases derivado de `google/embeddinggemma-300m`, especializado en la lengua uigur y publicado por el usuario `alphaedge-ai`. Se ha obtenido mediante la técnica de *trimming* de vocabulario: se reduce el vocabulario original de 262.144 tokens a 32.768 tokens, lo que recorta el tamaño del modelo un 57,27 % (de unos 307,6 millones de parámetros a unos 131,4 millones). El objetivo es disponer de un encoder de texto mucho más ligero y económico para búsqueda semántica y recuperación de información en uigur, sin renunciar a la arquitectura original de EmbeddingGemma.

El modelo se distribuye en formato `safetensors` bajo la librería `sentence-transformers`, con pipeline `sentence-similarity`, y es compatible con Text Embeddings Inference (TEI) y con endpoints. Su licencia es la Gemma Terms of Use, heredada del modelo base. Con apenas 26 descargas y sin likes en el momento de la consulta, se trata de una variante muy reciente y de nicho, orientada a un idioma de bajos recursos.

Su relevancia radica en que demuestra un patrón práctico de adaptación de un modelo multilingüe grande a un idioma concreto: recortar el vocabulario a los tokens realmente útiles para ese idioma reduce drásticamente el coste de almacenamiento y de inferencia, algo especialmente valioso en despliegues con recursos limitados o en mercados lingüísticos minoritarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder (familia `gemma3_text`), derivado de EmbeddingGemma |
| Parametros totales | 131.420.928 (metadatos del Hub: 126.702.336; modelo base: 307.581.696) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo base se distribuye en safetensors; el trimming es una reduccion de vocabulario, no una cuantizacion numerica) |
| Idiomas soportados | Uigur (`ug`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (libreria `sentence-transformers`) |
| Tamano del repositorio | 0,5 GB |
| Vocabulario | 32.768 tokens (frente a 262.144 del original; reduccion del 87,50 %) |
| Pipeline | `sentence-similarity` |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un encoder de texto de la familia Gemma 3 (`gemma3_text`) disenado para generar representaciones densas de frases. La modificacion aplicada es el *trimming* de vocabulario: se seleccionan los 32.768 tokens mas relevantes para el uigur y se eliminan el resto, lo que reduce tanto la matriz de embeddings de entrada como el tamaño total de parametros en un 57,27 %. No se trata de una cuantizacion de pesos, sino de una poda estructural del vocabulario.

Para determinar que tokens conservar se uso un proceso de *mining* sobre 24.729 textos del conjunto `lbourdois/fineweb-2-trimming`, un dataset especifico para esta tecnica. El metodo esta documentado en el blog de Hugging Face "Introduction to Trimming" y en el paper de EmbeddingGemma (arXiv:2509.20354). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases de ajuste adicional (RLHF/DPO) en esta variante concreta.

## Capacidades

- Generacion de embeddings de frases y documentos para tareas de similitud semantica (`encode_query`, `encode_document`).
- Recuperacion de informacion y ranking por similitud coseno en uigur.
- Busqueda semantica y clustering de textos en uigur.
- Compatible con el ecosistema `sentence-transformers` y con Text Embeddings Inference (TEI).
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- Capacidad multilingue limitada: el modelo esta optimizado exclusivamente para uigur.
- No dispone de soporte de tool calling, agentes, vision ni audio (es un modelo de embeddings, no generativo).

## Casos de uso

- Busqueda semantica en uigur: indexar un corpus de documentos en uigur y recuperar los fragmentos mas relevantes para una consulta mediante similitud coseno entre embeddings de query y de documento.
- Sistemas de preguntas y respuestas (RAG) en uigur: usar el modelo como retriever para alimentar un LLM generativo con los pasajes mas relevantes de una base documental en ese idioma.
- Clasificacion y agrupacion de textos: generar embeddings de noticias, comentarios o formularios en uigur y aplicar clustering o clasificacion por vecino mas cercano.
- Deduplicacion de contenidos: detectar documentos o parrafos duplicados o casi duplicados en uigur comparando sus representaciones vectoriales.
- Moderacion y filtrado de contenido: comparar mensajes de usuario contra una lista de patrones o categorias representadas como embeddings para detectar contenido similar.
- Recomendacion de contenidos: sugerir articulos o publicaciones en uigur similares a los que un usuario ha leido, calculando la similitud entre embeddings.
- Despliegue ligero en entornos con recursos limitados: al tener un 57,27 % menos de parametros que el modelo base, es adecuado para servir embeddings en CPU o en GPUs de gama baja con TEI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 131,4 millones de parametros en safetensors (posiblemente fp32/bf16) el modelo ocupa del orden de 0,5 GB en disco, por lo que la huella en memoria es reducida.
- GPU recomendadas: no se especifican; por tamano, cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, y tambien en GPUs de centro de datos (A100, H100) aunque estas estarian sobredimensionadas.
- Cabe en GPU consumer: si, previsiblemente en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), endpoints de inferencia compatibles; no se menciona soporte explicito de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-uig-32768` | 131,4 M | No disponible | Uigur | Gemma Terms of Use | Variante trimmed de EmbeddingGemma |
| `google/embeddinggemma-300m` | 307,6 M | No disponible | Multilingue | Gemma Terms of Use | Modelo base original |
| Otras variantes trimmed de EmbeddingGemma | No disponible | No disponible | Segun idioma | Gemma Terms of Use | Familia de variantes por idioma |

El modelo base `google/embeddinggemma-300m` es la referencia directa: es mas grande (307,6 M frente a 131,4 M) y multilingue, mientras que esta variante sacrifica cobertura de idiomas a cambio de un 57,27 % menos de parametros y un vocabulario centrado en uigur. No se dispone de datos de benchmarks que permitan comparar la calidad de recuperacion entre ambas variantes.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en uigur; su rendimiento en otros idiomas sera previsiblemente muy pobre tras el recorte de vocabulario.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de la perdida de calidad frente al modelo base.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar sus terminos antes de un despliegue en produccion.
- El modelo no esta afiliado ni respaldado por Google, segun indica la propia model card.
- Al ser un modelo de embeddings, no genera texto ni soporta razonamiento, tool calling o agentes.
- La longitud de contexto no esta documentada, lo que dificulta planificar el troceado de documentos largos.
- El repositorio tiene muy poca traccion (26 descargas, 0 likes) y fue creado recientemente, por lo que su mantenimiento y validacion comunitaria son limitados.
- Riesgo de sesgos y alucinacion en recuperacion: no hay informacion sobre evaluaciones de sesgo; como cualquier retriever, puede devolver pasajes irrelevantes si los embeddings no separan bien las consultas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-uig-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
