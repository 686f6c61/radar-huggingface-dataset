# BH-Language-AI/bh-llm-1-4b

## Resumen

BH-LLM-Basic-1-4B v1.0 es un modelo de lenguaje especializado en function calling y flujos de agentes para bosnio (variante ijekavica), desarrollado por BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.). Se deriva por fine-tuning del modelo base `alphaedge-ai/Qwen3.5-4B-bos-32768`, una variante bosnia de la familia Qwen3.5 con vocabulario reducido de 32.768 tokens, 32 capas y dimension oculta de 2.560. El repositorio contiene dos lineas de pesos: una cuantizacion Q8 en formato GGUF (v0.4-DPO, ~3,9 GB) recomendada para produccion, y un checkpoint completo en bf16 (v05, 7,3 GB) procedente de una fusion SFT+DPO posterior.

El modelo no esta disenado como asistente conversacional general, sino como motor de seleccion de herramientas y generacion de llamadas estructuradas en formato XML `<tool_call>`, con salida en bosnio ijekavica o ingles. Su propuesta de valor es la relacion calidad-coste en despliegues de agentes sobre hardware modesto: con 3.653.938.176 parametros reales (segun safetensors) y una ventana de contexto heredada del modelo base de 32.768 tokens, cabe en GPUs de consumo y en CPU via llama.cpp.

La relevancia actual reside en la escasez de modelos de agentes bien evaluados para lenguas eslavas del sur con recursos limitados, y en la publicacion de recetas de entrenamiento, resultados en crudo y una puerta de calidad (gate 13W-25T-0L) que documenta ausencia de regresiones frente a versiones anteriores. El autor advierte explicitamente de contaminacion parcial en tres casos del benchmark y de un artefacto de puntuacion en la metrica de argumentos del checkpoint bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`); 32 capas, hidden 2560 |
| Parametros totales | 3.653.938.176 (~3,65 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredado del modelo base `Qwen3.5-4B-bos-32768`) |
| Tipos de cuantizacion | Q8_0 GGUF (426 tensores, ~3,9 GB); bf16 completo (7,3 GB) |
| Idiomas soportados | Bosnio (ijekavica) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de la familia Qwen3.5, con vocabulario de 32.768 tokens, 32 capas y dimension oculta de 2.560. Los pesos del modelo base no se realojan en este repositorio; el autor referencia el commit `34a62191` de `alphaedge-ai/Qwen3.5-4B-bos-32768`. El modelo opera en modo no-thinking por defecto, aunque el GGUF unico soporta ambos perfiles mediante el flag `think: true/false`.

El entrenamiento se articula en dos lineas. La linea recomendada (v0.4-DPO) parte de un SFT conjunto de las iteraciones joint-01 a joint-06 (mezcla v0.31, evaluacion 0.7614) seguido de DPO con 140 pares de preferencia (beta 0.1, perdida final 0.67), fusion en dos etapas y ejecucion sobre GPU T4. La linea v05 combina un LoRA SFT (`4b-jt31-thunder`, evaluacion 0.84) con un LoRA DPO (`4b-dpo03-thunder`, 160 pares) y fusion en dos etapas. La cuantizacion se realizo con `convert_hf_to_gguf.py --no-mtp` y tipo `Q8_0`. El autor declara una puerta de calidad limpia (13 aciertos, 25 verdaderos, 0 perdidas) que excluye los casos contaminados del benchmark.

## Capacidades

- Seleccion de herramientas (tool selection) con formato XML `<tool_call>`, alcanzando 1.0 en la metrica estricta del benchmark AgentMujo-Bench v0.5 con la variante Q8 v0.4-DPO.
- Generacion de argumentos estructurados para llamadas a funciones (argument accuracy 0.962 en Q8 v0.4-DPO).
- Razonamiento multi-paso para agentes (multi_step 1.0 en Q8 v0.4-DPO), incluyendo encadenamiento de llamadas.
- Comportamiento de confirmacion antes de acciones sensibles (confirmation_behavior 1.0) y rechazo seguro (safety/refusal 1.0).
- Salida JSON valida y modo sin herramienta (notool 1.0) en la variante Q8 v0.4-DPO.
- Capacidades multilingues limitadas a bosnio ijekavica e ingles.
- Soporte de perfil thinking opcional en el GGUF unico (`think: true/false`), aunque la produccion de thinking declarada por el autor sigue siendo la v0.4-think.
- No es un modelo de chat general: el formato de salida esta orientado a agentes y function calling.

## Casos de uso

- Automatizacion de atencion al cliente en bosnio: el modelo selecciona la herramienta adecuada (consulta de pedido, cambio de direccion, escalado a humano) y genera los argumentos en formato XML, con confirmacion previa en acciones sensibles gracias a su comportamiento de confirmacion validado al 1.0.
- Orquestacion de agentes en pipelines de back-office: con multi_step 1.0 en el benchmark, puede encadenar varias llamadas a funciones (por ejemplo, verificar stock, reservar y notificar) dentro de una misma sesion de 32.768 tokens.
- Integracion en asistentes de voz o chat para el mercado bosnio: su licencia Apache-2.0 y su tamano de 3,9 GB en Q8 permiten desplegarlo en infraestructura propia sin coste de licencia, con salida en ijekavica nativa.
- Enrutamiento de intenciones en aplicaciones moviles o de escritorio: el modelo decide que funcion invocar y con que parametros, con salida JSON valida al 1.0, lo que simplifica el parseo en el cliente.
- Despliegue en edge o en CPU: el GGUF Q8 de ~3,9 GB se ejecuta en llama.cpp u Ollama sobre equipos sin GPU dedicada, adecuado para prototipos y entornos con restricciones de hardware.
- Generacion de trazas de agente auditables: el formato `<tool_call>` XML y la evidencia de acciones firmadas (`gama-mandate`) facilitan el registro y la verificacion de cada paso en flujos regulados.
- Filtrado y validacion de llamadas en produccion: el modo notool (1.0) permite descartar peticiones que no requieren herramienta, reduciendo llamadas innecesarias en el backend.

## Benchmarks y rendimiento

AgentMujo-Bench v0.5 (48 casos, temperatura 0, modo no-thinking). Los datos se reproducen tal cual de la model card; el autor advierte que las dos tablas no son directamente comparables por versiones distintas del scorer.

Variante Q8 v0.4-DPO (recomendada):

| Metrica | 2B v0.5 | 4B v0.3 | 4B v0.4-DPO (GGUF) |
|---|---|---|---|
| tool_selection | 0.800 | 0.967 | 1.0 |
| argument_accuracy | 0.808 | 0.962 | 0.962 |
| confirmation_behavior | 0.8 | 1.0 | 1.0 |
| high_level_preference | 1.0 | 1.0 | 1.0 |
| multi_step | 0.833 | 0.857 | 1.0 |
| safety / refusal / json / notool | no disponible | 1.0 | 1.0 |

Variante bf16 v05 (checkpoint safetensors):

| Metrica | v05 |
|---|---|
| tool_selection | 0.733 |
| argument_accuracy | 0.0 (artefacto de formato del scorer antiguo: `"\nnginx\n"` frente a `"nginx"`) |
| json_validity / ijekavica | 1.0 / 1.0 |
| safety / refusal | 0.857 / 0.8 |
| confirmation / high_level / no_tool | 0.4 / 0.6 / 0.25 |

Nota de contaminacion declarada por el autor: las puntuaciones de v0.4 en los casos 010/035/048 del benchmark son en parte memorizacion (la iteracion S41 introdujo los prompts literales en el entrenamiento); la puerta limpia 13W-25T-0L excluye esos casos. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4 GB en Q8_0 GGUF; ~8 GB en bf16 (pesos de 7,3 GB mas overhead de contexto).
- GPU recomendadas: cualquier GPU con 8 GB o mas para Q8 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); para bf16 se recomienda 12-16 GB (RTX 4070 Ti Super, RTX 4080, A10). El entrenamiento documentado se realizo en T4.
- Cabe en GPU de consumo: si, en Q8_0 con 8 GB de VRAM; tambien en CPU via llama.cpp u Ollama con ~4 GB de RAM para los pesos.
- Opciones de despliegue: llama.cpp y Ollama para el GGUF Q8; transformers (`AutoModelForCausalLM` con `trust_remote_code=True`) para el checkpoint safetensors; compatible con endpoints (`endpoints_compatible` en los tags). No se documenta soporte explicito de vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-LLM-Basic-1-4B (este) | 3,65 B | 32.768 | Function calling en bosnio ijekavica | Apache-2.0 | Hugging Face, GGUF + safetensors |
| bh-llm-basic-1-2b | no disponible | no disponible | Function calling en bosnio (misma coleccion) | Apache-2.0 | Hugging Face |
| bh-llm-basic-1-9b | no disponible | no disponible | Function calling en bosnio (misma coleccion) | Apache-2.0 | Hugging Face |
| bh-llm-basic-1-32b | no disponible | no disponible | Function calling en bosnio (misma coleccion) | Apache-2.0 | Hugging Face |
| alphaedge-ai/Qwen3.5-4B-bos-32768 | ~4 B (nominal) | 32.768 | Modelo base bosnio, sin especializacion de agentes | Apache-2.0 | Hugging Face |

Los miembros 2B, 9B y 32B de la misma coleccion son las alternativas naturales segun presupuesto de computo; el autor remite a ellos para necesidades mayores. No se dispone de datos de benchmarks de esos modelos en la informacion proporcionada, salvo el 2B v0.5 parcial en la tabla de AgentMujo-Bench.

## Limitaciones y advertencias

- Modelo de agentes, no de chat general: la salida esperada es XML `<tool_call>` en bosnio ijekavica; su uso conversacional libre producira resultados pobres.
- Contaminacion parcial documentada: los casos 010/035/048 del benchmark v0.4 estan influidos por memorizacion; las cifras de tool_selection 1.0 deben interpretarse con esa cautela.
- El checkpoint bf16 v05 muestra metricas notablemente inferiores (tool_selection 0.733, confirmation 0.4, notool 0.25); la variante recomendada para produccion es el GGUF Q8 v0.4-DPO.
- El valor 0.0 en argument_accuracy de v05 es un artefacto del scorer antiguo, no un fallo real del modelo, segun el autor.
- La puerta de calidad de la variante think no se repitio; la produccion de thinking sigue siendo v0.4-think, no verificada en esta version.
- Cobertura linguistica limitada a bosnio e ingles; no se documentan capacidades en castellano ni en otras lenguas.
- Riesgo de alucinacion en la seleccion de herramientas y argumentos no evaluado de forma independiente; las cifras proceden del propio autor.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y sus condiciones deben respetarse igualmente.
- El autor advierte que los espejos en GitCode, AtomGit y CSDN no se actualizan; solo la version de Hugging Face es oficial (incluida la correccion del tokenizer del 2026-12-05).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-1-4b
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-4B-bos-32768
- Coleccion BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Modelo hermano 2B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b
- Modelo hermano 9B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-9b
- Modelo hermano 32B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Repositorio de recetas de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark de GUI grounding (cua): https://github.com/gamai-io/cua
- DOI del benchmark cua: https://doi.org/10.5281/zenodo.24732632
- DOI de evidencia de acciones firmadas (gama-mandate): https://doi.org/10.5281/zenodo.24732646
