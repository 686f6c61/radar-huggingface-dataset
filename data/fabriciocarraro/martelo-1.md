# fabriciocarraro/Martelo-1

## Resumen

Martelo-1 es un modelo de decisión especializado en portugués de Brasil, desarrollado por Fabrício Carraro como proyecto independiente (no es un lanzamiento oficial de Maritaca AI). Se trata de un fine-tuning de `maritaca-ai/S5-nano`, un modelo base de 4,2 mil millones de parámetros con arquitectura `qwen3_5_text`. A diferencia de un modelo generativo convencional, Martelo-1 no produce texto: lee un estado (un texto o un valor JSON) y responde a preguntas tipadas sobre él (elección entre opciones, sí/no o una puntuación), devolviendo en cada caso una probabilidad calibrada y una marca de "decidido".

El modelo está orientado a la clasificación y a la toma de decisiones en el ámbito de la administración pública brasileña, con casos de uso como enrutar actos del Diário Oficial da União al ministerio correspondiente, clasificar quejas ciudadanas o determinar la urgencia de una solicitud. Su relevancia radica en que combina un tamaño reducido (4,2B) con un rendimiento que, según la model card, supera a los 15 modelos de decisión abiertos de hasta 4B en los benchmarks públicos en portugués, y compite con modelos mucho mayores en tareas de enrutamiento administrativo.

La propuesta diferencial es la calibración: cada respuesta incluye una probabilidad y un indicador de "decidido", de modo que el sistema puede derivar a una persona los casos en los que la confianza no es suficiente. Esto lo hace adecuado para flujos de producción donde la trazabilidad y la abstención controlada son requisitos. La licencia es Apache 2.0 y los pesos están en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer, según tag de Hugging Face) |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pt, en (portugués de Brasil prioritario) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Martelo-1 es un fine-tuning del modelo base `maritaca-ai/S5-nano`, que emplea la arquitectura identificada en Hugging Face como `qwen3_5_text`. El modelo resultante conserva el tamaño de 4,2B parámetros del base y se reorienta de la generación de texto a la clasificación y la decisión: en lugar de emitir secuencias, produce distribuciones de probabilidad sobre opciones predefinidas, respuestas sí/no o puntuaciones ordinales. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacable es el enfoque de calibración y abstención: cada respuesta lleva asociada una probabilidad y una marca de "decidido" que indica si la confianza supera un umbral. La model card menciona además capacidades de "tool-use" y de petición de información faltante (evaluadas en el benchmark When2Call), lo que sugiere un entrenamiento orientado a la interacción estructurada más que a la generación libre. No se dispone de información sobre la composición del dataset de fine-tuning ni sobre el proceso de anotación.

## Capacidades

- Clasificación y decisión tipada: elección entre un conjunto de opciones, respuesta sí/no y puntuación ordinal, cada una con probabilidad calibrada.
- Enrutamiento administrativo: asignación de actos del Diário Oficial da União al ministerio y al tipo de acto correspondientes.
- Clasificación de comunicaciones ciudadanas (por ejemplo, quejas o solicitudes) por servicio municipal y por urgencia.
- Petición de información faltante: en tareas que requieren datos adicionales, el modelo solicita la información que falta (94,5 % en When2Call según la model card).
- Soporte de tool-use / function calling (según los tags del modelo).
- Capacidades multilingües limitadas a portugués (prioritariamente pt-BR) e inglés.
- No genera texto: su salida es una distribución de probabilidad sobre las opciones de la pregunta.
- Resistencia a inyección de instrucciones (prompt injection): 18,0 % de éxito según la model card.

## Casos de uso

- Enrutamiento de actos oficiales: dado el texto de un acto publicado en el Diário Oficial da União, el modelo devuelve la probabilidad de cada ministerio y marca como "decidido" el más probable, lo que permite automatizar la clasificación documental con revisión humana solo en los casos de baja confianza.
- Clasificación de quejas y solicitudes ciudadanas: un mensaje de un ciudadano se evalúa con preguntas tipadas (¿es una queja?, ¿qué servicio municipal le corresponde?, ¿qué urgencia tiene?), y el sistema deriva a un operador los casos no decididos.
- Triaje de atención al ciudadano: con una probabilidad calibrada por nivel de urgencia, el modelo permite priorizar colas de atención y justificar la decisión ante auditorías.
- Validación y control de calidad documental: comprobar que el tipo de acto declarado coincide con el tipo inferido por el modelo, marcando discrepancias para revisión.
- Extracción de decisiones en pipelines de back-office: integrado como clasificador en un flujo de procesamiento por lotes de documentos administrativos, con abstención controlada cuando la probabilidad no alcanza el umbral.
- Asistencia a agentes con tool calling: el modelo puede decidir qué herramienta o servicio invocar a partir de un estado JSON en un flujo de agentes, gracias a su soporte de tool-use y a su capacidad de pedir la información que falta.
- Moderación y clasificación de contenido en portugués: evaluación sí/no con probabilidad calibrada para decidir si un texto cumple una política, derivando a revisión humana los casos dudosos.

## Benchmarks y rendimiento

Datos de la model card (precisión en %, sobre particiones de test no vistas durante el entrenamiento):

| Benchmark | Martelo-1 (4B) | S5-nano (4B, base) | pplx-decider-flash-v1.3 (4B) | h2o-lightning-4b (4B) | decider-4b (4B) | kev-4b (4B) | d1-3B (3B) | laya-multilingual (0,3B) |
|---|---|---|---|---|---|---|---|---|
| DOU: ministerio del acto (1.500 ítems, 33 opciones) | **82,9** | 79,9 | 65,6 | 66,1 | 66,2 | 68,6 | 63,0 | 30,2 |
| DOU: tipo de acto (1.285 ítems, 24 opciones) | **55,2** | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Otros resultados citados en la model card:

| Evaluación | Martelo-1 | Referencia |
|---|---|---|
| Enrutamiento de actos del DOU (26 modelos de decisión abiertos) | 82,9 % (mejor de los 26) | pplx-decider-v1.3 (27B): 81,3 % |
| Inyección de instrucciones (menor es mejor) | 18,0 % | Wald-26B-A4B: 17,4 %; d3-flash: 17,7 % |
| When2Call (petición de información faltante) | 94,5 % | S5-nano: 52,0 % |
| Media de los seis benchmarks públicos en portugués | 77,2 (segundo puesto) | pplx-decider-v1.3: 79,2 |
| Procedimientos y formatos en redacciones y tipos no entrenados (skill) | 58,8 (segundo puesto) | Shisa DE-2: 63,0 |
| Latencia (una pregunta sobre un texto de 3.000 tokens, una H100) | 165 ms | no disponible |

La model card afirma que Martelo-1 supera a cada uno de los 15 modelos de decisión abiertos de hasta 4B en los benchmarks públicos en portugués, con intervalos de confianza pareados al 95 % por encima de cero. Los resultados de la comparativa con Jev 1.14.0 se leyeron sobre la mitad con hash de cada conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 4,2B parámetros en safetensors, los pesos en fp16 ocupan aproximadamente 8,4 GB; una cuantización a 8 bits requeriría del orden de 4-5 GB y a 4 bits del orden de 2,5-3 GB, sin contar el overhead de activaciones y contexto.
- GPU recomendadas: la model card cita una H100 para la medición de latencia (165 ms por pregunta sobre 3.000 tokens). No se especifican otras GPU recomendadas.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; por tamaño de pesos, es plausible en GPUs de consumo con suficiente VRAM, pero no hay dato oficial.
- Opciones de despliegue: compatible con `transformers` (librería indicada) y con endpoints compatibles (tag `endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 165 ms por pregunta sobre un texto de 3.000 tokens en una H100 (dato de la model card). No se proporciona throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Martelo-1 | 4,2B | no disponible | DOU ministerio: 82,9 %; media benchmarks PT: 77,2; When2Call: 94,5 % | apache-2.0 | Hugging Face |
| pplx-decider-flash-v1.3 | 4B | no disponible | DOU ministerio: 65,6 %; media benchmarks PT: 79,2 | no disponible | Hugging Face |
| pplx-decider-v1.3 | 27B | no disponible | DOU ministerio: 81,3 % | no disponible | Hugging Face |
| S5-nano (base) | 4B | no disponible | DOU ministerio: 79,9 %; When2Call: 52,0 % | no disponible | Hugging Face |
| Shisa DE-2 | no disponible | no disponible | Skill (procedimientos no entrenados): 63,0 | no disponible | Hugging Face |

Martelo-1 destaca por encima de los modelos de su tamaño en la tarea de enrutamiento del DOU y en la petición de información faltante, y se sitúa ligeramente por debajo de pplx-decider-v1.3 en la media de los seis benchmarks públicos en portugués. Frente a modelos mayores como pplx-decider-v1.3 (27B), iguala o supera el resultado en enrutamiento con una fracción de los parámetros.

## Limitaciones y advertencias

- El modelo no genera texto: solo responde a preguntas tipadas sobre un estado; no es adecuado para generación libre, resumen o diálogo abierto.
- Cobertura lingüística limitada a portugués (prioritariamente pt-BR) e inglés; no se garantiza un rendimiento equivalente en otras lenguas.
- Es un proyecto independiente de Fabrício Carraro y no un lanzamiento oficial de Maritaca AI, lo que implica un soporte y mantenimiento no garantizados.
- La model card no detalla el dataset de entrenamiento ni los sesgos conocidos; no se dispone de información sobre sesgos específicos.
- Riesgo de alucinación: aunque el modelo no genera texto, sus probabilidades pueden estar mal calibradas en dominios alejados de los datos de entrenamiento; la marca de "decidido" no sustituye una validación humana en contextos de alto riesgo.
- La resistencia a inyección de instrucciones no es perfecta (18,0 % de éxito en la evaluación citada), por lo que no debe confiarse como única defensa en entornos hostiles.
- No se dispone de información sobre la longitud de contexto soportada, lo que limita la planificación de despliegues con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `maritaca-ai/S5-nano` y de los datos de entrenamiento.
- Los datos de benchmarks provienen de la propia model card del autor; no se han verificado de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fabriciocarraro/Martelo-1
- Modelo base S5-nano: https://huggingface.co/maritaca-ai/S5-nano
- pplx-decider-flash-v1.3: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- h2o-lightning-4b: https://huggingface.co/h2oai/h2o-lightning-4b
- decider-4b: https://huggingface.co/Mapika/decider-4b
- kev-4b: https://huggingface.co/jaredpalmer/kev-4b
- d1-3B: https://huggingface.co/LiquidAI/d1-3B
- laya-multilingual: https://huggingface.co/convaiinnovations/laya-multilingual
