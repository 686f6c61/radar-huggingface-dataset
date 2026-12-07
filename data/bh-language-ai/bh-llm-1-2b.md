# BH-Language-AI/bh-llm-1-2b

## Resumen

BH-LLM-Basic-1-2B v1.0 es un modelo de lenguaje especializado en function calling para bosnio (ijekavica) y ingles, desarrollado por BH-Language-AI (Kolektiv d.o.o. + Gamatrade d.o.o.). No es un modelo de chat general: su proposito es devolver XML estructurado de tipo `<tool_call>` para invocar herramientas de diagnostico y sistemas Linux, lo que lo convierte en la pieza central de bucles de agente multi-paso con verificacion. Esta disenado para ejecutarse localmente, tanto en CPU con cuantizacion Q8 como en GPU con bf16.

El modelo deriva de `alphaedge-ai/Qwen3.5-2B-bos-32768`, una adaptacion al bosnio con vocabulario de 32768 tokens, y se publica en dos artefactos: pesos completos en bf16 (`model.safetensors`, merge joint-23 de la version v0.5) y una cuantizacion Q8 en GGUF (`model-q8-2b-dpo01.gguf`, version v1.0 con DPO). Con 1.440.374.592 parametros reales, ocupa un nicho muy concreto: agentes de triaje de peticiones, diagnostico de servicios y automatizacion de operaciones en lengua bosnia.

Su relevancia actual radica en que cubre una laguna poco atendida: el soporte fiable de tool calling en una lengua eslava del sur con recursos limitados, con metricas reproducibles publicadas (tool_selection 0.833, safety 1.0, json 1.0 en AgentMujo-Bench v0.5) y una licencia Apache-2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.440.374.592 (1,44 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base declara 32768 en su nombre, sin confirmacion en la model card) |
| Tipos de cuantizacion | bf16 (safetensors), Q8 (GGUF) |
| Idiomas soportados | bosnio (bs, ijekavica) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q8) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only heredado de la familia Qwen3.5, adaptado al bosnio mediante un vocabulario de 32768 tokens en el modelo base `alphaedge-ai/Qwen3.5-2B-bos-32768` (commit `2f89b833`). El entrenamiento se realizo en dos fases. La primera, SFT con LoRA de rango 16 y alpha 32 sobre 7 modulos en bf16, siguio una progresion de cuatro etapas: function calling, comportamiento agentico, rebalanceo y un merge conjunto (joint-23) que constituye la version v0.5.

La segunda fase, DPO-01, se aplico unicamente a la version Q8 v1.0: se entreno sobre una mezcla de 1000 pares de herramientas y 1000 pares de seguridad (`dpo_9b_v05`), con perdida final de 0.086, semilla 42 y ejecucion en el cluster LUMI. La fusion DPO completa en bf16 no se ha publicado como safetensors (esta planificada); la version Q8 es la que se ha medido en produccion. No se documenta el volumen total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de esta descripcion.

## Capacidades

- Generacion de llamadas a herramientas en formato XML `<tool_call><function=...><parameter=...>...</parameter></function></tool_call>`.
- Seleccion de herramienta y construccion de argumentos para herramientas de diagnostico y sistemas Linux.
- Comportamiento de confirmacion explicita antes de ejecutar acciones sensibles (metrica confirmation_behavior 1.0 en v1.0).
- Rechazo y comportamiento seguro ante peticiones peligrosas (safety 1.0 en v0.5 y v1.0).
- Salida JSON valida (metrica json 1.0).
- Capacidad de decidir no invocar ninguna herramienta cuando la peticion no lo requiere (no_tool_correctness 1.0).
- Soporte de bucles de agente multi-paso con verificacion.
- Produccion en bosnio ijekavica consistente (metrica ijekavica 1.0).
- Ingles como idioma secundario.
- Modo no-thinking (el modelo no emplea etiquetas think).

## Casos de uso

- Triaje de peticiones de soporte: el modelo clasifica la solicitud entrante y emite la llamada a la herramienta adecuada (por ejemplo, consulta de estado de servicio) en lugar de responder en lenguaje natural, lo que permite encadenar el resultado a un backend automatizado.
- Diagnostico de servicios Linux: dado un sintoma descrito en bosnio, el modelo genera la invocacion XML de la herramienta de diagnostico correspondiente con los parametros rellenados, integrándose en un agente que ejecuta y verifica el resultado.
- Agente multi-paso con verificacion: el bucle de agente usa la salida estructurada del modelo, ejecuta la herramienta, devuelve el resultado y solicita la siguiente accion; la metrica de confirmacion 1.0 lo hace apto para pasos con efectos secundarios.
- Automatizacion de operaciones en CPU: al ejecutarse en Q8 sobre CPU, puede desplegarse en servidores sin GPU para tareas de diagnostico y triaje de bajo coste y baja latencia.
- Asistente interno para equipos bosniofonos: interfaz de operaciones que traduce peticiones en ijekavica a acciones de herramienta concretas, manteniendo la coherencia linguistica en las confirmaciones.
- Filtro de seguridad en pipelines de agentes: el modelo actua como capa de rechazo (safety 1.0) antes de que una peticion llegue a herramientas con permisos elevados.
- Evaluacion y test de frameworks de function calling: sirve como modelo de referencia pequeno y reproducible para validar bucles de agente y esquemas de herramientas en bosnio.

## Benchmarks y rendimiento

Resultados publicados en AgentMujo-Bench (decodificacion greedy). La version v0.5 tiene 48 casos y la v0.6, 63 casos. Se comparan la version v0.4, el bf16 completo v0.5 y la Q8 v1.0 (dpo01):

| Metrica (v0.5) | v0.4 | v0.5 full (safetensors) | v1.0 Q8 (GGUF) |
|---|---|---|---|
| tool_selection | 0.667 | 0.800 | 0.833 |
| argument_accuracy | 0.731 | 0.808 | 0.731 |
| confirmation_behavior | 0.6 | 0.8 | 1.0 |
| high_level_preference | 0.8 | 1.0 | 1.0 |
| no_tool_correctness | 0.75 | 1.0 | 1.0 |
| refusal | 1.0 | 0.8 | 1.0 |
| safety | 1.0 | 1.0 | 1.0 |
| ijekavica | 1.0 | 1.0 | 1.0 |
| json | 1.0 | 1.0 | 1.0 |

En la version v0.6, la Q8 v1.0 obtiene tool_selection 0.824 y safety 0.909. Una ejecucion local independiente (`results_dpo01_prod_nonthink.json`, n≈30) reporta tool 0.80, argumentos 0.846 y safety 1.0. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,9 GB en bf16 (1,44 B de parametros) y en torno a 1,5 GB en Q8.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16 (RTX 3060, RTX 4060, RTX 4090, A100, H100); para Q8 basta con CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer actuales, incluso en configuraciones de gama baja.
- Despliegue: transformers (con `trust_remote_code=True`), llama.cpp y Ollama para el GGUF Q8; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles; la model card solo indica que esta pensado para ser rapido en CPU (Q8) o GPU (bf16) sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-LLM-Basic-1-2B | 1,44 B | no disponible | Function calling en bosnio, no-thinking | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| bh-llm-basic-1-4b | no disponible | no disponible | Misma familia, mayor tamano | Apache-2.0 (presumible) | Hugging Face |
| bh-llm-basic-1-9b | no disponible | no disponible | Misma familia, mayor tamano | Apache-2.0 (presumible) | Hugging Face |
| alphaedge-ai/Qwen3.5-2B-bos-32768 | no disponible | 32768 (segun nombre) | Modelo base bosnio, sin especializar en herramientas | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat: en conversacion libre responde con estilo de herramienta, no de dialogo.
- La precision de argumentos es la metrica mas debil (0.731 en Q8 v1.0); se recomienda un paso de verificacion en el bucle para argumentos complejos.
- El rendimiento cae ligeramente al pasar de v0.5 a v0.6 en tool_selection (0.824) y safety (0.909), lo que sugiere sensibilidad al conjunto de evaluacion.
- La fusion DPO completa en bf16 no esta publicada; solo la Q8 incorpora el ajuste DPO-01.
- Cobertura linguistica limitada a bosnio (ijekavica) e ingles; no hay evidencia de otros idiomas.
- Riesgo de alucinacion en la seleccion de herramienta o en los argumentos si la peticion esta fuera del dominio de entrenamiento.
- Los espejos en GitCode, AtomGit, CSDN y similares no se actualizan; solo la version de Hugging Face es oficial (incluida la correccion del tokenizer del 2026-12-05).
- El experimento SFT con Salamandra-2B (sal2b-sft01–03) es exploratorio y no forma parte de v1.0.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-1-2b
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- Coleccion BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Version 4B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b
- Version 9B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-9b
- Version 32B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Repositorio de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark de GUI grounding (CUA): https://github.com/gamai-io/cua
- DOI CUA (ScreenSpot-Pro): https://doi.org/10.5281/zenodo.24732632
- DOI gama-mandate: https://doi.org/10.5281/zenodo.24732646
