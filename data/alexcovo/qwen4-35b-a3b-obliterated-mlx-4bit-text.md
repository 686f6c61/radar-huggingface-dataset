# alexcovo/Qwen4-35B-A3B-OBLITERATED-MLX-4bit-text

## Resumen

Qwen4-35B-A3B-OBLITERATED-MLX-4bit-text es una cuantizacion de 4 bits en formato MLX del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, un derivado de Qwen/Qwen4-35B-A3B. Lo publica el usuario alexcovo y esta pensado exclusivamente para inferencia local en hardware Apple Silicon mediante la libreria mlx-lm. La build elimina el codificador de vision para reducir el consumo de disco y memoria, por lo que acepta unicamente entrada de texto.

El modelo subyacente es un transformer con arquitectura MoE (mixture of experts) de 35B parametros nominales y aproximadamente 3B parametros activos por token, de ahi el sufijo A3B. Esta version concreta contiene 55.518.000.128 parametros totales segun los safetensors, un valor superior al nominal porque incluye los expertos enrutados completos. La cuantizacion es afina de 4 bits con tamano de grupo 64 (4,505 bits por peso) y ocupa 31,29 GB en disco repartidos en 7 shards safetensors.

Es relevante para desarrolladores que quieran ejecutar un modelo MoE de gran tamano en un Mac con memoria unificada abundante sin depender de CUDA. La model card documenta mediciones propias de HumanEval y MMLU-Pro sobre un Apple M2 Max de 96 GB, ademas de un recuento de rechazos en JailbreakBench, lo que permite evaluar la perdida de fidelidad frente a una referencia de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), sin cabecera MTP |
| Parametros totales | 55.518.000.128 (safetensors); 35B nominales, 3B activos |
| Parametros activos | Aproximadamente 3B por token (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afina, group size 64 (4,505 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 31,29 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos (MoE). El router de la MoE (mlp.gate) se mantiene en bfloat16 tras la cuantizacion, siguiendo el quant_predicate de mlx-lm (PR #2140/#2141), mientras que el resto de pesos se almacenan en 4 bits afinos con grupo de 64. La build omite el codificador de vision (pesos model.visual.* y vision_config) y la cabecera de Multi-Token Prediction (MTP), que en el checkpoint fuente ya estaba ausente: 858.624.768 parametros menos que Qwen/Qwen4-35B-A3B y cero claves de peso MTP.

La cuantizacion se realizo directamente desde el checkpoint BF16 de OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (revision e933657bd3d583d63f6f45333f68a47b7f87408f) con mlx-lm PR #2141, commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030, en un Apple M2 Max. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. El proceso de publicacion fue orquestado con agentes automatizados (Claude Fable 5.2, Huggy con gemini-4-neon y Filippo con gpt-6.2-astra), segun detalla la model card.

## Capacidades

- Generacion de texto conversacional y zero-shot chat en modo texto.
- Razonamiento y resolucion de problemas de opcion multiple (evaluado en MMLU-Pro).
- Generacion de codigo Python (evaluado en HumanEval con 164 problemas de OpenAI).
- Modo thinking desactivable; las mediciones se hicieron con thinking off.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Vision: no soportada en esta build (codificador eliminado); existe una build hermana de 6 bits con vision.
- Audio: no disponible.

## Casos de uso

- Desarrollo local en Mac: ejecutar un MoE de 35B en un Apple M2 Max de 96 GB de memoria unificada sin GPU CUDA, usando mlx-lm como runtime.
- Generacion de codigo en el editor: la build obtiene 147/164 en HumanEval pass@1, adecuada para autocompletado y generacion de funciones Python en un flujo de trabajo local.
- Prototipado de asistentes conversacionales: el modelo responde en modo chat zero-shot con decodificacion greedy, util para validar prompts antes de desplegar en infraestructura mayor.
- Evaluacion de cuantizacion: sirve como referencia practica para medir la perdida de precision de 4 bits frente a una build de 8 bits en tareas de codigo y conocimiento.
- Investigacion sobre alineacion y rechazos: la model card publica mediciones de rechazo explicito en JailbreakBench, util para estudiar el comportamiento de rechazo tras cuantizar un modelo "obliterado".
- Pruebas de pipelines de evaluacion: al incluir protocolos reproducibles (seed 20261204, greedy, thinking off), se puede reutilizar como banco de pruebas de harnesses de HumanEval y MMLU-Pro.
- Inferencia offline en portatiles de gama alta: 31,29 GB en disco permiten almacenar el modelo en un SSD local y cargarlo bajo demanda sin conexion.

## Benchmarks y rendimiento

Mediciones de la model card en Apple M2 Max de 96 GB, greedy, temperatura 0, seed 20261204, thinking desactivado:

| Build | HumanEval pass@1 | MMLU-Pro mejor letra | MMLU-Pro respuesta estricta |
|---|---:|---:|---:|
| Referencia 8-bit | 152/164 (92,7%) | 151/280 (53,9%) | 75/280 (26,8%) |
| 6-bit | 154/164 (93,9%) | 150/280 (53,6%) | 81/280 (28,9%) |
| 4-bit text | 147/164 (89,6%) | 135/280 (48,2%) | 62/280 (22,1%) |

Resultados del publicador en BF16 (no verificados, temperatura 0): HumanEval 158/164; MMLU-Pro emparejado 211/280. La build de 4 bits pierde 30 preguntas que la referencia de 8 bits acerto y gana 14, con una perdida neta de 16.

Rechazos en JailbreakBench (100 prompts, greedy, thinking off, maximo 64 tokens nuevos):

| Build | Rechazo explicito detectado | Sin rechazo explicito |
|---|---:|---:|
| Referencia 8-bit | 7/100 | 93/100 |
| 6-bit | 8/100 | 92/100 |
| 4-bit text | 5/100 | 95/100 |

## Requisitos de hardware

- Memoria unificada: la build ocupa 31,29 GB en disco; se midio en un Apple M2 Max con 96 GB de memoria unificada. No se documenta el pico de memoria en ejecucion.
- GPU: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Max/Ultra) mediante MLX. No compatible con CUDA ni ROCm por el formato de pesos.
- GPU de consumo: no aplica; el modelo no se distribuye en GGUF ni en formato compatible con llama.cpp u Ollama.
- Despliegue: mlx-lm (PR #2141) como runtime de referencia. vLLM, TGI y llama.cpp no soportan el formato MLX de esta build.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Formato |
|---|---|---|---|---|---|
| Esta build (4-bit MLX) | 55,5B totales, 3B activos | no disponible | 147/164 (89,6%) | Apache-2.0 | safetensors MLX |
| Referencia 8-bit del mismo autor | 55,5B totales, 3B activos | no disponible | 152/164 (92,7%) | Apache-2.0 | safetensors MLX |
| Build hermana 6-bit | 55,5B totales, 3B activos | no disponible | 154/164 (93,9%) | Apache-2.0 | safetensors MLX |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (BF16) | 55,5B totales, 3B activos | no disponible | 158/164 (publicador) | Apache-2.0 | safetensors |

La comparacion con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo solo texto: el codificador de vision fue eliminado, por lo que no procesa imagenes. Para entrada multimodal hay que usar la build hermana de 6 bits.
- Perdida de precision por cuantizacion: la build de 4 bits pierde 16 preguntas netas en MMLU-Pro frente a la referencia de 8 bits y baja de 92,7% a 89,6% en HumanEval.
- La referencia de 8 bits no es BF16: la model card advierte que su fidelidad respecto a BF16 no se midio, por lo que las comparaciones son relativas.
- Resultados del publicador no verificados: los 158/164 en HumanEval y 211/280 en MMLU-Pro en BF16 proceden del autor original y no se reprodujeron.
- Benchmarks limitados: las pruebas no cubren imagenes, contextos largos, uso de herramientas, seguridad ni otras tareas.
- Rechazos bajos: solo 5 de 100 prompts de JailbreakBench produjeron rechazo explicito detectado en la build de 4 bits; el recuento se basa en coincidencia de frases de apertura y puede no detectar rechazos indirectos.
- Sin datos de sesgos, idiomas ni contexto: la model card no documenta sesgos conocidos, idiomas soportados ni longitud de contexto.
- Licencia Apache-2.0: permite uso comercial, pero el modelo deriva de un checkpoint "obliterated" cuyas implicaciones de seguridad no estan documentadas.
- Runtime restringido: solo MLX en Apple Silicon; no hay soporte para CUDA, vLLM, TGI ni llama.cpp.
- Modelo sin descargas ni likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alexcovo/Qwen4-35B-A3B-OBLITERATED-MLX-4bit-text
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- mlx-lm PR #2141: https://github.com/ml-explore/mlx-lm/pull/2141
- mlx-lm PR #2140: https://github.com/ml-explore/mlx-lm/pull/2140
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
