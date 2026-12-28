# moxin-org/PAT-orchestrator

## Resumen
PAT-orchestrator es un modelo de vision-lenguaje de 27B parametros desarrollado por el grupo de investigacion de Juyi Lin y colaboradores, reempaquetado por Moxin bajo el identificador moxin-org/PAT-orchestrator. Forma parte del sistema PAT (un agente fisico local que entrena su propio VLA, segun el paper de arXiv 2612.04896) y actua como planificador ("orchestrator"): descompone una tarea de alto nivel en subtareas que ejecuta un modelo separado, el ejecutor pi0.5.

El modelo esta construido sobre Qwen/Qwen3.8-27B, con 27.356.728.560 parametros en pesos completos y cuantizacion FP8 publicada en safetensors. El repositorio ocupa 30,4 GB en el Hub. Su pipeline es image-text-to-text, lo que le permite procesar instrucciones con imagenes como entrada para generar el plan de subtareas.

Su relevancia actual radica en dos factores: la arquitectura de orquestador ligero que delega la ejecucion en un VLA especializado, y su publicacion con licencia Apache 2.0 junto con un paper asociado que describe el metodo de entrenamiento del agente fisico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-lenguaje derivada de Qwen/Qwen3.8-27B (pipeline image-text-to-text) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (segun la instruccion de servicio con vLLM) |
| Tipos de cuantizacion | FP8 (publicado en el repo); existe companion GGUF |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), mas un companion en GGUF |

## Arquitectura y entrenamiento
El modelo se presenta como planificador de un sistema de dos componentes: PAT-orchestrator recibe la tarea y la descompone en subtareas, y el ejecutor pi0.5 (publicado en juyil/PAT-pi05) las lleva a cabo. La base es Qwen/Qwen3.8-27B, cuantizada a FP8 para su publicacion, y con procesamiento image-text-to-text, lo que indica que en la descomposicion de tareas puede consumir imagenes ademas de texto.

La model card no detalla el presupuesto de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se describen innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La unica innovacion documentada en el repositorio es el uso de etiquetas think en el chat template (controlable mediante enable_thinking en la instruccion de vLLM) y la propia arquitectura de orquestacion con un ejecutor externo. Los datos de entrenamiento del ejecutor si se publican como dataset aparte (juyil/PAT-pi05-data), pero no los del planificador.

## Capacidades
- Planificacion de tareas: descompone instrucciones de alto nivel en subtareas ejecutables.
- Procesamiento image-text-to-text: admite imagenes como entrada junto con texto.
- Conversacional: tag conversational, orientado a dialogo multi-turno.
- Integracion como orquestador de agentes: pensado para coordinar con el ejecutor pi0.5 dentro del sistema PAT.
- Modo thinking opcional mediante etiquetas think en el chat template, desactivable con enable_thinking.
- Razonamiento y generacion de texto heredados de la base Qwen3.8-27B (no detallados en la model card).
- Multilingue: no disponible (el Hub no lista idiomas).
- Tool calling / function calling: no disponible en la informacion.
- Vision y audio: vision si (pipeline image-text-to-text); audio no disponible.

## Casos de uso
- Planificacion de tareas roboticas por subtareas: el modelo recibe una instruccion en lenguaje natural (opcionalmente con imagenes del entorno) y genera la secuencia de subtareas que ejecuta pi0.5. Es su caso de uso principal segun la model card y el paper PAT.
- Orquestacion de agentes en entornos locales: gracias a la licencia Apache 2.0 y la disponibilidad en FP8 y GGUF, se puede desplegar en clústeres locales para coordinar ejecutores especializados sin dependencias de API externas.
- Descomposicion de flujos con entrada visual: en casos donde la tarea dependa del estado del entorno (imagenes de camara o de escena), el pipeline image-text-to-text permite generar subtareas condicionadas por lo que aparece en la imagen.
- Evaluacion de sistemas VLA en investigacion: al tratarse de un orquestador separado del ejecutor, permite medir aisladamente la calidad de la planificacion frente a la calidad de ejecucion, util en experimentos de robotica.
- Integracion en pipelines de programacion de tareas con razonamiento: para casos de planificacion generalista en los que se aproveche la base Qwen3.8-27B y el modo thinking para tareas que requieran razonamiento previo a la descomposicion.
- Servicio con vLLM: la model card proporciona una orden lista (vllm serve con max-model-len 32768 y enable_thinking desactivado) que facilita el despliegue como servidor de inferencia en produccion o laboratorio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo FP8 ocupa 30,4 GB en disco, por lo que la inferencia en FP8 requiere del orden de 30 GB o mas de VRAM (la cifra exacta no esta publicada).
- GPU recomendadas: no hay recomendacion oficial en la model card; por tamano y cuantizacion FP8 encaja en GPU de datacenter como A100 40/80 GB, H100 o L40S. Las consumer GPU de 24 GB (RTX 4090, RTX 5090) no son adecuadas para el FP8 completo; seria necesario recurrir a la version GGUF cuantizada (juyil/PAT-orchestrator-GGUF) en sus variantes mas bajas.
- Cabe en consumer GPU: no se especifica; con la version GGUF podria intentarse en tarjetas de 24 GB o mas, pero no esta confirmado en la informacion.
- Opciones de despliegue: vLLM es el metodo documentado (servidor con contexto maximo de 32.768 tokens). Existe companion GGUF para llama.cpp u otros runtimes compatibles. No se mencionan Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponible |
|---|---|---|---|---|---|
| moxin-org/PAT-orchestrator (este) | 27.356.728.560 | 32.768 tokens | Orquestador de subtareas en sistema PAT, base Qwen3.8-27B | Apache 2.0 | Hub, FP8 safetensors y GGUF |
| Qwen/Qwen3.8-27B | no disponible (base) | no disponible | Modelo base de vision-lenguaje | no disponible | Hub (referenciado como base_model) |
| juyil/PAT-pi05 | no disponible | no disponible | Ejecutor VLA pi0.5 del mismo sistema PAT | no disponible (consultar su repo) | Hub |

No hay otros modelos comparables identificados en la informacion disponible; la comparativa queda limitada a la base y al ejecutor del propio sistema.

## Limitaciones y advertencias
- Dependencia del ejecutor: es un planificador que solo tiene sentido integrado con pi0.5 u otro ejecutor; no ejecuta tareas por si mismo.
- Idiomas soportados no documentados: no se puede asegurar su comportamiento multilingue.
- Benchmark no publicados: no hay numeros que permitan comparar su calidad de planificacion con otros modelos.
- Riesgo de alucinacion: inherente a un modelo de lenguaje de 27B; las subtareas generadas pueden ser invalidas respecto al entorno real, especialmente si el ejecutor no las verifica.
- Etiquetas think: el modo thinking esta presente en el chat template y debe desactivarse explicitamente (enable_thinking false) si se quiere servicio determinista y sin tokens de razonamiento.
- Licencia Apache 2.0 para el orquestador, pero la model card advierte que cada repositorio companion (GGUF del planificador, ejecutor pi0.5, dataset) tiene sus propios terminos de uso, que deben revisarse antes de uso comercial.
- Tension GPU: la cuantizacion FP8 del repositorio principal no cabe en consumer GPU de 24 GB; despliegues en equipos modestos requeriran la version GGUF.
- Advertencia de empaquetado: la model card indica que Moxin actualizo las instrucciones de servicio y enlaces companion sobre la publicacion original de Juyi Lin; conviene revisar el archivo MOXIN_RELEASE.md y los checksums.
- Modelo con muy baja traccion en el Hub (0 descargas y 0 likes en el momento de la consulta), lo que reduce la evidencia externa de calidad y estabilidad en produccion.

## Enlaces
- Hub: https://huggingface.co/moxin-org/PAT-orchestrator
- Release de Moxin y checksums: https://huggingface.co/moxin-org/PAT-orchestrator/blob/main/MOXIN_RELEASE.md
- Licencia: https://huggingface.co/moxin-org/PAT-orchestrator/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Publicacion original del autor: https://huggingface.co/juyil/PAT-orchestrator
- Companion GGUF: https://huggingface.co/juyil/PAT-orchestrator-GGUF
- Ejecutor pi0.5: https://huggingface.co/juyil/PAT-pi05
- Dataset de entrenamiento del ejecutor: https://huggingface.co/datasets/juyil/PAT-pi05-data
- Paper: https://arxiv.org/abs/2612.04896
- Web del proyecto PAT: https://lukelin-web.github.io/pat-website/
- Codigo: https://github.com/LukeLIN-web/PAT
