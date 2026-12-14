# alphaedge-ai/embeddinggemma-yor-32768

## Resumen

embeddinggemma-yor-32768 es un modelo de embeddings de frases (sentence-similarity) publicado por alphaedge-ai, derivado de google/embeddinggemma-300m y especializado en yoruba. Se ha obtenido mediante la tecnica de "trimming", que reduce el vocabulario original de 262.144 tokens a 32.768 tokens, lo que recorta el tamano del modelo un 57,27% (de 307.581.696 a 131.420.928 parametros segun la model card). El resultado es un encoder de texto ligero orientado a busqueda semantica y similitud entre frases en yoruba.

La relevancia de este modelo radica en su reduccion de huella: al mantener la arquitectura Gemma 3 text pero con un vocabulario mucho menor, permite desplegar embeddings en entornos con recursos limitados y con menor coste de almacenamiento de la matriz de embeddings. El proceso de trimming se realizo sobre 67.447 textos del dataset lbourdois/fineweb-2-trimming, seleccionando los tokens mas representativos para el yoruba.

Se distribuye bajo licencia Gemma, con pesos en formato safetensors y compatibilidad con la libreria sentence-transformers y con Text Embeddings Inference (endpoints compatibles).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer encoder) |
| Parametros totales | 131.420.928 (segun model card); 126.702.336 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no detallada) |
| Idiomas soportados | yoruba (yo) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un encoder basado en la arquitectura Gemma 3 text disenado para generar representaciones vectoriales de texto. La modificacion principal es el trimming del vocabulario: se pasa de 262.144 a 32.768 tokens (una reduccion del 87,50%), lo que elimina la mayor parte de la matriz de embeddings y reduce el total de parametros en un 57,27%. La seleccion de tokens se realizo mediante mineria sobre 67.447 textos del dataset lbourdois/fineweb-2-trimming, orientada al yoruba.

No se dispone de informacion sobre el numero de tokens de entrenamiento adicional, la composicion del dataset de preentrenamiento original ni sobre el uso de RLHF o DPO en este derivado. El modelo hereda la relacion "quantized" respecto a su base segun los metadatos del Hub. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica (pipeline sentence-similarity).
- Codificacion separada de consultas y documentos mediante encode_query y encode_document.
- Calculo de similitudes y rankings entre consultas y documentos.
- Soporte especifico para el idioma yoruba.
- Compatibilidad con sentence-transformers y con Text Embeddings Inference (endpoints compatibles).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en yoruba: indexar documentos en yoruba y recuperar los mas relevantes para una consulta mediante similitud coseno, aprovechando que el vocabulario reducido mantiene los tokens frecuentes del idioma.
- Sistemas de preguntas y respuestas (RAG) para yoruba: generar embeddings de fragmentos de conocimiento y de la pregunta del usuario para recuperar contexto antes de pasarlo a un modelo generativo.
- Deduplicacion de textos en yoruba: calcular similitudes entre documentos para detectar duplicados o casi-duplicados en corpus de gran tamano.
- Clasificacion y clustering de documentos: agrupar noticias, resenas o comentarios en yoruba por similitud semantica sin necesidad de etiquetas.
- Recomendacion de contenido: ordenar articulos o publicaciones en yoruba segun su cercania semantica a los intereses del usuario.
- Despliegue en entornos con recursos limitados: al ser un 57,27% mas pequeno que el modelo base, es adecuado para servidores modestos o inferencia en CPU donde el almacenamiento de la matriz de embeddings es un cuello de botella.
- Filtrado de moderacion o relevancia: puntuar la cercania entre una consulta y candidatos en yoruba para priorizar resultados antes de un procesamiento mas costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 131,4 millones de parametros en safetensors (repo de 0,5 GB), la inferencia en precision completa ronda el orden de 0,5-1 GB de memoria, aunque no se confirma en la documentacion.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: si, por el tamano reducido del modelo (0,5 GB de repo), aunque no se especifican modelos concretos.
- Opciones de despliegue: sentence-transformers (libreria indicada), Text Embeddings Inference (endpoints compatibles). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-yor-32768 | 131.420.928 (model card) | 32.768 | no disponible | gemma | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | no disponible | gemma | Hugging Face |
| Otros modelos de embeddings para yoruba | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente a su modelo base: el derivado reduce parametros un 57,27% y vocabulario un 87,50%, a cambio de especializarse en yoruba. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en yoruba: el vocabulario reducido puede degradar el rendimiento en otros idiomas.
- Riesgo de perdida de calidad frente al modelo base al eliminar el 87,50% del vocabulario; no hay benchmarks publicados que cuantifiquen la degradacion.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de chunks en produccion.
- Licencia Gemma: el uso esta sujeto a los Gemma Terms of Use; no esta afiliado ni respaldado por Google.
- No es un modelo generativo: no debe usarse para tareas de generacion de texto, razonamiento o tool calling.
- Posible sesgo derivado de los 67.447 textos usados para la mineria del vocabulario.
- Numero de descargas muy bajo (25) y sin likes, lo que sugiere poca validacion comunitaria.
- Discrepancia entre el numero de parametros de la model card (131.420.928) y los metadatos del Hub (126.702.336); conviene verificar antes de planificar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-yor-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv): https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
