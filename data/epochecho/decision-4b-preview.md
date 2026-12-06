# EpochEcho/decision-4b-preview

## Resumen

Decision 4B Preview es un modelo de decisión estructurada desarrollado por EpochEcho, obtenido mediante ajuste fino supervisado sobre el backbone Qwen/Qwen3.5-4B. Su función no es generar texto libre, sino recibir un estado (texto o JSON) junto con una o varias preguntas que incluyen criterios de respuesta explícitos, y devolver una opción seleccionada más una probabilidad por cada alternativa. Esto lo convierte en una herramienta orientada a clasificación de intención, enrutamiento de flujos de trabajo, selección de herramientas y juicios de evidencia, tareas todas ellas con un espacio de respuestas acotado y definido en cada petición.

El modelo cuenta con 4.659.865.088 parámetros totales almacenados en safetensors (BF16 para el backbone y FP32 para la cabeza de decisión), una ventana de contexto de 32.768 tokens y soporte únicamente para inglés. A diferencia de un modelo conversacional, las etiquetas se suministran en cada solicitud, de modo que el modelo no está restringido a un conjunto fijo de clases: admite entre 1 y 255 criterios nombrados por pregunta, además de un tipo de pregunta `noul` que estima la probabilidad de que una proposición sea verdadera.

La relevancia de esta publicación radica en su enfoque: sustituye la generación de explicaciones por una salida probabilística estructurada y calibrada, lo que facilita su integración en pipelines deterministas. Se distribuye bajo licencia Apache 2.0 con pesos ya fusionados (el adaptador LoRA de rango 64 y alpha 64 está incorporado en el checkpoint), por lo que no requiere descargar el modelo base ni cargar adaptadores PEFT. Es una versión preview, con 91 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido basado en Qwen3.5-4B: capas de atención completa bidireccional sobre la entrada completa de cada pregunta y capas Gated DeltaNet con comportamiento causal nativo; cabeza de decisión lineal (255 filas de código de respuesta × 2.560 dimensiones ocultas, sin sesgo) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens (incluye estado, pregunta, criterios y formateo de una pregunta) |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos en BF16 para el backbone y FP32 para la cabeza de decisión; no se documentan cuantizaciones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint completo fusionado, con tokenizer, configuración y readout lineal; incluye manifest.json con sumas de verificación) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3.5-4B, una arquitectura híbrida que combina capas de atención completa con capas Gated DeltaNet. EpochEcho modifica el comportamiento de las capas de atención completa para que sean bidireccionales sobre la entrada completa de cada pregunta, mientras que las capas Gated DeltaNet conservan su comportamiento causal nativo. Sobre la representación resultante se aplica una cabeza de decisión lineal de 255 filas por 2.560 dimensiones ocultas y sin sesgo, que produce una distribución de probabilidad sobre los códigos de respuesta válidos. El renderizado de la entrada, la máscara bidireccional y el readout por marcadores forman parte del código personalizado del repositorio y son imprescindibles: la generación de texto causal ordinaria no reproduce el comportamiento del modelo.

El entrenamiento consistió en un ajuste fino supervisado sobre 2 millones de registros de decisión, con un adaptador LoRA de rango 64 y alpha 64 que posteriormente se fusionó en los pesos publicados. Los datos cubren conocimiento y razonamiento, comprensión del lenguaje, recuperación y clasificación, herramientas y automatización, preferencias y decisiones basadas en esquemas, e incluyen supervisión de tareas original junto con anotaciones sintéticas y de preferencia de origen. La selección del modelo se realizó con un conjunto de desarrollo separado de 15.935 solicitudes. No se documenta en la información disponible el uso de RLHF o DPO, ni el número total de tokens de entrenamiento.

## Capacidades

- Clasificación de intención y enrutamiento: selecciona una opción entre 1 y 255 criterios nombrados por pregunta, con una probabilidad asociada a cada alternativa.
- Estimación de probabilidad de proposiciones mediante preguntas de tipo `noul`, que devuelven el valor `noul` junto con la probabilidad estimada de que la proposición sea verdadera.
- Evaluación independiente de múltiples preguntas: cada pregunta se evalúa de forma aislada con el estado completo y las respuestas se combinan en una única respuesta.
- Procesamiento por lotes de solicitudes independientes mediante `model.decide_many(requests)`.
- Aceptación de estado en texto plano o en cualquier valor compatible con JSON.
- Criterios definidos por el usuario en cada petición, sin conjunto fijo de clases.
- Temperatura fija de 1.0 y normalización de probabilidades únicamente sobre las opciones válidas.
- Rechazo de entradas que superan el límite de 32.768 tokens en lugar de truncarlas.
- No soporta generación libre de texto, entrada de imagen o vídeo, ni rúbricas de puntuación arbitrarias.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una incidencia, el modelo decide a qué equipo asignarla (facturación, técnico, etc.) usando criterios explícitos con descripciones, y devuelve la probabilidad de cada equipo para aplicar umbrales de escalado.
- Clasificación de intención en asistentes conversacionales: con un conjunto de intenciones definido por el desarrollador en cada petición, el modelo asigna la intención más probable sin necesidad de reentrenar cuando cambia el catálogo de clases.
- Selección de herramientas en agentes: el modelo evalúa qué función o API debe invocarse a partir del estado de la conversación y de los criterios de cada herramienta, lo que encaja en pipelines de function calling deterministas.
- Juicio de evidencia en sistemas de recuperación: mediante preguntas de tipo `noul`, estima si un fragmento recuperado respalda una afirmación concreta, útil para filtrado y verificación en pipelines RAG.
- Validación de esquemas y decisiones de cumplimiento: comprueba si un registro o una solicitud cumple criterios definidos y devuelve la probabilidad de cada opción, lo que permite auditar decisiones con umbrales documentados.
- Triaje de solicitudes en flujos de trabajo: clasifica entradas entrantes según prioridad, categoría o departamento con criterios versionados en cada petición, facilitando el mantenimiento sin reentrenamiento.
- Procesamiento por lotes de grandes volúmenes: gracias a `decide_many` y a la evaluación independiente por pregunta, puede aplicarse a la clasificación masiva de registros donde cada elemento requiere el mismo conjunto de decisiones.

## Benchmarks y rendimiento

Resultados publicados en la model card para el Official Decision Index 0.4.1:

| Metrica | Resultado |
|---|---:|
| Full Score | 49.17 |
| Public Index 0.3 | 57.72 |
| Private same-skills | 53.38 |
| Private new domains | 33.09 |
| Expected calibration error | 5.19% |
| Latencia por solicitud (mediana / media / P95) | 89,8 / 159,8 / 378,1 ms |

Desglose del run público enviado (Public Index 0.3):

| Categoria publica | Puntuacion |
|---|---:|
| Knowledge & Reasoning | 42.12 |
| Language Understanding | 65.04 |
| Retrieval & Classification | 64.02 |
| Tools & Automation | 73.38 |
| Arts & Human Taste | 37.83 |

El run público respondió con éxito las 140.178 solicitudes. La latencia indicada corresponde a la medición de solicitud única del leaderboard, realizada sobre una NVIDIA RTX PRO 6000; la medición temporal del run público se recogió con batching en cuatro GPU H800 NVL. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en BF16 ronda los 9,3 GB de tamaño de repositorio, por lo que se necesita al menos ese margen más overhead de activaciones y contexto; con contexto de 32.768 tokens el consumo aumenta de forma apreciable.
- GPU recomendadas: NVIDIA RTX PRO 6000 (usada en la evaluación oficial), H800 NVL (usada en el run público con batching) y, en general, GPU con suficiente memoria para el checkpoint BF16.
- Cabe en GPU de consumo: no disponible como dato confirmado; el requisito de CUDA y el tamaño del checkpoint BF16 lo sitúan en el límite de las GPU de consumo de gama alta, pero no se documenta una cuantización que lo reduzca.
- Opciones de despliegue: la pila de referencia usa Python 3.13, PyTorch 2.14.1, CUDA 13.2 y Transformers 5.17.0, con código personalizado del repositorio (`model.py`, renderizador, máscara bidireccional y readout por marcadores). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia de solicitud única de 89,8 ms de mediana, 159,8 ms de media y 378,1 ms en P95 según el leaderboard; el throughput con batching no se detalla en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decision 4B Preview (EpochEcho) | 4.659.865.088 | 32.768 tokens | Decisión estructurada con probabilidades por opción, basado en Qwen3.5-4B | Apache 2.0 | Hugging Face, pesos fusionados |
| Qwen/Qwen3.5-4B (modelo base) | No disponible en la información proporcionada | No disponible en la información proporcionada | Generación de texto causal | No disponible en la información proporcionada | Hugging Face |
| Alternativas de clasificación y enrutamiento de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables de la misma categoría, por lo que la comparación cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Solo texto: no admite entrada de imagen o vídeo, generación libre de texto ni rúbricas de puntuación arbitrarias.
- Las probabilidades son estimaciones del modelo y no una confianza calibrada garantizada; es necesario validar los umbrales sobre datos propios reservados. El error de calibración esperado publicado es del 5,19%.
- El límite de 32.768 tokens incluye estado, pregunta, criterios y formateo de una sola pregunta; las entradas que lo superan se rechazan en lugar de truncarse.
- El rendimiento en dominios nuevos es notablemente inferior al de habilidades conocidas (33,09 frente a 53,38 en la evaluación privada), lo que aconseja validar antes de desplegar en dominios alejados de los datos de entrenamiento.
- Solo soporta inglés, lo que limita su uso en entornos en castellano u otros idiomas sin trabajo adicional.
- Requiere el código personalizado del repositorio (renderizador, máscara bidireccional y readout por marcadores); la generación causal estándar no reproduce el comportamiento del modelo.
- La temperatura está fijada en 1.0 y las probabilidades solo se normalizan sobre las opciones válidas, sin margen para ajustar la temperatura en inferencia.
- Es una versión preview, con posible inestabilidad de API y cambios en futuras versiones.
- No se documentan sesgos conocidos en la información disponible; al ser un ajuste sobre Qwen3.5-4B, hereda los sesgos del modelo base, que no se detallan.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EpochEcho/decision-4b-preview
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Leaderboard del Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Datos oficiales de puntuación: https://huggingface.co/spaces/multimodalart/jev-decision-index/blob/43c7f9b760d06fce7194575017c97ad8373b5e98/data/v03.json
- Pull request de envío #437: https://github.com/apolinario/decision-index/pull/437
- Archivos del run público: https://huggingface.co/datasets/EpochEcho/decision-index-results/tree/2a56f021a8d6ff7d291289055bd49a78a973385a/runs/decision-4b-preview
