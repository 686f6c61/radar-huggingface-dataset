# fabriciocarraro/Martelo-1

## Resumen

Martelo-1 es un modelo de decisión especializado en portugués de Brasil, desarrollado por Fabrício Carraro como proyecto independiente (no es un lanzamiento oficial de Maritaca AI). Se trata de un fine-tuning de maritaca-ai/S5-nano, un transformer de 4.205.751.296 parámetros, que en lugar de generar texto libre responde a preguntas tipadas sobre un estado de entrada (un texto o un valor JSON): elección entre opciones, sí/no o puntuación, cada una acompañada de una probabilidad calibrada y una marca de "decidido".

El modelo resuelve el problema de la clasificación y el enrutamiento fiable en dominios administrativos y de atención al ciudadano en portugués brasileño, donde la salida debe ser una decisión auditable con confianza cuantificada, no una respuesta generativa. Su relevancia radica en que combina un tamaño contenido (4,2B) con un rendimiento que, según la model card, supera a los 15 modelos de decisión abiertos de hasta 4B en los benchmarks públicos en portugués y alcanza el mejor resultado entre 26 modelos abiertos en el enrutamiento de actos del Diário Oficial da União (82,9 %).

La arquitectura subyacente es la del modelo base S5-nano (familia qwen3_5_text según los tags), con licencia Apache 2.0, soporte para portugués e inglés y un pipeline declarado de text-classification. Su latencia reportada es de 165 ms por pregunta sobre un texto de 3.000 tokens en una H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5_text, fine-tuning de maritaca-ai/S5-nano) |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pt (portugués, con foco en pt-BR), en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tamano del repositorio | 8,4 GB |
| Modelo base | maritaca-ai/S5-nano |
| Descargas | 240 |
| Likes | 16 |

## Arquitectura y entrenamiento

Martelo-1 parte del modelo base maritaca-ai/S5-nano, un transformer de 4,2B parámetros, y se entrena mediante fine-tuning para una tarea de decisión tipada en lugar de generación de texto. La model card indica explícitamente que el modelo "no genera texto": lee un estado (texto o valor JSON) y responde preguntas con opciones discretas, devolviendo para cada opción una probabilidad calibrada y una bandera de "decidido" cuando la confianza supera un umbral. Esta formulación convierte la clasificación en una decisión con incertidumbre cuantificada, lo que permite derivar a revisión humana los casos no decididos.

Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y el uso de RLHF/DPO no están disponibles en la información proporcionada. La model card sí menciona que todos los ítems de evaluación provienen de particiones de test no vistas durante el entrenamiento, y que el modelo se ha evaluado en escenarios con instrucciones plantadas (prompt injection) y en tareas que requieren solicitar información faltante (When2Call), lo que sugiere un entrenamiento orientado a robustez y calibración.

## Capacidades

- Clasificación y decisión tipada: elección entre opciones, preguntas de sí/no y puntuaciones, cada una con probabilidad calibrada.
- Salida con bandera de "decidido": indica si la confianza supera el umbral necesario para automatizar la decisión.
- Calibración de probabilidades: la probabilidad reportada se aproxima a la frecuencia real de acierto, lo que permite umbralizar y derivar a humano.
- Solicitud de información faltante: en tareas When2Call pide los datos que faltan en el 94,5 % de los casos que lo requieren (frente al 52,0 % del modelo base).
- Robustez frente a prompt injection: las instrucciones plantadas alteran aproximadamente el 18,0 % de las respuestas, en línea con los mejores modelos de la comparativa.
- Soporte de tool-use y function calling: etiquetado como decision-model y tool-use, orientado a enrutamiento y selección de herramientas.
- Capacidades multilingües: portugués (pt-BR) e inglés.
- Dominio administrativo: enrutamiento de actos del Diário Oficial da União por ministerio y por tipo de acto.
- No genera texto libre; su salida es estructurada (opciones con probabilidades).

## Casos de uso

- Enrutamiento de actos oficiales: dado un acto del Diário Oficial da União, decidir de qué ministerio proviene entre 33 opciones (82,9 % de acierto) y qué tipo de acto es entre 24 opciones (55,2 %), con probabilidad por opción para derivar los casos dudosos a revisión.
- Triaje de mensajes ciudadanos: clasificar quejas, solicitudes o consultas y asignarlas al servicio municipal correspondiente (por ejemplo, iluminación pública) con una probabilidad calibrada que permite automatizar solo los casos decididos.
- Priorización de urgencias: asignar un nivel de urgencia a una solicitud mediante una pregunta de puntuación, usando la probabilidad de que el nivel verdadero esté a una distancia de uno para decidir si se automatiza o se escala a un operador humano.
- Clasificación documental en administración pública: etiquetar expedientes, oficios y comunicaciones según categorías predefinidas, aprovechando la calibración para mantener una tasa de error controlada en producción.
- Enrutamiento de herramientas en agentes: seleccionar la herramienta o función adecuada en un pipeline de agentes gracias a su soporte de tool-use y a la salida con probabilidades por opción.
- Detección de información faltante en formularios: usar el comportamiento de When2Call para identificar cuándo una solicitud está incompleta y solicitar al usuario los datos que faltan antes de procesarla.
- Filtrado y moderación con umbral de confianza: aplicar preguntas de sí/no (por ejemplo, si un mensaje es una queja) y usar la probabilidad para decidir la acción automática o la revisión humana.
- Verificación de robustez frente a inyección de instrucciones: desplegar el modelo en entornos donde los textos de entrada pueden contener instrucciones maliciosas, apoyándose en su resistencia medida (18,0 % de éxito de inyección).

## Benchmarks y rendimiento

Resultados de la model card (precisión en %, salvo indicación contraria; negrita = mejor de la fila). Todos los ítems provienen de particiones de test no vistas durante el entrenamiento.

| Benchmark | Martelo-1 (4B) | S5-nano (4B, base) | pplx-decider-flash-v1.3 (4B) | h2o-lightning-4b (4B) | decider-4b (4B) | kev-4b (4B) | d1-3B (3B) | laya-multilingual (0,3B) |
|---|---|---|---|---|---|---|---|---|
| DOU: ministerio del acto (1.500 ítems, 33 opciones) | **82,9** | 79,9 | 65,6 | 66,1 | 66,2 | 68,6 | 63,0 | 30,2 |
| DOU: tipo de acto (1.285 ítems, 24 opciones) | **55,2** | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Datos adicionales reportados en la model card:

| Métrica | Martelo-1 | Referencia |
|---|---|---|
| Enrutamiento DOU (todos los modelos abiertos, 26) | 82,9 % (mejor) | pplx-decider-v1.3 (27B): 81,3 % |
| Éxito de prompt injection (menor es mejor) | 18,0 % | Wald-26B-A4B: 17,4 %; d3-flash: 17,7 % |
| When2Call (solicita información faltante) | 94,5 % | S5-nano: 52,0 % |
| Media de los seis benchmarks públicos en portugués | 78,9 (segundo) | pplx-decider-v1.3: 79,2 |
| Procedimientos y formatos en redacciones y tipos nunca entrenados | 58,8 (segundo) | Shisa DE-2: 63,0 |

La model card indica que Martelo-1 supera a cada uno de los 15 modelos de decisión abiertos de hasta 4B en los benchmarks públicos en portugués, con intervalos de confianza pareados del 95 % todos por encima de cero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,2B parámetros en safetensors (fp16/bf16) se requieren aproximadamente 8,4 GB de pesos, más memoria para activaciones y KV cache.
- GPU recomendadas: H100 para la latencia reportada (165 ms por pregunta sobre un texto de 3.000 tokens). Para despliegue en producción se puede usar A100 o H100; no se especifican requisitos mínimos.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo en la información disponible; por tamaño, cabría en GPUs con 12-16 GB o más en precisión reducida, pero no hay datos oficiales.
- Opciones de despliegue: transformers (librería declarada); compatible con endpoints (tag endpoints_compatible). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 165 ms por pregunta sobre un texto de 3.000 tokens en una H100 (dato de la model card). No se reporta throughput agregado ni latencia en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Martelo-1 | 4,2B | no disponible | DOU ministerio 82,9 %; media PT 78,9; inyección 18,0 % | Apache 2.0 | Hugging Face |
| pplx-decider-flash-v1.3 | 4B | no disponible | DOU ministerio 65,6 %; media PT 79,2 | no disponible | Hugging Face |
| pplx-decider-v1.3 | 27B | no disponible | DOU ministerio 81,3 %; media PT 79,2 | no disponible | Hugging Face |
| S5-nano (base) | 4B | no disponible | DOU ministerio 79,9 %; When2Call 52,0 % | no disponible | Hugging Face |
| h2o-lightning-4b | 4B | no disponible | DOU ministerio 66,1 % | no disponible | Hugging Face |

Martelo-1 destaca por combinar el mejor resultado en enrutamiento DOU entre 26 modelos abiertos con un tamaño de 4,2B, empatando en la práctica con un modelo de 27B (pplx-decider-v1.3) y superando a su propio modelo base (S5-nano) en 3 puntos en esa tarea y en más de 40 puntos en When2Call.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre; solo responde preguntas tipadas con opciones y probabilidades.
- Cobertura lingüística limitada a portugués (pt-BR) e inglés; no se garantiza rendimiento en otras lenguas.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al operar sobre textos administrativos brasileños puede heredar sesgos del corpus del modelo base.
- Riesgo de alucinación: al no generar texto, el riesgo se traslada a decisiones erróneas con alta confianza; la calibración y la bandera de "decidido" mitigan pero no eliminan este riesgo.
- Robustez imperfecta: el 18,0 % de éxito de prompt injection indica que las instrucciones plantadas aún pueden alterar una parte de las respuestas.
- Rendimiento moderado en tipos de acto DOU (55,2 %) y en redacciones y formatos nunca entrenados (58,8), lo que limita su uso autónomo en esas tareas.
- Licencia Apache 2.0: permite uso comercial, pero el autor lo declara proyecto independiente y no oficial de Maritaca AI; conviene verificar la licencia del modelo base S5-nano para producción.
- Longitud de contexto y cuantizaciones no documentadas: dificulta planificar despliegues con textos muy largos o en hardware limitado.
- Proyecto con pocas descargas (240) y reciente (creado en diciembre de 2026): menor validación comunitaria que modelos establecidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fabriciocarraro/Martelo-1
- Modelo base S5-nano: https://huggingface.co/maritaca-ai/S5-nano
- pplx-decider-flash-v1.3: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- h2o-lightning-4b: https://huggingface.co/h2oai/h2o-lightning-4b
- decider-4b: https://huggingface.co/Mapika/decider-4b
- kev-4b: https://huggingface.co/jaredpalmer/kev-4b
- d1-3B: https://huggingface.co/LiquidAI/d1-3B
- laya-multilingual: https://huggingface.co/convaiinnovations/laya-multilingual
