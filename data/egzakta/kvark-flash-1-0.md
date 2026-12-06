# Egzakta/Kvark-Flash-1.0

## Resumen

KVARK Flash 1.0 es un "serving recipe" (receta de servicio) publicado por Egzakta AI Lab, no un modelo de pesos. Se trata de un proxy compatible con la API de OpenAI que se coloca delante de DeepSeek V4.1-Flash-1017 sin modificar sus pesos, y que ajusta por petición cuánto puede "pensar" el modelo subyacente y qué instrucciones recibe antes de empezar a responder. El objetivo es reducir el coste de razonamiento (tokens de pensamiento) manteniendo la precisión dentro de unos márgenes controlados.

El repositorio no contiene pesos: los pesos reales son los del modelo original de DeepSeek. La receta añade un enrutador basado en reglas (sin llamadas a modelo) que selecciona un perfil según las herramientas y el texto de la petición, aplica límites de pensamiento (budget forcing), reglas de parada para trabajo documental y protecciones para el uso de herramientas. Según el autor, en su conjunto de benchmarks público consume entre un 30 % y un 50 % menos de tokens de razonamiento que la configuración por defecto de DeepSeek, con una precisión que se mantiene dentro de 2,5 puntos en 4x H100 y 3,5 puntos en 2x DGX Spark.

Es relevante ahora porque aborda un problema práctico de despliegue: el coste y la latencia de los modelos de razonamiento en producción local y soberana. En lugar de entrenar un modelo nuevo, propone una capa de orquestación reproducible y auditable (con dataset de evaluaciones publicado) para controlar el esfuerzo de razonamiento por tipo de tarea.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene pesos; es un proxy sobre DeepSeek V4.1-Flash-1017) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (la receta fija un tope de pensamiento de 65.536 tokens en las evaluaciones) |
| Tipos de cuantización | La receta no define cuantizaciones propias; en 2x DGX Spark se usó una cuantización EXL3 de 2,9 bpw de terceros (Mia-AiLab) |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica (no hay pesos en el repositorio; el repo ocupa 0,0 GB) |

## Arquitectura y entrenamiento

No hay entrenamiento asociado a este repositorio. KVARK Flash 1.0 es una capa de servicio: un proxy pequeño compatible con OpenAI que intercepta cada petición y decide, mediante un enrutador de reglas, qué perfil aplicar al modelo subyacente DeepSeek V4.1-Flash-1017. Los perfiles disponibles son `general`, `code`, `docs` y `plan` (con variantes `-spark` para DGX Spark), y cada uno define un nivel de esfuerzo de razonamiento, un tope de tokens de pensamiento y, en su caso, reglas adicionales.

Las innovaciones técnicas de la receta son: asignación de esfuerzo de razonamiento por tipo de tarea (menor para chat, matemáticas, ciencia y código; mayor para planificación larga); un enrutador que infiere el perfil a partir de las herramientas y el texto de la petición; budget forcing para código que cierra el pensamiento tras 28.672 tokens y obliga a responder; una regla de parada para trabajo documental que responde `NOT IN DOCUMENTS` tras tres búsquedas sin página de apoyo; y un guard de límite de llamadas a herramientas que elimina texto residual de tool-call y, si no queda respuesta, pide una respuesta final. Un `reasoning_effort` enviado por el cliente siempre prevalece sobre el perfil.

## Capacidades

- Generación de texto y razonamiento con control del esfuerzo de pensamiento por petición.
- Enrutado automático por perfil según herramientas y texto de la petición.
- Perfil de código con budget forcing (cierre del pensamiento a los 28.672 tokens).
- Perfil documental con regla de parada y respuesta `NOT IN DOCUMENTS`.
- Soporte de tool calling y function calling (hereda las capacidades del modelo subyacente; la receta añade protecciones).
- Compatibilidad con la API de OpenAI, incluyendo paso directo de nombres de modelo desconocidos a DeepSeek.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento (thinking) con topes configurables y tope global de 65.536 tokens en las evaluaciones.

## Casos de uso

- Despliegue local soberano: organizaciones que necesitan ejecutar un modelo de razonamiento en infraestructura propia (on-prem) pueden usar la receta para reducir el coste de inferencia sin cambiar los pesos ni el motor.
- Atención al cliente automatizada: el perfil `general` con esfuerzo bajo reduce tokens de pensamiento en conversaciones multi-turno donde no se requiere razonamiento profundo.
- Asistentes de código en producción: el perfil `code` con budget forcing evita que el modelo se extienda indefinidamente en tareas de generación o edición de código, acotando latencia y coste.
- Sistemas RAG documentales: el perfil `docs` con regla de parada evita respuestas inventadas cuando la recuperación no encuentra páginas de apoyo, devolviendo `NOT IN DOCUMENTS`.
- Agentes con límite de llamadas a herramientas: el guard de tool-cap limpia texto residual y fuerza una respuesta final cuando la aplicación ya no permite más llamadas.
- Planificación de tareas largas: el perfil `plan` (invocado por nombre) eleva el esfuerzo de razonamiento para tareas de planificación que lo requieren.
- Evaluación y benchmarking reproducible: el dataset público de respuestas permite auditar el comportamiento de la receta frente a la configuración por defecto de DeepSeek.

## Benchmarks y rendimiento

Resultados publicados por el autor en 4x H100 (KVARK Flash menos DeepSeek; intervalos del 95 % por bootstrap emparejado). "DeepSeek" es el mismo motor sin `reasoning_effort` fijado.

| Benchmark | KVARK Flash | DeepSeek | Diferencia | Tokens de razonamiento | Velocidad |
|---|---|---|---|---|---|
| GPQA Diamond | 91,2 | 89,6 | −1,5 [−3,5; +0,4] | −49 % | 1,5× |
| AIME 2026 | 95,8 | 98,3 | +2,5 [0,0; +6,7] | −29 % | 1,6× |
| HMMT | 97,2 | 94,8 | −2,4 [−4,8; −0,4] | −30 % | 1,4× |
| IFEval | 94,8 | 95,0 | +0,2 [−1,7; +2,0] | −35 % | 1,4× |
| LiveCodeBench | 90,7 | 92,0 | +1,3 [−1,3; +4,0] | −41 % | 1,7× |
| MMLU-Pro | 88,3 | 88,3 | 0,0 [−1,2; +1,1] | −34 % | 1,5× |
| FRAMES | 69,5 | 69,1 | −0,5 [−1,9; +1,0] | −38 % | 1,4× |

En 2x DGX Spark la precisión se mantiene dentro de 3,5 puntos; la mayor caída es AIME (−3,3, no significativa). Las mayores caídas en H100 son HMMT (−2,4, límite de significación) y AIME en Spark.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada (depende de los pesos de DeepSeek V4.1-Flash-1017 y de la cuantización elegida).
- GPU evaluadas: 4x H100 (SGLang) y 2x DGX Spark (TensorFold con cuantización EXL3 de 2,9 bpw de Mia-AiLab).
- ¿Cabe en GPU de consumo? No disponible; la receta no documenta configuraciones de consumo.
- Opciones de despliegue: SGLang (H100) y TensorFold (DGX Spark); el proxy es compatible con la API de OpenAI.
- Latencia y throughput: el autor reporta aceleraciones de 1,4× a 1,7× frente a DeepSeek por defecto según benchmark; no se detallan valores absolutos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Pesos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KVARK Flash 1.0 | Receta de servicio (proxy) | No incluye | No disponible | Apache 2.0 | Hugging Face |
| DeepSeek V4.1-Flash-1017 | Modelo de razonamiento | Sí | No disponible | No disponible en la información | Hugging Face |
| DeepSeek V4.1-Flash-1017 EXL3 2,9 bpw (Mia-AiLab) | Cuantización de terceros | Sí | No disponible | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: requiere descargar DeepSeek V4.1-Flash-1017 por separado.
- El enrutador es solo de reglas; una aplicación que envía herramientas de código siempre recibe el perfil `code`, incluso para preguntas que no lo necesitan. Los agentes que mezclan herramientas deben llamar a un perfil por nombre.
- La precisión puede degradarse hasta 2,5 puntos en H100 y 3,5 puntos en Spark; HMMT en H100 (−2,4) está en el límite de significación.
- Idioma limitado al inglés según la model card.
- Riesgo de alucinación: la regla `NOT IN DOCUMENTS` mitiga, pero no elimina, respuestas sin apoyo documental.
- La cuantización EXL3 usada en Spark es de terceros (Mia-AiLab) y no forma parte de la receta.
- Licencia Apache 2.0 para la receta; las condiciones de los pesos subyacentes de DeepSeek deben verificarse por separado.
- Solo 91 descargas y 1 like en el momento de la consulta: ecosistema y validación externa muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Egzakta/Kvark-Flash-1.0
- Pesos originales: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Cuantización EXL3 2,9 bpw (Mia-AiLab): https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1-2.9-bpw
- Dataset de evaluaciones: https://huggingface.co/datasets/Egzakta/kvark-flash-1.0-evals
