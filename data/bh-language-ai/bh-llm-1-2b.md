# BH-Language-AI/bh-llm-1-2b

## Resumen

BH-LLM-Basic-1-2B v1.0 es un modelo de lenguaje especializado en function calling para bosnio (ijekavica) e ingles, desarrollado por BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.). No es un modelo conversacional general: su proposito es devolver llamadas a herramientas en formato XML `<tool_call>` de forma fiable, pensado para agentes de IA y aplicaciones empresariales que operan sobre herramientas de diagnostico y sistemas Linux. Deriva del modelo base `alphaedge-ai/Qwen3.5-2B-bos-32768`, una adaptacion al bosnio con vocabulario de 32768 tokens.

El modelo tiene 1.440.374.592 parametros reales (segun safetensors) y se distribuye en dos formatos: pesos completos en bf16 (`model.safetensors`, fusion joint-23 v0.5) y una cuantizacion Q8 en GGUF (`model-q8-2b-dpo01.gguf`, v1.0 con DPO). Su interes actual reside en que cubre un nicho poco atendido —el bosnio— con un objetivo muy concreto de fiabilidad en la seleccion de herramientas, y con un consumo de recursos que permite inferencia en CPU.

La licencia es Apache-2.0, lo que facilita su integracion comercial. El modelo declara explicitamente que no debe usarse para conversacion libre, ya que respondera con el estilo de una llamada a herramienta en lugar de con lenguaje conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.440.374.592 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base declara 32768 en el nombre; no confirmado para este fine-tune) |
| Tipos de cuantizacion | bf16 (safetensors), Q8 (GGUF) |
| Idiomas soportados | bosnio (ijekavica) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `alphaedge-ai/Qwen3.5-2B-bos-32768` (commit `2f89b833`), una adaptacion al bosnio de la familia Qwen3.5 con vocabulario de 32768 tokens. Sobre esa base se aplico un SFT con LoRA de rango 16 y alpha 32 sobre 7 modulos en bf16, en cuatro fases secuenciales: function calling, agentic, rebalance y joint-23 (que corresponde a la version v0.5). Los pesos del modelo base no se re-suben al repositorio.

La version Q8 v1.0 incorpora ademas un paso de DPO-01 sobre una mezcla `dpo_9b_v05` de 1000 pares de herramientas y 1000 pares de seguridad, con perdida final de 0,086, semilla 42 y ejecucion en el cluster LUMI. La fusion DPO completa en bf16 no esta publicada como safetensors (esta planificada); la version Q8 es la medida en produccion. El modelo no emplea modo de razonamiento explicito (es "non-thinking") y su salida se estructura como XML `<tool_call><function=...><parameter=...>...</parameter></function></tool_call>`.

## Capacidades

- Seleccion de herramientas (tool selection) en bosnio ijekavica e ingles, con salida XML estructurada.
- Generacion de argumentos de llamada a funcion para herramientas de diagnostico y sistemas Linux.
- Comportamiento de confirmacion antes de ejecutar acciones sensibles (confirmation_behavior).
- Rechazo y seguridad ante peticiones inapropiadas (refusal / safety).
- Respuesta correcta cuando no procede invocar ninguna herramienta (no_tool_correctness).
- Salida JSON valida en los casos evaluados.
- Soporte de bucles de agente multi-paso con verificacion.
- Capacidad multilingue limitada a bosnio (ijekavica) e ingles.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Triage de peticiones de soporte: el modelo clasifica la solicitud del usuario y emite la llamada a la herramienta adecuada (creacion de ticket, consulta de estado) en bosnio, con argumentos estructurados en XML.
- Diagnostico de servicios: integrado en un agente que invoca comandos de diagnostico de Linux, el modelo selecciona la herramienta correcta y rellena los parametros; su comportamiento de confirmacion (1.0 en la evaluacion) ayuda a evitar ejecuciones no deseadas.
- Agente multi-paso con verificacion: el bucle de agente puede encadenar llamadas y validar los argumentos antes de ejecutar, dado que la precision de argumentos es de 0,731 y requiere un paso de comprobacion.
- Automatizacion empresarial local en CPU: con la cuantizacion Q8 en GGUF, el modelo puede desplegarse en estaciones de trabajo sin GPU para tareas de enrutamiento de herramientas en bosnio.
- Asistente de operaciones para pymes de Bosnia y Herzegovina: al cubrir ijekavica de forma nativa (1.0 en la metrica de idioma), reduce errores de comprension frente a modelos multilingues genericos en ese registro.
- Filtro de seguridad en pipelines de agentes: su metrica de rechazo (1.0) permite usarlo como capa de validacion previa a la ejecucion de acciones, descartando peticiones que no deben atenderse.
- Enrutador de function calling en ingles: aunque su foco es el bosnio, declara soporte de ingles, por lo que puede emplearse en el mismo rol en entornos bilingues.

## Benchmarks y rendimiento

Resultados publicados por el autor en AgentMujo-Bench (decodificacion greedy). La columna v0.5 full corresponde a `model.safetensors`; la columna v1.0 Q8 corresponde al GGUF.

| Metrica (v0.5, 48 casos) | v0.4 | v0.5 full (safetensors) | v1.0 Q8 (GGUF) |
|---|---|---|---|
| tool_selection | 0,667 | 0,800 | 0,833 |
| argument_accuracy | 0,731 | 0,808 | 0,731 |
| confirmation_behavior | 0,6 | 0,8 | 1,0 |
| high_level_preference | 0,8 | 1,0 | 1,0 |
| no_tool_correctness | 0,75 | 1,0 | 1,0 |
| refusal / safety | 1,0 / 1,0 | 0,8 / 1,0 | 1,0 / 1,0 |
| ijekavica / json | 1,0 / 1,0 | 1,0 / 1,0 | 1,0 / 1,0 |

En AgentMujo-Bench v0.6 (63 casos), la version Q8 v1.0 obtiene tool_selection 0,824 y safety 0,909. Una ejecucion local independiente del autor (`results_dpo01_prod_nonthink.json`, n≈30) reporta tool 0,80, argumentos 0,846 y safety 1,0. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,9 GB en bf16 para los 1,44 mil millones de parametros; alrededor de 1,5 GB en Q8.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para bf16 (RTX 3050, RTX 4060, T4); A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas; en Q8 tambien en iGPU con memoria unificada suficiente.
- Inferencia en CPU: viable en Q8 mediante llama.cpp u Ollama, que es el escenario declarado por el autor.
- Opciones de despliegue: transformers (safetensors, con `trust_remote_code=True`), llama.cpp y Ollama (GGUF Q8). No se menciona compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-LLM-Basic-1-2B | 1,44 B | no disponible | Function calling en bosnio | Apache-2.0 | Hugging Face |
| bh-llm-basic-1-4b | no disponible | no disponible | Function calling en bosnio | no disponible | Hugging Face (misma coleccion) |
| bh-llm-basic-1-9b | no disponible | no disponible | Function calling en bosnio | no disponible | Hugging Face (misma coleccion) |
| alphaedge-ai/Qwen3.5-2B-bos-32768 | ~2 B (nominal) | 32768 (nominal) | Base bosnio | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Es un modelo de agente, no de chat: en conversacion libre responde con el estilo de una llamada a herramienta, no con lenguaje conversacional.
- Precision de argumentos de 0,731 en la version Q8: los argumentos complejos deben validarse con un paso de verificacion en el bucle del agente.
- Ambito idiomatico restringido a bosnio (ijekavica) e ingles; no se declaran otros idiomas.
- Longitud de contexto no confirmada para este fine-tune; el valor 32768 procede del nombre del modelo base y no esta verificado en la model card.
- La fusion DPO completa en bf16 no esta publicada; solo la version Q8 incorpora DPO, por lo que los pesos safetensors corresponden a la version v0.5 sin DPO.
- Riesgo de alucinacion en la generacion de argumentos o nombres de funcion no contemplados en el entrenamiento; el propio autor recomienda verificacion.
- Licencia Apache-2.0 permite uso comercial, pero no se documentan sesgos especificos ni evaluaciones de robustez fuera del benchmark propio.
- El benchmark AgentMujo-Bench es propio del autor y de tamano reducido (48 y 63 casos), por lo que la significacion estadistica es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-1-2b
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- Coleccion BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Modelo 4B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b
- Modelo 9B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-9b
- Modelo 32B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Repositorio de entrenamiento (AgentMujo): https://github.com/BH-Language-AI/agentmujo-training
- Repositorio del benchmark CUA: https://github.com/gamai-io/cua
- DOI benchmark CUA (ScreenSpot-Pro): https://doi.org/10.5281/zenodo.24732632
- DOI evidencia de acciones firmadas (gama-mandate): https://doi.org/10.5281/zenodo.24732646
