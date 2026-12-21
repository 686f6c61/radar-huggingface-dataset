# DEVHarshita/OrderPatch-AI

## Resumen

OrderPatch AI es un adaptador LoRA publicado por DEVHarshita sobre el modelo base Qwen/Qwen3.5-2B. Su tarea es interpretar una corrección en hindi o hinglish sobre un pedido de restaurante ya existente y devolver un único objeto JSON con los campos `action`, `item` y `qty`, donde las acciones posibles son SET, KEEP y CLARIFY. El objetivo es resolver la ambigüedad típica de las correcciones coloquiales: por ejemplo, "teen chai aur bhejna" sobre un carrito con dos chais significa cinco en total, no tres adicionales.

El adaptador se entrenó con instrucciones sintéticas (1.200 pares prompt-completion, sin datos reales de clientes) y está pensado para integrarse en una aplicación que confirme y aplique el cambio propuesto, no para ejecutarlo directamente. Es relevante ahora porque demuestra un patrón de ajuste muy específico (structured output en un dominio acotado con mezcla de escrituras devanagari y latina) sobre un modelo pequeño de 2B, con un adaptador de apenas 21,8 millones de parámetros y 0,2 GB de peso en disco.

La ficha se basa únicamente en la información publicada en la model card; no hay datos verificados del adaptador tras el ajuste ni benchmarks comparativos con otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-2B; el código de carga usa la clase `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 21.823.488 parámetros del adaptador LoRA (el modelo base es de 2B; parámetros exactos del base no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo usa bfloat16 o float16) |
| Idiomas soportados | Hindi (devanagari), hindi romanizado e inglés; mezcla hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA en formato PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-2B mediante LoRA con rango 32 y alpha 64. El entrenamiento se realizó con el recetario Adaption AutoScientist, que seleccionó ajuste por instrucciones con LoRA; el proveedor registra en la configuración original `togethercomputer/Qwen3.5-2B` como base, aunque la revisión exacta de ese checkpoint no se conoce. La ejecución completó 72 pasos durante 3 épocas. El código de ejemplo requiere Transformers 5.3 o superior, PEFT, Accelerate y safetensors, y usa la arquitectura condicional completa para que coincidan los nombres de capas del adaptador con el modelo base.

El conjunto de datos es sintético y contiene 1.200 pares prompt-completion con peticiones en devanagari, hindi romanizado y escritura mixta. Las etiquetas se reparten en 600 ejemplos SET, 400 CLARIFY y 200 KEEP. No se usaron pedidos reales de clientes. Adaption Adaptive Data puntuó el texto fuente con 8,0/10 y el texto adaptado con 8,8/10 (se trata de una puntuación de calidad del dataset, no de rendimiento del modelo). El dashboard del proveedor informa de una mejora del 87,4 %, pero esa cifra no está respaldada por el benchmark independiente de 24 casos que aparece en la model card. La inferencia recomendada desactiva el modo de razonamiento (`enable_thinking=False`), usa decodificación greedy con `max_new_tokens=80` y solo acepta entradas de texto.

## Capacidades

- Generación de texto con salida estructurada en un único objeto JSON con claves `action`, `item` y `qty`.
- Clasificación en tres acciones: SET (fijar cantidad final, 0 para eliminar), KEEP (sin cambios explícitos o cantidad ya igual) y CLARIFY (objetivo ambiguo, cantidad ausente, decremento imposible, artículo inexistente o múltiples ediciones).
- Interpretación de correcciones en hindi devanagari, hindi romanizado e hinglish mezclado.
- Resolución de referencias anafóricas dentro de un pedido dado, eligiendo la última corrección clara al mismo artículo.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso fuera del formato JSON pedido.
- Capacidad multilingüe limitada a los idiomas declarados (hi y en); no hay evaluación en otros idiomas.

## Casos de uso

- Atención al cliente en pedidos de comida a domicilio: el modelo recibe el carrito actual en JSON y una corrección coloquial del cliente, y devuelve la edición propuesta para que la app muestre una confirmación antes de aplicarla. Es adecuado porque su salida es un JSON con acción tipada y la aplicación controla la escritura final.
- Chatbots de pedidos por WhatsApp en India: permite interpretar mensajes como "चाय हटा दो" o "teen chai aur bhejna" sin obligar al usuario a cambiar de idioma ni a usar comandos estructurados, manteniendo la interfaz conversacional.
- Integración en POS de restaurante: un camarero dicta una corrección en hinglish y el sistema propone el cambio de cantidad; el modelo devuelve SET con la cantidad final, evitando errores de suma acumulativa.
- Detección de ambigüedad antes de aplicar cambios: cuando el cliente dice "teen aur bhejna" con varios artículos en el carrito, el modelo devuelve CLARIFY y la aplicación puede preguntar al usuario qué artículo quiere modificar.
- Evaluación de canal de voz con transcripción previa: aunque el modelo no procesa audio, puede colocarse detrás de un ASR que entregue texto en hindi o hinglish y normalizar la intención en JSON antes de tocar el pedido.
- Generación de datos etiquetados para entrenar otros modelos: el adaptador puede servir como anotador de correcciones de pedidos en un pipeline de aumento de datos, produciendo pares (edición, acción, artículo, cantidad) consistentes con las reglas del dominio.
- Pruebas de regresión de sistemas de pedidos: se puede usar como oráculo sintético para validar que un motor de reglas produce la misma acción que el modelo ante un conjunto de ediciones conocidas.

## Benchmarks y rendimiento

Los únicos resultados publicados corresponden al modelo base Qwen3.5-2B antes del ajuste, sobre un conjunto sintético de 24 casos (12 SET, 6 KEEP, 6 CLARIFY) sin solapamiento exacto con el entrenamiento, con decodificación greedy, modo de razonamiento desactivado y límite de 80 tokens nuevos.

| Metrica | Respuestas en bruto | Tras eliminar solo las vallas Markdown |
|---|---:|---:|
| Un único objeto JSON con claves únicas | 0/24 | 22/24 |
| Campos requeridos y valores válidos | 0/24 | 2/24 |
| Acción correcta | 0/24 | 9/24 |
| Acción, artículo y cantidad correctos | 0/24 | 1/24 |

Todas las respuestas del baseline incluían vallas Markdown, lo que un consumidor JSON estricto rechaza. La segunda columna aísla ese problema de formato eliminando únicamente las vallas. La coincidencia exacta ignora el orden de claves y los espacios. Los resultados del adaptador ajustado no se han verificado todavía en la model card; el 87,4 % que reporta el dashboard del proveedor no equivale a exactitud en este benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un modelo base de 2B en bfloat16 o float16 y un adaptador de 21,8 M de parámetros, el peso completo ronda los 4-5 GB en GPU, aunque el dato no está publicado.
- GPU recomendadas: no disponibles; el ejemplo de carga ejecuta el modelo en CUDA sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el tamaño del modelo base (2B) sugiere que podría ejecutarse en tarjetas de consumo con suficiente VRAM, pero no hay medición publicada.
- Opciones de despliegue: el ejemplo oficial usa Transformers 5.3 o superior con PEFT y Accelerate. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Los modelos que podrían ser comparables por tamaño o tarea (otros adaptadores LoRA sobre Qwen de 2B, o modelos especializados en salida JSON para dominios de pedidos) no aparecen referenciados en la model card ni en los metadatos del repositorio.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OrderPatch AI (este) | 21,8 M en adaptador LoRA sobre base 2B | No disponible | No verificado tras ajuste | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El benchmark es pequeño (24 casos sintéticos) y no demuestra precisión en tráfico real de restaurantes, errores de reconocimiento de voz, variantes regionales ni nombres de menú desconocidos.
- La tarea excluye explícitamente pedidos nuevos, pagos, sustituciones y cambios simultáneos a varios artículos; el adaptador no debe usarse para esos casos.
- El modelo base sin ajustar produce vallas Markdown en todas sus respuestas; el adaptador está pensado para corregir ese comportamiento, pero los resultados del ajuste no se han verificado en el benchmark publicado.
- No se usaron datos reales de clientes en el entrenamiento, por lo que el sesgo hacia expresiones sintéticas es probable; no hay análisis de sesgos publicado.
- Riesgo de alucinación en artículos no presentes en el pedido o en cantidades no mencionadas; la aplicación debe validar la respuesta JSON antes de aplicarla.
- La revisión exacta del checkpoint base usado en el entrenamiento (`togethercomputer/Qwen3.5-2B`) es desconocida, lo que puede provocar diferencias si se carga `Qwen/Qwen3.5-2B` desde Hugging Face.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen3.5-2B, cuyos términos deben revisarse por separado.
- Solo se admiten entradas de texto; no hay soporte de audio, imagen ni tool calling.
- El modelo debe usarse como proponente de cambios, no como ejecutor: la confirmación y aplicación corresponden a la aplicación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DEVHarshita/OrderPatch-AI
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Checkpoint base registrado en la configuración de entrenamiento: `togethercomputer/Qwen3.5-2B` (no se proporciona URL directa en la información disponible)
