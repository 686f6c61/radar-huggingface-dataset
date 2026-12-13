# flintglass/PrismMCP-Clean-9B-GGUF

## Resumen

PrismMCP-Clean-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo flintglass/PrismMCP-Clean-9B, un ajuste fino de Qwen/Qwen3.5-9B orientado especificamente a agentes que operan sobre el Model Context Protocol (MCP). Lo desarrolla Flintglass Labs y su proposito es mejorar la fiabilidad de los modelos a la hora de encadenar llamadas a herramientas, recuperarse de errores, despachar herramientas en paralelo y sintetizar JSON estructurado, tareas en las que los modelos base genericos suelen fallar. El modelo conserva los 8.953.803.264 parametros del original (aproximadamente 9B) y se publica bajo licencia Apache-2.0, sin dependencias de datos de Salesforce xLAM segun declara el autor.

La relevancia de esta ficha radica en que el autor publica una evaluacion cuantitativa sobre 1.144 pasos multi-turno de MCP repartidos en 469 trayectorias de test, comparando el modelo ajustado con el base bajo decodificacion greedy identica. El ajuste mejora la tasa de exito del 47,29% al 57,69% (+10,40 puntos) y reduce el consumo medio de tokens de 97,3 a 72,1 (-25,9%), lo que indica respuestas mas concisas ademas de mas correctas. Esta version GGUF incluye cuantizaciones Q4_K_M, Q5_K_M y Q8_0 verificadas con llama.cpp, lo que permite desplegar el modelo en hardware de consumo sin GPU de datacenter.

El modelo esta entrenado y evaluado unicamente en ingles y no declara capacidades multimodales ni de audio. Su interes principal para desarrolladores es practico: ofrece una mejora medible en tareas de function calling dentro del ecosistema MCP con una licencia permisiva y pesos disponibles en BF16 y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF); BF16 en el repo base |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (esta version); safetensors BF16 en el modelo base |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only heredado de Qwen/Qwen3.5-9B, sin modificaciones estructurales declaradas. El ajuste se realizo sobre el dataset flintglass/PrismMCP-Agent-Corpus, un corpus propio de trayectorias de agente MCP. El autor indica que se selecciono el checkpoint de la epoca 3 estrictamente por validacion (512 pasos, tasa de acierto del 50,00%), lo que sugiere un proceso de entrenamiento supervisado con seleccion de checkpoint por rendimiento en validacion y no por test. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal no esta en la arquitectura sino en el objetivo de entrenamiento: el modelo se optimiza para cinco habilidades concretas de agentes MCP (abstencion y clarificacion, recuperacion de errores y reintento, cadenas multi-paso de herramientas, despacho paralelo de herramientas y sintesis de JSON estructurado). La evaluacion se realiza con una funcion determinista verify_tool_calls() y decodificacion greedy (temperature=0.0, max_tokens=384, enable_thinking=False), lo que hace los resultados reproducibles. Las cuantizaciones GGUF se generaron con llama.cpp y el autor afirma que Q4_K_M supero una prueba de humo en vivo con llama-cli.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de agente.
- Function calling y tool calling en el contexto del Model Context Protocol (MCP).
- Encadenamiento multi-paso de herramientas (multi_step_tool_chain).
- Despacho paralelo de herramientas (parallel_tool_dispatch).
- Recuperacion de errores y reintento ante fallos de herramientas (error_recovery_retry).
- Sintesis de JSON estructurado (structured_json_synthesis).
- Abstencion y solicitud de clarificacion cuando falta informacion (abstention_clarification).
- Capacidades multilingues: solo ingles declarado.
- Modo thinking: la evaluacion se realizo con enable_thinking=False; no se documentan resultados con modo thinking activado.

## Casos de uso

- Orquestacion de agentes MCP en produccion: el modelo puede actuar como cerebro de un agente que descubre y ejecuta herramientas MCP, con una tasa de exito medida del 57,69% en trayectorias multi-turno, superior al 47,29% del base.
- Pipelines de function calling con validacion estricta: la mejora de +14,56 puntos en structured_json_synthesis (del 30,65% al 45,21%) lo hace adecuado para generar payloads JSON validables en sistemas con esquemas estrictos.
- Automatizacion de tareas con reintentos: la mejora de +11,99 puntos en error_recovery_retry (del 43,07% al 55,06%) permite construir agentes que se recuperan de fallos de API o respuestas malformadas sin intervencion humana.
- Ejecucion paralela de herramientas: con +7,24 puntos en parallel_tool_dispatch, es util en escenarios donde el agente debe lanzar varias llamadas simultaneas (por ejemplo, consultas a varios servicios) y agregar resultados.
- Asistentes que piden aclaraciones: la tasa del 97,71% en abstention_clarification lo hace apropiado para agentes de atencion al cliente que deben solicitar datos faltantes en lugar de inventarlos.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo con llama.cpp u Ollama en equipos sin GPU de datacenter, reduciendo costes de inferencia en prototipos y entornos de desarrollo.
- Integracion en CI/CD para pruebas de agentes: al ser determinista con temperature=0.0 y consumir menos tokens (72,1 de media frente a 97,3), puede usarse como componente de pruebas automatizadas de flujos de herramientas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el modelo BF16 sin cuantizar, evaluados con verify_tool_calls() determinista, greedy, max_tokens=384 y enable_thinking=False, sobre n=1.144 pasos multi-turno MCP en 469 trayectorias de test.

| Modelo | Modo de evaluacion | Aciertos / Total | Tasa de exito | Tokens medios |
|---|---|---:|---:|---:|
| Qwen/Qwen3.5-9B (base) | Greedy identico (max=384) | 541 / 1.144 | 47,29% | 97,3 |
| flintglass/PrismMCP-Clean-9B | Greedy identico (max=384) | 660 / 1.144 | 57,69% | 72,1 |
| Delta vs base identico | — | +119 | +10,40 pts | -25,2 (-25,9%) |

Desglose por habilidad MCP (n=1.144):

| Habilidad MCP | Pasos | Base | PrismMCP-Clean-9B | Delta |
|---|---:|---:|---:|---:|
| abstention_clarification | 131 | 89,31% | 97,71% | +8,40 pts |
| error_recovery_retry | 267 | 43,07% | 55,06% | +11,99 pts |
| multi_step_tool_chain | 333 | 52,25% | 60,36% | +8,11 pts |
| parallel_tool_dispatch | 152 | 36,18% | 43,42% | +7,24 pts |
| structured_json_synthesis | 261 | 30,65% | 45,21% | +14,56 pts |

Baselines de referencia mas grandes sin ajustar, con la misma funcion verify_tool_calls() y n=1.144:

| Modelo | Tasa de exito | Tokens medios |
|---|---:|---:|
| Qwen/Qwen3.6-35B-A3B (base) | 50,35% (576 / 1.144) | 94,3 |
| Qwen/Qwen3.8-27B (base) | 46,07% (527 / 1.144) | 102,1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa para un modelo de aproximadamente 9B, Q4_K_M requiere del orden de 5-6 GB, Q5_K_M del orden de 6-7 GB y Q8_0 del orden de 9-10 GB, mas overhead de contexto.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) o RTX 3090 pueden ejecutar Q8_0 con contexto amplio; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas para Q4_K_M y con 12 GB o mas para Q8_0, aunque el autor no publica cifras de VRAM.
- Opciones de despliegue: llama.cpp (llama-cli verificado por el autor), Ollama, y cualquier runtime compatible con GGUF. El modelo base BF16 puede servirse con vLLM o TGI.
- Latencia y throughput: no disponibles. El autor solo reporta el consumo medio de tokens de salida (72,1 frente a 97,3 del base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de exito MCP (n=1.144) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| flintglass/PrismMCP-Clean-9B-GGUF | 8,95B | no disponible | 57,69% | Apache-2.0 | GGUF y BF16 en Hugging Face |
| Qwen/Qwen3.5-9B (base) | aproximadamente 9B | no disponible | 47,29% | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | 35B (MoE, 3B activos) | no disponible | 50,35% | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | 46,07% | no disponible en la informacion | Hugging Face |

El dato destacable es que el modelo ajustado de 9B supera en la tarea MCP a los baselines base de 27B y 35B-A3B, lo que sugiere que el ajuste especifico compensa la diferencia de tamano en este dominio concreto.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3.5-9B hereda los sesgos del modelo base, no evaluados en la model card.
- Riesgo de alucinacion: la tasa de exito del 57,69% implica que aproximadamente 4 de cada 10 pasos multi-turno fallan en el conjunto de test; no es adecuado para flujos autonomos sin validacion externa.
- Limitaciones de idioma: solo se declara ingles; el rendimiento en castellano no esta evaluado.
- Limitaciones de contexto: la longitud de contexto no se especifica en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-9B del que deriva.
- Caveat de evaluacion: los resultados se midieron sobre el modelo BF16 sin cuantizar; las cuantizaciones GGUF solo pasaron una prueba de humo con llama-cli, por lo que el rendimiento real de Q4_K_M, Q5_K_M y Q8_0 puede diferir.
- Caveat de thinking: la evaluacion se hizo con enable_thinking=False; no hay datos sobre el comportamiento con modo thinking activado.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismMCP-Clean-9B-GGUF
- Modelo base BF16: https://huggingface.co/flintglass/PrismMCP-Clean-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismMCP-Agent-Corpus
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
