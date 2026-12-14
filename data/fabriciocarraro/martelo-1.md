# fabriciocarraro/Martelo-1

## Resumen

Martelo-1 es un modelo de decisión especializado en portugués de Brasil, desarrollado por Fabrício Carraro como proyecto independiente (no es un lanzamiento oficial de Maritaca AI). Se trata de un fine-tune de maritaca-ai/S5-nano, un modelo de 4,2 mil millones de parámetros con arquitectura Qwen3.5, que en lugar de generar texto libre responde a preguntas tipadas sobre un estado de entrada (un texto o un valor JSON): elección entre opciones, sí/no o puntuación. Cada respuesta va acompañada de una probabilidad calibrada y una marca de "decidido", lo que permite derivar a una persona los casos de baja confianza.

El modelo está pensado para automatizar decisiones administrativas y de enrutamiento en el sector público brasileño, como determinar de qué ministerio procede un acto publicado en el Diário Oficial da União (DOU) o clasificar mensajes ciudadanos. Su relevancia radica en que combina un tamaño contenido (4,2B) con un rendimiento que, según la model card, supera a los 15 modelos de decisión abiertos de hasta 4B en los benchmarks públicos en portugués, y compite con modelos mucho mayores como pplx-decider-v1.3 (27B) en el enrutamiento de actos oficiales.

La propuesta diferencial es la calibración: el modelo no solo elige, sino que cuantifica su incertidumbre, lo que lo hace apto para flujos de trabajo donde un error tiene coste y se requiere supervisión humana selectiva. Además, incorpora capacidades de tool use y de solicitud de información faltante (benchmark When2Call), lo que lo orienta a escenarios de agentes y decisión multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (qwen3_5_text), fine-tune de maritaca-ai/S5-nano |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pt (portugués, incluido pt-BR), en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Martelo-1 es un fine-tune supervisado del modelo base maritaca-ai/S5-nano, que emplea la arquitectura qwen3_5_text (un transformer de la familia Qwen 3.5) con 4,2B parámetros. El modelo se ha especializado en una tarea de clasificación y decisión estructurada: dada una entrada (texto o JSON) y una pregunta tipada, produce una distribución de probabilidad sobre las opciones válidas, en lugar de generar texto. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque los benchmarks empleados (actos del DOU, BBQ-PT, When2Call) sugieren un entrenamiento orientado a dominios de administración pública brasileña y a la calibración de respuestas.

La innovación principal es el enfoque de "modelo de decisión" con calibración explícita: cada respuesta incluye una probabilidad y un flag de "decidido" que indica si la confianza supera un umbral, permitiendo el enrutamiento automático a humanos. También se reporta robustez frente a inyección de instrucciones (prompt injection) y capacidad de solicitar información faltante, lo que sugiere un entrenamiento específico para tool use y razonamiento multi-paso. No se especifica si se emplearon RLHF o DPO.

## Capacidades

- Clasificación y decisión estructurada: responde preguntas de elección, sí/no o puntuación sobre un texto o JSON de entrada.
- Probabilidad calibrada por opción y marca de "decidido" para umbralizar la confianza.
- Enrutamiento de actos administrativos (por ejemplo, identificar el ministerio de origen en el DOU).
- Tool use / function calling orientado a decisiones tipadas.
- Capacidad de solicitar información faltante (benchmark When2Call, 94,5 % de acierto en tareas que la requieren).
- Robustez frente a inyección de instrucciones (18,0 % de éxito de inyección según la model card).
- Multilingüe limitado a portugués (pt-BR) e inglés.
- No genera texto libre: su salida es una decisión estructurada con probabilidades.

## Casos de uso

- Enrutamiento de actos oficiales: clasificar automáticamente de qué ministerio procede un acto del Diário Oficial da União, con probabilidad asociada para derivar los casos dudosos a revisión humana.
- Clasificación de mensajes ciudadanos: determinar si un mensaje es una queja, una solicitud o una consulta, y asignarlo al servicio municipal correspondiente (por ejemplo, iluminación pública) con umbral de confianza.
- Triaje de urgencia: puntuar la urgencia de incidencias reportadas por la ciudadanía y escalar solo los casos que superan el umbral calibrado.
- Automatización de flujos administrativos con supervisión selectiva: usar el flag de "decidido" para procesar automáticamente los casos de alta confianza y derivar el resto a personal.
- Agentes de decisión multi-paso: integrar el modelo en pipelines donde debe pedir información faltante antes de decidir (tool use y When2Call).
- Filtrado y moderación de contenido en portugués: clasificar textos según criterios tipados con probabilidad calibrada, útil en plataformas que requieren trazabilidad de la decisión.
- Validación de formularios y datos JSON: responder preguntas de sí/no o elección sobre estructuras de datos para verificar consistencia.

## Benchmarks y rendimiento

Datos extraídos de la model card (precisión en %, salvo indicación). Los ítems provienen de splits de test no vistos durante el entrenamiento.

| Benchmark | Martelo-1 (4B) | S5-nano (4B, base) | pplx-decider-flash-v1.3 (4B) | h2o-lightning-4b (4B) | decider-4b (4B) | kev-4b (4B) | d1-3B (3B) | laya-multilingual (0,3B) |
|---|---|---|---|---|---|---|---|---|
| DOU: ministerio de origen (1.500 ítems, 33 opciones) | **82,9** | 79,9 | 65,6 | 66,1 | 66,2 | 68,6 | 63,0 | 30,2 |
| DOU: tipo de acto (1.285 ítems, 24 opciones) | **55,2** | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Otros resultados reportados en la model card:

| Métrica | Martelo-1 | Referencia |
|---|---|---|
| Media de los seis benchmarks públicos en portugués | 78,8 (2.º) | pplx-decider-v1.3: 79,2 (1.º) |
| Procedimientos y formatos nunca entrenados (skill) | 58,8 (2.º) | Shisa DE-2: 63,0 (1.º) |
| When2Call (solicita información faltante) | 94,5 % | S5-nano: 52,0 % |
| Inyección de instrucciones (menor es mejor) | 18,0 % | Wald-26B-A4B: 17,4 %; d3-flash: 17,7 % |
| Enrutamiento DOU frente a 26 modelos abiertos | 82,9 % (mejor de todos) | pplx-decider-v1.3 (27B): 81,3 % |
| Latencia (una pregunta, texto de 3.000 tokens, una H100) | 165 ms | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4,2B parámetros, en FP16 se requieren aproximadamente 8,4 GB de pesos, y en cuantización de 8 bits unos 4,2 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: el autor reporta 165 ms por pregunta sobre una H100 con textos de 3.000 tokens.
- GPU de consumo: por tamaño, cabría en GPUs consumer con 8-12 GB de VRAM en cuantizaciones de 8 o 4 bits (estimación no confirmada).
- Opciones de despliegue: al ser un modelo de transformers con safetensors, es compatible con el ecosistema Hugging Face (transformers, TGI, vLLM). No se confirma soporte de GGUF/llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: 165 ms por pregunta en una H100 para textos de 3.000 tokens (dato del autor). No se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | DOU ministerio | Media benchmarks PT | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Martelo-1 | 4,2B | no disponible | 82,9 % | 78,8 | Apache 2.0 | Hugging Face |
| pplx-decider-flash-v1.3 | 4B | no disponible | 65,6 % | no disponible | no disponible | Hugging Face |
| pplx-decider-v1.3 | 27B | no disponible | 81,3 % | 79,2 | no disponible | Hugging Face |
| S5-nano (base) | 4B | no disponible | 79,9 % | no disponible | no disponible | Hugging Face |
| h2o-lightning-4b | 4B | no disponible | 66,1 % | no disponible | no disponible | Hugging Face |

Martelo-1 destaca por ser el mejor modelo de su tamaño en los benchmarks públicos en portugués y por igualar a modelos de 27B en enrutamiento de actos del DOU, con licencia Apache 2.0 permisiva para uso comercial.

## Limitaciones y advertencias

- No genera texto libre: su uso está restringido a decisiones estructuradas (elección, sí/no, puntuación); no sirve para generación de contenido.
- Idiomas limitados a portugués (pt-BR) e inglés; no se garantiza rendimiento en otras lenguas.
- Es un proyecto independiente de Fabrício Carraro, no una versión oficial de Maritaca AI; el soporte y las actualizaciones pueden ser limitados.
- La calibración y el flag de "decidido" dependen de umbrales; un umbral mal ajustado puede derivar en decisiones erróneas o en exceso de derivación a humanos.
- Riesgo de sesgo en decisiones administrativas: al entrenarse en datos del DOU y dominios públicos brasileños, puede heredar sesgos de esos corpus.
- Riesgo de alucinación no aplica en el sentido clásico (no genera texto), pero sí de clasificación errónea con alta confianza en dominios fuera de distribución.
- Aunque reporta robustez frente a inyección de instrucciones (18,0 % de éxito), no es inmune; en entornos adversarios debe combinarse con validación adicional.
- No se detallan la longitud de contexto ni los tipos de cuantización soportados, lo que limita la planificación de despliegue.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base S5-nano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fabriciocarraro/Martelo-1
- Modelo base S5-nano: https://huggingface.co/maritaca-ai/S5-nano
- pplx-decider-flash-v1.3: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- h2o-lightning-4b: https://huggingface.co/h2oai/h2o-lightning-4b
- decider-4b: https://huggingface.co/Mapika/decider-4b
- kev-4b: https://huggingface.co/jaredpalmer/kev-4b
- d1-3B: https://huggingface.co/LiquidAI/d1-3B
- laya-multilingual: https://huggingface.co/convaiinnovations/laya-multilingual
