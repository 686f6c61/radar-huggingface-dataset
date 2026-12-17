# fabriciocarraro/Martelo-1

## Resumen

Martelo-1 es un modelo de decisión especializado en portugués de Brasil, desarrollado por Fabrício Carraro como proyecto independiente (no es una release oficial de Maritaca AI). Se obtiene mediante fine-tuning de maritaca-ai/S5-nano, un modelo de 4.205.751.296 parámetros (aproximadamente 4,2B), y su propósito no es generar texto, sino responder preguntas tipadas sobre un estado de entrada (un texto o un valor JSON): elección entre opciones, sí/no o una puntuación, cada una con una probabilidad calibrada y un indicador de "decidido".

El modelo está orientado a administración pública, clasificación y uso de herramientas, con especial énfasis en documentos oficiales brasileños como los actos del Diário Oficial da União. Su relevancia actual radica en que ofrece un enfoque de "modelo de decisión" calibrado y de tamaño contenido (4,2B), con capacidad declarada de pedir información faltante cuando es necesario, lo que lo hace apto para flujos de triaje y enrutamiento donde la incertidumbre debe ser explícita.

La información disponible no detalla la arquitectura interna ni la longitud de contexto del modelo; los metadatos del Hub indican el tag `qwen3_5_text` y una licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (tag de arquitectura en el Hub: `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugues (pt, portugues de Brasil pt-BR) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Los metadatos del Hub incluyen el tag `qwen3_5_text`, lo que sugiere una base de arquitectura de tipo transformer de texto, pero no se confirma ni se detalla en la model card disponible. El modelo es un fine-tuning de maritaca-ai/S5-nano (relacion `finetune`), con 4.205.751.296 parametros totales segun los metadatos del Hub.

Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card si menciona que todos los elementos de evaluacion provienen de splits de test sobre los que Martelo-1 nunca fue entrenado, y que el modelo se evalua en tareas de clasificacion, decision y uso de herramientas, incluyendo resistencia a inyeccion de prompts. Se referencia un paper (arxiv:2612.19516) y un repositorio de codigo y resultados, que serian las fuentes para detalles de entrenamiento no incluidos aqui.

## Capacidades

- Decision tipada sobre un estado de entrada (texto o JSON): eleccion entre opciones, respuesta si/no y puntuacion, cada una con probabilidad calibrada.
- Indicador de "decidido" por respuesta, que permite derivar a revision humana cuando la confianza no alcanza el umbral.
- Clasificacion de documentos administrativos: identificacion del ministerio emisor de un acto del DOU y del tipo de acto.
- Capacidad de pedir informacion faltante cuando la tarea lo requiere (evaluado en When2Call, con 94,5 % de acierto en tareas que la necesitan, frente al 52,0 % del modelo base S5-nano).
- Uso de herramientas (tag `tool-use`) y orientacion a flujos de decision multi-paso.
- Multilingue limitado a portugues (pt-BR) e ingles.
- No genera texto libre: su salida son probabilidades y etiquetas de decision.

## Casos de uso

- Enrutamiento de actos oficiales del Diario Oficial da Uniao: clasificar que ministerio emite un acto y de que tipo es, usando la probabilidad calibrada para derivar a revision humana los casos por debajo del umbral de confianza.
- Triaje de solicitudes ciudadanas: clasificar mensajes de ciudadanos por servicio municipal (por ejemplo, iluminacion publica), detectar si constituyen una queja y asignar un nivel de urgencia con probabilidad asociada.
- Automatizacion de atencion al ciudadano con derivacion controlada: el indicador "decidido" permite que solo las decisiones con confianza suficiente se automaticen y el resto pase a un agente humano.
- Clasificacion documental en back-office publico: etiquetado de expedientes y formularios en portugues de Brasil con salidas tipadas y calibradas, integrable en pipelines de gestion documental.
- Deteccion de informacion faltante en formularios: usar la capacidad de pedir datos ausentes (When2Call) para generar solicitudes de completado antes de tomar una decision.
- Filtrado y moderacion con resistencia a inyeccion de prompts: el modelo muestra una tasa de exito de inyeccion del 18,0 %, lo que lo hace util en entornos donde los textos de entrada pueden contener instrucciones maliciosas.
- Evaluacion de riesgo en flujos de concesion de servicios: puntuaciones calibradas de urgencia o prioridad para ordenar colas de tramitacion.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a precision en porcentaje sobre splits de test no vistos durante el entrenamiento. La tabla siguiente recoge los datos disponibles frente a modelos de decision abiertos de tamano similar (hasta 4B):

| Benchmark | Martelo-1 (4B) | S5-nano (4B, base) | pplx-decider-flash-v1.3 (4B) | h2o-lightning-4b (4B) | decider-4b (4B) | kev-4b (4B) | d1-3B (3B) | laya-multilingual (0,3B) |
|---|---|---|---|---|---|---|---|---|
| DOU: ministerio emisor (1.500 items, 33 opciones) | 82,9 | 79,9 | 65,6 | 66,1 | 66,2 | 68,6 | 63,0 | 30,2 |
| DOU: tipo de acto (1.285 items, 24 opciones) | no disponible en el extracto | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| When2Call (peticion de informacion faltante) | 94,5 | 52,0 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Inyeccion de prompts (menor es mejor) | 18,0 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Datos adicionales citados en la model card: en el enrutamiento de actos del DOU, Martelo-1 obtiene la puntuacion mas alta de los 26 modelos de decision abiertos evaluados (82,9 %), a la par con pplx-decider-v1.3 (27B, 81,3 %). En la media de los seis benchmarks publicos de portugues, Martelo-1 queda segundo con 78,8, por detras de pplx-decider-v1.3 con 79,2. En la tarea de procedimiento y formatos en formulaciones y tipos no entrenados, Martelo-1 queda segundo con 58,8, tras Shisa DE-2 con 63,0. En la comparativa con Jev 1.14.0, este ultimo ocupa las posiciones sexta, quinta, cuarta y octava; las cifras de Martelo-1 sobre la mitad hasheada de cada test set son 81,3, 58,0, 78,5 y 17,5 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 4,2B parametros, la inferencia en precision completa (fp16/bf16) requeriria en torno a 8-9 GB de VRAM, y en cuantizacion de 8 bits o 4 bits se reduciria aproximadamente a la mitad o a un cuarto, respectivamente; estas cifras son estimaciones basadas en el tamano del modelo, no datos publicados.
- GPU recomendadas: no se especifican. La model card reporta 165 ms por pregunta sobre un texto de 3.000 tokens en una sola H100.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por tamano, seria plausible en GPUs de consumo con 12-16 GB o mas en cuantizacion, pero no hay datos publicados que lo verifiquen.
- Opciones de despliegue: libreria transformers (formato safetensors); el Hub indica `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 165 ms por pregunta sobre un texto de 3.000 tokens en una H100 (dato unico publicado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Martelo-1 | 4,2B | No disponible | DOU ministerio 82,9 %; When2Call 94,5 %; inyeccion 18,0 % | Apache 2.0 | Hugging Face (fabriciocarraro/Martelo-1) |
| S5-nano (modelo base) | 4,2B | No disponible | DOU ministerio 79,9 %; When2Call 52,0 % | No disponible en la informacion | Hugging Face (maritaca-ai/S5-nano) |
| pplx-decider-v1.3 | 27B | No disponible | DOU ministerio 81,3 %; media seis benchmarks PT 79,2 | No disponible en la informacion | Hugging Face (perplexity-ai/pplx-decider-flash-v1.3) |
| Shisa DE-2 | No disponible | No disponible | Procedimiento y formatos 63,0 | No disponible en la informacion | No disponible en la informacion |

La comparativa se limita a los datos publicados en la model card; no se dispone de informacion sobre contexto, licencias ni disponibilidad de los modelos alternativos salvo lo indicado.

## Limitaciones y advertencias

- El modelo no genera texto: solo produce probabilidades y etiquetas de decision sobre preguntas tipadas; no es adecuado para tareas generativas.
- Cobertura linguistica limitada a portugues (pt-BR) e ingles; no se garantiza rendimiento en otros idiomas.
- La model card no detalla sesgos conocidos ni riesgos de alucinacion especificos; al ser un modelo de clasificacion, el riesgo principal es la clasificacion erronea con confianza alta, mitigado parcialmente por la calibracion y el indicador "decidido".
- La resistencia a inyeccion de prompts es del 18,0 % de exito de ataque, lo que implica que una parte no despreciable de entradas maliciosas puede influir en la decision; deben aplicarse controles adicionales en produccion.
- Es un proyecto independiente de Fabrício Carraro y no una release oficial de Maritaca AI; el soporte y la evolucion del modelo no estan garantizados por el autor del modelo base.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; no se indican restricciones adicionales en la informacion disponible.
- No se dispone de datos sobre longitud de contexto, cuantizaciones soportadas ni requisitos de hardware verificados, lo que limita la planificacion de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/fabriciocarraro/Martelo-1
- Paper: https://arxiv.org/abs/2612.19516
- Codigo y resultados: https://github.com/fabriciocarraro/Martelo-1-paper
- Modelo base: https://huggingface.co/maritaca-ai/S5-nano
- Modelos comparados citados en la model card:
  - https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
  - https://huggingface.co/h2oai/h2o-lightning-4b
  - https://huggingface.co/Mapika/decider-4b
  - https://huggingface.co/jaredpalmer/kev-4b
  - https://huggingface.co/LiquidAI/d1-3B
  - https://huggingface.co/convaiinnovations/laya-multilingual
