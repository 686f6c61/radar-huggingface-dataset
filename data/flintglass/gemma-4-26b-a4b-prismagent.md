# flintglass/Gemma-4-26B-A4B-PrismAgent

## Resumen

Flintglass Gemma-4-26B-A4B-PrismAgent es un ajuste fino (LoRA SFT fusionado) del modelo multimodal `google/gemma-4-26b-a4b-it` de Google, desarrollado por Flintglass Labs. Parte de una arquitectura MoE (Mixture of Experts) con 26 mil millones de parametros totales y 4 mil millones activos por token, e incorpora una ventana de contexto nativa de Gemma-4 (no detallada en la model card). Su proposito es especializar el modelo base en tool calling nativo, uso de MCP (Model Context Protocol), generacion de SQL y sintesis de JSON estructurado, manteniendo la licencia Apache-2.0 del modelo original.

El modelo aborda un problema concreto: los modelos generalistas suelen sobre-abstenerse, fallar en cadenas multi-paso de herramientas y consumir muchos tokens en tareas agenticas. PrismAgent se entrena con una mezcla multi-turno orientada a reducir la sobre-abtencion y mejorar la recuperacion de errores, el encadenamiento de herramientas y el despacho paralelo. Segun la model card, obtiene una macro media de 77,35 % en 5.377 tareas agenticas (frente al 74,23 % del base) y reduce el consumo de tokens entre un 20 % y un 44 % en varios suites.

Es relevante ahora porque combina pesos abiertos Apache-2.0, un tamano MoE eficiente en inferencia (4B activos) y capacidades agenticas medibles, lo que lo hace atractivo para despliegues de agentes en produccion con presupuesto de hardware moderado. El repositorio incluye pesos en safetensors (26,5 GB) y existen GGUFs verificados publicados por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma-4), clase `Gemma4ForConditionalGeneration` |
| Parametros totales | 26B |
| Parametros activos | 4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original); GGUF Q4_K_M (16 GB) y Q5_K_M (18 GB) verificados |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-4-26b-a4b-it`: un transformer MoE multimodal con 26B parametros totales y 4B activos, disenado para entrada imagen-texto y generacion de texto (`AutoModelForImageTextToText`). El ajuste se realizo mediante LoRA SFT en precision completa BF16 con DDP, con rango `r=32`, `alpha=64` y tasa de aprendizaje `5e-5`, sin descartes por NaN, y los adaptadores se fusionaron de forma limpia en el modelo nativo BF16.

El entrenamiento utilizo una mezcla propietaria denominada "Anti-Over-Abstention Multi-Turn Tool & MCP Mix", orientada a reducir la abtencion excesiva, mejorar la recuperacion ante errores, el encadenamiento de herramientas y el despacho paralelo. No se detallan en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO adicionales. El template nativo de tool calling de Gemma-4 (`<|tool_call>call:...<tool_call|>`) se mantiene intacto.

## Capacidades

- Generacion de texto y conversacion multi-turno con soporte de plantilla de chat.
- Tool calling y function calling nativo con el formato de Gemma-4.
- Uso de MCP (Model Context Protocol) para orquestacion de herramientas externas.
- Razonamiento multi-paso con cadenas de herramientas y despacho paralelo.
- Recuperacion de errores y reintentos en flujos agenticos.
- Abtencion y clarificacion controladas (capacidad reforzada frente al base).
- Generacion de SQL y ejecucion sobre SQLite en vivo.
- Sintesis de JSON estricto conforme a JSON Schema.
- Capacidades multimodales de entrada imagen-texto heredadas del modelo base.
- Soporte multilingue (ingles y otros idiomas, sin listado detallado).

## Casos de uso

- Agentes de atencion al cliente: el modelo puede gestionar conversaciones multi-turno y decidir cuando pedir aclaracion o abstenerse, gracias al refuerzo en `abstention_clarification` (97,71 % frente a 80,92 % del base).
- Orquestacion de herramientas MCP en produccion: integrable como cerebro de un agente que invoca APIs y servicios externos mediante MCP, con mejoras medidas en `multi_step_tool_chain` y `parallel_tool_dispatch`.
- Generacion y ejecucion de SQL: util para asistentes de analitica que traducen preguntas en lenguaje natural a consultas SQLite y las ejecutan, con 82,00 % de exito en ejecucion en vivo.
- Sintesis de JSON estructurado: adecuado para pipelines que requieren salidas conformes a JSON Schema, como extraccion de datos o rellenado de formularios, con menor consumo de tokens (101,8 frente a 163,7).
- Backend de function calling en asistentes de codigo o IDE: el soporte nativo de tool calling y el bajo coste en tokens (40,4 en BFCL Live) lo hacen apto para llamadas frecuentes de bajo presupuesto.
- Automatizacion de flujos con reintentos: la mejora en `error_recovery_retry` (52,81 % frente a 39,70 %) lo hace util en pipelines donde las herramientas fallan y el agente debe recuperarse.
- Despliegue en hardware moderado: con 4B parametros activos y GGUFs de 16-18 GB, puede ejecutarse en una sola GPU consumer de gama alta para prototipos y agentes de baja latencia.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados en BF16 con temperatura 0, template nativo de Gemma-4 y verificadores programaticos (sin LLM-as-a-judge):

| Suite | Tareas | Base (`gemma-4-26b-a4b-it`) | PrismAgent | Delta |
|---|---:|---:|---:|---:|
| Macro media 4 suites | 5.377 | 74,23 % | 77,35 % | +3,12 pts |
| OOD `PrismMCP-Test` (5 skills) | 1.144 | 45,98 % (74,0 tok) | 55,94 % (49,1 tok) | +9,96 pts (-34 % tok) |
| `BFCL Live` | 2.233 | 78,06 % (71,5 tok) | 79,18 % (40,4 tok) | +1,12 pts (-44 % tok) |
| Live-SQLite Execution | 1.000 | 79,40 % (37,4 tok) | 82,00 % (29,9 tok) | +2,60 pts (-20 % tok) |
| Strict JSON-Schema Synthesis | 1.000 | 93,50 % (163,7 tok) | 92,30 % (101,8 tok) | -1,20 pts (-38 % tok) |

Desglose de `PrismMCP-Test` por skill:

| Skill MCP | Base | PrismAgent | Delta |
|---|---:|---:|---:|
| `abstention_clarification` | 80,92 % | 97,71 % | +16,79 pts |
| `error_recovery_retry` | 39,70 % | 52,81 % | +13,11 pts |
| `structured_json_synthesis` | 32,57 % | 44,06 % | +11,49 pts |
| `multi_step_tool_chain` | 52,55 % | 58,86 % | +6,31 pts |
| `parallel_tool_dispatch` | 35,53 % | 39,47 % | +3,94 pts |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~52 GB en BF16 para los 26B parametros totales; ~16 GB con GGUF Q4_K_M y ~18 GB con Q5_K_M.
- GPU recomendadas: A100 80 GB o H100 para BF16 completo; RTX 4090 (24 GB) o similar para GGUF Q4/Q5.
- Cabe en GPU consumer: si, con cuantizacion GGUF Q4_K_M o Q5_K_M en GPUs de 24 GB o mas.
- Opciones de despliegue: `transformers` (soporte nativo `AutoModelForImageTextToText`), llama.cpp u Ollama mediante los GGUFs verificados; vLLM y TGI no confirmados en la informacion disponible.
- Latencia y throughput: no disponibles; la model card solo reporta reduccion de tokens generados (hasta -44 % en BFCL Live), lo que implica menor coste por llamada pero no se traduce en cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flintglass Gemma-4-26B-A4B-PrismAgent | 26B totales / 4B activos | no disponible | Agentes, tool calling, MCP, SQL, JSON | Apache-2.0 | HF (safetensors + GGUF) |
| google/gemma-4-26b-a4b-it (base) | 26B totales / 4B activos | no disponible | Generalista multimodal | Apache-2.0 | HF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo proporciona comparacion directa contra el modelo base. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste esta orientado a tareas agenticas; su rendimiento en tareas genericas puede diferir del base (de hecho, baja 1,20 pts en sintesis JSON estricta).
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en cadenas largas de herramientas y en la generacion de SQL sobre esquemas desconocidos.
- Sesgos no documentados en la model card; se heredan los del modelo base de Google.
- Idiomas: la model card solo lista ingles y "multilingue" sin detallar cobertura; el rendimiento fuera del ingles no esta verificado.
- Longitud de contexto no especificada; no se puede garantizar el comportamiento en conversaciones muy largas.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base de Google y de los datasets de entrenamiento no detallados.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion independiente de terceros sobre los resultados reportados.
- Los benchmarks son autoinformados por el autor; no se dispone de replicacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismAgent
- GGUFs verificados: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismAgent-GGUF
- Coleccion Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
