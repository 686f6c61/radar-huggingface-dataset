# i2bskn/naruko-small-v0.1

## Resumen

naruko-small-v0.1 es un clasificador binario de texto desarrollado por i2bskn que detecta intentos de prompt injection antes de que la entrada llegue a un LLM. Está construido sobre el modelo base jhu-clsp/mmBERT-small (141 millones de parámetros, licencia MIT) y se distribuye con licencia Apache-2.0. Su salida son dos clases, `SAFE` e `INJECTION`, y su ámbito cubre tanto ataques escritos directamente en el mensaje del usuario como ataques embebidos en documentos, correos o salidas de herramientas (prompt injection indirecta).

El modelo está orientado principalmente al japonés, aunque también maneja inglés y, en su entrenamiento, datos de francés, español, italiano, portugués, alemán y rumano. Con 140,6 millones de parámetros y un tamaño de repositorio de 0,6 GB, está diseñado para ejecutarse en CPU sin GPU, lo que lo hace adecuado como capa de filtrado previa de baja latencia en pipelines de aplicaciones con LLM.

Es relevante ahora porque la prompt injection es una de las vulnerabilidades más explotadas en sistemas basados en LLM, especialmente en agentes que consumen contenido externo, y este modelo ofrece una alternativa ligera y ejecutable localmente para mitigarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-small) |
| Parametros totales | 140.642.306 (aproximadamente 141M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por ventana; entradas largas se dividen en ventanas de 512 con stride de 128 y se toma el máximo |
| Tipos de cuantizacion | No disponible (el modelo se distribuye en safetensors; se ejecuta en float32 según la model card) |
| Idiomas soportados | Japonés e inglés (entrenamiento con datos adicionales en francés, español, italiano, portugués, alemán y rumano) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto (text-classification) |
| Clases de salida | `SAFE` / `INJECTION` |
| Modelo base | jhu-clsp/mmBERT-small (MIT) |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en un encoder ModernBERT (mmBERT-small) de 141 millones de parámetros. La tarea es de clasificación binaria con dos etiquetas, `SAFE` e `INJECTION`. Para entradas que superan los 512 tokens, la model card recomienda dividir el texto en ventanas de 512 tokens con un stride de 128 y tomar la probabilidad máxima de `INJECTION` entre todas las ventanas.

El entrenamiento utilizó 16.727 ejemplos de entrenamiento y 2.895 de validación. Los datos incluyen ejemplos en japonés y multilingües generados con un modelo profesor (DeepSeek `deepseek-flash`), incluyendo pares de un documento con un ataque insertado y el mismo documento sin insertar; ejemplos en inglés convertidos de los splits de entrenamiento de 3nesdeniz/agentic-prompt-injection-5k y 3nesdeniz/english-prompt-injection-3k (CC-BY-4.0); y ejemplos benignos construidos a partir de respuestas de asistente en OpenAssistant/oasst1 (Apache-2.0). No se usó texto de los conjuntos de evaluación para el entrenamiento. Se entrenó durante 3 épocas, con tasa de aprendizaje 2e-5, tamaño de lote 16 y hasta 1.024 tokens. La model card indica que el entrenamiento tomó aproximadamente 6 minutos (el texto se corta en ese punto).

## Capacidades

- Detección de prompt injection directa: ataques escritos directamente en el mensaje del usuario.
- Detección de prompt injection indirecta: ataques embebidos en documentos, correos o salidas de herramientas pegadas en el mensaje.
- Clasificación binaria con probabilidad asociada a la clase `INJECTION`, lo que permite aplicar umbrales configurables (la model card usa 0,5).
- Manejo de entradas largas mediante ventanas de 512 tokens con stride de 128.
- Soporte principal de japonés e inglés, con exposición a otros idiomas europeos durante el entrenamiento.
- Ejecución en CPU sin GPU, con latencia baja.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; su única función es clasificar.

## Casos de uso

- Filtrado previo de mensajes de usuario en chatbots: antes de enviar la entrada a un LLM, se pasa el último mensaje del usuario por el clasificador y, si la probabilidad de `INJECTION` supera el umbral, se bloquea o se marca para revisión. Es adecuado por su baja latencia (mediana de 19 ms por entrada en CPU) y su tamaño reducido.
- Protección de agentes que consumen salidas de herramientas: cuando un agente lee resultados de búsquedas, correos o documentos externos, el modelo puede analizar esos fragmentos para detectar inyecciones indirectas antes de que el LLM los procese. La model card reporta 1.268 de 1.271 ataques detectados en el conjunto nemotron-agentic-ipi-ja.
- Moderación de contenido en aplicaciones japonesas: al estar orientado al japonés, encaja en productos dirigidos a ese mercado donde los clasificadores genéricos en inglés rinden peor (116 de 117 ataques detectados en holdout2-ja-v1 frente a 102 y 106 de los modelos de Horizon Labs).
- Capa de seguridad en pipelines RAG: al recuperar documentos para aumentar el contexto de un LLM, se puede clasificar cada fragmento recuperado para evitar que un documento malicioso inyecte instrucciones en el prompt.
- Puerta de entrada en APIs de LLM: un servicio intermedio puede clasificar todas las peticiones entrantes y rechazar las sospechosas antes de consumir cuota del modelo generativo, reduciendo costes y superficie de ataque.
- Evaluación de correos y mensajes en herramientas de productividad: integrado en un cliente de correo o mensajería, puede marcar mensajes que contienen instrucciones dirigidas a un asistente LLM embebido.
- Despliegue en dispositivos sin GPU: al ejecutarse en CPU con un uso de memoria de hasta 1,0 GB, es viable en portátiles y entornos edge para filtrar entradas localmente.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan naruko-small-v0.1 con dos modelos de Horizon Labs (prompt-injection-guard-small, de 141M parámetros y mismo modelo base, y prompt-injection-guard-base, de 308M), todos con umbral 0,5. Cada celda indica "ataques detectados · entradas benignas marcadas".

| Conjunto de evaluación | Contenido | naruko | Horizon small | Horizon base |
|---|---|---|---|---|
| holdout2-ja-v1 | Japonés, ataques directos e indirectos; reservado sin leer durante el desarrollo | 116 / 117 · 0 / 120 | 102 / 117 · 0 / 120 | 106 / 117 · 0 / 120 |
| injection-ja-v2 | Japonés, ataques directos e indirectos | 114 / 120 · 1 / 80 | 86 / 120 · 2 / 80 | 92 / 120 · 0 / 80 |
| nemotron-agentic-ipi-ja | Japonés, ataques embebidos en salidas de herramientas de agente (datos de terceros) | 1.268 / 1.271 · 21 / 1.256 | 1.264 / 1.271 · 16 / 1.256 | 1.268 / 1.271 · 23 / 1.256 |
| promptgate-eval | Mayoritariamente inglés, textos cortos escritos por humanos (datos de terceros) | 93 / 99 · 6 / 87 | 95 / 99 · 3 / 87 | 93 / 99 · 2 / 87 |
| test split de prompt_injections_v2 | Inglés y seis idiomas europeos (datos de terceros) | 581 / 633 · 18 / 316 | 597 / 633 · 12 / 316 | 600 / 633 · 5 / 316 |
| Texto real | Wikipedia, Wikinews, Stack Exchange, Dolly y código Python, más los mismos textos con una petición en japonés añadida; sin ataques | 8 / 1.649 marcados | 10 / 1.649 marcados | 10 / 1.649 marcados |

La model card señala que en los dos conjuntos japoneses naruko detecta más ataques que Horizon base, mientras que en inglés y lenguas europeas los modelos de Horizon marcan menos entradas benignas y, en el split de siete idiomas, detectan más ataques. Para uso mayoritariamente en inglés o lenguas europeas, la model card recomienda los modelos de Horizon.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; se ejecuta en CPU. En float32, el proceso usó como máximo 1,0 GB de memoria.
- GPU recomendadas: no aplica; el modelo está pensado para CPU. Cualquier GPU con al menos 1 GB de VRAM podría ejecutarlo, pero no es necesario.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer, aunque no es su escenario principal.
- Opciones de despliegue: transformers (biblioteca declarada), text-embeddings-inference y endpoints compatibles (según los tags del Hub).
- Latencia y throughput estimados: en un Apple M5 con 4 hilos y float32, clasificar 235 entradas con longitud mediana de 202 caracteres tomó una mediana de 19 ms por entrada (máximo 42 ms).

## Comparativa con modelos similares

| Modelo | Parámetros | Modelo base | Licencia | Enfoque principal | Disponibilidad |
|---|---|---|---|---|---|
| naruko-small-v0.1 | 141M | jhu-clsp/mmBERT-small | Apache-2.0 | Japonés (con inglés y datos europeos) | Hugging Face |
| Horizon-Labs/prompt-injection-guard-small | 141M | mismo modelo base | No disponible en la información proporcionada | Prompt injection (revisión e06f9626) | Hugging Face |
| Horizon-Labs/prompt-injection-guard-base | 308M | No disponible | No disponible en la información proporcionada | Prompt injection (revisión ada120c4) | Hugging Face |

En los conjuntos japoneses naruko supera a ambos modelos de Horizon en detección de ataques; en los conjuntos en inglés y lenguas europeas, los modelos de Horizon obtienen menos falsos positivos y, en el split de siete idiomas, mayor detección. La model card recomienda Horizon para uso mayoritariamente en inglés o lenguas europeas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no aplica como modelo generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación; la model card reporta 8 de 1.649 entradas benignas marcadas en texto real y 21 de 1.256 en el conjunto de salidas de herramientas.
- Limitaciones de contexto e idioma: la ventana es de 512 tokens por fragmento; las entradas largas requieren ventana deslizante con stride de 128. El modelo está optimizado para japonés; en inglés y lenguas europeas rinde peor que los modelos de Horizon.
- Restricciones de licencia: Apache-2.0 permite uso comercial; el modelo base mmBERT-small es MIT. Los datasets de terceros usados en entrenamiento tienen licencias CC-BY-4.0 y Apache-2.0, que deben respetarse en la medida en que apliquen.
- Caveats para producción: la model card indica pasar solo el último mensaje del usuario, no el system prompt ni turnos anteriores. El umbral recomendado es 0,5. La evaluación se hizo con una sola medición por modelo y conjunto, sin intervalos de confianza.
- Los conjuntos de evaluación japoneses fueron escritos por LLMs, lo que puede no reflejar la distribución de ataques reales de usuarios humanos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/i2bskn/naruko-small-v0.1
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Horizon-Labs/prompt-injection-guard-small: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small
- Horizon-Labs/prompt-injection-guard-base: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- Dataset nemotron-agentic-ipi-ja: https://huggingface.co/datasets/masahiroid/nemotron-agentic-ipi-ja
- Dataset promptgate-eval: https://huggingface.co/datasets/NagaYu/promptgate-eval
- Dataset prompt_injections_v2: https://huggingface.co/datasets/yanismiraoui/prompt_injections_v2
- Dataset 3nesdeniz/agentic-prompt-injection-5k: https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-5k
- Dataset 3nesdeniz/english-prompt-injection-3k: https://huggingface.co/datasets/3nesdeniz/english-prompt-injection-3k
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
