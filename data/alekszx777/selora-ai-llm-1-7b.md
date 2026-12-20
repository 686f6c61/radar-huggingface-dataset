# Alekszx777/Selora-AI-LLM-1.7B

## Resumen

Selora AI LLM 1.7B es un modelo de lenguaje instruccional especializado en el control de hogares inteligentes mediante Home Assistant, la plataforma open source de domotica. Lo desarrolla Alekszx777 (bajo la organizacion Selora Homes) y se construye como un conjunto de cinco adaptadores LoRA de proposito unico fine-tuneados sobre la base Qwen3 1.7B, cada uno orientado a una intencion concreta: ejecucion de comandos, creacion de automatizaciones, respuesta sobre el estado del hogar, aclaraciones y utilidades de mantenimiento.

Cada especialista emite un objeto JSON compacto denominado "slim envelope", que actua como representacion intermedia: el modelo no ejecuta acciones ni inventa estados de dispositivos, sino que genera las llamadas de servicio, las entidades a consultar o la automatizacion YAML que la integracion de Selora AI completa contra Home Assistant en vivo. El modelo esta pensado para despliegues IoT autoalojados, privados y offline-first, ejecutandose en hardware local como Raspberry Pi 5, Mac mini o equipos tipo NUC.

La ficha corresponde a la version v0.8.1 del bundle de cinco adaptadores, que ha sido marcada como obsoleta (deprecated) en favor del modelo fusionado `selorahomes/Selora-AI-LLM-1.7B-ollama`. Los archivos siguen disponibles para integraciones anteriores al modelo fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3 1.7B) con adaptadores LoRA por especialista |
| Parametros totales | No disponible (recuento de parametros sin verificar; no inferir del tamano del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base GGUF Q6_K; adaptadores LoRA en F16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (base) + adaptadores LoRA (F16); compatible con transformers |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3 1.7B, un transformer denso de la familia Qwen3, sobre el que se han fine-tuneado cinco adaptadores LoRA independientes, uno por especialista (`command`, `automation`, `answer`, `clarification`, `utilities`). La distribucion combina una base GGUF cuantizada en Q6_K con los cinco adaptadores en F16, permitiendo a la integracion intercambiar especialistas en caliente segun la intencion detectada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica principal es el diseno de "slim envelope": cada adaptador produce un JSON minimo con claves de un solo caracter para reducir el consumo de tokens, y ese envelope se interpreta como representacion intermedia que la integracion `_convert_slim_shape` traduce a llamadas de servicio de Home Assistant, resolucion de estado en vivo, construccion de YAML o citas documentales. El modelo nunca fabrica estado de dispositivos por diseno.

## Capacidades

- Generacion de texto instruccional en ingles orientada a domotica.
- Emision de JSON estructurado ("slim envelope") por especialista: comandos, automatizaciones, respuestas, aclaraciones y utilidades.
- Soporte de tool use / function calling indirecto: el modelo genera las llamadas de servicio que la integracion ejecuta.
- Generacion de automatizaciones de Home Assistant en YAML y blueprints a partir de lenguaje natural.
- Respuestas sobre el estado del hogar mediante plantillas con marcadores `{entity_id}` que la integracion rellena con estado en vivo.
- Preguntas de aclaracion con opciones de respuesta rapida cuando una peticion es ambigua.
- Ayuda tecnica fundamentada en documentacion recuperada (bloque `RELEVANT DOCS`) con citas a los fragmentos fuente.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Control conversacional de dispositivos: el adaptador `command` traduce ordenes como "turn off the kitchen lights" en llamadas de servicio de Home Assistant que la integracion ejecuta contra el estado real de las entidades.
- Creacion de automatizaciones en lenguaje natural: el adaptador `automation` convierte descripciones en ingles ("when the front door opens after 10pm, turn on the porch light") en YAML valido de Home Assistant como borrador revisable antes de guardarse.
- Orquestacion de escenas y rutinas: encadenar acciones sobre multiples entidades ("good night" para cerrar puertas, atenuar luces y ajustar termostato) sin escribir scripts a mano.
- Preguntas y respuestas sobre el hogar: el adaptador `answer` devuelve las entidades a consultar y una plantilla de respuesta que la integracion rellena con estado en vivo, por ejemplo "is the laundry running?" o "what's the temperature upstairs?".
- Soporte tecnico fundamentado en documentacion: el adaptador `utilities` responde dudas de mantenimiento, resolucion de problemas y configuracion a partir de documentacion recuperada de Home Assistant, con citas a los fragmentos fuente.
- Asistente de hogar con privacidad primero: despliegue completamente local en Raspberry Pi 5, Mac mini o equipos tipo NUC sin dependencia de la nube, de modo que comandos y telemetria del hogar no salen de la red local.
- Deteccion de ambiguedad en la interaccion: el adaptador `clarification` formula una pregunta de seguimiento con opciones rapidas cuando la peticion del usuario no es concluyente, evitando acciones erroneas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa 1.8 GB y la base es GGUF Q6_K con adaptadores F16; el despliegue local se plantea en Raspberry Pi 5, Mac mini y equipos tipo NUC.
- GPU recomendadas: no disponible. El caso de uso declarado es hardware local de bajo consumo y despliegue en la nube via vLLM.
- Cabe en GPU de consumo: no disponible de forma explicita; el modelo base de 1.7B en Q6_K es compatible con hardware modesto, pero no se confirman modelos concretos de GPU.
- Opciones de despliegue: llama-server (runtime de la integracion de Home Assistant), Ollama y vLLM en la nube.
- Latencia y throughput: no disponible.
- Existe una variante de 14B para despliegues con 16 GB publicada como `selorahomes/Selora-AI-LLM-14B`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selora AI LLM 1.7B (este) | No disponible (base Qwen3 1.7B) | No disponible | Domotica / Home Assistant, 5 LoRA | Apache-2.0 | Hugging Face (bundle v0.8.1, deprecated) |
| Selora AI LLM 1.7B-ollama | No disponible (base Qwen3 1.7B) | No disponible | Modelo fusionado para Ollama | Apache-2.0 | Hugging Face (`selorahomes`) |
| Selora AI LLM 14B | No disponible | No disponible | Domotica, despliegue 16 GB | No disponible | Hugging Face (`selorahomes`) |
| Qwen3 1.7B (base) | 1.7B | No disponible | LLM generalista | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Version obsoleta: el bundle de cinco adaptadores fue retirado tras v0.8.1 y no recibe actualizaciones; se recomienda migrar al modelo fusionado `selorahomes/Selora-AI-LLM-1.7B-ollama`.
- El modelo no ejecuta acciones por si mismo: emite un envelope JSON que requiere la integracion de Selora AI (o un parser equivalente) para convertirse en llamadas de servicio, estado en vivo o YAML.
- Solo soporta ingles; no hay soporte multilingue declarado.
- No fabrica estado de dispositivos por diseno, pero puede generar entidades o servicios incorrectos que la integracion debe validar.
- Riesgo de alucinacion en nombres de servicios, entidades o fragmentos de YAML no presentes en el contexto inyectado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache-2.0 permite uso comercial, pero el modelo depende funcionalmente de la integracion de Home Assistant para ser util.
- El recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir del tamano del repo.

## Enlaces

- Hugging Face: https://huggingface.co/Alekszx777/Selora-AI-LLM-1.7B
- Modelo fusionado: https://huggingface.co/selorahomes/Selora-AI-LLM-1.7B-ollama
- Variante 14B: https://huggingface.co/selorahomes/Selora-AI-LLM-14B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Integracion Home Assistant: https://github.com/SeloraHomes/ha-selora-ai
- Web de Selora Homes: https://selorahomes.com
- Home Assistant: https://www.home-assistant.io/
