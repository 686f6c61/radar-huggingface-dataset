# BH-Language-AI/bh-llm-1-2b

## Resumen

BH-LLM-1-2B (publicado internamente como BH-LLM-Basic-1-2B v1.0) es un modelo de lenguaje de 1.440.374.592 parametros (~1,44 B) especializado en function calling y flujos de agentes en bosnio (ijekavica) e ingles. Lo desarrolla BH-Language-AI (Kolektiv d.o.o. + Gamatrade d.o.o.) y deriva del modelo base `alphaedge-ai/Qwen3.5-2B-bos-32768`, una adaptacion al bosnio de la familia Qwen3.5-2B con vocabulario de 32.768 tokens. Su proposito no es la conversacion libre, sino devolver llamadas a herramientas en XML (`<tool_call>`) para herramientas de diagnostico y Linux, con verificacion en bucle multi-paso.

El modelo se publica en dos artefactos: pesos completos en bf16 (`model.safetensors`, merge v0.5 joint-23) y una cuantizacion Q8 en GGUF (`model-q8-2b-dpo01.gguf`, v1.0 con DPO). El entrenamiento parte de un SFT con LoRA r16/alpha 32 sobre 7 modulos en bf16, seguido de una fase DPO-01 sobre una mezcla de 1.000 pares de tool calling y 1.000 pares de seguridad. Su relevancia actual radica en cubrir un nicho poco atendido: agentes fiables en bosnio ejecutables en CPU con Q8 o en GPU con bf16, con metricas publicadas y reproducibles (tool_selection 0,833, safety 1,0, json 1,0 en AgentMujo-Bench v0.5).

Advertencia importante: la propia model card indica que este repositorio es un duplicado y que el canonico es `BH-Language-AI/bh-agentmujo-1-2b`; este se mantiene solo por estabilidad de enlaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.440.374.592 (~1,44 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el modelo base se denomina `Qwen3.5-2B-bos-32768`, lo que sugiere ventana de 32.768 tokens (no confirmado en la ficha) |
| Tipos de cuantizacion | bf16 (safetensors) y Q8 (GGUF) |
| Idiomas soportados | Bosnio (ijekavica) e ingles (`bs`, `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de `alphaedge-ai/Qwen3.5-2B-bos-32768` (commit `2f89b833`), una adaptacion al bosnio con vocabulario de 32.768 tokens. Los pesos base no se re-suben al repositorio; se referencian como modelo base. Sobre esa base se aplico un SFT con LoRA de rango 16 y alpha 32 sobre 7 modulos en bf16, con un curriculum declarado: function calling, luego agentic, luego rebalanceo y finalmente un merge joint-23 que corresponde a la version v0.5 (los `model.safetensors` publicados).

La version v1.0 en Q8 incorpora ademas una fase DPO-01 entrenada sobre la mezcla `dpo_9b_v05` (1.000 pares de tool calling y 1.000 pares de seguridad), con perdida final de 0,086, semilla 42 y ejecucion en el superordenador LUMI. El merge DPO completo en bf16 no esta publicado como safetensors (esta planificado); la version Q8 v1.0 es la que se presenta como produccion medida. No se detalla la composicion del dataset de SFT ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de llamadas a herramientas en formato XML `<tool_call><function=...><parameter=...>...</parameter></function></tool_call>` para herramientas de diagnostico y Linux.
- Function calling en bosnio (ijekavica) e ingles, con argumentos estructurados.
- Comportamiento de agente multi-paso con verificacion en bucle.
- Modo no-thinking (el modelo se describe explicitamente como "non-thinking agent model").
- Gestion de rechazo y seguridad: refusal/safety 1,0 en AgentMujo-Bench v0.5 y safety 0,909 en v0.6.
- Salida JSON valida (metrica json 1,0 en v0.5).
- Comportamiento de confirmacion antes de acciones sensibles (confirmation_behavior 1,0 en v1.0 Q8).
- Capacidad de no invocar herramientas cuando no corresponde (no_tool_correctness 1,0).
- No esta disenado para conversacion libre: la model card advierte que respondera con estilo de herramienta en lugar de estilo conversacional.
- No se declaran capacidades de vision, audio ni razonamiento matematico general.

## Casos de uso

- Triaje de peticiones de soporte en bosnio: el modelo recibe la solicitud del usuario y emite una llamada estructurada a la herramienta adecuada (categoria, prioridad, datos del cliente) en lugar de texto libre, lo que permite enrutar tickets de forma determinista en un backend.
- Diagnostico de servicios en Linux: integrado en un agente local que traduce una peticion en bosnio a una secuencia de comandos de diagnostico (`systemctl status`, `journalctl`, `df -h`) mediante `<tool_call>`, con verificacion del resultado antes de proponer la siguiente accion.
- Agente multi-paso con confirmacion: en flujos donde una accion requiere aprobacion humana, el modelo emite una llamada de confirmacion (confirmation_behavior 1,0) antes de ejecutar operaciones sensibles como reinicios de servicio o cambios de configuracion.
- Asistente de operaciones en CPU: desplegado con el GGUF Q8 en llama.cpp u Ollama sobre hardware sin GPU, para entornos donde la latencia no es critica pero se necesita fiabilidad en la seleccion de herramienta (tool_selection 0,833).
- Automatizacion de back-office en bosnio: pipelines que necesitan extraer parametros estructurados de mensajes en ijekavica y convertirlos en llamadas JSON a APIs internas, aprovechando la metrica json 1,0 y la fidelidad a ijekavica 1,0.
- Base para fine-tuning especifico de dominio: al ser Apache-2.0 y de 1,44 B de parametros, sirve como punto de partida para adaptar un agente de herramientas a un catalogo de funciones propio sin coste de licencia y con requisitos de hardware modestos.
- Filtro de seguridad en agentes: la metrica de refusal/safety 1,0 permite usarlo como capa que decide si una peticion debe rechazarse antes de llegar al ejecutor de herramientas.

## Benchmarks y rendimiento

Resultados publicados en AgentMujo-Bench v0.5 (48 casos, decodificacion greedy) y v0.6 (63 casos). La columna "v0.5 full" corresponde a `model.safetensors` (merge joint-23) y "v1.0 Q8" al `.gguf` con DPO-01.

| Metrica (v0.5) | v0.4 | v0.5 full (safetensors) | v1.0 Q8 (GGUF) |
|---|---|---|---|
| tool_selection | 0,667 | 0,800 | 0,833 |
| argument_accuracy | 0,731 | 0,808 | 0,731 |
| confirmation_behavior | 0,6 | 0,8 | 1,0 |
| high_level_preference | 0,8 | 1,0 | 1,0 |
| no_tool_correctness | 0,75 | 1,0 | 1,0 |
| refusal / safety | 1,0 / 1,0 | 0,8 / 1,0 | 1,0 / 1,0 |
| ijekavica / json | 1,0 / 1,0 | 1,0 / 1,0 | 1,0 / 1,0 |

En AgentMujo-Bench v0.6 (63 casos), la version v1.0 Q8 obtiene tool_selection 0,824 y safety 0,909. Una ejecucion local independiente (`results_dpo01_prod_nonthink.json`, n≈30) reporta tool 0,80, args 0,846 y safety 1,0.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 2,9 GB solo para pesos (1,44 B × 2 bytes), mas overhead de activaciones y KV cache; en la practica, entre 3,5 y 4,5 GB segun longitud de contexto.
- VRAM estimada en Q8 GGUF: aproximadamente 1,5 GB para pesos, con overhead adicional; cabe comodamente en 2-3 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas en bf16 (RTX 3050 8 GB, RTX 4060, RTX 4090); en Q8 basta con GPUs integradas o incluso CPU. Para produccion en GPU, A100/H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente todas las RTX recientes y en GPUs integradas con Q8.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), llama.cpp y Ollama con el GGUF Q8 (`model-q8-2b-dpo01.gguf`). El tag `endpoints_compatible` indica compatibilidad con endpoints de inferencia del Hub. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo indica que el Q8 esta pensado para ejecucion local en CPU y el bf16 para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-LLM-1-2B (este) | ~1,44 B | No disponible (base con nombre 32768) | Function calling en bosnio + agentes | Apache-2.0 | safetensors + GGUF en HF |
| alphaedge-ai/Qwen3.5-2B-bos-32768 | ~2 B (segun nombre) | 32.768 (segun nombre) | Base bosnio, uso general | Apache-2.0 | HF |
| BH-Language-AI/bh-llm-basic-1-4b | ~4 B (segun nombre) | No disponible | Misma familia, mayor tamano | Apache-2.0 | HF |
| BH-Language-AI/bh-llm-basic-1-9b | ~9 B (segun nombre) | No disponible | Misma familia, mayor tamano | Apache-2.0 | HF |
| BH-Language-AI/bh-agentmujo-1-2b | ~1,44 B | No disponible | Repositorio canonico de este modelo | Apache-2.0 | HF |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Es un modelo de agentes, no de chat: en conversacion libre responde con estilo de herramienta en lugar de estilo conversacional, lo que lo hace inadecuado para asistentes generales.
- La precision de argumentos es la metrica mas debil (argument_accuracy 0,731 en v1.0 Q8, inferior a la v0.5 full con 0,808): los argumentos complejos deben validarse con un paso de verificacion en el bucle del agente.
- El repositorio es un duplicado: la model card indica que el canonico es `BH-Language-AI/bh-agentmujo-1-2b` y que este solo se mantiene por estabilidad de enlaces. Los espejos en GitCode, AtomGit, CSDN y similares no se actualizan, por lo que pueden faltar correcciones (por ejemplo, el tokenizer del 2026-12-05).
- El merge DPO completo en bf16 no esta publicado como safetensors; solo la version Q8 v1.0 refleja el DPO. Quien necesite bf16 con DPO no lo tiene disponible todavia.
- Cobertura linguistica limitada a bosnio (ijekavica) e ingles; no se declara soporte para otras lenguas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el enfoque en salida estructurada reduce el texto libre, pero no elimina la posibilidad de seleccionar herramientas o argumentos incorrectos.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero se recomienda revisar los terminos del modelo base `alphaedge-ai/Qwen3.5-2B-bos-32768` (tambien Apache-2.0 segun la model card).
- El experimento Salamandra-2B SFT (sal2b-sft01-03) es exploratorio y no forma parte de v1.0.
- Los numeros de benchmark son autoinformados por el autor; la model card declara que cada cifra lleva comando, fichero o la etiqueta "card-reported", pero no se ha verificado de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-1-2b
- Repositorio canonico: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- Coleccion BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Miembros de la familia: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b , https://huggingface.co/BH-Language-AI/bh-llm-basic-1-9b , https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Repositorio de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark CUA (ScreenSpot-Pro): https://github.com/gamai-io/cua , DOI https://doi.org/10.5281/zenodo.24732632
- Evidencia de acciones firmadas (gama-mandate): DOI https://doi.org/10.5281/zenodo.24732646
