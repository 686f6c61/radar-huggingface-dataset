# guosss/CIPO-Qwen3.5-4B

## Resumen

CIPO-Qwen3.5-4B es un ajuste fino del modelo multimodal Qwen3.5-4B publicado por el usuario guosss en Hugging Face. El checkpoint incorpora el entrenamiento CIPO (Contextual Information Policy Optimization), una variante de aprendizaje por refuerzo orientada a tareas de busqueda y respuesta a preguntas con recuperacion de evidencia. El modelo conserva los componentes de vision y el procesador del modelo base, aunque la evaluacion reportada se centra exclusivamente en texto.

El modelo resuelve el problema de la busqueda multi-turno con recuperacion: en lugar de responder directamente, el modelo ejecuta llamadas a la herramienta `web_search`, recibe pasajes recuperados y decide la siguiente accion en funcion de la evidencia obtenida. CIPO combina una recompensa de coincidencia exacta con una asignacion de credito por turno basada en como la evidencia recuperada afecta a la accion siguiente, usando la variante local acotada.

Con 4.539.265.536 parametros y un repositorio de 9,1 GB en safetensors, es un modelo de tamano medio apto para despliegue en una sola GPU. El checkpoint corresponde al paso 200 de entrenamiento y omite la cabeza opcional de prediccion multi-token (MTP) del modelo base, por lo que debe usarse decodificacion autorregresiva estandar. La relevancia actual radica en que demuestra un pipeline completo de RL para agentes de busqueda sobre un modelo base abierto con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.5-4B), con componentes de vision y procesador |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo usa BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de los pesos originales de Qwen3.5-4B y conserva su arquitectura multimodal, incluyendo los componentes de vision y el procesador. El ajuste fino se realizo con CIPO (Contextual Information Policy Optimization), que combina una recompensa de resultado por coincidencia exacta con credito a nivel de turno basado en el efecto de la evidencia recuperada sobre la accion siguiente. Se uso la variante local acotada del metodo.

El entrenamiento duro 200 iteraciones con 191 actualizaciones del optimizador; nueve iteraciones omitieron la actualizacion porque la norma del gradiente no era finita. El conjunto de entrenamiento contiene 80.000 preguntas de Natural Questions, TriviaQA y 2WikiMultiHopQA. El paso 200 fue el checkpoint con mayor F1 macro sobre el split de seleccion dev875. El checkpoint omite la cabeza opcional de prediccion multi-token (MTP) del modelo base, por lo que se debe emplear decodificacion autorregresiva estandar.

## Capacidades

- Generacion de texto y respuesta a preguntas cortas, con salida final marcada en etiquetas answer.
- Busqueda multi-turno mediante llamadas a la herramienta `web_search` y consumo de pasajes recuperados.
- Razonamiento sobre evidencia recuperada para decidir la siguiente accion (politica entrenada con CIPO).
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text), aunque la evaluacion reportada es solo de texto.
- Soporte de plantilla de chat con control de modo thinking (parametro `enable_thinking`).
- Capacidades multilingues: no disponible.
- Soporte de agentes multi-paso: si, dentro del bucle de busqueda evaluado (GrepSeek).

## Casos de uso

- Busqueda aumentada con recuperacion en produccion: el modelo puede integrarse en un bucle de agente que ejecuta `web_search`, recibe pasajes y emite una respuesta corta, usando un recuperador como `intfloat/e5-base-v2` sobre un indice de Wikipedia o corpus propio.
- Respuesta a preguntas de dominio cerrado: con un indice congelado de documentacion interna, el modelo formula busquedas y sintetiza respuestas breves verificables, adecuado por su entrenamiento especifico en QA con evidencia.
- Asistente de investigacion multi-hop: para preguntas que requieren encadenar varias busquedas (tipo HotpotQA o 2WikiMultiHopQA), el credito por turno de CIPO favorece el uso iterativo de la herramienta.
- Extraccion de respuestas para pipelines de datos: la salida en etiquetas answer facilita el parseo automatico y la integracion en sistemas de enriquecimiento de datos.
- Evaluacion de recuperadores: al fijar el modelo y variar el retriever o el indice, sirve como banco de pruebas para medir como afecta la calidad de la evidencia a la respuesta final.
- Prototipado de agentes con tool calling: el ejemplo de carga en transformers con `AutoModelForImageTextToText` permite desplegar el modelo en una sola GPU CUDA con BF16 para experimentacion.
- Moderacion de respuestas factuales: la combinacion de recompensa exacta y evidencia puede usarse para filtrar respuestas no respaldadas por el corpus recuperado.

## Benchmarks y rendimiento

Resultados sobre dev875 (125 ejemplos por benchmark), F1 por conjunto, decodificacion greedy con limite de 512 tokens de respuesta, bucle de busqueda con GrepSeek, recuperador `intfloat/e5-base-v2` e indice de Wikipedia congelado:

| Benchmark | F1 |
|---|---:|
| Natural Questions (NQ) | 0,494638 |
| TriviaQA (TQ) | 0,755994 |
| HotpotQA | 0,570752 |
| 2WikiMultiHopQA | 0,583221 |
| MuSiQue | 0,403864 |
| Bamboogle | 0,658952 |
| PopQA | 0,572305 |
| Macro F1 | 0,577104 |

Coincidencia exacta macro: 0,486857. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 4,54 mil millones de parametros, en BF16 requiere aproximadamente 9 GB solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits rondaria 5-6 GB y en 4 bits unos 3-4 GB (estimacion, no confirmada por el autor).
- GPU recomendadas: A100 o H100 para el bucle de busqueda con contexto largo; RTX 4090 (24 GB) suficiente en BF16 para generacion local.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en BF16 y en tarjetas de 8 GB con cuantizacion (estimacion).
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForImageTextToText` y `AutoProcessor`), vLLM y TGI previsiblemente compatibles al ser arquitectura Qwen; llama.cpp y Ollama no confirmados para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CIPO-Qwen3.5-4B | 4,54 B | no disponible | RL para busqueda y QA con evidencia | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4 B aprox. | no disponible | Modelo multimodal general | Apache 2.0 | Hugging Face |
| Alternativas de QA con recuperacion de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint omite la cabeza MTP del modelo base; usar decodificacion autorregresiva estandar, no especulativa.
- La evaluacion reportada cubre solo texto; el rendimiento en tareas de vision no esta documentado.
- El bucle de busqueda requiere un recuperador externo y un runner de herramientas; el paquete solo contiene pesos y ficheros de preprocesamiento.
- Resultados medidos sobre dev875 con 125 ejemplos por benchmark, muestra pequena; la varianza puede ser alta.
- El rendimiento en MuSiQue (F1 0,403864) es notablemente inferior al resto, lo que sugiere dificultades en preguntas multi-hop complejas.
- Nueve iteraciones de entrenamiento se descartaron por gradientes no finitos; posible inestabilidad residual del ajuste.
- Riesgo de alucinacion: aunque entrenado para basarse en evidencia, no hay garantia de que la respuesta final este respaldada por los pasajes recuperados.
- Idiomas soportados no documentados; asumir comportamiento del modelo base sin confirmacion.
- Licencia Apache 2.0 heredada de Qwen3.5-4B; revisar LICENSE y NOTICE del repositorio para terminos upstream y cambios del checkpoint.
- Sin descargas ni likes en el momento de la consulta; modelo sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/guosss/CIPO-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Recuperador usado en evaluacion: https://huggingface.co/intfloat/e5-base-v2
- LICENSE del repositorio: https://huggingface.co/guosss/CIPO-Qwen3.5-4B/blob/main/LICENSE
- NOTICE del repositorio: https://huggingface.co/guosss/CIPO-Qwen3.5-4B/blob/main/NOTICE
