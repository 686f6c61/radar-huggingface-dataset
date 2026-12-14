# alphaedge-ai/embeddinggemma-xho-32768

## Resumen

embeddinggemma-xho-32768 es un modelo de embeddings de texto derivado de google/embeddinggemma-300m, publicado por alphaedge-ai. Se trata de una version podada (trimmed) del modelo original, en la que se ha reducido el vocabulario de 262.144 a 32.768 tokens mediante la tecnica de trimming, lo que disminuye el numero de parametros un 57,27% (de 307.581.696 a 131.420.928 parametros). El modelo esta especializado en el idioma xhosa (codigo `xh`) y se distribuye bajo la libreria sentence-transformers con pesos en formato safetensors.

La relevancia de este modelo radica en su eficiencia: al reducir drasticamente el vocabulario, se obtiene un modelo mucho mas ligero (repo de 0,5 GB) manteniendo la arquitectura base Gemma 3 text, lo que facilita su despliegue en entornos con recursos limitados para tareas de similitud semantica y recuperacion de informacion en xhosa. El modelo fue creado el 4 de diciembre de 2025 y actualizado el 14 de diciembre de 2026, con 28 descargas y 0 likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 text (transformer, encoder de embeddings) |
| Parametros totales | 131.420.928 (segun model card); 126.702.336 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base tiene relacion de cuantizacion) |
| Idiomas soportados | xhosa (xh) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,5 GB |
| Vocabulario | 32.768 tokens (reduccion del 87,50% respecto al original) |
| Pipeline | sentence-similarity |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un modelo de embeddings basado en la arquitectura Gemma 3 text. La modificacion principal consiste en la reduccion del vocabulario de 262.144 a 32.768 tokens mediante el metodo de trimming, que elimina los tokens menos relevantes para el idioma objetivo (xhosa). Esta poda reduce el tamano del modelo un 57,27% en numero de parametros y un 87,50% en vocabulario.

El proceso de minado de vocabulario utilizo 99.567 textos del dataset lbourdois/fineweb-2-trimming. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset de preentrenamiento original ni si hubo fases de RLHF o DPO. La model card no detalla innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de embeddings de texto para tareas de similitud semantica y recuperacion de informacion.
- Codificacion de consultas (`encode_query`) y documentos (`encode_document`) con la API de sentence-transformers.
- Calculo de similitudes entre embeddings para ranking de documentos.
- Soporte especifico para el idioma xhosa.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes, al tratarse de un modelo de embeddings.

## Casos de uso

- Busqueda semantica en xhosa: el modelo permite indexar documentos en xhosa y recuperar los mas relevantes ante una consulta, usando `encode_query` y `encode_document` para calcular similitudes.
- Sistemas de recomendacion de contenido en xhosa: se pueden generar embeddings de articulos o productos y comparar similitudes para sugerir items relacionados.
- Clasificacion de textos por similitud: agrupar documentos en xhosa por tematica comparando sus embeddings con prototipos de cada clase.
- Deduplicacion de contenido: detectar textos duplicados o casi duplicados en corpus en xhosa mediante la similitud entre embeddings.
- RAG (generacion aumentada por recuperacion) en xhosa: usar el modelo como recuperador en pipelines RAG para lenguas con pocos recursos, aprovechando su ligereza (0,5 GB) para despliegue en entornos limitados.
- Filtrado de spam o moderacion: comparar mensajes con embeddings de referencia para detectar contenido no deseado en xhosa.
- Analisis de similitud entre consultas de usuarios: agrupar preguntas frecuentes en xhosa para construir un sistema de soporte automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 131 millones de parametros en safetensors (aproximadamente 0,5 GB en fp32), la inferencia en fp16 requeriria alrededor de 0,3 GB de VRAM, y en cuantizacion de 8 bits aproximadamente 0,15 GB. No se dispone de datos oficiales de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: sentence-transformers (libreria principal), text-embeddings-inference (tag `text-embeddings-inference`), endpoints compatibles del Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idioma | Licencia | Contexto |
|---|---|---|---|---|---|
| embeddinggemma-xho-32768 | 131.420.928 | 32.768 | xhosa | Gemma Terms of Use | no disponible |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | multilingue | Gemma Terms of Use | no disponible |
| Otros modelos de embeddings para xhosa | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparativo principal es su base, google/embeddinggemma-300m, del que hereda arquitectura y licencia pero con una reduccion del 57,27% en parametros y del 87,50% en vocabulario, especializandose en xhosa. No se dispone de informacion sobre otros modelos comparables de embeddings especificos para xhosa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de un modelo entrenado con datos web, puede heredar sesgos del corpus original.
- Riesgo de alucinacion: al ser un modelo de embeddings, no genera texto, por lo que el riesgo de alucinacion se limita a posibles errores en la representacion semantica; no se documenta.
- Limitaciones de contexto o idioma: el modelo esta especializado exclusivamente en xhosa (`xh`); su rendimiento en otros idiomas no esta garantizado. La longitud de contexto no esta documentada.
- Restricciones de licencia: uso gobernado por Gemma Terms of Use; es necesario aceptar dichos terminos. El modelo no esta afiliado ni respaldado por Google.
- Caveats para produccion: el modelo tiene solo 28 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion comunitaria. No se han publicado benchmarks que avalen su rendimiento. La discrepancia entre los parametros de la model card (131.420.928) y los metadatos del Hub (126.702.336) debe tenerse en cuenta. La reduccion de vocabulario puede degradar la calidad en tareas que requieran tokens eliminados.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-xho-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv): https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Imagen de estadisticas: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/embeddingemma-32768.png
