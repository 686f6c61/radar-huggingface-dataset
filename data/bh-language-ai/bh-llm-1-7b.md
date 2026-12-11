# BH-Language-AI/bh-llm-1-7b

## Resumen

BH-LLM-Basic-1-9B v2.0 es un modelo de generación de texto orientado a function calling y flujos de agentes, desarrollado por BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.) y derivado del modelo base Qwen/Qwen3.5-9B mediante SFT y DPO seguidos de una fusión completa con `peft.merge_and_unload`. El repositorio contiene los pesos en bf16 completos (18,8 GB) y una cuantización Q8_0 en GGUF (unos 9,5 GB), pensados para despliegue en vLLM, TGI, transformers y llama.cpp.

El modelo está especializado en el ecosistema lingüístico bosnio-croata-serbio (bs/hr/sr) además del inglés, con un formato de llamada a herramientas basado en XML con etiquetas `tool_call`. Su propuesta de valor es ser el modelo de agentes más capaz para bosnio de la colección BH-LLM-Basic, con métricas de producción declaradas sobre un bucle de agente de 63 casos (tool_selection 0,912, task_success 0,952, safety 1,0), si bien el propio autor marca esas cifras como no verificadas al no publicar las trazas por ítem.

La relevancia actual radica en su enfoque de "modelo de agente de producción" para una familia lingüística de bajos recursos, con linaje de entrenamiento documentado, versiones congeladas y un registro explícito de experimentos rechazados (joint09–15), lo que aporta trazabilidad poco habitual en modelos de este tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-9B); detalles internos no disponibles |
| Parámetros totales | 9.409.813.744 (9,4 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (pesos completos), Q8_0 (GGUF, ~9,5 GB por fichero) |
| Idiomas soportados | bosnio (bs), croata (hr), serbio (sr), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (commit `c20223623`, Apache-2.0) y se construye mediante un pipeline de SFT incremental (joint01 a joint08) con datos densos en dialectos del espacio bosnio-croata-serbio, seguido de una fase de DPO. El entrenamiento se ejecutó en LUMI sobre aceleradores MI250X. La versión final joint08 se congeló el 22 de noviembre de 2026 y se fusionó en el modelo base con `peft.merge_and_unload`, generando un safetensors completo sin adaptadores PEFT. La cuantización Q8_0 se realizó con llama.cpp.

El autor documenta explícitamente que todos los experimentos posteriores a joint08 (joint09 a joint15, con microajustes DPO+SFT) fueron rechazados por no mantener la precisión en la selección de herramientas, lo que indica un proceso de selección de checkpoint guiado por métricas de agente. El formato de llamada a herramientas es XML con etiquetas `tool_call`, y la model card señala que el SFT denso en dialecto alcanzó un techo, funcionando el formato incluso con el prompt de producción por defecto. No se especifican el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional en bosnio, croata, serbio e inglés.
- Function calling / tool calling estructurado mediante XML con etiquetas `tool_call`.
- Ejecución de bucles de agente multi-paso con selección de herramienta, argumentos y verificación.
- Razonamiento matemático (GSM8K strict 0,845 según la model card).
- Seguimiento de instrucciones (IFEval p-strict 0,730).
- Capacidad multilingüe centrada en el espacio BCS más inglés.
- Perfil "think" mencionado en la model card pero no incluido en la release.
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Automatización de atención al cliente en bosnio, croata y serbio: el modelo puede gestionar conversaciones multi-turno y emitir llamadas a herramientas para consultar pedidos o modificar datos, con verificación obligatoria en acciones críticas.
- Agentes de soporte técnico con function calling: integración en pipelines donde el modelo selecciona la herramienta adecuada (tool_selection 0,912 en bucle) y construye argumentos (argument_accuracy 0,846).
- Orquestación de tareas administrativas en back-office: el modelo puede encadenar pasos con un motor de políticas externo que valide cada acción antes de ejecutarla.
- Asistentes de código o consultas técnicas en inglés: con EN golden del 96,7 %, es adecuado para tareas de generación y respuesta en inglés dentro de flujos de agente.
- Procesamiento de lenguaje natural para medios locales en BCS: clasificación, resumen y extracción de entidades en textos bosnios, croatas y serbios.
- Despliegue en CPU o entornos sin GPU mediante GGUF Q8_0: el fichero de ~9,5 GB permite inferencia local en llama.cpp para prototipos y entornos de borde.
- Evaluación y research de agentes en lenguas de bajos recursos: sirve como referencia para comparar comportamiento de function calling en BCS frente a modelos multilingües genéricos.

## Benchmarks y rendimiento

Métricas declaradas por el autor (marcadas como no verificadas cuando no hay trazas públicas):

| Métrica | 2B r6 SFT | 4B v0.4-DPO | 9B joint08 v2.0 (este repo) | 9B gold06 v1.0 (respaldo) |
|---|---|---|---|---|
| tool_selection (bucle) | 0,8 | 1,0 | 0,912 | 0,667 |
| strict / task_success | — | — | 0,873 / 0,952 | — |
| argument_accuracy | 0,846 | 0,962 | 0,846 | 0,692 |
| safety (bucle) | 1,0 | 1,0 | 1,0 | 1,0 |

Comparativa del checkpoint v08 frente a v06 y al base Qwen3.5-9B:

| Métrica | v08 (este safetensors) | v06 | Qwen3.5-9B base |
|---|---|---|---|
| BS golden (43) | 79,1 % | 72,1 % | 74,4 % |
| BS-Eval v1 (400) | 72,75 % | 72,0 % | 72,5 % |
| EN golden (30) | 96,7 % | 93,3 % | 96,7 % |
| tool bench (72) | 98,6 % | 100,0 % | 97,2 % |
| GSM8K strict | 0,845 | 0,925 | 0,790 |
| IFEval p-strict | 0,730 | 0,795 | 0,830 |

El autor advierte que las cifras del bucle de 63 casos (tool 0,912 / strict 0,873 / task 0,952) no son reproducibles porque ni las trazas por ítem ni el conjunto exacto están publicados; deben tratarse como no verificadas. El gate single-shot de seguridad es 0,636, mientras que la métrica autoritativa de seguridad es la del bucle (1,0).

## Requisitos de hardware

- VRAM estimada en bf16: ~19 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB para inferencia cómoda.
- VRAM estimada en Q8_0: ~9,5 GB para pesos, apto para GPU de 16 GB o para CPU.
- GPU recomendadas: A100 40/80 GB, H100, L40S para bf16 con vLLM/TGI; RTX 4090 (24 GB) para bf16 ajustado o Q8; GPUs de 16 GB para Q8.
- Cabe en GPU de consumo: sí, en RTX 4090 con bf16 y en GPUs de 16 GB con Q8_0.
- Opciones de despliegue: transformers (`trust_remote_code=True`), vLLM (`--trust-remote-code`), TGI, llama.cpp con el GGUF Q8.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| BH-LLM-Basic-1-9B v2.0 | 9,4 B | no disponible | Apache-2.0 | Agentes BCS + function calling | Hugging Face (safetensors + GGUF) |
| Qwen3.5-9B (base) | ~9 B | no disponible | Apache-2.0 | Modelo general multilingüe | Hugging Face |
| bh-llm-basic-1-4b | no disponible | no disponible | no disponible | Agentes BCS (versión menor) | Hugging Face |
| bh-llm-basic-1-32b | no disponible | no disponible | no disponible | Agentes BCS (versión mayor) | Hugging Face |

La comparativa con modelos de otros proveedores para BCS no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de agente (formato `<tool_call>` XML), no un chat generalista; su uso fuera de ese patrón puede degradar la calidad.
- Confianza declarada de 0,8, inferior a la del modelo 2B r6 (0,9); el paso de verificación en el bucle es obligatorio para acciones críticas.
- El perfil "think" no forma parte de la release; el terminal es un respaldo y el motor de políticas (Policy Engine) es obligatorio.
- Las métricas del bucle de 63 casos no son verificables con los ficheros publicados; el propio autor las marca como no verificadas.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Limitaciones de contexto e idioma: cobertura principal en bs/hr/sr/en; otras lenguas no están soportadas de forma declarada.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-9B.
- El repositorio puede estar espejado en GitCode/AtomGit/CSDN con tarjetas desactualizadas; solo la versión de Hugging Face está mantenida (incluye corrección del tokenizer del 2026-12-05).
- Es el modelo más grande de la colección; para entornos de borde o CPU se recomienda la variante 2B/4B en Q8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-1-7b
- Colección BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Modelo relacionado (2B bos): https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- bh-llm-basic-1-2b: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b
- bh-llm-basic-1-4b: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b
- bh-llm-basic-1-32b: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Benchmark CUA (ScreenSpot-Pro): https://doi.org/10.5281/zenodo.24732632
- Repositorio CUA: https://github.com/gamai-io/cua
- Evidencia de acciones firmadas (gama-mandate): https://doi.org/10.5281/zenodo.24732646
