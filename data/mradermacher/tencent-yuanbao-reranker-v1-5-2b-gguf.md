# mradermacher/Tencent-Yuanbao-Reranker-v1.5-2B-GGUF

## Resumen

Tencent-Yuanbao-Reranker-v1.5-2B-GGUF es una conversión a formato GGUF, realizada por el usuario mradermacher, del modelo Tencent-Yuanbao-Reranker-v1.5-2B publicado por Tencent. Se trata de un modelo de reranking de 2.000 millones de parámetros, es decir, un cross-encoder diseñado para reordenar por relevancia una lista de documentos candidatos devuelta por un sistema de recuperación (búsqueda léxica, densa o híbrida) en pipelines de generación aumentada por recuperación (RAG).

El interés de esta publicación concreta es que pone a disposición del ecosistema llama.cpp y Ollama una versión cuantizada del reranker original en safetensors, con múltiples niveles de cuantización que van desde Q2_K hasta Q8_0 y F16. Esto permite desplegar la etapa de reranking en hardware modesto, incluso en CPU o en GPU de consumo, sin necesidad de infraestructura de servidor dedicada.

La información disponible sobre esta ficha es muy limitada: la model card del repositorio GGUF solo indica que se trata de cuantizaciones estáticas del modelo original de Tencent y enumera los tipos de cuantización generados. No se han publicado en la información proporcionada datos sobre arquitectura interna, contexto, licencia, idiomas ni benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reranking tipo cross-encoder, según el nombre del repositorio) |
| Parámetros totales | 2B (según el nombre del repositorio) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas generadas con quantize_version 2, output_tensor_quantised 1, convert_type hf) |

## Arquitectura y entrenamiento

No se ha proporcionado información sobre la arquitectura interna del modelo original Tencent-Yuanbao-Reranker-v1.5-2B: no consta el tipo de transformer, el mecanismo de atención, la longitud máxima de secuencia ni la composición del dataset de entrenamiento. El nombre del repositorio indica que es un reranker de 2B parámetros, lo que en la práctica implica un modelo de tipo cross-encoder que puntúa pares (consulta, documento) para reordenar resultados de recuperación.

Respecto al proceso de conversión a GGUF, la model card del repositorio de mradermacher indica que las cuantizaciones son estáticas y se generaron a partir del modelo original en formato Hugging Face (convert_type: hf), con quantize_version 2 y output_tensor_quantised 1. No se detalla si se omitió algún tensor (skip_mmproj vacío) ni el vocabulario utilizado (vocab_type vacío).

## Capacidades

- Reranking de documentos: puntuación de relevancia de pares consulta-documento para reordenar listas de candidatos.
- Integración en pipelines RAG: uso como etapa de segunda fase tras un recuperador inicial (BM25, embeddings densos o búsqueda híbrida).
- Ejecución en llama.cpp y derivados: al estar en formato GGUF, es compatible con llama.cpp, Ollama y otros motores que soportan GGUF.
- Cuantización flexible: 12 variantes de cuantización disponibles para ajustar el equilibrio entre calidad y uso de memoria.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, modo thinking): no disponible.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar, por ejemplo, 50 documentos candidatos con un recuperador vectorial, el modelo puntúa cada par (consulta, documento) y reordena los resultados para que los más relevantes lleguen al generador de lenguaje. Es adecuado porque un cross-encoder captura interacciones token a token entre consulta y documento, algo que los modelos bi-encoder no pueden hacer.
- Búsqueda empresarial sobre documentación interna: en un buscador corporativo, la primera fase recupera candidatos con BM25 o embeddings y este reranker refina el orden antes de mostrar resultados al usuario, mejorando la precisión en las primeras posiciones.
- Atención al cliente con base de conocimiento: para consultas de usuarios, el sistema recupera artículos de la base de conocimiento y el reranker selecciona los fragmentos más pertinentes antes de que un LLM redacte la respuesta, reduciendo alucinaciones por contexto irrelevante.
- Filtrado de resultados en motores de búsqueda de código: dado un problema descrito en lenguaje natural, reordenar fragmentos de código o documentación técnica recuperados para priorizar los más relevantes antes de pasarlos a un asistente de programación.
- Evaluación de relevancia en datasets de anotación: uso del modelo para pre-anotar pares consulta-documento con puntuaciones de relevancia, acelerando el etiquetado humano en la construcción de datasets de evaluación de sistemas de recuperación.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones Q4_K_M o Q5_K_M, el modelo puede ejecutarse en CPU o en GPU de consumo para prototipos y entornos de desarrollo donde no hay acceso a GPUs de centro de datos.
- Reranking multilingüe: si el modelo original soporta varios idiomas (dato no disponible en la información proporcionada), podría aplicarse a búsqueda en catálogos multilingües; esta capacidad debe verificarse en la model card del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa basada en el tamaño de 2B parámetros y las cuantizaciones listadas, Q4_K_M ocuparía del orden de 1,2-1,5 GB de pesos, Q8_0 del orden de 2-2,5 GB y F16 del orden de 4 GB, pero estos valores son estimaciones generales y no datos publicados para este modelo concreto.
- GPU recomendadas: no disponible. Por tamaño, el modelo en cuantizaciones Q4-Q5 podría ejecutarse en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090; en F16 requeriría al menos una GPU con 4-6 GB de VRAM libre. No hay datos publicados que confirmen estos requisitos.
- Cabe en consumer GPU: probablemente sí en cuantizaciones Q4_K_M y Q5_K_M, pero no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF. No consta soporte específico en vLLM o TGI para este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente en la búsqueda proporcionada para establecer una comparativa con alternativas concretas (como BGE-Reranker, Cohere Rerank o Jina Reranker). Los datos de parámetros, contexto, rendimiento y licencia de este modelo no están publicados en la información disponible, por lo que cualquier comparación numérica sería especulativa.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Tencent-Yuanbao-Reranker-v1.5-2B-GGUF | 2B (según nombre) | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Información muy escasa: la model card del repositorio GGUF no documenta arquitectura, contexto, idiomas, licencia ni benchmarks; antes de usar el modelo en producción debe consultarse la model card del modelo original de Tencent.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo original Tencent-Yuanbao-Reranker-v1.5-2B antes de desplegarlo.
- Riesgo de alucinación: no aplica en el mismo sentido que a un modelo generativo, pero un reranker puede puntuar mal documentos ambiguos o fuera de dominio; conviene validar su comportamiento con datos propios.
- Limitaciones de contexto: no se conoce la longitud máxima de secuencia; los documentos largos podrían truncarse sin que conste el límite.
- Idiomas: no se especifica qué idiomas soporta; no asumir multilingüismo sin verificar la documentación del modelo original.
- Cuantizaciones agresivas: las variantes Q2_K y Q3_K pueden degradar la precisión del ranking respecto a F16; para producción se recomienda Q5_K_M o superior salvo que la memoria sea crítica.
- Conversión de terceros: este repositorio es una cuantización no oficial realizada por mradermacher; no hay garantía de que el proceso de conversión preserve exactamente el comportamiento del modelo original.
- Sin descargas ni likes registrados en el momento de la consulta: el repositorio es muy reciente y no cuenta con validación de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tencent-Yuanbao-Reranker-v1.5-2B-GGUF
- Modelo original: https://huggingface.co/tencent/Tencent-Yuanbao-Reranker-v1.5-2B
