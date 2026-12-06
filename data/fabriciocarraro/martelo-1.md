# fabriciocarraro/Martelo-1

## Resumen

Martelo-1 es un modelo de decisión especializado en portugués de Brasil, desarrollado por Fabrício Carraro como proyecto independiente (no es un lanzamiento oficial de Maritaca AI). Se trata de un fine-tuning supervisado del modelo base maritaca-ai/S5-nano, un transformer de 4.205.751.296 parámetros (4,2B) con arquitectura qwen3_5_text. A diferencia de los modelos generativos convencionales, Martelo-1 no produce texto: lee un estado (un texto o un valor JSON) y responde a preguntas tipadas sobre él (elección entre opciones, sí/no o puntuación), devolviendo cada respuesta con una probabilidad calibrada y una marca de "decidido".

El modelo está orientado a la administración pública brasileña y a tareas de enrutamiento y clasificación documental, con especial énfasis en actos del Diário Oficial da União (DOU). Su relevancia actual radica en que combina un tamaño reducido (4,2B) con resultados que, según la model card, superan a modelos de decisión abiertos de hasta 4B en los benchmarks públicos en portugués, y compiten con modelos mucho mayores (hasta 27B) en tareas de enrutamiento de actos oficiales.

La propuesta diferencial es la calibración: cada respuesta incluye una probabilidad y un indicador de si el modelo considera que puede decidir con garantías, lo que permite derivar los casos dudosos a revisión humana. Está publicado bajo licencia Apache 2.0 y soporta portugués e inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (qwen3_5_text), fine-tuning de maritaca-ai/S5-nano |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pt (portugués de Brasil), en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tamaño del repositorio | 8,4 GB |
| Modelo base | maritaca-ai/S5-nano |
| Descargas | 161 |
| Likes | 10 |

## Arquitectura y entrenamiento

Martelo-1 parte de maritaca-ai/S5-nano, un modelo de 4,2B parámetros con arquitectura etiquetada como qwen3_5_text en los metadatos de Hugging Face. Sobre esa base se aplica un fine-tuning supervisado orientado a decisión y clasificación, no a generación de texto libre. El modelo no genera tokens de respuesta abierta: recibe un estado (texto o JSON) y una pregunta tipada, y devuelve una distribución de probabilidad sobre las opciones posibles, junto con una marca de "decidido" cuando la confianza supera un umbral.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se indica que todos los ítems de evaluación provienen de splits de test que el modelo nunca vio durante el entrenamiento, y que se evaluó frente a 26 modelos de decisión abiertos. La innovación técnica destacable es el enfoque de calibración: el modelo no solo elige la opción más probable, sino que cuantifica la incertidumbre y decide cuándo conviene derivar la tarea a una persona. Según la model card, en el benchmark When2Call solicita la información faltante en el 94,5 % de las tareas que la requieren (frente al 52,0 % del modelo base S5-nano).

## Capacidades

- Clasificación y decisión tipada: elección entre opciones (choice), preguntas de sí/no y puntuaciones (score) sobre un estado de entrada.
- Probabilidad calibrada por opción y marca de "decidido" para umbralizar la confianza.
- Detección de información faltante: pide los datos que faltan en lugar de decidir a ciegas (When2Call).
- Enrutamiento de actos administrativos: identificación del ministerio de origen y del tipo de acto en textos del DOU.
- Robustez frente a inyección de instrucciones (prompt injection) en el texto de entrada.
- Soporte de tool-use y function calling, según las etiquetas del repositorio.
- Capacidades multilingües limitadas a portugués e inglés.
- No genera texto: su salida es una decisión estructurada con probabilidades.

## Casos de uso

- Enrutamiento de actos del Diário Oficial da União: dado el texto de un acto, determinar qué ministerio lo publica (33 opciones) y de qué tipo es (24 opciones), con probabilidad asociada. Es el caso para el que el modelo muestra mejores resultados (82,9 % en ministerio).
- Triaje de atención ciudadana: clasificar mensajes de ciudadanos en categorías de servicio municipal (por ejemplo, iluminación pública) con una probabilidad calibrada que permite derivar los casos dudosos a un operario humano.
- Detección de quejas y solicitudes: responder preguntas de sí/no sobre si un texto constituye una queja, una solicitud o una denuncia, con umbral de confianza configurable.
- Priorización por urgencia: asignar un nivel de urgencia (score) a incidencias o expedientes, usando la mediana y el intervalo de confianza para decidir si se requiere revisión manual.
- Clasificación documental en back-office administrativo: etiquetar expedientes, formularios o correos entrantes en flujos de gestión pública, integrado como paso previo a sistemas de tramitación.
- Filtrado y moderación de entradas con robustez ante inyección: usar el modelo para decidir sobre textos que pueden contener instrucciones maliciosas, aprovechando su resistencia medida a prompt injection (18,0 % de éxito).
- Decisión asistida en pipelines de agentes: emplear el modelo como componente de decisión (tool-use) dentro de un agente mayor, donde cada paso requiere elegir una acción entre un conjunto finito con confianza cuantificada.

## Benchmarks y rendimiento

Datos de la model card (precisión en %, salvo indicación; negrita = mejor de la fila). Todos los ítems provienen de splits de test no vistos.

| Benchmark | Martelo-1 (4B) | S5-nano (4B, base) | pplx-decider-flash-v1.3 (4B) | h2o-lightning-4b (4B) | decider-4b (4B) | kev-4b (4B) | d1-3B (3B) | laya-multilingual (0,3B) |
|---|---|---|---|---|---|---|---|---|
| DOU: ministerio del acto (1.500 ítems, 33 opciones) | **82,9** | 79,9 | 65,6 | 66,1 | 66,2 | 68,6 | 63,0 | 30,2 |
| DOU: tipo de acto (1.285 ítems, 24 opciones) | **55,2** | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

Otros resultados citados en la model card:

| Métrica | Martelo-1 | Referencia |
|---|---|---|
| Enrutamiento DOU (ministerio), frente a 26 modelos abiertos | 82,9 % (mejor de todos) | pplx-decider-v1.3 (27B): 81,3 % |
| Robustez a prompt injection (menor es mejor) | 18,0 % | Wald-26B-A4B: 17,4 %; d3-flash: 17,7 % |
| When2Call (petición de información faltante) | 94,5 % | S5-nano: 52,0 % |
| Media de los seis benchmarks públicos en portugués | 77,2 (segundo) | pplx-decider-v1.3: 79,2 |
| Habilidades (procedimientos y formatos no entrenados) | 58,8 (segundo) | Shisa DE-2: 63,0 |

Latencia indicada: 165 ms por pregunta sobre un texto de 3.000 tokens en una H100.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,2B parámetros en safetensors, los pesos en fp16 rondan los 8,4 GB (tamaño del repo), por lo que se necesita al menos una GPU con ~10 GB libres para fp16.
- GPU recomendadas: H100 (latencia medida de 165 ms por pregunta en textos de 3.000 tokens); A100 como alternativa de centro de datos.
- GPU de consumo: no se confirma en la información disponible; por tamaño, cabría en GPUs con 12-16 GB o más en fp16, y en 8 GB con cuantización, aunque no se documentan formatos GGUF ni cuantizaciones publicadas.
- Opciones de despliegue: transformers (librería indicada); no se confirman vLLM, llama.cpp, Ollama ni TGI en la información disponible. El repositorio incluye la etiqueta endpoints_compatible.
- Latencia y throughput: 165 ms por pregunta en H100 con texto de 3.000 tokens; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | DOU ministerio | Prompt injection | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Martelo-1 | 4,2B | no disponible | 82,9 % | 18,0 % | Apache 2.0 | Hugging Face |
| pplx-decider-flash-v1.3 | 4B | no disponible | 65,6 % | no disponible en el extracto | no disponible | Hugging Face |
| pplx-decider-v1.3 | 27B | no disponible | 81,3 % | no disponible en el extracto | no disponible | Hugging Face |
| S5-nano (base) | 4B | no disponible | 79,9 % | no disponible en el extracto | no disponible | Hugging Face |
| h2o-lightning-4b | 4B | no disponible | 66,1 % | no disponible en el extracto | no disponible | Hugging Face |

Martelo-1 destaca por obtener el mejor resultado en enrutamiento DOU entre los 26 modelos abiertos evaluados, empatando en la práctica con un modelo de 27B, y por su calibración y detección de información faltante. En la media de los seis benchmarks públicos en portugués queda segundo (77,2) por detrás de pplx-decider-v1.3 (79,2).

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre; solo responde a preguntas tipadas (elección, sí/no, puntuación).
- Proyecto independiente de Fabrício Carraro, no un lanzamiento oficial de Maritaca AI; el soporte y mantenimiento no están garantizados por la empresa.
- Idiomas limitados a portugués (Brasil) e inglés; el rendimiento en otras lenguas no está documentado.
- Longitud de contexto no especificada en la información disponible; los ejemplos de latencia usan textos de 3.000 tokens, pero no se confirma el máximo.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de decisiones erróneas con alta confianza; la calibración mitiga pero no elimina este riesgo, por lo que se recomienda umbral y revisión humana.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre datos de administración pública brasileña, puede heredar sesgos de ese corpus.
- La evaluación se limita a los benchmarks reportados por el autor; no hay validación independiente disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base S5-nano.
- El repositorio tiene pocas descargas (161) y likes (10), lo que sugiere adopción temprana y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fabriciocarraro/Martelo-1
- Modelo base: https://huggingface.co/maritaca-ai/S5-nano
- pplx-decider-flash-v1.3: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- h2o-lightning-4b: https://huggingface.co/h2oai/h2o-lightning-4b
- decider-4b: https://huggingface.co/Mapika/decider-4b
- kev-4b: https://huggingface.co/jaredpalmer/kev-4b
- d1-3B: https://huggingface.co/LiquidAI/d1-3B
- laya-multilingual: https://huggingface.co/convaiinnovations/laya-multilingual
