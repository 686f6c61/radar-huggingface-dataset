# Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario Honkware. Se trata de un modelo de 30B de parametros (6.519.236.992 parametros de pesos completos segun los metadatos del Hub, lo que sugiere una arquitectura con pesos compartidos o atados) orientado a tareas de codigo agentico, uso de herramientas y entrada imagen-texto, con un pipeline declarado de `image-text-to-text`.

La cuantizacion emplea 2.5 bits por peso con codebook `mul1` (tasas semi-enteras, `k_step=0.5`), atencion fusionada Q/K/V/G y un suelo de atencion completa NoPE de al menos 4 bits. El repositorio ocupa 13.1 GB y el autor indica un requisito de 8.3 GiB de VRAM, lo que lo hace desplegable en GPU de consumo de gama alta (12-16 GB) con margen para el contexto KV.

Su relevancia radica en la compresion agresiva: segun la tabla del autor, a 2.5 bpw la perplejidad sobre `wiki2, 10x2048` es 6.58 frente a 6.05 de la referencia sin cuantizar (+8.76% de delta de PPL), con una KL media de 0.1163, lo que permite ejecutar un modelo de 30B multimodal en hardware modesto manteniendo una degradacion controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B nominales (6.519.236.992 parametros de pesos completos en los metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2.5 bpw (SC), codebook `mul1`; repos hermanos a 2.0, 3.0, 3.5, 4.0, 5.0 y 6.0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria `exllamav3`) |

## Arquitectura y entrenamiento

La informacion disponible corresponde unicamente a la cuantizacion, no al entrenamiento del modelo base. El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, una variante multimodal con capacidades de codigo agentico y tool use. La model card de la cuantizacion menciona detalles de la arquitectura que afectan al proceso de cuantizacion: atencion con Q/K/V/G fusionadas y atados, y capas de atencion completa NoPE con un minimo de 4 bits, lo que indica la presencia de mecanismos de atencion sin codificacion posicional rotatoria en parte de la red.

El proceso de cuantizacion usa el formato EXL3 de ExLlamaV3 (version >= 1.7.5), con codebook `mul1`, `k_step=0.5` (tasas semi-enteras), 5 bits para la cabeza de salida, 6 bits para la torre de vision, escalas de salida en modo `auto` y 250 filas de calibracion. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Comprension de imagenes y texto combinados (multimodal, torre de vision cuantizada a 6 bits).
- Codigo agentico: el autor etiqueta el modelo con `agentic-coding`.
- Uso de herramientas y function calling (tag `tool-use`).
- Razonamiento multi-paso orientado a agentes (implicito en los tags `agentic-coding` y `tool-use`).
- Decodificacion especulativa mediante drafters DFlash-2 del mismo autor (asistentes en EXL3 de 3.0, 4.0, 6.0 y 8.0 bpw, y referencia BF16).
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo agentico en local: el modelo puede integrarse en un bucle de agente que planifica, invoca herramientas (ejecucion de tests, lectura de ficheros) y corrige errores, gracias a los tags `agentic-coding` y `tool-use` y a un despliegue en 8.3 GiB de VRAM que cabe en una RTX 4090 o similar.
- Atencion al cliente multimodal: al aceptar entrada imagen-texto, puede gestionar conversaciones donde el usuario envia capturas de pantalla o fotos de productos, manteniendo el contexto conversacional en un servidor OpenAI-compatible con TabbyAPI.
- Analisis de documentacion tecnica con imagenes: extraccion de informacion de diagramas, capturas de interfaces o esquemas junto con texto, util en herramientas internas de soporte a desarrolladores.
- Automatizacion de pipelines de CI/CD con tool calling: el modelo puede actuar como planificador que decide que comandos o APIs invocar y sintetiza el resultado, desplegado detras de TabbyAPI para exponer una API compatible con OpenAI.
- Prototipado de agentes en estaciones de trabajo con GPU de consumo: gracias a la cuantizacion a 2.5 bpw y a los drafters DFlash-2 de 1.4-3.0 GB, es viable ejecutar el modelo con decodificacion especulativa en GPUs de 12-16 GB.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas KL y PPL por nivel de bpw, lo que permite a investigadores medir el impacto de la compresion en tareas reales antes de elegir el nivel de cuantizacion para produccion.
- Servidor de inferencia self-hosted: con ExLlamaV3 >= 1.7.5 o TabbyAPI se puede levantar un endpoint HTTP compatible con clientes OpenAI para equipos que no pueden enviar datos a la nube.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son metricas de cuantizacion frente a la referencia sin cuantizar (PPL 6.05 sobre `wiki2, 10x2048`):

| BPW | Tamano | VRAM | med KL | mean KL | p95 KL | PPL | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2.0 (SC) | 11.4 GB | 6.8 GiB | 0.0953 | 0.2662 | 1.0564 | 7.42 | +22.79% |
| 2.5 (SC) | 13.1 GB | 8.3 GiB | 0.0369 | 0.1163 | 0.4392 | 6.58 | +8.76% |
| 3.0 (SC) | 14.6 GB | 9.8 GiB | 0.0194 | 0.0703 | 0.2826 | 6.23 | +3.05% |
| 3.5 (SC) | 16.2 GB | 11.3 GiB | 0.0098 | 0.0381 | 0.1558 | 6.14 | +1.61% |
| 4.0 (SC) | 17.8 GB | 12.7 GiB | 0.0054 | 0.0288 | 0.1141 | 6.07 | +0.33% |
| 5.0 (SC) | 20.9 GB | 15.6 GiB | 0.0019 | 0.0223 | 0.0676 | 6.01 | -0.60% |
| 6.0 (SC) | 24.1 GB | 18.6 GiB | 0.0005 | 0.0017 | 0.0063 | 6.06 | +0.29% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8.3 GiB segun el autor para los pesos a 2.5 bpw; hay que sumar la cache KV, cuyo tamano depende de la longitud de contexto (no disponible).
- GPU recomendadas: el autor indica que el drafter de 3.0 bpw esta pensado para GPUs de 12-16 GB; el modelo principal a 2.5 bpw cabe en GPUs de 12 GB o superiores con margen limitado.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB (por ejemplo RTX 3060 12 GB, RTX 4070 Ti Super 16 GB, RTX 4080/4090) siempre que se controle la longitud de contexto para no desbordar la cache KV.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui con el loader ExLlamaV3, y la API Python directa de ExLlamaV3 >= 1.7.5. No es compatible con llama.cpp, Ollama ni vLLM en este formato.
- Decodificacion especulativa: se puede emparejar con drafters DFlash-2 del mismo autor (1.4 GB a 3.0 GB en EXL3, o 5.5 GB en BF16) para acelerar la generacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw (este) | 30B | no disponible | EXL3 2.5 bpw | Apache 2.0 | 13.1 GB, 8.3 GiB VRAM, PPL 6.58 |
| Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw | 30B | no disponible | EXL3 4.0 bpw | Apache 2.0 | 17.8 GB, 12.7 GiB VRAM, PPL 6.07 (+0.33%) |
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | safetensors sin cuantizar | Apache 2.0 | Referencia, PPL 6.05; requisitos de VRAM muy superiores |
| Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw | Drafter | no disponible | EXL3 6.0 bpw | Apache 2.0 | 2.4 GB, drafter para decodificacion especulativa |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2.5 bpw introduce una degradacion medible: +8.76% de PPL y KL media de 0.1163 frente al modelo sin cuantizar; para tareas sensibles a la precision conviene usar 3.5-4.0 bpw o superiores.
- La torre de vision se cuantiza a 6 bits y la cabeza de salida a 5 bits; no hay evaluacion publicada del impacto en tareas de vision.
- Riesgo de alucinacion: no hay datos especificos; como cualquier modelo de lenguaje, puede generar contenido incorrecto, especialmente en modo agente con tool calling.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede garantizar un buen rendimiento en castellano sin evaluacion previa.
- Longitud de contexto: no disponible; el consumo de VRAM de la cache KV puede limitar el contexto efectivo en GPUs de 12 GB.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` antes de desplegar en produccion.
- Compatibilidad restringida: solo funciona con ExLlamaV3 >= 1.7.5 (TabbyAPI, text-generation-webui o API Python); no es utilizable con llama.cpp, Ollama ni vLLM.
- El repositorio tiene muy pocas descargas (6) y ningun like en el momento de la consulta; no hay validacion comunitaria extensa.
- El campo `inference: false` en la model card indica que el modelo no se ejecuta en la infraestructura de inferencia del Hub.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de cuantizaciones SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Coleccion de cuantizaciones EXL3 estandar: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- Repos hermanos: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-5.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw
- Drafters DFlash-2: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter de referencia BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
