# flintglass/PrismMCP-Clean-27B

## Resumen

PrismMCP-Clean-27B es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.8-27B desarrollado por Flintglass Labs, orientado de forma especifica a la orquestacion de servidores MCP (Model Context Protocol) en conversaciones multi-turno. El modelo parte de una base densa de 27.781 millones de parametros y se especializa en la generacion de llamadas a herramientas, la recuperacion de errores con reintentos, el despacho paralelo de herramientas y la sintesis de JSON estructurado dentro de flujos de agente. Se distribuye bajo licencia Apache-2.0, lo que lo hace apto para uso comercial sin restricciones adicionales.

La relevancia del modelo radica en su enfoque de procedencia limpia: se entrena exclusivamente con el corpus sintetico PrismMCP-Agent-Corpus, generado por el propio autor, sin recurrir a datos de terceros como Salesforce xLAM ni a material con licencias no comerciales. Esto simplifica la trazabilidad legal en entornos de produccion. El ajuste se realiza mediante LoRA con rango 32 sobre todas las capas lineales, fusionado a BF16 limpio, y se publican tambien los pesos LoRA independientes.

El modelo declara un incremento de 12,93 puntos porcentuales en la tasa de exito multi-turno frente a su base sin ajustar, medido sobre 1.144 pasos de evaluacion con decodificacion greedy identica. Su tamano de 27B lo situa en la franja de modelos densos de gama alta, desplegable en GPUs profesionales y, con cuantizacion agresiva, en hardware de consumo de gran capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B, tag `qwen3_5`) |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K (repo separado); pesos base en BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); LoRA en `lora/`; GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo es un transformer denso heredado de Qwen/Qwen3.8-27B, sin modificaciones estructurales en la arquitectura. El ajuste se aplica mediante LoRA con rango 32 sobre todas las capas lineales, y los adaptadores se fusionan posteriormente en pesos BF16 limpios para producir un checkpoint autonomo. Ademas, se incluyen los pesos LoRA sin fusionar en el subdirectorio `lora/`, lo que permite reutilizar el adaptador sobre la base original.

El entrenamiento utiliza exclusivamente el split `train` de flintglass/PrismMCP-Agent-Corpus, compuesto por 2.392 trayectorias MCP multi-turno y 5.807 pasos de asistente. El corpus cubre cadenas de herramientas multi-paso, recuperacion de errores y reintentos, despacho paralelo de herramientas, sintesis de JSON estructurado y abstencion o peticion de aclaracion. La seleccion del checkpoint se realiza estrictamente sobre el split `validation` (512 pasos), eligiendo la epoca 2, con una tasa de exito de validacion que pasa del 41,02% al 53,12%. No se menciona el uso de RLHF ni DPO en la informacion disponible; el ajuste se presenta como supervisado sobre trayectorias sinteticas. La evaluacion se efectua con decodificacion greedy determinista (`temperature=0.0`, `max_tokens=384`, `enable_thinking=False`) y verificacion mediante `verify_tool_calls()`.

## Capacidades

- Generacion de texto conversacional multi-turno orientada a tareas de agente.
- Llamada a funciones y herramientas (function calling / tool calling) con verificacion determinista de llamadas.
- Orquestacion de servidores MCP: cadenas de herramientas multi-paso con dependencias entre pasos.
- Recuperacion de errores y reintentos ante fallos de herramientas.
- Despacho paralelo de multiples herramientas en un mismo turno.
- Sintesis de JSON estructurado como salida de las llamadas.
- Abstencion y peticion de aclaracion cuando falta informacion o la peticion es ambigua.
- Razonamiento multi-paso dentro de flujos de agente.
- Capacidad multilingue limitada al ingles segun la model card.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (el autor evalua con `enable_thinking=False`).

## Casos de uso

- Orquestacion de agentes con MCP: el modelo actua como cerebro que decide que herramienta invocar en cada turno de una conversacion con un servidor MCP, encadenando llamadas segun las dependencias detectadas. Su entrenamiento especifico en cadenas multi-paso lo hace adecuado para este rol.
- Automatizacion de pipelines con herramientas externas: integrado en un orquestador que expone funciones (APIs, bases de datos, servicios internos), el modelo genera las llamadas con los argumentos correctos y sintetiza la respuesta en JSON estructurado, lo que facilita el parseo aguas abajo.
- Asistentes de soporte tecnico con acceso a herramientas: el modelo puede gestionar conversaciones multi-turno en las que consulta sistemas de tickets, estado de servicios o documentacion mediante llamadas a herramientas, y pide aclaracion cuando la consulta es ambigua (su tasa de acierto en abstencion es del 97,71%).
- Recuperacion ante fallos en produccion: cuando una herramienta devuelve error, el modelo reintenta con parametros corregidos o rutas alternativas, gracias a su entrenamiento en `error_recovery_retry` (57,68% de exito frente al 45,69% de la base).
- Despacho paralelo de herramientas: en flujos donde varias consultas son independientes, el modelo puede emitir multiples llamadas en un mismo turno, reduciendo la latencia total del agente (46,05% de exito en este skill).
- Generacion de payloads JSON para integraciones: el modelo produce estructuras JSON validas para APIs y webhooks, con una mejora de 14,95 puntos en `structured_json_synthesis` respecto a la base.
- Prototipado de agentes en investigacion: al ser Apache-2.0 y con procedencia sintetica limpia, sirve como base para experimentos de investigacion sobre orquestacion de herramientas sin ataduras de licencia.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split `test` (469 trayectorias, 1.144 pasos), con decodificacion greedy identica (`temperature=0.0`, `max_tokens=384`, `enable_thinking=False`):

| Modelo | Modo de evaluacion | Pasos superados / total | Tasa de exito | Tokens medios |
|---|---|---:|---:|---:|
| Qwen/Qwen3.8-27B (base) | Greedy identico (`max=384`) | 527 / 1144 | 46,07% | 102,1 |
| flintglass/PrismMCP-Clean-27B | Greedy identico (`max=384`) | 675 / 1144 | 59,00% | 73,1 |
| Delta frente a la base | — | +148 | +12,93 pts | -29,0 (-28,4%) |

Desglose por habilidad MCP (n = 1.144):

| Habilidad MCP | Pasos | Base | PrismMCP-Clean-27B | Delta |
|---|---:|---:|---:|---:|
| `abstention_clarification` | 131 | 77,10% | 97,71% | +20,61 pts |
| `error_recovery_retry` | 267 | 45,69% | 57,68% | +11,99 pts |
| `multi_step_tool_chain` | 333 | 48,65% | 60,96% | +12,31 pts |
| `parallel_tool_dispatch` | 152 | 40,13% | 46,05% | +5,92 pts |
| `structured_json_synthesis` | 261 | 31,03% | 45,98% | +14,95 pts |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 64-80 GB.
- VRAM estimada en GGUF Q4_K_M: en torno a 17-18 GB; Q5_K_M: aproximadamente 20-21 GB; Q6_K: aproximadamente 24-25 GB.
- GPUs recomendadas: A100 80GB, H100 80GB o H200 para BF16 sin cuantizar; A6000 48GB o L40S 48GB para cuantizaciones Q6_K; RTX 4090 24GB para Q4_K_M o Q5_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 24GB con Q4_K_M o Q5_K_M, y en RTX 3090 24GB con las mismas cuantizaciones.
- Opciones de despliegue: vLLM y TGI para BF16 en servidor; llama.cpp y Ollama para las variantes GGUF; el repositorio GGUF separado facilita el uso en entornos de inferencia local.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismMCP-Clean-27B | 27,78B denso | No disponible | Orquestacion MCP multi-turno | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.8-27B (base) | 27B denso | No disponible | Proposito general | Apache-2.0 | Hugging Face |
| Alternativas de orquestacion de agentes de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa disponible es con el modelo base Qwen/Qwen3.8-27B, sobre el que se documenta una mejora de 12,93 puntos en la tasa de exito multi-turno. No se dispone de datos de otros modelos comparables de orquestacion MCP en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea inferior.
- El corpus de entrenamiento es 100% sintetico y generado por el propio autor, lo que puede introducir sesgos de distribucion que no reflejen la variabilidad de herramientas y APIs del mundo real.
- La tasa de exito absoluta en el split de test es del 59,00%, lo que implica que aproximadamente 4 de cada 10 pasos fallan; no es adecuado para flujos criticos sin verificacion externa.
- El skill con peor rendimiento es `parallel_tool_dispatch` (46,05%), por lo que el despacho paralelo debe validarse con cuidado en produccion.
- Riesgo de alucinacion en la generacion de argumentos de herramientas y payloads JSON; se recomienda validacion determinista de las llamadas (como el `verify_tool_calls()` usado en la evaluacion).
- La longitud de contexto no se declara en la model card; debe verificarse contra la del modelo base antes de disenar flujos con historiales largos.
- El modelo se evalua con `enable_thinking=False`; no se documenta el comportamiento con modo de razonamiento activado.
- Aunque la licencia es Apache-2.0 y la procedencia de datos es limpia, el uso comercial debe acompanarse de una evaluacion propia sobre el dominio objetivo, dado que los benchmarks publicados son del autor y sobre datos sinteticos.
- El modelo se publico el 12 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismMCP-Clean-27B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismMCP-Clean-27B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismMCP-Agent-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
