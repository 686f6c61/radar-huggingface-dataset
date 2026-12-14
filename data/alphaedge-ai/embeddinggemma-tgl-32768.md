# alphaedge-ai/embeddinggemma-tgl-32768

## Resumen

`alphaedge-ai/embeddinggemma-tgl-32768` es un modelo de embeddings de frases (sentence-similarity) derivado de `google/embeddinggemma-300m` mediante la tecnica de *trimming* de vocabulario, orientado al idioma tagalo (`tl`). El autor, alphaedge-ai, reduce el vocabulario original de 262.144 tokens a 32.768, lo que elimina el 87,50 % de las entradas del vocabulario y reduce el numero de parametros del modelo un 57,27 %, pasando de 307.581.696 a 131.420.928 parametros.

El modelo resuelve un problema muy concreto: desplegar un encoder de texto ligero y especializado en tagalo para tareas de recuperacion de informacion, busqueda semantica y similitud entre frases, con una huella de memoria y almacenamiento mucho menor que el modelo base. La reduccion de vocabulario es especialmente relevante en entornos con recursos limitados o para servir embeddings a gran escala, donde el coste de la capa de embeddings y de la matriz de salida domina el presupuesto.

La arquitectura subyacente es `gemma3_text` (transformer encoder), empaquetada en formato `sentence-transformers` con pesos `safetensors`. El repositorio ocupa 0,5 GB y la licencia es Gemma Terms of Use. Es un modelo de nicho, con 21 descargas y 0 likes en el momento de la consulta, pensado para pipelines de embeddings en tagalo mas que para generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (`gemma3_text`) |
| Parametros totales | 131.420.928 (metadatos del Hub: 126.702.336) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `safetensors`; el modelo base es `quantized` respecto al original) |
| Idiomas soportados | Tagalo (`tl`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | `safetensors` |
| Dimension de embedding | No disponible |
| Tamano del repositorio | 0,5 GB |
| Libreria | `sentence-transformers` |
| Pipeline | `sentence-similarity` |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un encoder de texto de la familia Gemma 3 (`gemma3_text`) disenado para generar representaciones densas de frases. Sobre esa base se aplica la tecnica de *trimming* de vocabulario descrita en el blog de Hugging Face "Introduction to Trimming": se minan 110.351 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas relevantes en tagalo y se recorta el vocabulario de 262.144 a 32.768 entradas, eliminando el 87,50 % de los tokens.

El recorte afecta principalmente a la matriz de embeddings de entrada y a la capa de proyeccion de salida, que es donde se concentra la mayor parte de los parametros en modelos con vocabularios grandes. El resultado es un modelo un 57,27 % mas pequeno (131,4 M frente a 307,6 M de parametros) que conserva la arquitectura transformer del original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento ni si hubo etapas de ajuste fino adicionales (RLHF, DPO u otras) mas alla del proceso de trimming. La model card no detalla innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el modelo es un encoder estandar para embeddings.

## Capacidades

- Generacion de embeddings de frases y documentos en tagalo mediante `encode_query` y `encode_document`.
- Calculo de similitud semantica y ranking entre consultas y documentos (`model.similarity`).
- Recuperacion de informacion (retrieval) y busqueda semantica en tagalo.
- Agrupamiento (clustering) y deduplicacion de textos por similitud.
- Clasificacion zero-shot basada en similitud de embeddings.
- Compatible con `text-embeddings-inference` y con `endpoints_compatible` del Hub.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- Soporte multilingue limitado al tagalo (`tl`); no se declaran otros idiomas.

## Casos de uso

- Busqueda semantica en tagalo: indexar documentos en tagalo y recuperar los mas relevantes para una consulta mediante similitud coseno entre embeddings de consulta y de documento, aprovechando la reduccion de vocabulario para servir el modelo con menor huella de memoria.
- Deduplicacion de corpus en tagalo: calcular embeddings de articulos o registros y agrupar los que superan un umbral de similitud para eliminar duplicados antes de entrenar otros modelos.
- Clasificacion de tickets o comentarios: generar embeddings de textos de usuarios en tagalo y entrenar un clasificador ligero (regresion logistica o kNN) sobre ellos para enrutar incidencias por tema.
- Sistemas de recomendacion de contenido: representar items (noticias, productos, publicaciones) como vectores y recomendar los mas similares a los que ha consumido un usuario.
- RAG en tagalo: usar el modelo como retriever en un pipeline de generacion aumentada por recuperacion, combinado con un LLM generativo que responda a partir de los fragmentos recuperados.
- Filtrado de contenido y moderacion: comparar embeddings de mensajes nuevos contra una base de ejemplos etiquetados para detectar contenido similar a casos conocidos de abuso o spam.
- Analisis de encuestas abiertas: agrupar respuestas de texto libre en tagalo para identificar temas recurrentes sin necesidad de etiquetado previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de reduccion (vocabulario de 262.144 a 32.768 tokens, 87,50 %; parametros de 307.581.696 a 131.420.928, 57,27 %) y el numero de textos usados para el minado (110.351), sin metricas de evaluacion como MTEB, retrieval o similitud.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 131,4 M de parametros; en FP16 ocupa aproximadamente 0,26 GB de pesos, y en FP32 unos 0,53 GB. Con overhead de activaciones y batch pequeno, cabe en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU para cargas moderadas. Para servir a gran escala, A100 o H100 permiten lotes muy grandes, aunque el modelo no las requiere.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (el tag del Hub indica `text-embeddings-inference` y `endpoints_compatible`), y exportacion a ONNX o GGUF mediante herramientas de la comunidad (no documentado en la model card).
- Latencia y throughput estimados: no disponibles. Al ser un encoder de 131 M de parametros, se espera baja latencia por lote en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-tgl-32768` | 131,4 M | 32.768 | No disponible | Tagalo | Gemma Terms of Use |
| `google/embeddinggemma-300m` | 307,6 M | 262.144 | No disponible | Multilingue (segun modelo base) | Gemma Terms of Use |
| Otros modelos de embeddings en tagalo | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo base `google/embeddinggemma-300m` es la referencia directa: tiene mas del doble de parametros y un vocabulario 8 veces mayor, pero no esta especializado en tagalo. El modelo recortado sacrifica cobertura de vocabulario multilingue a cambio de un 57,27 % menos de parametros y una huella de 0,5 GB. No se dispone de datos de rendimiento comparativo entre ambos en tareas en tagalo, por lo que no es posible afirmar si la reduccion de vocabulario penaliza la calidad de los embeddings en ese idioma.

## Limitaciones y advertencias

- El modelo esta especializado unicamente en tagalo (`tl`); su rendimiento en otros idiomas no esta documentado y probablemente sea deficiente tras el recorte de vocabulario.
- La reduccion del 87,50 % del vocabulario puede degradar la representacion de terminos poco frecuentes o de caracteres fuera del conjunto de tokens conservados; no hay evaluacion publicada que lo cuantifique.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero los embeddings pueden producir similitudes enganosas en textos ambiguos o muy cortos.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos antes de desplegar en produccion. El modelo no esta afiliado ni respaldado por Google.
- La longitud de contexto no esta documentada en la model card; conviene verificar la del modelo base (`embeddinggemma-300m`) antes de usarlo con documentos largos.
- El modelo tiene muy poca adopcion (21 descargas, 0 likes) y no cuenta con evaluacion independiente; para produccion se recomienda validar su calidad frente al modelo base en el caso de uso concreto.
- Al ser un modelo derivado mediante trimming, no se garantiza que el proceso de minado (110.351 textos) sea representativo de todos los dominios en tagalo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-tgl-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv:2509.20354): https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
