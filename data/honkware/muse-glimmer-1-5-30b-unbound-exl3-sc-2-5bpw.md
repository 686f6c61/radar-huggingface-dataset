# Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-2.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Unbound-exl3-SC-2.5bpw es una cuantizacion EXL3 de 2,5 bits por peso del modelo multimodal nokeepai/Muse-Glimmer-1.5-30B-Unbound, realizada por Honkware con la herramienta pack-llama. El modelo base es un modelo de 30.000 millones de parametros con capacidad de vision y pipeline image-text-to-text, orientado a conversacion multimodal. Esta version cuantizada reduce el peso del repositorio a 13,1 GB y requiere aproximadamente 8,3 GiB de VRAM en inferencia, lo que permite ejecutar un modelo de 30B en GPUs de consumo de gama alta.

La relevancia de esta ficha radica en que demuestra la viabilidad de comprimir modelos multimodales de 30B a 2,5 bpw manteniendo una perplejidad de 7,17 frente a 6,51 en BF16 (un incremento del 9,99%), a cambio de una huella de memoria muy reducida. La cuantizacion emplea una receta SC/P (self-calibrated + probe + 2-sided YAQA) con codebook mul1, head de 6 bits y torre de vision tambien a 6 bits.

El modelo esta pensado para despliegue local con ExLlamaV3, TabbyAPI o text-generation-webui, y soporta decodificacion especulativa mediante drafters DFlash-2 de la misma familia. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal con torre de vision; arquitectura interna no detallada) |
| Parametros totales | 30B (segun nombre del modelo base); pesos almacenados en el repo: 6.514.391.424 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,5 bpw (SC/P, codebook mul1, head 6 bits, vision tower 6 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base nokeepai/Muse-Glimmer-1.5-30B-Unbound en la documentacion proporcionada. Los metadatos indican que es un modelo multimodal con pipeline image-text-to-text y que incluye una torre de vision, cuantizada a 6 bits en esta build. El nombre del modelo sugiere una arquitectura transformer de 30.000 millones de parametros, pero no se confirma en la informacion disponible.

El proceso de cuantizacion si esta documentado: se aplico EXL3 mediante pack-llama con metodo SC/P (self-calibrated + probe + 2-sided YAQA), bits por peso de 2,5, codebook mul1, head_bits=6, out-scales en modo auto con hreg=0,10, y calibracion con una mezcla self-gen 85/15. Los parametros de cuantizacion adicionales incluyen -ks 0.5, -mink 2 y -maxk 5. No se detallan datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional multimodal (image-text-to-text).
- Procesamiento de imagenes combinadas con texto como entrada, segun el pipeline declarado.
- Capacidad de vision integrada mediante torre de vision cuantizada a 6 bits.
- Inferencia compatible con ExLlamaV3, TabbyAPI (servidor HTTP compatible con OpenAI) y text-generation-webui.
- Soporte de decodificacion especulativa mediante drafters DFlash-2 de la familia Muse-Glimmer-1.5-30B-assistant.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal local: el modelo puede gestionar conversaciones que combinan texto e imagenes gracias a su pipeline image-text-to-text, ejecutandose en una GPU de consumo con solo 8,3 GiB de VRAM.
- Despliegue en servidor compatible con OpenAI: mediante TabbyAPI se expone una API HTTP compatible con clientes OpenAI, permitiendo integrar el modelo como drop-in en aplicaciones existentes sin cambiar el codigo cliente.
- Analisis de imagenes en entornos con recursos limitados: la cuantizacion a 2,5 bpw permite procesar imagenes y texto en GPUs de 12-16 GB, escenario inviable con el modelo en BF16 (que requeriria del orden de 60 GB).
- Generacion de texto con decodificacion especulativa: emparejando el modelo con un drafter DFlash-2 (por ejemplo, el de 6.0 bpw de 2,4 GB) se acelera la generacion manteniendo la aceptacion cercana a BF16.
- Prototipado e investigacion en local: la API Python de ExLlamaV3 permite embeber el modelo en pipelines propios de investigacion sin depender de infraestructura cloud.
- Chat UI local: mediante text-generation-webui se puede usar el modelo en una interfaz de chat local para pruebas interactivas de capacidades multimodales.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye metricas comparativas (KL en wiki2 y self-gen, PPL) frente a BF16, util para investigar el impacto de distintas tasas de bits en modelos multimodales.

## Benchmarks y rendimiento

La model card incluye metricas de calidad de cuantizacion (qbench frente a BF16, wiki2 32x2048 con PPL de referencia 6,51 y ruido de 0,00012; self-gen con PPL de referencia 1,61 y ruido de 0,00022):

| Variante | Head | Tamano | VRAM | wiki2 KL | self-gen KL | PPL | ΔPPL |
|---|---|---|---|---|---|---|---|
| 2.5 (SC) (este repo) | H6 | 13,0 GB | 8,3 GiB | 0,1214 | 0,0971 | 7,17 | +9,99% |
| 3.0 (SC) | H6 | 14,6 GB | 9,7 GiB | 0,0583 | 0,0439 | 6,81 | +4,54% |
| 4.0 | H6 | 17,8 GB | 12,7 GiB | 0,0096 | 0,0150 | 6,55 | +0,51% |
| 4.0 (SC) | H6 | 17,8 GB | 12,7 GiB | 0,0149 | 0,0115 | 6,58 | +1,05% |
| 4.0 (SC H5) | H5 | 17,6 GB | 12,5 GiB | 0,0158 | 0,0118 | 6,58 | +1,04% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,3 GiB segun la model card (tamano del repo 13,1 GB).
- GPU recomendadas: GPUs de consumo de gama alta con 12-16 GB de VRAM o superiores; el modelo cabe en GPUs de 12 GB o mas segun la propia documentacion (los drafters recomiendan 12-16 GB, 16 GB, 24-32 GB segun variante).
- Cabe en consumer GPU: si, en GPUs con al menos ~10-12 GB de VRAM (el modelo ocupa 8,3 GiB, dejando margen para contexto y overhead).
- Opciones de despliegue: ExLlamaV3 (API Python), TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3).
- Decodificacion especulativa: soportada con drafters DFlash-2 en exllamav3 >= 1.7.5 o TabbyAPI (parametro draft_model); drafters disponibles de 1,4 GB a 3,0 GB.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bpw | VRAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-2.5bpw (este) | 30B | no disponible | EXL3 2,5 bpw | 8,3 GiB | Apache 2.0 | Hugging Face |
| Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.0bpw | 30B | no disponible | EXL3 3,0 bpw | 9,7 GiB | Apache 2.0 | Hugging Face |
| Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw | 30B | no disponible | EXL3 4,0 bpw | 12,7 GiB | Apache 2.0 | Hugging Face |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound (base) | 30B | no disponible | BF16 | no disponible | no disponible | Hugging Face |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bpw introduce una degradacion medible: PPL de 7,17 frente a 6,51 en BF16 (+9,99%) y KL de 0,1214 en wiki2, superior a la de las variantes de 3,0 y 4,0 bpw.
- El modelo base es una variante "Unbound" de la que no se documentan datos de entrenamiento ni sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; debe asumirse el riesgo habitual de los modelos generativos.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base nokeepai/Muse-Glimmer-1.5-30B-Unbound, no documentada en la informacion proporcionada.
- El campo inference: false en los metadatos de la model card indica que el repositorio no declara inferencia automatica en el Hub; es necesario usar ExLlamaV3 o un loader compatible.
- La cuantizacion EXL3 es especifica de ExLlamaV3 y no es portable a otros runtimes como llama.cpp, vLLM u Ollama.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validacion en produccion.
- Los datos de calibracion de la cuantizacion (mezcla self-gen 85/15) son parciales en la model card, que aparece truncada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-2.5bpw
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Coleccion de cuantizaciones: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-unbound-6b2c564d858bf807cc120ab2
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- Variante 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.0bpw
- Variante 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw
- Variante 4.0 bpw SC: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw
- Variante 4.0 bpw SC H5: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw-H5
- Drafter 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter 6.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter 8.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter de referencia BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
