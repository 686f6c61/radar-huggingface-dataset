# elrashid/Qwen2.5-7B-Instruct-HQQ-3bit

## Resumen

Qwen2.5-7B-Instruct-HQQ-3bit es una versión cuantizada a 3 bits del modelo Qwen2.5-7B-Instruct, publicada por el usuario elrashid en Hugging Face. La cuantización se ha realizado con la herramienta HQQ (Half-Quadratic Quantization) en su versión 0.2.8.post1, con un tamaño de grupo de 64 y aritmética en bfloat16. El resultado es un checkpoint de aproximadamente 5,2 GB que reproduce el comportamiento del modelo original con una huella de memoria notablemente reducida, pensado para escenarios donde el espacio en VRAM o en disco es limitado.

El modelo base, desarrollado por Alibaba Cloud (equipo Qwen), es un transformer denso de 7 mil millones de parámetros con 128 000 tokens de contexto, entrenado para instrucciones y conversación multilingüe. Esta variante cuantizada no introduce cambios arquitectónicos: es una copia de los pesos originales transformados por HQQ, lo que permite cargarla con la librería HQQ y transformers en lugar de los pesos en bfloat16.

La relevancia de esta ficha es doble: por un lado, documenta una opción de despliegue de bajo coste para Qwen2.5-7B-Instruct; por otro, advierte de que se trata de un artefacto de cuantización sin benchmarks publicados ni validación independiente, por lo que su uso en producción debe ir precedido de una evaluación propia. La licencia Apache 2.0 del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), cuantizado con HQQ |
| Parametros totales | 7 000 millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | 3 bits con HQQ, group size 64, aritmética en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base es multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint HQQ guardado (compatible con transformers y la librería hqq); no se indica GGUF |
| Tamano del repositorio | 5,2 GB |
| Herramienta de cuantizacion | hqq 0.2.8.post1, torch 2.13.0, transformers 5.20.2 |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con atención por grupos (GQA), activaciones SwiGLU y normalización RMSNorm, entrenado por Alibaba Cloud sobre un corpus multilingüe de varios billones de tokens y posteriormente alineado con instrucciones mediante SFT y optimización de preferencias. Esta información corresponde al modelo base; la model card de esta variante no detalla el dataset ni el proceso de alineación.

La innovación de esta publicación es exclusivamente la cuantización. HQQ es un método de cuantización post-entrenamiento que minimiza una pérdida half-quadratic para aproximar los pesos originales sin necesidad de datos de calibración, lo que permite comprimir a 3 bits con un tamaño de grupo de 64. Según la model card, la cuantización se realiza en memoria en cada carga a partir del modelo fuente y los archivos publicados son una copia guardada de los pesos resultantes; el mismo proceso puede reproducirse con la misma herramienta y ajustes. No se documenta ningún entrenamiento adicional, destilación ni decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Qwen2.5-7B-Instruct.
- Generación y explicación de código en múltiples lenguajes, así como resolución de problemas matemáticos.
- Soporte de tool calling y function calling, según las capacidades del modelo base.
- Conversaciones multi-turno con ventanas de contexto de hasta 128 000 tokens.
- Capacidades multilingües del modelo original (la model card de esta variante no especifica la lista de idiomas).
- Modo instructivo: responde a instrucciones y sigue formatos de chat definidos por la plantilla de Qwen2.5.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en esta variante.

## Casos de uso

- Despliegue en GPU de gama media: con 3 bits y 5,2 GB de pesos, el modelo puede cargarse en tarjetas con 8-12 GB de VRAM, lo que permite ejecutar un modelo de 7B instructivo en hardware consumer.
- Asistente de código en local: generación y revisión de fragmentos de código en entornos de desarrollo sin conexión, aprovechando la ventana de contexto para incluir varios archivos.
- Procesamiento de documentos largos: resumen y extracción de información de contratos o informes de hasta 128 000 tokens, útil en pipelines de back office.
- Chatbot de atención al cliente: conversaciones multi-turno con contexto amplio para mantener el historial de la sesión y consultar bases de conocimiento.
- Prototipado rápido de agentes: integración con frameworks de tool calling para tareas de automatización de bajo coste antes de escalar a modelos mayores.
- Evaluación comparativa de cuantizaciones: servir como referencia para medir la degradación de calidad de HQQ a 3 bits frente a otros métodos (GPTQ, AWQ, GGUF) sobre el mismo modelo base.
- Inferencia en entornos con restricciones de memoria: servidores sin GPU dedicada de gran capacidad o instancias cloud económicas donde el ahorro de VRAM es prioritario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad, latencia ni throughput para esta variante cuantizada, ni comparaciones con el modelo base en bfloat16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB solo para los pesos en 3 bits; hay que sumar la memoria de activaciones y caché KV, que crece con la longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10, L4, A100 y H100. En GPUs de 8 GB puede ser ajustado según la longitud de contexto.
- Cabe en GPU consumer: sí, en modelos con 8 GB o más de VRAM para contextos moderados.
- Opciones de despliegue: carga con transformers y la librería hqq (versión 0.2.8.post1 o compatible); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este formato de checkpoint.
- Latencia y throughput estimados: no disponibles. La model card no proporciona mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/Qwen2.5-7B-Instruct-HQQ-3bit | 7B | 128 000 | 3 bits HQQ | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7B | 128 000 | bfloat16 | Apache 2.0 | Hugging Face |
| Variantes GGUF de Qwen2.5-7B-Instruct (p. ej. Q4_K_M) | 7B | 128 000 | 4 bits GGUF | Apache 2.0 | Hugging Face |
| Variantes GPTQ/AWQ de Qwen2.5-7B-Instruct | 7B | 128 000 | 4 bits GPTQ/AWQ | Apache 2.0 | Hugging Face |

La comparación de rendimiento entre estas variantes no está disponible en la información proporcionada; no se han publicado métricas para esta cuantización concreta.

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad: se desconoce la degradación respecto al modelo base en bfloat16, especialmente en razonamiento y matemáticas, donde la cuantización a 3 bits suele ser más sensible.
- El repositorio no registra descargas ni likes, y la model card es mínima; no hay validación independiente de la comunidad.
- La cuantización HQQ requiere cargar la librería hqq y una versión concreta de transformers; la compatibilidad con otras herramientas de inferencia no está garantizada.
- El uso de 3 bits con group size 64 puede introducir artefactos en tareas de precisión, como cálculo numérico o generación de código con APIs estrictas.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y debe verificarse cualquier restricción adicional de Qwen2.5.
- La model card no especifica los idiomas soportados en esta variante; conviene validar el comportamiento multilingüe antes de usarla en producción.
- No se documentan sesgos específicos de esta cuantización; los sesgos del modelo base siguen presentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elrashid/Qwen2.5-7B-Instruct-HQQ-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Librería HQQ: https://github.com/mobiusml/hqq
- Documentación de Qwen2.5: https://qwen.readthedocs.io/
