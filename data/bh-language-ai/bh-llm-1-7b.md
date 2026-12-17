# BH-Language-AI/bh-llm-1-7b

## Resumen

BH-LLM-1-7B es un modelo de generación de texto publicado por BH-Language-AI, orientado a function calling y agentes en bosnio, croata, serbio e inglés. El repositorio se presenta como duplicado del repositorio canónico `BH-Language-AI/bh-agentmujo-1-9b`, que se mantiene solo por estabilidad de enlaces y no se actualiza. Según la model card, el modelo deriva de `Qwen/Qwen3.5-9B` (Apache-2.0) mediante SFT y DPO, con un merge completo en bf16 y una cuantización Q8 en GGUF.

La información disponible es internamente inconsistente: el identificador del repositorio indica 7B, la model card describe un modelo de 9B (`BH-LLM-Basic-1-9B v2.0`), el campo `base_model` apunta a `Qwen/Qwen3.5-9B` y el tamaño del repositorio es de 37,9 GB. Además, la propia model card advierte de que las métricas del bucle de agente (tool 0,912 / strict 0,873 / task_success 0,952) son mediciones propias no verificables porque no se publican las trazas ni el conjunto exacto de 63 casos.

El modelo resulta relevante para desarrolladores que necesitan un modelo de agentes y function calling con soporte para lenguas del ámbito bosnio-croata-serbio, con despliegue tanto en GPU (safetensors bf16) como en CPU (GGUF Q8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de `Qwen/Qwen3.5-9B` (tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | No disponible de forma fiable: el ID indica 7B y la model card describe un modelo de 9B |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (safetensors) y Q8_0 (GGUF, ~9,5 GB por fichero) |
| Idiomas soportados | Bosnio (bs), croata (hr), serbio (sr), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 18,8 GB), GGUF (`model-q8-joint08.gguf`, backup Q8 gold06) |

## Arquitectura y entrenamiento

La arquitectura es una transformer derivada de `Qwen/Qwen3.5-9B` (commit `c20223623`, Apache-2.0). Según la model card, el entrenamiento consistió en una fase SFT con datos densos en dialecto (adaptadores `joint01` a `joint08`, ejecutada en LUMI MI250X) seguida de una fase DPO. El adaptador `joint08` se fusionó en el modelo base mediante `peft.merge_and_unload`, generando un safetensors completo sin PEFT. La cuantización GGUF Q8_0 se produjo con llama.cpp.

La model card indica que todas las ejecuciones posteriores a `joint08` (`joint09` a `joint15`, micro-deltas de DPO+SFT) fueron rechazadas por no mantener la precisión en tool calling, y que el perfil de razonamiento (etiquetas think) no forma parte de la release. El formato de invocación de herramientas es XML con etiquetas `tool_call`.

## Capacidades

- Generación de texto y conversación multi-turno en bosnio, croata, serbio e inglés.
- Function calling / tool calling con formato XML de etiquetas `tool_call`.
- Uso en agentes con bucles multi-paso (agent loop), métrica principal declarada por el autor.
- Razonamiento y matemáticas (evaluado con GSM8K en modo strict).
- Seguimiento de instrucciones (evaluado con IFEval p-strict).
- Perfil de razonamiento (etiquetas think): no incluido en la release según la model card.
- Visión y audio: no disponibles.

## Casos de uso

- Automatización de atención al cliente en bosnio, croata y serbio: el modelo puede gestionar conversaciones multi-turno e invocar herramientas (consultas de pedidos, cambios de estado) mediante el formato XML de tool calling, con la advertencia de que la longitud de contexto no está publicada y debe verificarse antes de desplegar.
- Agentes de automatización de tareas con herramientas externas: la model card lo posiciona explícitamente como modelo de agentes; la métrica de bucle (tool 0,912, task_success 0,952) sugiere aptitud para pipelines con verificación posterior, aunque esas cifras están marcadas como no verificadas.
- Despliegue en CPU o entornos sin GPU: la versión GGUF Q8_0 (~9,5 GB) permite ejecución local con llama.cpp en equipos con RAM suficiente, siendo el formato declarado como opción de producción por el autor.
- Integración en servicios con vLLM o TGI: el safetensors bf16 de 18,8 GB se puede servir con `--trust-remote-code` en vLLM, adecuado para APIs internas con requisitos de function calling.
- Procesamiento de documentos y extracción estructurada en lenguas del ámbito bosnio-croata-serbio: el modelo puede generar salidas estructuradas invocando funciones de extracción, aprovechando su entrenamiento denso en dialecto.
- Evaluación comparativa de modelos para lenguas de baja representación: el autor publica métricas propias (BS golden 79,1 %, BS-Eval v1 72,75 %) que sirven como referencia, aunque no son reproducibles con los ficheros publicados.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card. Las métricas del bucle de agente están marcadas explícitamente como no verificadas (no se publican trazas ni el conjunto de 63 casos).

| Metrica | 2B r6 SFT | 4B v0.4-DPO | 9B joint08 v2.0 (este repo) | 9B gold06 v1.0 (backup) |
|---|---|---|---|---|
| tool_selection (loop) | 0,8 | 1,0 | 0,912 (no verificado) | 0,667 |
| strict / task_success | no disponible | no disponible | 0,873 / 0,952 (no verificado) | no disponible |
| argument_accuracy | 0,846 | 0,962 | 0,846 | 0,692 |
| safety (loop) | 1,0 | 1,0 | 1,0 | 1,0 |

Comparativa con el modelo base (mismo harness, 22-11-2026):

| Metrica | v08 (safetensors) | v06 | Qwen3.5-9B base |
|---|---|---|---|
| BS golden (43) | 79,1 % | 72,1 % | 74,4 % |
| BS-Eval v1 (400) | 72,75 % | 72,0 % | 72,5 % |
| EN golden (30) | 96,7 % | 93,3 % | 96,7 % |
| tool bench (72) | 98,6 % | 100,0 % | 97,2 % |
| GSM8K strict | 0,845 | 0,925 | 0,790 |
| IFEval p-strict | 0,730 | 0,795 | 0,830 |

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 19 GB de pesos (18,8 GB de safetensors) más overhead de KV cache; se recomienda GPU con 24 GB o más.
- VRAM/RAM para GGUF Q8_0: ~9,5 GB por fichero, ejecutable en CPU con RAM suficiente o en GPU consumer de 12-16 GB.
- GPU recomendadas: A100, H100 o L40S para bf16 en producción; RTX 4090 (24 GB) cabe en bf16 con margen ajustado; RTX 3090/4090 pueden usar Q8.
- Despliegue: vLLM (`--trust-remote-code`), TGI, transformers con `device_map="auto"`, llama.cpp/Ollama con el GGUF Q8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| BH-LLM-1-7B (este repo) | 7B/9B (inconsistente) | no disponible | Apache-2.0 | Duplicado de `bh-agentmujo-1-9b`; orientado a agentes bs/hr/sr/en |
| BH-LLM-Basic-1-2B | ~2B | no disponible | Apache-2.0 | Misma colección; opción para edge/CPU |
| BH-LLM-Basic-1-4B | ~4B | no disponible | Apache-2.0 | Misma colección; intermedio |
| BH-LLM-Basic-1-32B | ~32B | no disponible | Apache-2.0 | Misma colección; el mayor |
| Qwen3.5-9B (base) | ~9B | no disponible | Apache-2.0 | Modelo base sin ajuste para agentes bs/hr/sr |

## Limitaciones y advertencias

- Repositorio duplicado y no actualizado: la model card remite al canónico `BH-Language-AI/bh-agentmujo-1-9b`; las correcciones (por ejemplo, el tokenizer del 2026-12-05) pueden no estar aplicadas aquí.
- Inconsistencia de tamaño: el ID indica 7B y la model card describe 9B; el tamaño del repo (37,9 GB) sugiere que contiene más de una variante de pesos.
- Métricas de agente no verificadas: los valores tool 0,912 / strict 0,873 / task_success 0,952 no se pueden recalcular con los ficheros publicados.
- Es un modelo de agentes con formato XML de tool calling, no un modelo de chat general; el autor lo desaconseja como chat genérico.
- Confianza declarada de 0,8: el paso de verificación en el bucle de agente es obligatorio para acciones críticas.
- Safety en modo single-shot de 0,636; el 1,0 corresponde solo a la medición en bucle.
- Perfil de razonamiento (etiquetas think) no incluido en la release.
- Longitud de contexto no publicada; debe verificarse antes de usarlo con documentos largos.
- Riesgo de alucinación no cuantificado; el autor no publica tasas de alucinación.
- Licencia Apache-2.0: permite uso comercial, pero los pesos derivan de Qwen3.5-9B y heredan sus condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-1-7b
- Repositorio canónico: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Colección BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Repositorio de entrenamiento y resultados: https://github.com/BH-Language-AI/agentmujo-training
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelos relacionados: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b, https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b, https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Benchmark de computer-use (ScreenSpot-Pro): DOI https://doi.org/10.5281/zenodo.24732632
- Modelo de partida citado: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
