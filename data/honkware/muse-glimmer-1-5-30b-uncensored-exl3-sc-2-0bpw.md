# Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.0bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.0bpw es una cuantizacion EXL3 de 2,0 bits por peso (receta "SC", con codebook `mul1`, tasas semi-enteras, atencion con Q/K/V/G fusionadas y un suelo de atencion completa NoPE de al menos 4 bits) del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, realizada por Honkware para el runtime ExLlamaV3 (>= 1.7.5). El objetivo es comprimir un modelo de 30.000 millones de parametros hasta 11,4 GB en disco (6,8 GiB de VRAM), de modo que pueda ejecutarse en GPUs de consumo de 12-16 GB con perdida de calidad moderada.

El modelo base es multimodal (pipeline `image-text-to-text`) y esta orientado a codigo agentico y uso de herramientas, segun las etiquetas del repositorio. La cuantizacion es agresiva: la perplexity pasa de 6,09 (referencia sin cuantizar) a 7,52, un incremento del 23,38 %, con KL medio de 0,2701. Existen variantes hermanas a 2,5, 3,0, 3,5, 4,0, 5,0 y 6,0 bpw en la misma coleccion, con degradaciones progresivamente menores.

Es relevante porque permite probar un modelo de 30B multimodal en hardware modesto, aunque a costa de una perdida de fidelidad notable que conviene evaluar antes de usarlo en produccion. La licencia declarada es Apache 2.0 y el repo tiene 6 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B nominales (5.675.948.416 parametros reportados en metadatos del Hub para los pesos cuantizados) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,0 bpw (SC); variantes hermanas a 2,5, 3,0, 3,5, 4,0, 5,0 y 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (libreria exllamav3) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card de esta cuantizacion solo describe el proceso de cuantizacion: formato EXL3 con codebook `mul1`, tasas semi-enteras, atencion con Q/K/V/G fusionadas y un suelo de atencion completa NoPE de al menos 4 bits. El modelo base es multimodal, con pipeline `image-text-to-text`, y esta etiquetado como orientado a codigo agentico y uso de herramientas.

La innovacion tecnica destacable de este repositorio es la receta de cuantizacion "SC" de Honkware, que ofrece una tabla comparativa de calidad frente a bits por peso: a 2,0 bpw la perplexity es 7,52 (+23,38 % sobre la referencia de 6,09), mientras que a 3,0 bpw baja a 6,33 (+3,90 %) y a 4,0 bpw a 6,12 (+0,49 %). La evaluacion se realizo sobre `wiki2, 10x2048`. Tambien se documenta soporte de decodificacion especulativa mediante drafters DFlash-2 (modelos assistant en EXL3 de 1,4 a 3,0 GB, o el BF16 de 5,5 GB).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversacional).
- Procesamiento de imagen y texto combinados (image-text-to-text).
- Codigo agentico y uso de herramientas (etiquetas `agentic-coding` y `tool-use`).
- Razonamiento multi-paso y flujos de agente, segun las etiquetas del repositorio.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Otras capacidades especiales (audio, vision avanzada): no disponible.

## Casos de uso

- Asistente de codigo local en GPU de consumo: con 6,8 GiB de VRAM en 2,0 bpw, el modelo cabe en GPUs de 12-16 GB y puede usarse con TabbyAPI como servidor compatible con OpenAI para autocompletado y generacion de codigo en un entorno de desarrollo local.
- Agente de uso de herramientas en prototipos: las etiquetas `tool-use` y `agentic-coding` sugieren soporte de function calling; se usaria en pipelines de agentes que invocan APIs y ejecutan pasos encadenados, siempre validando la salida por la degradacion de la cuantizacion.
- Analisis de imagenes con texto en local: al ser multimodal, puede recibir capturas de pantalla o diagramas junto a una pregunta; util para prototipos de extraccion de informacion de imagenes sin enviar datos a la nube.
- Evaluacion comparativa de cuantizaciones: este repo sirve como punto de partida para medir la perdida de calidad a 2,0 bpw frente a las variantes de 3,0 y 4,0 bpw antes de elegir una para produccion.
- Chat conversacional privado: despliegue en text-generation-webui con el loader ExLlamaV3 para conversaciones locales sin conexion externa.
- Aceleracion con decodificacion especulativa: combinado con un drafter DFlash-2 (por ejemplo el assistant de 6,0 bpw, 2,4 GB), se reduce la latencia en GPUs con margen de VRAM, util en entornos interactivos.
- Entorno de investigacion con recursos limitados: permite experimentar con un modelo de 30B multimodal en una unica GPU de 16 GB, a costa de asumir el +23,38 % de perplexity.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de calidad son las metricas de cuantizacion frente a la referencia sin cuantizar (PPL 6,09 sobre `wiki2, 10x2048`):

| BPW | Tamano | VRAM | med KL | mean KL | p95 KL | PPL | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2,0 (SC) | 11,4 GB | 6,8 GiB | 0,1015 | 0,2701 | 1,0544 | 7,52 | +23,38 % |
| 2,5 (SC) | 13,1 GB | 8,3 GiB | 0,0395 | 0,1217 | 0,4812 | 6,63 | +8,72 % |
| 3,0 (SC) | 14,6 GB | 9,8 GiB | 0,0195 | 0,0626 | 0,2333 | 6,33 | +3,90 % |
| 3,5 (SC) | 16,2 GB | 11,4 GiB | 0,0101 | 0,0350 | 0,1347 | 6,20 | +1,79 % |
| 4,0 (SC) | 17,8 GB | 12,7 GiB | 0,0057 | 0,0249 | 0,1017 | 6,12 | +0,49 % |
| 5,0 (SC) | 20,9 GB | 15,7 GiB | 0,0018 | 0,0082 | 0,0316 | 6,12 | +0,34 % |
| 6,0 (SC) | 24,1 GB | 18,6 GiB | 0,0005 | 0,0149 | 0,0342 | 6,03 | -1,00 % |

## Requisitos de hardware

- VRAM estimada para inferencia: 6,8 GiB para los pesos a 2,0 bpw, mas el overhead de contexto KV y del runtime ExLlamaV3; en la practica, se recomienda una GPU de 12 GB o superior.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080 16 GB, RTX 4090 24 GB, A100 y H100; en GPUs de 12-16 GB cabe con margen limitado.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas a 2,0 bpw; para 8 GB no se garantiza por el overhead de contexto.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui con loader ExLlamaV3, API Python directa de ExLlamaV3 (>= 1.7.5). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Decodificacion especulativa: drafters DFlash-2 de 1,4 GB (3,0 bpw), 1,7 GB (4,0 bpw), 2,4 GB (6,0 bpw) y 3,0 GB (8,0 bpw), o el BF16 de 5,5 GB.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas para comparar con otros modelos de la misma categoria. La comparacion posible es entre las variantes de cuantizacion del mismo modelo:

| Variante | BPW | Tamano | VRAM | PPL | ΔPPL |
|---|---:|---:|---:|---:|---:|
| Este repo | 2,0 | 11,4 GB | 6,8 GiB | 7,52 | +23,38 % |
| Hermana | 3,0 | 14,6 GB | 9,8 GiB | 6,33 | +3,90 % |
| Hermana | 4,0 | 17,8 GB | 12,7 GiB | 6,12 | +0,49 % |
| Hermana | 6,0 | 24,1 GB | 18,6 GiB | 6,03 | -1,00 % |

Comparativa con modelos de otros autores: no disponible.

## Limitaciones y advertencias

- La cuantizacion a 2,0 bpw degrada la perplexity un 23,38 % respecto a la referencia (7,52 frente a 6,09) y presenta un KL p95 de 1,0544; es la variante de menor fidelidad de la coleccion.
- El modelo base esta etiquetado como "Uncensored"; no se detallan los sesgos ni el comportamiento resultante, pero conviene auditar las salidas antes de usarlo en produccion.
- Riesgo de alucinacion: no hay datos especificos, pero la perdida de calidad por cuantizacion agresiva puede incrementarlo.
- Longitud de contexto e idiomas soportados: no disponibles, por lo que no se puede garantizar el comportamiento en contextos largos ni en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento no estan documentados en esta ficha.
- Requiere ExLlamaV3 >= 1.7.5; no es compatible con otros runtimes (llama.cpp, vLLM, Ollama) sin conversion.
- El repositorio tiene muy poca traccion (6 descargas, 0 likes) y no hay evaluaciones independientes de calidad de tareas.
- La model card indica `inference: false` en los metadatos, aunque el repositorio esta pensado para inferencia con ExLlamaV3; conviene verificar la configuracion antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.0bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Coleccion de cuantizaciones SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-uncensored-exl3-sc-6b273fa211a248fd09b9e3ba
- Coleccion Base SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Variantes hermanas: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.5bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.5bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-4.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-5.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-6.0bpw
- Drafters especulativos: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw, https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
