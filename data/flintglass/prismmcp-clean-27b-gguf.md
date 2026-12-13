# flintglass/PrismMCP-Clean-27B-GGUF

## Resumen

PrismMCP-Clean-27B-GGUF es la distribucion en cuantizaciones GGUF del modelo PrismMCP-Clean-27B, desarrollado por Flintglass Labs. Se trata de un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.8-27B orientado especificamente a tareas de agentes y function calling dentro del protocolo MCP (Model Context Protocol). El repositorio incluye tres cuantizaciones verificadas para llama.cpp: Q4_K_M, Q5_K_M y Q6_K, lo que permite desplegar el modelo en hardware de consumo con perdida de precision controlada.

El modelo resuelve el problema de la fiabilidad en cadenas de llamadas a herramientas multi-turno: segun la model card, mejora la tasa de exito global del 46,07% del base a un 59,00% sobre 1144 pasos de evaluacion, con una reduccion del 28,4% en tokens generados de media. Es relevante para desarrolladores que construyen agentes que necesitan encadenar herramientas, recuperarse de errores y sintetizar JSON estructurado de forma determinista.

Con 27.320.697.856 parametros totales, licencia Apache-2.0 limpia (sin componentes de Salesforce xLAM, segun el autor) y un corpus de entrenamiento propio (flintglass/PrismMCP-Agent-Corpus), el modelo se posiciona como una alternativa permisiva para pipelines de agentes en produccion. La longitud de contexto no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.8-27B) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K (GGUF); pesos BF16 en el repo base |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors/BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base Qwen/Qwen3.8-27B, por lo que hereda su arquitectura transformer. El autor no detalla en la model card la composicion exacta del dataset ni el numero de tokens de entrenamiento, aunque si indica que se entreno sobre el corpus flintglass/PrismMCP-Agent-Corpus, orientado a pasos multi-turno de MCP. El checkpoint seleccionado corresponde a la epoca 2, elegido estrictamente sobre validacion (512 pasos, tasa de exito de validacion del 41,02% al 53,12%).

La evaluacion se realizo con decodificacion greedy determinista (temperature=0.0, max_tokens=384, enable_thinking=False) y verificacion determinista de llamadas a herramientas mediante verify_tool_calls(). No se especifica en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion, ni innovaciones arquitectonicas adicionales mas alla del ajuste fino. El autor declara que el modelo es 100% Apache-2.0 y sin componentes de Salesforce xLAM.

## Capacidades

- Generacion de texto conversacional en ingles.
- Function calling y tool calling estructurado, con verificacion determinista de llamadas.
- Cadenas multi-paso de herramientas (multi_step_tool_chain).
- Despacho paralelo de herramientas (parallel_tool_dispatch).
- Recuperacion de errores y reintentos (error_recovery_retry).
- Sintesis de JSON estructurado (structured_json_synthesis).
- Abtencion y solicitud de aclaracion cuando falta informacion (abstention_clarification).
- Razonamiento de agente multi-turno dentro del protocolo MCP.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Agentes MCP en produccion: el modelo esta entrenado especificamente para pasos multi-turno de MCP, por lo que puede integrarse como motor de decision en orquestadores de agentes que invocan servidores MCP, con una tasa de exito medida del 59,00% en el conjunto de test.
- Encadenamiento de herramientas en pipelines de datos: la mejora de +12,31 puntos en multi_step_tool_chain lo hace adecuado para flujos donde una herramienta alimenta a la siguiente (por ejemplo, consulta a base de datos seguida de transformacion y escritura).
- Despacho paralelo de APIs: con +5,92 puntos en parallel_tool_dispatch, sirve para escenarios donde el agente debe lanzar varias llamadas independientes de forma simultanea, como agregacion de multiples fuentes.
- Recuperacion de errores en integraciones fragiles: la mejora de +11,99 puntos en error_recovery_retry permite usarlo en sistemas donde las APIs externas fallan de forma intermitente y se requiere reintento con ajuste de parametros.
- Sintesis de JSON para backends: con +14,95 puntos en structured_json_synthesis, es util para generar payloads validos que alimenten APIs REST o colas de mensajes, reduciendo la necesidad de post-procesado.
- Asistentes que piden aclaracion: la tasa del 97,71% en abstention_clarification lo hace apropiado para interfaces conversacionales donde el agente debe preguntar antes de actuar con informacion ambigua.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M, Q5_K_M y Q6_K permiten ejecutar el modelo con llama.cpp en estaciones de trabajo sin GPUs de datacenter.

## Benchmarks y rendimiento

Resultados medidos sobre el modelo sin cuantizar, con decodificacion greedy identica (temperature=0.0, max_tokens=384, enable_thinking=False), n=1144 pasos de test.

| Modelo | Modo de evaluacion | Aprobados / Total | Tasa de exito | Tokens medios |
|---|---|---:|---:|---:|
| Qwen/Qwen3.8-27B (base) | Greedy identico (max=384) | 527 / 1144 | 46,07% | 102,1 |
| flintglass/PrismMCP-Clean-27B | Greedy identico (max=384) | 675 / 1144 | 59,00% | 73,1 |
| Delta vs base | — | +148 | +12,93 pts | -29,0 (-28,4%) |

Desglose por habilidad MCP (n=1144):

| Habilidad MCP | Pasos | Base | PrismMCP-Clean-27B | Delta |
|---|---:|---:|---:|---:|
| abstention_clarification | 131 | 77,10% | 97,71% | +20,61 pts |
| error_recovery_retry | 267 | 45,69% | 57,68% | +11,99 pts |
| multi_step_tool_chain | 333 | 48,65% | 60,96% | +12,31 pts |
| parallel_tool_dispatch | 152 | 40,13% | 46,05% | +5,92 pts |
| structured_json_synthesis | 261 | 31,03% | 45,98% | +14,95 pts |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; el tamano del repo es de 59,1 GB, lo que incluye las tres cuantizaciones. A modo orientativo, un modelo de 27B en Q4_K_M suele requerir del orden de 16-18 GB, en Q5_K_M en torno a 19-21 GB y en Q6_K cerca de 22-24 GB, aunque estas cifras no las proporciona el autor.
- GPU recomendadas: no especificadas por el autor. Para las cuantizaciones GGUF, llama.cpp permite descarga parcial a CPU/RAM.
- Cabe en GPU de consumo: previsiblemente en GPUs con 24 GB o mas (RTX 3090, RTX 4090) para Q4_K_M y Q5_K_M; Q6_K puede requerir offload parcial. Dato no confirmado por el autor.
- Opciones de despliegue: llama.cpp (verificado con llama-cli en Q4_K_M), y por extension cualquier runtime compatible con GGUF (Ollama, LM Studio, llama-cpp-python). No se menciona soporte verificado para vLLM o TGI con estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de exito MCP (test) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| flintglass/PrismMCP-Clean-27B-GGUF | 27,3B | no disponible | 59,00% | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | 46,07% | no disponible en la informacion | HF |
| Otros modelos orientados a function calling | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Idiomas: solo se declara soporte de ingles; el rendimiento en castellano no esta evaluado.
- Longitud de contexto: no especificada, lo que impide planificar despliegues con ventanas largas sin verificacion previa.
- Alucinacion: no se documentan tasas de alucinacion; la evaluacion se centra en validez de llamadas a herramientas, no en veracidad del contenido.
- Sesgos: no se documentan sesgos conocidos en la model card.
- Rendimiento modesto en despacho paralelo: la tasa del 46,05% en parallel_tool_dispatch sigue siendo baja en terminos absolutos (menos de la mitad de los pasos correctos).
- Los benchmarks se midieron sobre el modelo sin cuantizar; las cuantizaciones GGUF pueden degradar ligeramente el rendimiento, y solo Q4_K_M paso una prueba de humo con llama-cli.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que implica ausencia de validacion comunitaria.
- El checkpoint se selecciono sobre validacion con un conjunto pequeno (512 pasos); la generalizacion a otros dominios MCP no esta verificada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismMCP-Clean-27B-GGUF
- Modelo base (BF16): https://huggingface.co/flintglass/PrismMCP-Clean-27B
- Dataset de entrenamiento: flintglass/PrismMCP-Agent-Corpus (referenciado en la model card)
- Modelo base original: Qwen/Qwen3.8-27B (referenciado en la model card)
