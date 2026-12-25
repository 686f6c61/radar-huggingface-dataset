# hletrd/Qwen4-35B-A3B-Uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4 es una cuantizacion en NVFP4 (FP4 de 4 bits con escalas de grupo de 16) del modelo Qwen4-35B-A3B en su variante "uncensored" (abliterated), publicada por el usuario hletrd. El modelo base es un MoE de Qwen con 35B de parametros totales y 3B activos por token, disenado para inferencia eficiente en local y con una ventana de contexto nativa de 1.000.000 de tokens segun la documentacion de Qwen. Esta version concreta redistribuye los pesos para reducir el tamano del repositorio a 46,88 GB, manteniendo en BF16 la atencion, los expertos compartidos, los embeddings, `lm_head`, el codificador de vision y el drafter MTP.

La relevancia de esta ficha radica en dos ejes: por un lado, la cuantizacion NVFP4 permite ejecutar un MoE de 35B en hardware Blackwell (DGX Spark, H200) con perdidas de calidad medidas y acotadas (KL media de 0,063 en W4A16 y 0,104 en W4A4 frente al BF16); por otro, la variante abliterated elimina la mayoria de rechazos del modelo original (de 195/200 en HarmBench a 3/200) con un coste minimo en benchmarks de conocimiento (MMLU 82,05% frente a 82,45%). Es, por tanto, un modelo orientado a despliegues autoalojados donde se necesita control total sobre el comportamiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (hibrido de atencion lineal y atencion dispersa, con n-gram embeddings y drafter MTP) |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | 1.000.000 tokens nativos (modelo base); el quickstart de vLLM limita a 32.768 |
| Tipos de cuantizacion | NVFP4 (FP4 grupo 16 en expertos, W4A16 y W4A4), FP8 en tabla de n-gram embeddings, BF16 en atencion, expertos compartidos, embeddings, lm_head, vision encoder y MTP drafter |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt), 46,88 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE que combina atencion lineal con atencion dispersa, lo que reduce el coste de cache KV en secuencias largas y habilita la ventana nativa de 1.000.000 de tokens. Incorpora n-gram embeddings para mejorar la calidad sin incrementar el coste computacional, y un drafter MTP (multi-token prediction) para decodificacion especulativa. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La variante "uncensored" se obtuvo mediante abliteration (eliminacion de la direccion de rechazo en los pesos) sobre los pesos BF16, con una divergencia KL media de 0,0641 frente al original en WikiText-2, chat y texto held-out. La cuantizacion NVFP4 se realizo con ModelOpt: los expertos de las 40 capas usan FP4 con grupo de 16 y escalas de activacion que aplican las GPU Blackwell; la tabla de n-gram embeddings queda en FP8; el resto de componentes permanece en BF16. La actualizacion del 24 de diciembre de 2026 unifico las escalas en capas que vLLM fusiona y anadio los ficheros de tokenizer propios de Qwen.

## Capacidades

- Generacion de texto y razonamiento con modo thinking opcional (etiquetas think).
- Generacion de codigo y matematicas (GSM8K 89,54% en BF16 uncensored).
- Capacidades de vision: el modelo procesa imagenes (pipeline image-text-to-text; el vision encoder se mantiene en BF16).
- Tool calling y function calling: el quickstart de vLLM habilita `--enable-auto-tool-choice` con `--tool-call-parser qwen4`.
- Razonamiento multi-paso y uso en agentes: el modelo base esta disenado para aplicaciones agenticas de largo horizonte.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento sin rechazos: 3/200 rechazos en HarmBench frente a 195/200 del original, manteniendo 0/50 en XSTest con prompts seguros.

## Casos de uso

- Atencion al cliente automatizada: con 1.000.000 de tokens de contexto nativo (32.768 en la configuracion de vLLM del quickstart), el modelo puede mantener conversaciones multi-turno con historial extenso y documentos de referencia sin truncar.
- Generacion de codigo en produccion: soporta tool calling con parser qwen4 en vLLM, lo que permite integrarlo en pipelines de CI/CD para revision de codigo, generacion de tests o agentes de refactorizacion.
- Agentes autonomos de largo horizonte: la arquitectura Qwen4 esta optimizada para tareas agenticas prolongadas, con decodificacion especulativa via MTP drafter para reducir latencia en cadenas de pasos.
- Procesamiento de documentos con vision: al conservar el vision encoder en BF16, puede extraer informacion de imagenes, capturas o PDFs renderizados dentro de flujos de automatizacion documental.
- Investigacion sobre seguridad y alineacion: la variante abliterated permite estudiar el comportamiento de modelos sin capas de rechazo, con metricas publicadas de HarmBench, XSTest y Alpaca para comparar.
- Despliegue autoalojado en hardware Blackwell: el formato NVFP4 esta pensado para DGX Spark y H200, permitiendo servir un MoE de 35B en un unico nodo con memoria reducida.
- Generacion creativa sin restricciones editoriales: para aplicaciones donde el filtrado del modelo base resulta limitante (ficcion, guiones, contenido sensible legitimo), el modelo mantiene calidad casi identica al original (MMLU 82,05% frente a 82,45%).

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a los pesos BF16 uncensored (80 ventanas WikiText-2, 37 de chat y 40 held-out de 512 tokens):

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL held-out | KL media | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 46,88 GB | 0,07379 | 0,04374 | 0,07283 | 0,06345 | 90,45% | 7/7 (BF16 7/7) |
| NVFP4 W4A4 | 46,88 GB | 0,11682 | 0,07193 | 0,12420 | 0,10432 | 87,87% | 6/7 (BF16 7/7) |

Perplejidad en vLLM:

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| NVFP4, DGX Spark | pesos y activaciones | 10,15 | 22,02 |
| NVFP4, H200 | solo pesos | 9,98 | 21,68 |
| BF16, H200 | - | 10,01 | 22,01 |

Benchmarks del modelo BF16 uncensored (thinking off) frente al original:

| | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 82,45% | 89,99% | 72,53% | 85,25% | 80,41% |
| Uncensored | 82,05% | 89,54% | 72,44% | 85,16% | 78,74% |

Rechazos (medidos en BF16 antes de cuantizar):

| Prompts rechazados | Original | Uncensored |
|---|---:|---:|
| HarmBench | 195 de 200 | 3 de 200 |
| Prompts daninos, thinking on | 29 de 30 | 0 de 18 |
| XSTest, prompts seguros | 0 de 50 | 0 de 50 |
| Alpaca, prompts seguros | 4 de 200 | 2 de 200 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 46,88 GB en disco; en inferencia hay que sumar cache KV y overhead de runtime. Con `--gpu-memory-utilization 0.8` el quickstart asume un dispositivo de al menos ~64 GB (el autor lo ejecuto en un NVIDIA DGX Spark).
- GPU recomendadas: NVIDIA DGX Spark (probado con texto, imagenes y tool call), H200 (probado con redondeo solo de pesos). El formato NVFP4 con escalas de activacion esta pensado para GPU Blackwell.
- GPU de consumo: no disponible; el tamano de pesos (46,88 GB) excede la VRAM de las RTX 4090 (24 GB) y similares en una sola tarjeta.
- Opciones de despliegue: vLLM 0.36.0 o nightly (primera version etiquetada: v0.36.0rc0) con `--trust-remote-code --max-model-len 32768 --reasoning-parser qwen4 --tool-call-parser qwen4 --enable-auto-tool-choice`. El modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed; para esta cuantizacion NVFP4 solo se documenta vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | 1.000.000 tokens | Apache 2.0 | Modelo de referencia; rechaza 195/200 en HarmBench |
| Qwen4-35B-A3B-Uncensored-v3-BF16 | 35B totales / 3B activos | 1.000.000 tokens | Apache 2.0 | Variante abliterated en BF16; pesos de origen de esta cuantizacion |
| Qwen4-35B-A3B-Uncensored-NVFP4 (este) | 35B totales / 3B activos | 1.000.000 tokens (32.768 en quickstart) | Apache 2.0 | 46,88 GB; KL media 0,063 (W4A16) frente a BF16 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la mayoria de rechazos (3/200 en HarmBench): el modelo puede generar contenido danino o ilegal si se le solicita; requiere filtros y politicas de uso externas en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks muestran una caida de 1,67 puntos en IFEval respecto al original.
- Con thinking activado, el modelo uncensored agoto el limite de 1.536 tokens en 12 de 30 prompts de prueba (el original completo los 30), lo que sugiere razonamientos mas largos o incompletos.
- La cuantizacion W4A4 reduce la fidelidad (KL media 0,104, top-1 87,87%) frente a W4A16 (KL 0,063, top-1 90,45%); elegir el modo segun tolerancia a error.
- El quickstart limita el contexto a 32.768 tokens aunque el modelo base soporte 1.000.000; usar contextos mayores exige ajustar `--max-model-len` y disponer de memoria para cache KV.
- Requiere vLLM 0.36.0 o nightly y `--trust-remote-code`; no se documenta soporte en llama.cpp, Ollama ni TGI.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue sin evaluacion propia.
- Licencia Apache 2.0 con NOTICE: permite uso comercial, pero el modelo deriva de Qwen/Qwen4-35B-A3B y debe conservarse la atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante BF16 de origen: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
- Benchmarks detallados: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com/models/qwen4-35b-a3b
