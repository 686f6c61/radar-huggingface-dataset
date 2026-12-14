# alphaedge-ai/embeddinggemma-mlt-16384

## Resumen

embeddinggemma-mlt-16384 es una version reducida de google/embeddinggemma-300m, un modelo de embeddings de texto desarrollado originalmente por Google, adaptado al maltes (codigo de idioma `mt`) mediante la tecnica de *trimming* de vocabulario. El modelo lo publica el usuario alphaedge-ai en Hugging Face y reduce el vocabulario original de 262.144 tokens a 16.384 tokens (un 93,75% menos), lo que rebaja el tamano del modelo un 61,36%, de 307.581.696 a 118.838.016 parametros.

La relevancia de esta version radica en su eficiencia: al recortar el vocabulario a los tokens realmente utiles para el maltes, se obtiene un modelo de embeddings mucho mas ligero (el repositorio ocupa unos 0,5 GB) manteniendo la arquitectura Gemma 3 de texto del modelo base. Esta pensado para tareas de similitud semantica y recuperacion de informacion (RAG, busqueda semantica, clustering) en maltes, un idioma de bajos recursos donde los modelos multilingues genericos suelen ser sobredimensionados.

El modelo se distribuye en formato safetensors, es compatible con sentence-transformers y text-embeddings-inference, y esta sujeto a la licencia Gemma. Su pipeline declarado es `sentence-similarity`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 de texto (gemma3_text), encoder para embeddings de frases |
| Parametros totales | 118.838.016 (114.119.424 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | maltes (`mt`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un modelo de embeddings basado en la arquitectura Gemma 3 de texto, y aplica la tecnica de *trimming* descrita en el blog de Hugging Face "Introduction to Trimming". El proceso consiste en reducir el vocabulario del tokenizador de 262.144 a 16.384 tokens, seleccionando los tokens mas relevantes para el maltes a partir de un corpus de mineria de 200.000 textos del dataset lbourdois/fineweb-2-trimming. Al eliminar las filas de la matriz de embeddings y de la cabeza de salida correspondientes a los tokens descartados, el numero de parametros cae de 307.581.696 a 118.838.016.

No se documenta en la informacion disponible si hubo un reentrenamiento adicional tras el recorte, ni detalles sobre el dataset de entrenamiento original de EmbeddingGemma, el uso de RLHF/DPO o innovaciones tecnicas especificas mas alla del propio *trimming*. El modelo base EmbeddingGemma se asocia al articulo arXiv:2509.20354 ("EmbeddingGemma: Powerful and Lightweight Text Representations").

## Capacidades

- Generacion de embeddings de texto para similitud semantica (`sentence-similarity`).
- Codificacion diferenciada de consultas y documentos (`encode_query` y `encode_document`), orientada a recuperacion de informacion.
- Calculo de similitudes y ranking de documentos frente a una consulta.
- Soporte para tareas de RAG, busqueda semantica y clustering en maltes.
- Compatibilidad con sentence-transformers y text-embeddings-inference.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento (es un modelo de embeddings, no generativo).

## Casos de uso

- Busqueda semantica en maltes: indexar documentos en maltes con `encode_document` y consultar con `encode_query` para recuperar los fragmentos mas relevantes por similitud coseno, aprovechando el vocabulario recortado especifico para el idioma.
- RAG sobre corpus malteses: generar embeddings de chunks de documentos y de preguntas de usuario para alimentar un sistema de recuperacion aumentada antes de pasar el contexto a un LLM generativo.
- Clustering y agrupacion de textos en maltes: agrupar noticias, comentarios o documentos por tematica usando los embeddings como caracteristicas de entrada a algoritmos de clustering.
- Deduplicacion de contenido: detectar documentos o parrafos casi duplicados en maltes comparando similitudes entre embeddings.
- Clasificacion de textos por similitud con prototipos: asignar categorias comparando el embedding de un texto con embeddings de referencia de cada clase.
- Despliegue ligero en produccion: al ocupar unos 0,5 GB y contar con unos 119 millones de parametros, es adecuado para servir embeddings en entornos con recursos limitados mediante text-embeddings-inference o sentence-transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con unos 119 millones de parametros en safetensors (repo de 0,5 GB), la inferencia en precision completa requiere aproximadamente 0,5 GB de memoria para los pesos, mas overhead de activaciones.
- GPU recomendadas: no disponible; por tamano, el modelo cabe en GPUs consumer de gama media y baja.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM libre (no confirmado en la informacion).
- Opciones de despliegue: sentence-transformers, text-embeddings-inference; no se documentan otras (vLLM, llama.cpp, Ollama) en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-mlt-16384 | 118.838.016 | 16.384 | maltes | Gemma | Version recortada de EmbeddingGemma |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | multilingue (segun modelo base) | Gemma | Modelo base original |
| Otros modelos de embeddings para maltes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de informacion sobre alternativas especificas para embeddings en maltes.

## Limitaciones y advertencias

- El recorte de vocabulario a 16.384 tokens puede degradar el rendimiento en textos con caracteres, prestamos o terminologia fuera del vocabulario seleccionado para maltes.
- El modelo esta especializado en maltes (`mt`); su uso en otros idiomas no esta documentado y previsiblemente sera deficiente.
- Riesgo de alucinacion no aplica directamente (es un modelo de embeddings), pero la calidad de la recuperacion depende de la representacion semantica y puede producir rankings erroneos en dominios no vistos.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion; el modelo no esta afiliado ni respaldado por Google.
- No se documentan la longitud de contexto ni los tipos de cuantizacion soportados, lo que limita la planificacion de despliegue en produccion.
- No hay benchmarks publicados que validen la calidad de los embeddings tras el recorte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-mlt-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Articulo EmbeddingGemma (arXiv): https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
