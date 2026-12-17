# KRLabsOrg/lettucedect-ultrabert-380m

## Resumen

`lettucedect-ultrabert-380m` es un detector de alucinaciones a nivel de span desarrollado por KRLabsOrg, construido sobre el encoder inglés de contexto largo UltraBERT-380M (377,5 millones de parámetros). Dado un contexto (documentos recuperados, código o salida de una herramienta), una petición del usuario y una respuesta generada, etiqueta cada token de la respuesta como soportado o no soportado y devuelve los fragmentos concretos que el contexto no respalda, con offsets de caracteres.

El modelo resuelve un problema específico de los sistemas RAG y de los agentes de código: verificar de forma rápida y precisa si una respuesta está fundamentada en las fuentes proporcionadas. A diferencia de los jueces basados en LLM generativos, es un clasificador de tokens de una sola pasada de encoder, sin decodificación, lo que permite procesar grandes volúmenes de respuestas registradas en una sola GPU.

Es relevante ahora porque la versión v2 de LettuceDetect amplía la detección más allá de la prosa RAG hacia respuestas de agentes de código y salidas de herramientas, y este modelo reporta los mejores resultados de la familia LettuceDetect en el benchmark unificado de 10.698 filas, por encima del modelo generativo de 2B `lettucedect-v2-qwen-2b` y del encoder `lettucedect-v2-mmbert-base`. Está orientado principalmente al inglés, con evaluación multilingüe parcial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (UltraBERT-380M), clasificador binario de tokens |
| Parametros totales | 377.539.586 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, es, ca, zh, it, hi, fi, eu, fa, cs, sv, ar, fr, de (orientado principalmente al inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 380M de parámetros (UltraBERT-380M, de dmis-lab) adaptado como clasificador binario a nivel de token: cada token de la respuesta recibe la etiqueta 0 (soportado) o 1 (no soportado). No hay generación de texto ni categorización del tipo de alucinación; la salida son spans binarios con offsets de caracteres. Una única pasada de encoder procesa entradas de hasta 32.768 tokens, lo que permite leer contextos largos completos sin trocearlos.

El entrenamiento parte de la receta de LettuceDetect v1 (originalmente entrenada sobre RAGTruth, datos de prosa RAG) y se aplica sobre UltraBERT-380M usando el benchmark público LettuceDetect v2, que cubre respuestas RAG, respuestas de agentes de código, salida de herramientas, extractos de papers de ACL, Wikipedia, READMEs, RAGTruth y PsiloQA en 14 idiomas. Los conjuntos de datos asociados son `KRLabsOrg/lettucedect-code-hallucination` y `KRLabsOrg/lettucedect-prose-hallucination`. Además, las predicciones de este modelo se usaron como objetivos de entrenamiento (destilación) para los spans de alucinación de los modelos de auditoría de la misma familia.

## Capacidades

- Detección de spans de alucinación en prosa, código y salida de herramientas en un único modelo.
- Clasificación binaria a nivel de token con offsets de caracteres (inicio y fin de cada span).
- Verificación de respuestas RAG frente a los documentos recuperados.
- Revisión de respuestas de agentes de código frente al código proporcionado.
- Verificación de resúmenes de agentes frente a la salida de herramientas o comandos.
- Procesamiento de entradas largas de hasta 32.768 tokens en una sola pasada.
- Evaluación multilingüe parcial (PsiloQA en 14 idiomas), aunque el modelo es inglés primero.
- No soporta tool calling, function calling, generación de texto ni modo de razonamiento, al ser un clasificador de tokens.

## Casos de uso

- Verificación de respuestas RAG: se envían las pasajes recuperados, la pregunta y la respuesta; el modelo devuelve los spans de la respuesta que los pasajes no respaldan, lo que permite filtrar o marcar respuestas antes de mostrarlas al usuario.
- Revisión de agentes de código: se envía la respuesta del agente sobre un repositorio junto con el código que se le dio; el modelo marca las afirmaciones sobre el código que este no respalda, útil en pipelines de revisión automatizada de pull requests o informes de agentes.
- Verificación de salida de herramientas: se envía la salida de un comando o herramienta y el resumen que el agente hace de ella; el modelo señala las partes del resumen no soportadas por la salida, reduciendo errores en flujos de automatización.
- Cribado a gran escala de respuestas registradas: con una sola GPU se pueden procesar miles de respuestas para localizar las que contienen spans no soportados antes de una revisión manual más costosa; en una A40 el conjunto de test completo de 10.698 filas se puntúa en 340 s (31,5 ejemplos/s).
- Auditoría de calidad de sistemas de preguntas y respuestas sobre documentación: el contexto largo de 32.768 tokens permite verificar respuestas que citan documentos extensos o múltiples pasajes sin truncar.
- Monitorización en producción de asistentes con RAG: integrado como paso de post-procesado, marca respuestas potencialmente alucinadas en tiempo real con coste de una pasada de encoder, sin la latencia de un juez generativo.
- Evaluación comparativa de modelos generadores: sirve como métrica automática de fidelidad al contexto para comparar pipelines RAG o configuraciones de recuperación.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| LettuceDetect v2 test set (10.698 filas) | span-F1 | 0,703 |
| LettuceDetect v2 test set (10.698 filas) | example-F1 | 0,918 |
| LettuceDetect v2 test set (10.698 filas) | IoU | 0,743 |
| Respuestas de agentes de código | span-F1 / example-F1 | 0,643 / 0,856 |
| Salida de herramientas | span-F1 | 0,747 |
| Extractos de papers ACL | span-F1 | 0,767 |
| Wikipedia | span-F1 | 0,832 |
| RAGTruth | span-F1 / example-F1 | 0,617 / 82,3 |

Comparaciones reportadas en la model card: en el test set unificado, `lettucedect-v2-qwen-2b` obtiene 0,689 de span-F1 y `lettucedect-v2-mmbert-base` 0,642 (frente a 0,703 de este modelo). En respuestas de agentes de código, el modelo generativo de 2B reporta 0,602 / 0,835 frente a 0,643 / 0,856 de este modelo. En RAGTruth, Qwen-2B obtiene 81,8 de example-F1 y 0,574 de span-F1, y LettuceDetect-large v1 79,2 de example-F1. Los modelos de auditoría de la misma familia reportan 68,01 / 73,11 / 74,14 de span-F1 (×100) en el mismo test set, pero se puntuaron por separado y no forman una comparación directa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 377,5 millones de parámetros en fp32 los pesos ocupan aproximadamente 1,5 GB, y en fp16/bf16 alrededor de 0,75 GB, más el coste de activaciones para entradas de hasta 32.768 tokens.
- GPU recomendadas: la model card reporta tiempos sobre una A40 (340 s para el test set completo de 10.698 filas, 31,5 ejemplos/s). No se especifican otras GPU.
- Cabida en GPU de consumo: no disponible de forma explícita; por tamaño de pesos (menos de 2 GB en fp32) es previsible que quepa en GPU de consumo con suficiente memoria para la longitud de contexto, aunque no hay datos publicados.
- Opciones de despliegue: librería transformers con código personalizado (`custom_code`), pipeline `token-classification` y API `lettucedetect`; compatible con endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 31,5 ejemplos/s en una A40 con la API `lettucedetect` sobre el test set de 10.698 filas.

## Comparativa con modelos similares

| Modelo | Tipo / parametros | Contexto | span-F1 (test v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lettucedect-ultrabert-380m | Encoder, 380M | 32.768 tokens | 0,703 | Apache 2.0 | Hugging Face (KRLabsOrg) |
| lettucedect-v2-qwen-2b | Generativo, 2B | No disponible | 0,689 (reportado) | No disponible | Hugging Face (KRLabsOrg) |
| lettucedect-v2-mmbert-base | Encoder | No disponible | 0,642 (reportado) | No disponible | Hugging Face (KRLabsOrg) |
| audit-small | Modelo de auditoría multiuso | No disponible | 68,01 (×100, puntuación separada) | No disponible | Hugging Face (KRLabsOrg) |

## Limitaciones y advertencias

- Orientado principalmente al inglés: aunque declara 14 idiomas, la model card indica que es inglés primero y remite a una tabla por idioma para el rendimiento multilingüe.
- Etiquetado binario: no distingue tipos de alucinación (por ejemplo, contradicción frente a invención); solo marca soportado o no soportado.
- Solo spans: no genera explicaciones ni texto; la salida son offsets de caracteres.
- Riesgo de falsos positivos y negativos inherente a un clasificador de tokens; no se reportan tasas de error específicas por dominio.
- La comparación con los modelos de auditoría de la familia no es directa, ya que se puntuaron por separado y este modelo no aparece en sus tablas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Requiere `custom_code` en transformers, lo que implica confiar en código remoto del repositorio al cargar el modelo.
- No se han publicado datos de cuantización ni de despliegue en GPU de consumo, por lo que el rendimiento en entornos de bajos recursos no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KRLabsOrg/lettucedect-ultrabert-380m
- Modelo de auditoría relacionado: https://huggingface.co/KRLabsOrg/audit-small
- Dataset de alucinaciones en código: https://huggingface.co/datasets/KRLabsOrg/lettucedect-code-hallucination
- Dataset de alucinaciones en prosa: https://huggingface.co/datasets/KRLabsOrg/lettucedect-prose-hallucination
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Paper (arXiv:2607.00895): https://arxiv.org/abs/2607.00895
- Paper (arXiv:2502.17125): https://arxiv.org/abs/2502.17125
