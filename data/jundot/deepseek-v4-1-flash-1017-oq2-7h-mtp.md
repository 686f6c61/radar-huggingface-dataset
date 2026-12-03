# Jundot/DeepSeek-V4.1-Flash-1017-oQ2.7h-mtp

## Resumen

DeepSeek-V4.1-Flash-1017-oQ2.7h-mtp es un checkpoint cuantizado en formato oQh del modelo deepseek-ai/DeepSeek-V4.1-Flash-1017, una actualización menor de DeepSeek-V4.1-Flash con mejoras en razonamiento, código, tareas agénticas y visión. Lo publica el usuario Jundot dentro del ecosistema oMLX, una herramienta de cuantización de precisión mixta orientada a Apple Silicon. El modelo base es un MoE vision-language con 552B de parámetros en el modelo de lenguaje, 197B en tablas Engram de n-gramas y un módulo MTP de 14B.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de frontera de DeepSeek con capacidades multimodales y de razonamiento; por otro, muestra una técnica de cuantización (oQh) que aplica una transformada de Hadamard a los pesos de los expertos antes de cuantizarlos, lo que permite reducir la divergencia KL respecto al original sin aumentar el tamaño del fichero. El checkpoint ocupa 329,474 GiB y promedia 3,708 bits por peso.

La licencia es MIT, heredada del modelo fuente, lo que facilita su uso comercial. El checkpoint requiere oMLX 0.8.0 o superior con soporte oQh; versiones anteriores no pueden cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-language (deepseek_v41) con tablas Engram y cabecera MTP |
| Parametros totales | 763,205B lógicos en el checkpoint (96.779.423.538 según safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh mixta: 3-bit y 4-bit row scale, Engram affine 4-bit grupo 32, affine 8-bit grupo 64, MXFP4 y MXFP8 de origen, BF16 y FP32 |
| Idiomas soportados | no disponible (la model card menciona prompts de evaluación en 7 idiomas vía FLORES+ y Aya) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), formato oQh |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts multimodal. La model card desglosa los componentes: un backbone de lenguaje de 551,566B de pesos lógicos, tablas Engram de 196,929B, un codificador de visión de 0,485B y una cabecera de predicción multi-token (MTP) de 14,225B. Las tablas Engram son representaciones de n-gramas que complementan al transformer, y la cabecera MTP permite decodificación especulativa multi-token. El pipeline declarado es image-text-to-text, por lo que acepta imágenes y texto como entrada.

El checkpoint no incluye información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). La innovación documentada aquí es la cuantización oQh: rota los pesos de los expertos con una transformada de Hadamard antes de cuantizarlos, de modo que se necesitan menos escalas y el espacio ahorrado se dedica a más bits en las zonas sensibles. En oQ2.7h, diez proyecciones gate/up enrutadas pasan de 2 a 3 bits y diez proyecciones down enrutadas de 3 a 4 bits, sin que ningún tensor enrutado quede en 2 bits. Las proyecciones de atención y los expertos compartidos se mantienen en grupos afines de 8 bits; embedding de tokens, cabeza de salida, router y wo_a en BF16; las tablas Engram en grupos afines de 4 bits de tamaño 32; la cabecera MTP conserva los formatos FP4/FP8 de origen y el codificador de visión queda en BF16.

## Capacidades

- Generación de texto y razonamiento: el modelo base se describe como una actualización con mejoras en razonamiento.
- Generación de código: la model card evalúa la cuantización sobre código Python y reporta mejoras en tareas de coding.
- Tareas agénticas: se mencionan explícitamente mejoras en tareas agentic.
- Visión: pipeline image-text-to-text con codificador de visión incluido en el checkpoint.
- Predicción multi-token: cabecera MTP de 14B que habilita decodificación especulativa.
- Multilingüismo: la evaluación de cuantización usa prompts en 7 idiomas (FLORES+ y Aya); el listado oficial de idiomas no está disponible.
- Tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento multimodal en local sobre Apple Silicon: el checkpoint está pensado para oMLX en hardware Apple; se puede usar para analizar imágenes y documentos con razonamiento encadenado sin depender de la nube, aprovechando el codificador de visión y el backbone de 552B.
- Generación de código asistida: la model card reporta mejoras en coding y evalúa la cuantización sobre código Python; encaja en asistentes de programación que necesiten un modelo de gran capacidad ejecutado en estación de trabajo.
- Flujos agénticos multi-paso: las mejoras agentic del modelo base y la cabecera MTP (decodificación especulativa) reducen la latencia en bucles de agente con muchas llamadas cortas.
- Procesamiento de documentación multilingüe: la evaluación con FLORES+ y Aya en 7 idiomas sugiere uso en traducción y resumen de documentos, siempre que se valide el comportamiento en el idioma objetivo.
- Investigación en cuantización: el checkpoint sirve como referencia para estudiar el efecto de la rotación Hadamard y la asignación de bits por tensor comparando KL frente a oQe y oQ3.
- Prototipado de aplicaciones image-text-to-text: al ser un checkpoint MLX con licencia MIT, es adecuado para prototipos comerciales internos en macOS sin coste de licencia.
- Evaluación comparativa de motores MLX: permite medir latencia y throughput de oMLX 0.8.0+ frente a otros motores MLX con el mismo modelo base.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K). Solo reporta divergencia KL frente al checkpoint original, que es una métrica de fidelidad de cuantización, no de capacidad:

| Nivel | Tamano | FLORES+ KL, oQe -> oQh | Aya KL, oQe -> oQh | Code KL, oQe -> oQh |
|---|---|---|---|---|
| oQ2 | 284,0 GiB | 0,59 -> 0,40 (-32%) | 0,20 -> 0,14 (-31%) | 0,16 -> 0,11 (-32%) |
| oQ2.5 | 311,4 GiB | 0,43 -> 0,28 (-34%) | 0,14 -> 0,084 (-38%) | 0,11 -> 0,068 (-38%) |
| oQ2.7 | 322,0 GiB | 0,27 | 0,069 | no disponible |
| oQ3 | 347,3 GiB | 0,26 -> 0,23 (-9%) | 0,060 -> 0,051 (-15%) | 0,056 -> 0,047 (-16%) |

En una ejecución posterior, oQ2.7h obtuvo un 6% menos de KL que oQ2.5h en FLORES+, un 17% menos en Aya y un 15% menos en código Python, con 10,5 GiB más de tamaño.

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el checkpoint ocupa 329,474 GiB (353,770 GB), por lo que no cabe en ninguna GPU de consumo actual ni en una única GPU de 80 GB. Requiere almacenamiento en disco de al menos 354 GB y memoria unificada equivalente para cargarlo completo.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon con memoria unificada; se necesita un Mac con al menos 384 GB de memoria unificada (por ejemplo, Mac Studio M3 Ultra de 512 GB). No está pensado para A100, H100 ni RTX 4090 por formato y tamaño.
- GPU de consumo: no cabe en ninguna RTX ni en Apple Silicon de gama consumer (16-128 GB).
- Despliegue: exclusivamente oMLX 0.8.0 o superior con soporte oQh; otras versiones de oMLX no pueden cargarlo. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-oQ2.7h-mtp (este) | 763,205B lógicos (3,708 bits/peso) | no disponible | MLX oQh | MIT | Hugging Face, requiere oMLX 0.8.0+ |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | 552B LM + 197B Engram + 14B MTP | no disponible | safetensors | MIT | Hugging Face |
| oQ2.5h del mismo modelo | 311,4 GiB | no disponible | MLX oQh | MIT | Hugging Face |
| oQ3 del mismo modelo | 347,3 GiB | no disponible | MLX oQh | MIT | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de oMLX 0.8.0 o superior con soporte oQh; versiones anteriores no cargan el checkpoint.
- Tamaño de 329,474 GiB: inviable en hardware de consumo y en GPUs de 80 GB; requiere memoria unificada muy alta.
- La cuantización introduce divergencia respecto al original (KL de 0,27 en FLORES+, 0,069 en Aya); en tareas sensibles a la fidelidad conviene validar contra el modelo base.
- No hay benchmarks de tareas publicados, solo métricas de KL; el rendimiento real en MMLU, HumanEval o GSM8K no está documentado.
- Listado oficial de idiomas no disponible; el multilingüismo solo está respaldado por los conjuntos de evaluación de la cuantización.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia MIT heredada del modelo fuente; conviene revisar el fichero LICENSE del repositorio para confirmar condiciones.
- El checkpoint incluye la cabecera MTP con formatos FP4/FP8 de origen; su comportamiento tras la cuantización no está evaluado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/DeepSeek-V4.1-Flash-1017-oQ2.7h-mtp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
- Pull request del formato oQh: https://github.com/jundot/omlx/pull/5317
