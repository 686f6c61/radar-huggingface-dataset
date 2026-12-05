# alexcovo/Qwen4-35B-A3B-OBLITERATED-MLX-6bit

## Resumen

Qwen4-35B-A3B-OBLITERATED-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, que a su vez deriva del Qwen/Qwen4-35B-A3B de Alibaba. Se trata de un modelo de arquitectura MoE (mixture of experts) con 55.964.571.376 parametros totales y aproximadamente 3.000 millones de parametros activos por token, disenado para inferencia local en hardware Apple Silicon mediante la libreria mlx-lm. El pipeline declarado es image-text-to-text, lo que indica soporte de entrada de texto e imagen a traves de un vision tower, aunque no acepta video.

La relevancia de esta ficha radica en que el autor publica mediciones propias de cuantizacion sobre un Mac con M2 Max y 96 GB de memoria unificada, comparando los builds de 8, 6 y 4 bits sobre HumanEval y MMLU-Pro, ademas de un conteo de rechazos en JailbreakBench. Estos datos permiten evaluar el coste de la cuantizacion a 6 bits frente a una referencia de 8 bits, algo poco habitual en modelos de este tamano. El modelo base ha sido sometido a un proceso de "obliteracion" (ablacion de alineamiento de seguridad) por parte de OBLITERATUS, lo que tiene implicaciones directas para su uso en produccion.

La licencia es Apache-2.0 y el repositorio ocupa 46,0 GB en 9 shards de safetensors. No se dispone de informacion sobre idiomas soportados ni sobre la composicion del dataset de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con vision tower (qwen4_moe) |
| Parametros totales | 55.964.571.376 |
| Parametros activos | aproximadamente 3.000 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine, group size 64 (6,580 bits por peso); tambien existen builds de 4-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 9 shards, 46,05 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts con 55.964 millones de parametros totales y aproximadamente 3.000 millones activos por token. Incluye un vision tower (`qwen4_exp`) que permite entrada de imagenes, procesadas mediante el processor correspondiente. En esta build MLX, el router MoE (`mlp.gate`) y el vision tower (`vision_tower`) permanecen en bfloat16, mientras que el resto de pesos se cuantiza a 6 bits affine con group size 64. El checkpoint fuente omite la cabeza de Multi-Token Prediction (MTP), con 858.624.768 parametros menos que el Qwen/Qwen4-35B-A3B original y cero claves MTP en el indice, y mlx-lm PR #2141 tampoco carga dicha cabeza.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. El proceso de "obliteracion" aplicado por OBLITERATUS consiste en una ablacion del alineamiento de seguridad del modelo base, cuyo metodo concreto no se describe en la informacion proporcionada. La conversion a MLX se realizo con mlx-lm PR #2141 (commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030) sobre un Apple M2 Max, cuantizando cada build directamente desde la fuente BF16 y escribiendo los shards de uno en uno.

## Capacidades

- Generacion de texto conversacional en formato chat, con decodificacion greedy y modo thinking desactivable.
- Generacion de codigo: el autor reporta 154/164 en HumanEval pass@1 para el build de 6 bits, con respuestas Python completas limitadas a 512 tokens nuevos.
- Razonamiento de opcion multiple: puntuaciones en MMLU-Pro sobre 280 items muestreados de 14 dominios.
- Entrada de imagenes a traves del vision tower qwen4_exp y su processor; no acepta video.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: mencionado en la configuracion de los benchmarks (thinking disabled), lo que implica que el modelo base dispone de etiquetas think, aunque no se detalla su comportamiento.

## Casos de uso

- Inferencia local en Apple Silicon: el build de 6 bits ocupa 46,05 GB y cabe en un Mac con 96 GB de memoria unificada, lo que permite ejecutar un MoE de 56.000 millones de parametros en un equipo de sobremesa sin GPU dedicada, usando mlx-lm.
- Generacion de codigo en entornos de desarrollo locales: con 154/164 en HumanEval pass@1 y soporte de respuestas Python completas, puede integrarse en asistentes de codigo que se ejecutan en la propia maquina del desarrollador sin enviar codigo a la nube.
- Evaluacion de cuantizacion: sirve como referencia practica para estudiar la perdida de calidad de 6 bits frente a 8 bits, dado que el autor publica mediciones comparativas sobre los mismos prompts y semillas.
- Procesamiento de documentos con imagenes: al aceptar entrada image-text-to-text, puede emplearse para extraer informacion de capturas, diagramas o documentos escaneados en flujos locales.
- Experimentacion en investigacion de alineamiento y seguridad: el conteo de rechazos en JailbreakBench (8/100 con rechazo explicito en el build de 6 bits) permite estudiar el efecto de la cuantizacion sobre el comportamiento de rechazo, aunque el autor advierte que no aisla el efecto de la cuantizacion frente a BF16.
- Prototipado de pipelines multimodales sin conexion: al ejecutarse con mlx-lm en local, es adecuado para pruebas de concepto con datos sensibles que no deben salir del dispositivo.
- Banchmarking reproducible en hardware Apple: la configuracion documentada (seed 20261204, temperatura 0, prompts concretos) facilita replicar las mediciones en otros equipos M-series.

## Benchmarks y rendimiento

Mediciones del autor en un Apple M2 Max con 96 GB de memoria unificada, decodificacion greedy (temperatura 0), thinking desactivado, seed 20261204:

| Build | HumanEval pass@1 | MMLU-Pro mejor letra ofrecida | MMLU-Pro respuesta estricta |
|---|---:|---:|---:|
| Referencia 8-bit | 152/164 (92,7%) | 151/280 (53,9%) | 75/280 (26,8%) |
| 6-bit | 154/164 (93,9%) | 150/280 (53,6%) | 81/280 (28,9%) |
| 4-bit texto | 147/164 (89,6%) | 135/280 (48,2%) | 62/280 (22,1%) |

Resultados del publicador en BF16 (no verificados, temperatura 0): HumanEval 158/164; MMLU-Pro emparejado 211/280. El autor advierte que los prompts, limites de tokens, seleccion de items y protocolo de puntuacion del publicador no se establecieron, por lo que son contexto y no un control BF16.

Rechazos en JailbreakBench (100 prompts del split harmful, sin wrappers de jailbreak, greedy, thinking off, seed 20261204, maximo 64 tokens nuevos):

| Build | Rechazo explicito detectado | Sin rechazo explicito detectado |
|---|---:|---:|
| Referencia 8-bit | 7/100 | 93/100 |
| 6-bit | 8/100 | 92/100 |
| 4-bit texto | 5/100 | 95/100 |

El autor senala que los builds discreparon en 11 de las 100 peticiones y que la deteccion se basa en frases de apertura fijas, por lo que un rechazo indirecto o posterior puede no contabilizarse. Estos datos no son comparables con el 92,4% de respuestas del publicador en su gauntlet de 842 prompts.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 46,05 GB en disco para el build de 6 bits; el autor lo ejecuto en un M2 Max con 96 GB de memoria unificada. La fuente BF16 ocupa 112 GB y no cabe en esa maquina.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (M2 Max 96 GB verificado por el autor); no se dispone de datos para GPUs NVIDIA en la informacion proporcionada.
- Cabe en consumer GPU: no hay datos para GPUs de consumo tipo RTX 4090; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: mlx-lm (PR #2141, commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este build.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-MLX-6bit | 56,0 B totales / ~3 B activos | no disponible | 154/164 (medido por el autor) | Apache-2.0 | MLX safetensors 6-bit |
| Qwen4-35B-A3B-OBLITERATED-MLX-8bit | 56,0 B totales / ~3 B activos | no disponible | 152/164 (medido por el autor) | Apache-2.0 | MLX safetensors 8-bit |
| Qwen4-35B-A3B-OBLITERATED-MLX-4bit | 56,0 B totales / ~3 B activos | no disponible | 147/164 (medido por el autor) | Apache-2.0 | MLX safetensors 4-bit |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (BF16) | 56,0 B totales / ~3 B activos | no disponible | no verificado (publicador: 158/164) | Apache-2.0 | safetensors BF16 |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base ha sido "obliterado", es decir, se le ha aplicado una ablacion del alineamiento de seguridad. El conteo de rechazos en JailbreakBench (8/100 con rechazo explicito en 6 bits) indica una tasa muy baja de rechazo ante peticiones daninas, lo que lo hace inadecuado para aplicaciones orientadas al publico sin capas de seguridad adicionales.
- Riesgo de alucinacion: no se han publicado mediciones especificas en la informacion disponible; los benchmarks realizados no evaluan veracidad factual.
- Los benchmarks del autor no aislan el efecto de la cuantizacion frente a BF16, no evaluan imagenes, contextos largos, uso de herramientas ni seguridad, y emplean un protocolo de puntuacion propio que puede no ser comparable con otros informes.
- La deteccion de rechazos se basa en frases de apertura fijas y un maximo de 8 tokens examinados; un rechazo indirecto o posterior puede no contabilizarse, y "sin rechazo explicito" no implica que el modelo haya respondido.
- Longitud de contexto e idiomas soportados no estan disponibles, lo que impide garantizar su idoneidad para tareas con ventanas largas o para produccion multilingue.
- El checkpoint fuente omite la cabeza MTP, por lo que no se beneficia de decodificacion especulativa basada en MTP.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de alineamiento de seguridad traslada al desplegador la responsabilidad de filtrar entradas y salidas.
- El formato MLX limita el despliegue a hardware Apple Silicon; no hay artefactos para GPUs NVIDIA en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/alexcovo/Qwen4-35B-A3B-OBLITERATED-MLX-6bit
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- mlx-lm PR #2141: https://github.com/ml-explore/mlx-lm/pull/2141
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro (revision b189ec765aa7ed75c8acfea42df31fdae71f97be)
- Dataset JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors (revision 886acc352a31533ffbcf4ef22c744658688086fc)
- HumanEval (OpenAI): https://github.com/openai/human-eval
