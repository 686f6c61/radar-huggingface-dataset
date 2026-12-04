# BH-Language-AI/bh-llm-basic-1-2b

## Resumen

BH-LLM-Basic-1-2B v1.0 es un modelo de lenguaje especializado en function calling para bosnio (ijekavica) e ingles, desarrollado por BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.). No es un modelo conversacional general: su proposito es devolver llamadas a herramientas en formato XML `<tool_call>` de forma fiable, pensado para agentes de IA y aplicaciones de negocio que necesitan triaje de peticiones, diagnostico de servicios y bucles de agente con verificacion, ejecutandose localmente en CPU (Q8) o GPU (bf16).

El modelo deriva de `alphaedge-ai/Qwen3.5-2B-bos-32768`, una adaptacion al bosnio con vocabulario de 32768 tokens, y se publica en dos artefactos: los pesos completos en bf16 (`model.safetensors`, merge joint-23 de la v0.5) y una cuantizacion Q8 en GGUF (`model-q8-2b-dpo01.gguf`, v1.0 con DPO). Los pesos reales declarados en safetensors suman 1.440.374.592 parametros, por debajo de los 2B nominales del nombre comercial.

Su relevancia radica en cubrir un nicho poco atendido: agentes de herramientas en una lengua eslava del sur con pocos recursos, con metricas de seleccion de herramienta, seguridad y validez JSON cercanas a 1.0 en su benchmark propio, y con licencia Apache-2.0 que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.440.374.592 (safetensors); nombre comercial 1-2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base declara 32768 en su nombre, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | bf16 (safetensors) y Q8 (GGUF) |
| Idiomas soportados | bosnio (ijekavica) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only heredado de la familia Qwen3.5, adaptado al bosnio mediante un vocabulario especifico de 32768 tokens en el modelo base. Sobre esa base se aplico un SFT con LoRA de rango 16 y alpha 32 sobre 7 modulos en bf16, en cuatro fases encadenadas: function calling, comportamiento agentico, rebalanceo y un merge conjunto (joint-23) que constituye la version v0.5 publicada como safetensors.

La version Q8 v1.0 incorpora ademas una fase de DPO con una mezcla de 1000 pares de herramientas y 1000 pares de seguridad (`dpo_9b_v05`), con perdida final de 0,086 y semilla 42, ejecutada en el cluster LUMI. La fusion DPO completa en bf16 no se ha publicado como safetensors (esta planificada); la Q8 es la version medida en produccion. Los pesos del modelo base no se re-suben al repositorio.

## Capacidades

- Generacion de llamadas a herramientas en formato XML `<tool_call>` con etiquetas `function` y `parameter`.
- Seleccion de herramienta entre un catalogo dado, con comportamiento de confirmacion explicito antes de acciones sensibles.
- Capacidad de no invocar herramienta cuando la peticion no lo requiere (metrica `no_tool_correctness` de 1.0 en v0.5 y v1.0).
- Salida JSON valida en el 100 % de los casos medidos (metrica `json` de 1.0).
- Uso correcto de la variante ijekavica del bosnio (metrica `ijekavica` de 1.0).
- Comportamiento de rechazo y seguridad ante peticiones inapropiadas (metrica `safety` de 1.0 en v1.0 Q8).
- Soporte de bucles de agente multi-paso con verificacion, segun la model card.
- Capacidad bilingue bosnio/ingles.
- No dispone de modo de razonamiento extendido (modelo "non-thinking" segun el autor), ni de vision ni audio.

## Casos de uso

- Triaje de peticiones de soporte: el modelo clasifica la solicitud entrante y emite una llamada a herramienta con los parametros extraidos (categoria, prioridad, identificador de cliente), lo que permite encaminarla automaticamente a un sistema de tickets sin intervencion humana.
- Diagnostico de servicios en Linux: dado un sintoma, el modelo genera la invocacion XML de la herramienta de diagnostico adecuada (por ejemplo, comprobacion de disco, red o procesos), integrándose en un agente que ejecuta el comando y verifica la salida.
- Agente de operaciones con confirmacion: gracias a la metrica de comportamiento de confirmacion de 1.0, es adecuado para flujos donde una accion destructiva requiere validacion explicita antes de ejecutarse.
- Asistente de negocio en bosnio: atencion a usuarios en ijekavica que necesitan consultar datos internos mediante herramientas, con salida estructurada que el backend puede parsear sin ambiguedad.
- Ejecucion local en CPU para entornos sin GPU: la cuantizacion Q8 en GGUF permite desplegarlo con llama.cpp u Ollama en portatiles o servidores modestos, util para prototipos y despliegues en sucursales.
- Pipeline de validacion de herramientas: como generador de llamadas en pruebas automatizadas de un catalogo de funciones, comprobando que las firmas y los argumentos son correctos antes de publicar el catalogo.
- Filtro de seguridad en frontales conversacionales: el modelo puede actuar como primera capa que decide si una peticion debe rechazarse o derivarse, con la metrica de seguridad en 1.0.

## Benchmarks y rendimiento

Resultados publicados por el autor en AgentMujo-Bench v0.5 (48 casos, greedy) y v0.6 (63 casos):

| Metrica (v0.5) | v0.4 | v0.5 full (safetensors) | v1.0 Q8 (GGUF) |
|---|---|---|---|
| tool_selection | 0.667 | 0.800 | 0.833 |
| argument_accuracy | 0.731 | 0.808 | 0.731 |
| confirmation_behavior | 0.6 | 0.8 | 1.0 |
| high_level_preference | 0.8 | 1.0 | 1.0 |
| no_tool_correctness | 0.75 | 1.0 | 1.0 |
| refusal / safety | 1.0 / 1.0 | 0.8 / 1.0 | 1.0 / 1.0 |
| ijekavica / json | 1.0 / 1.0 | 1.0 / 1.0 | 1.0 / 1.0 |

En AgentMujo-Bench v0.6 (63 casos) la version Q8 v1.0 obtiene tool_selection 0.824 y safety 0.909. Una ejecucion local independiente del autor (`results_dpo01_prod_nonthink.json`, n≈30) reporta tool 0.80, argumentos 0.846 y safety 1.0. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 2,9 GB solo para pesos (1,44 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB.
- VRAM estimada en Q8: aproximadamente 1,5 GB para pesos, con margen para cache KV; cabe en CPU sin GPU.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas en bf16 (RTX 3060, RTX 4060, RTX 4090); en Q8 funciona incluso en iGPU o CPU.
- Cabe en GPU consumer: si, en todas las RTX modernas y en muchas GTX con suficiente memoria.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), llama.cpp y Ollama para el GGUF Q8; vLLM y TGI no estan confirmados para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-LLM-Basic-1-2B | 1,44 B | no disponible | Function calling bosnio/ingles | Apache-2.0 | HF (safetensors + GGUF) |
| alphaedge-ai/Qwen3.5-2B-bos-32768 | ~2 B (nominal) | 32768 (nominal) | Base bosnio | Apache-2.0 | HF |
| BH-LLM-Basic-1-4B | no disponible | no disponible | Function calling bosnio, mayor tamano | Apache-2.0 (segun coleccion) | HF |
| BH-LLM-Basic-1-9B | no disponible | no disponible | Function calling bosnio, mayor tamano | Apache-2.0 (segun coleccion) | HF |

La comparacion con modelos genericos de function calling (por ejemplo, variantes pequenas de Qwen o Llama) no esta disponible en la informacion proporcionada, ya que no se aportan metricas cruzadas.

## Limitaciones y advertencias

- No es un modelo conversacional: en chat libre responde con estilo de herramienta, no de conversacion; usarlo como asistente general produce resultados pobres.
- La precision de argumentos (0.731 en v1.0 Q8) es el punto debil: en produccion conviene anadir un paso de verificacion en el bucle del agente para argumentos complejos.
- El benchmark propio (AgentMujo-Bench) es de autoria del mismo equipo y tiene tamano reducido (48 y 63 casos); no sustituye a una evaluacion independiente.
- Los resultados en v0.6 muestran una caida de seguridad a 0.909 frente a 1.0 en v0.5, lo que sugiere sensibilidad al conjunto de evaluacion.
- Solo cubre bosnio (ijekavica) e ingles; no se ha validado en croata, serbio ni otras variantes.
- La fusion DPO completa en bf16 no esta publicada; solo la Q8 v1.0 refleja el entrenamiento DPO, de modo que el safetensors disponible corresponde a la v0.5.
- La longitud de contexto efectiva no se documenta en la ficha; no asumir los 32768 del nombre del modelo base sin verificacion.
- Riesgo de alucinacion en nombres de herramientas o parametros no presentes en el catalogo; el formato XML estricto mitiga pero no elimina el problema.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y sus dependencias deben revisarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b
- Coleccion BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- Hermano 4B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b
- Hermano 9B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-9b
- Hermano 32B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Repositorio de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark CUA (ScreenSpot-Pro): https://github.com/gamai-io/cua
- DOI benchmark CUA: https://doi.org/10.5281/zenodo.24732632
- DOI evidencia de acciones firmadas: https://doi.org/10.5281/zenodo.24732646
