# flintglass/PrismAgent-27B

## Resumen

PrismAgent-27B es un ajuste fino del modelo Qwen/Qwen3.8-27B desarrollado por el usuario flintglass, orientado especificamente a la ejecucion fiable de tareas de agente: function calling, abtencion estricta de herramientas, cumplimiento de JSON Schema, ejecucion de SQL sobre SQLite y sintesis de codigo Python. El modelo parte de un backbone multimodal (pipeline image-text-to-text) y conserva intacta la torre de vision nativa del modelo base, por lo que mantiene capacidad de procesamiento de imagenes ademas de texto.

La relevancia del modelo reside en su metodo de entrenamiento: en lugar de SFT off-policy, se entreno exclusivamente con GRPO on-policy (PPO-clipped RLVR) usando cuatro verificadores deterministas (tool call, JSON Schema, SQLite y tests unitarios de Python) y un LoRA de rango 64 fusionado en BF16. El objetivo es eliminar el "bloat" de razonamiento: el modelo esta pensado para operar con `enable_thinking=False`, es decir, respondiendo de forma directa y compacta, lo que reduce el numero de tokens de salida entre un 8 % y un 26 % segun el benchmark.

El modelo tiene 27.781 millones de parametros, se distribuye bajo licencia Apache-2.0 y soporta siete idiomas declarados (en, zh, ko, es, fr, de, ja). Su contexto maximo no aparece especificado en la informacion disponible. Con solo 42 descargas y 0 likes en el momento de la consulta, es un modelo muy reciente y de nicho, pero con resultados medidos sobre 4.775 tareas de evaluacion estrictamente held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.8; backbone de vision nativo conservado |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K (repo separado PrismAgent-27B-GGUF); BF16 para pesos completos |
| Idiomas soportados | en, zh, ko, es, fr, de, ja, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen/Qwen3.8-27B, un transformer multimodal con torre de vision. El ajuste se realizo con LoRA de rango 64 aplicado a todas las proyecciones de atencion y MLP, y posteriormente fusionado sin perdida en BF16. No se realizo SFT: el entrenamiento fue Pure On-Policy 4-Verifier GRPO (PPO-clipped RLVR) durante 50 pasos sincronos, con 45 prompts estratificados por paso y K=8 rollouts on-policy por prompt, lo que suma 18.000 ejecuciones reales de verificadores sobre el modelo de 27B.

Los cuatro verificadores son deterministas y no usan LLM-as-a-judge ni destilacion de modelos propietarios: (1) un matcher AST de tool calls nativos de Qwen3.8 con comprobaciones de abtencion multilingue ante parametros requeridos ausentes o peticiones no soportadas del mismo dominio; (2) validacion en vivo de JSON Schema en versiones Draft-4/7/2020-12, con recompensa mayor para JSON crudo sin fences (1.0 frente a 0.85); (3) un verificador de ejecucion SQLite en memoria con equivalencia de result-set sobre DDL, INSERT y SELECT; y (4) un verificador de tests unitarios de Python en subproceso aislado sobre nvidia/OpenCodeInstruct, deduplicado contra EvalPlus. Solo los grupos de prompts con varianza de recompensa distinta de cero entre los K=8 rollouts contribuyen a la actualizacion de gradientes, lo que segun el autor evita el olvido catastrofico y mantiene la mejora en las cinco categorias de BFCL Live.

## Capacidades

- Generacion de texto y razonamiento en modo directo (`enable_thinking=False`), optimizado para baja verbosidad.
- Function calling y tool use con el formato nativo de Qwen3.8 (etiquetas tool_call, function y parameter), validado por AST.
- Abtencion estricta de herramientas: rechazo ante parametros requeridos ausentes o peticiones no soportadas del mismo dominio, con comprobaciones multilingues.
- Cumplimiento de JSON Schema (Draft-4, 7 y 2020-12) con preferencia por JSON crudo sin bloques de codigo.
- Ejecucion y generacion de SQL sobre SQLite (DDL, INSERT, SELECT).
- Sintesis de codigo Python verificado contra tests unitarios.
- Procesamiento de imagenes (pipeline image-text-to-text heredado del modelo base).
- Capacidades multilingues en en, zh, ko, es, fr, de y ja.
- Soporte de agentes y razonamiento multi-paso mediante tool calling encadenado (categorias live_multiple, live_parallel y live_par_mult de BFCL).
- Integracion con servidores OpenAI-compatibles (vLLM con `--enable-auto-tool-choice` y parser `qwen3_xml`).

## Casos de uso

- Atencion al cliente automatizada con herramientas: el modelo puede decidir cuando invocar una funcion (consulta de pedido, cambio de direccion) y cuando abstenerse si faltan parametros, gracias al verificador de abtencion entrenado; reduce llamadas erroneas en produccion.
- Pipelines de extraccion de datos estructurados: genera JSON conforme a un schema Draft-2020-12 sin fences, lo que simplifica el parseo directo en servicios backend y evita post-procesado de bloques Markdown.
- Agentes de analisis de datos sobre SQLite: traduce preguntas en lenguaje natural a SQL ejecutable y verifica la equivalencia de resultados, util para asistentes de BI embebidos o entornos de analitica local.
- Generacion de codigo en produccion: con 89,02 % en HumanEval+ y 77,78 % en MBPP+ en modo no-thinking, es adecuado para autocompletado y generacion de funciones en pipelines de CI/CD con tests automaticos.
- Orquestacion de agentes multi-herramienta: las mejoras en live_parallel (+6,25 pts) y live_par_mult (+12,50 pts) frente al base lo hacen apto para flujos que requieren llamadas paralelas a APIs.
- Asistentes multimodales: al conservar la torre de vision, puede procesar capturas de pantalla o documentos escaneados y emitir tool calls o JSON estructurado a partir de la imagen.
- Despliegue en hardware de consumo: las cuantizaciones GGUF Q4_K_M permiten ejecutarlo en una GPU de 24 GB o en un Mac Apple Silicon de 32 GB, habilitando prototipos locales de agentes.

## Benchmarks y rendimiento

Evaluacion determinista con `temperature=0` y `enable_thinking=False` sobre 4.775 tareas held-out (832 fugas de evaluacion purgadas):

| Modelo | Avg 5-Bench | BFCL v3 Live (2.233) | JSONSchema (1.000) | SQLite SQL (1.000) | HumanEval+ (164) | MBPP+ (378) |
|---|---:|---:|---:|---:|---:|---:|
| NousResearch/Hermes-3-Llama-3.1-8B | 62,65 % | 61,98 % | 86,00 % | 77,90 % | 46,34 % | 41,01 % |
| Qwen/Qwen2.5-7B-Instruct | 76,93 % | 71,47 % | 89,40 % | 78,80 % | 76,22 % | 68,78 % |
| Qwen/Qwen3-8B (no_think) | 78,59 % | 75,77 % | 86,20 % | 80,40 % | 76,22 % | 74,34 % |
| flintglass/PrismAgent-8B | 80,11 % | 77,43 % | 91,70 % | 82,10 % | 76,83 % | 72,49 % |
| Qwen/Qwen3.8-27B (no_think) | 81,24 % | 73,44 % | 86,00 % | 79,50 % | 88,41 % | 78,84 % |
| PrismAgent-27B (GRPO Step 25) | 84,04 % | 75,86 % | 96,50 % | 80,10 % | 90,24 % | 77,51 % |
| PrismAgent-27B (GRPO Step 50) | 84,37 % | 78,46 % | 96,40 % | 80,20 % | 89,02 % | 77,78 % |

Desglose de BFCL v3 Live por categoria:

| Modelo | Micro (2.233) | Macro (5 cat.) | live_simple (258) | live_multiple (1.053) | live_parallel (16) | live_par_mult (24) | live_irrelevance (882) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.8-27B (no_think) | 73,44 % | 74,72 % | 77,52 % | 71,79 % | 87,50 % | 62,50 % | 74,26 % |
| PrismAgent-27B | 78,46 % | 81,30 % | 81,01 % | 74,45 % | 93,75 % | 75,00 % | 82,31 % |

Eficiencia de salida frente al base Qwen3.8-27B: JSONSchemaBench 96,40 % con un 8,3 % menos de tokens (123,1 frente a 134,3); HumanEval+ 89,02 % con un 15,8 % menos de tokens (229,0 frente a 272,1); MBPP+ 77,78 % con un 25,7 % menos de tokens (114,6 frente a 154,2).

## Requisitos de hardware

- VRAM para BF16: aproximadamente 55,6 GB solo de pesos, mas overhead de activaciones y KV cache; se recomienda A100 80 GB, H100 80 GB o dos GPU de 40-48 GB con tensor parallelism.
- VRAM para GGUF Q6_K: en torno a 22-24 GB; Q5_K_M en torno a 19-21 GB; Q4_K_M en torno a 16-18 GB (estimaciones segun el tamano de pesos, no confirmadas en la model card).
- GPU de consumo: las cuantizaciones GGUF permiten ejecucion en una unica GPU de 24 GB (por ejemplo RTX 4090 o RTX 3090) o en un Mac Apple Silicon de 32 GB, segun el autor.
- Despliegue: vLLM con `--dtype bfloat16 --enable-auto-tool-choice --tool-call-parser qwen3_xml` para servidor OpenAI-compatible; llama.cpp u Ollama para las versiones GGUF; transformers para uso directo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg 5-Bench | BFCL Live Micro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismAgent-27B | 27,78 B | no disponible | 84,37 % | 78,46 % | Apache-2.0 | Hugging Face (42 descargas) |
| Qwen/Qwen3.8-27B (base) | 27 B aprox. | no disponible | 81,24 % | 73,44 % | no disponible | Hugging Face |
| PrismAgent-8B | 8 B aprox. | no disponible | 80,11 % | 77,43 % | no disponible | Hugging Face (repo hermano) |
| Qwen/Qwen3-8B | 8 B aprox. | no disponible | 78,59 % | 75,77 % | no disponible | Hugging Face |

Frente a su modelo base, PrismAgent-27B gana 3,13 puntos en la media de cinco benchmarks y 5,02 puntos en BFCL Live Micro, a costa de una ligera perdida de 1,06 puntos en MBPP+. Frente al hermano de 8B, el modelo de 27B es claramente superior en la media, aunque el 8B obtiene mejor resultado en SQLite (82,10 % frente a 80,20 %).

## Limitaciones y advertencias

- Modelo muy reciente y con escasa adopcion (42 descargas, 0 likes): no hay validacion independiente de los resultados reportados por el autor.
- Los benchmarks son autoinformados y proceden de verificadores disenados por el mismo autor; pueden no ser directamente comparables con evaluaciones externas.
- El modo optimizado es `enable_thinking=False`; no se documenta el comportamiento con thinking habilitado ni su calidad en tareas de razonamiento profundo.
- Longitud de contexto no especificada: no es posible planificar aplicaciones con ventanas largas sin verificacion empirica.
- Riesgo de alucinacion en tool calls y SQL no cubierto por los benchmarks: las tareas held-out no garantizan robustez ante esquemas o bases de datos fuera de distribucion.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base Qwen3.8-27B.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.8-27B, cuya licencia no se detalla en la informacion proporcionada.
- El rendimiento en espanol y otros idiomas distintos del ingles no se ha medido con benchmarks especificos; solo se declara soporte multilingue.
- El repo pesa 55,6 GB en safetensors BF16, lo que exige infraestructura de almacenamiento y transferencia considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismAgent-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismAgent-27B-GGUF
- Hermano de 8B: https://huggingface.co/flintglass/PrismAgent-8B
- GGUF del 8B: https://huggingface.co/flintglass/PrismAgent-8B-GGUF
- Dataset de entrenamiento RLVR: https://huggingface.co/datasets/flintglass/PrismAgent-RLVR-Dataset
