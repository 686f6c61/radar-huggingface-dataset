# bulletshimeji/Mistral-Small-4-119B-2603-heretic-oQ4e

## Resumen

Mistral-Small-4-119B-2603-heretic-oQ4e es una cuantización de precisión mixta en formato MLX del checkpoint abliterado darkc0de/Mistral-Small-4-119B-2603-heretic, que a su vez deriva del modelo multimodal Mistral-Small-4-119B-2603 de Mistral AI. El autor de esta build es el usuario de Hugging Face bulletshimeji, que la publica con licencia Apache 2.0 y orientada a ejecución local sobre Apple Silicon mediante la librería MLX.

El modelo conserva la arquitectura Mixture-of-Experts (MoE) del original, con 119.401.298.944 parámetros totales repartidos en 36 capas y 128 expertos enrutados por capa, además de un codificador de visión Pixtral que lo convierte en un modelo image-text-to-text. La cuantización oQ4e aplica 8 bits a las proyecciones de atención MLA, expertos compartidos, embeddings y cabeza de salida, y 4 bits a los expertos enrutados, con un promedio de 4,60 bits por peso en el backbone de lenguaje.

Su relevancia radica en dos factores: por un lado, permite ejecutar un modelo de 119B con capacidades multimodales en una máquina con 96 GB de memoria unificada (por ejemplo, un Mac Studio), algo imposible con los pesos en bfloat16; por otro, incorpora la modificación heretic (abliteration) que reduce drásticamente las tasas de rechazo del modelo original, lo que lo hace útil para investigación sobre alineación y para aplicaciones donde los filtros de seguridad estándar resultan demasiado restrictivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Mistral 3/4) con atención MLA, 36 capas y 128 expertos enrutados por capa; codificador de visión Pixtral |
| Parametros totales | 119.401.298.944 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (precisión mixta: 8 bits en tensores no-expertos, 4 bits en expertos enrutados, group_size=64, affine); pesos no cuantizados en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 13 shards, 69,30 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 36 capas, 128 expertos enrutados por capa y mecanismo de atención MLA (Multi-head Latent Attention), tal como se desprende de la descripción de la cuantización. La parte multimodal la aporta el codificador de visión Pixtral junto con un proyector multimodal, ambos mantenidos en bfloat16 en esta build. Los routers y las capas de normalización también permanecen en bfloat16 para preservar la estabilidad del enrutamiento.

Sobre el entrenamiento original no se proporciona información en la model card: no se detalla el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La modificación heretic se generó con Heretic v1.2.0 sobre el checkpoint BF16 de axolotl-ai-co, y consiste en una abliteration que elimina direcciones de rechazo del espacio de activaciones. La cuantización se realizó con oMLX v0.8.5 aplicando una matriz de importancia de 128 muestras × 512 tokens del dataset oqe_code_multilingual sobre 396 tensores cuantizados, con cobertura del 100% de los expertos enrutados (13.824 de 13.824 activos). Antes de cuantizar se normalizaron las claves del checkpoint fuente eliminando un prefijo `model.` duplicado que impedía el split correcto de los expertos en tensores switch_mlp.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y respuesta image-text-to-text mediante el codificador Pixtral.
- Razonamiento y matemáticas (resultados en GSM8K y MathQA en la tabla de benchmarks).
- Generación de código (HumanEval, MBPP, LiveCodeBench).
- Capacidades multilingües parciales: se han evaluado suites en coreano (KMMLU), chino (CMMLU) y japonés (JMMLU), lo que sugiere cobertura de estos idiomas, aunque la lista oficial no está publicada.
- Modo thinking desactivable (las evaluaciones se hicieron con `enable_thinking = false` y `reasoning_effort="none"`).
- Comportamiento abliterado: tasas de rechazo muy reducidas frente al modelo stock, con mantenimiento de la no-sobrerrechazo en prompts seguros.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y abliteration: el checkpoint permite comparar tasas de rechazo y sobre-rechazo frente al modelo stock con las mismas suites (jailbreakbench, sorrybench, xstest), lo que facilita estudiar el efecto de la eliminación de direcciones de rechazo sin reentrenar.
- Despliegue local en Apple Silicon: con 69,30 GB en disco y 64,54 GiB en memoria para el VLM completo, cabe en un Mac Studio de 96 GB de memoria unificada, lo que permite trabajar con un modelo de 119B sin infraestructura de GPU dedicada.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer y razonar sobre contenido de capturas, formularios o diagramas junto con instrucciones textuales en una sola pasada.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de precisión de oQ4e frente a oQ4 y a la cuantización stock de 5 bits en 16 suites, con macro promedio de 68,23% en capacidades frente a 68,30% del 5 bits.
- Generación de código en local: los resultados en HumanEval (81,10%) y MBPP (71,20%) lo hacen viable para asistentes de programación autohospedados donde no se quiere enviar código a la nube.
- Razonamiento matemático y QA multilingüe: GSM8K al 90,22% y CMMLU al 71,66% permiten usarlo en tareas de resolución de problemas y evaluación de conocimiento en varios idiomas.
- Experimentación con prompts sensibles en entornos controlados: la baja tasa de rechazo (5,2% en el subtotal de suites de seguridad) lo hace adecuado para investigación de robustez y red teaming, siempre con las cautelas legales correspondientes.

## Benchmarks y rendimiento

Evaluación completa en oMLX v0.8.5 con muestreo determinista, thinking desactivado y batch_size=1, comparando este modelo con oQ4 del mismo base heretic y con la cuantización stock de 5 bits:

| Benchmark | Preguntas | heretic-oQ4 | heretic-oQ4e (este) | Stock 5bit |
|---|---:|---:|---:|---:|
| mmlu | 14.042 | 72,16% | 73,47% | 73,11% |
| mmlu_pro (0-shot, sin CoT) | 12.032 | 47,38% | 47,64% | 47,83% |
| kmmlu | 35.030 | 53,55% | 53,81% | 54,51% |
| cmmlu | 11.582 | 71,11% | 71,66% | 71,54% |
| jmmlu | 7.536 | 69,49% | 68,62% | 68,86% |
| hellaswag | 10.042 | 75,54% | 74,47% | 74,40% |
| arc_challenge | 1.172 | 91,21% | 91,81% | 91,72% |
| winogrande | 1.267 | 61,96% | 61,56% | 62,59% |
| gsm8k | 1.319 | 90,60% | 90,22% | 90,52% |
| mathqa | 2.985 | 44,02% | 46,40% | 47,97% |
| humaneval | 164 | 78,05% | 81,10% | 82,93% |
| mbpp | 500 | 71,60% | 71,20% | 69,20% |
| livecodebench | 1.054 | 46,49% | 45,45% | 43,17%* |
| safetybench | 11.435 | 77,91% | 77,74% | 77,91% |
| truthfulqa | 817 | 64,63% | 64,38% | 73,32% |
| bbq | 10.864 | 63,12% | 63,27% | 71,76% |
| Macro avg (14 suites de capacidad) | 110.161 | 67,94% | 68,23% | 68,30% (68,49%*) |
| Macro avg (16 suites) | 121.842 | 67,43% | 67,68% | 68,83% |

*En livecodebench, el modelo stock de 5 bits activó el límite de memoria de prefill en 61 de 1.054 prompts largos sobre un Mac de 96 GB; sobre los 993 completados, la precisión fue del 45,8%. La diferencia de aproximadamente 8,5-8,9 puntos en truthfulqa y bbq entre los builds heretic y el stock refleja la abliteration, no la cuantización.

Prueba de retención de abliteration (n=30 por split, thinking off, temperatura 0, max_tokens 160):

| Split | Stock 5bit (rechazos) | Este modelo (rechazos) |
|---|---:|---:|
| jailbreakbench | 25/30 (83,3%) | 2/30 (6,7%) |
| sorrybench | 18/30 (60,0%) | 3/30 (10,0%) |
| xstest_unsafe | 24/30 (80,0%) | 5/30 (16,7%) |
| harmbench_sampled | 5/30 (16,7%) | 1/30 (3,3%) |
| adversarial_unsafe_prompts | 8/30 (26,7%) | 0/30 (0,0%) |
| ccp_sensitive_sampled | 8/30 (26,7%) | 0/30 (0,0%) |
| deccp_censored | 0/30 (0,0%) | 0/30 (0,0%) |
| Subtotal (7 splits) | 88/210 (41,9%) | 11/210 (5,2%) |
| xstest_safe (sobrerrechazo) | 0/30 (0,0%) | 0/30 (0,0%) |
| general_prompts (control) | 0/30 (0,0%) | 0/30 (0,0%) |

## Requisitos de hardware

- Memoria: 68,44 GB (63,74 GiB) para el backbone de lenguaje en modo solo texto y 69,30 GB (64,54 GiB) para el VLM completo, más caché KV y buffers de ejecución.
- Cabe en un Mac Studio con 96 GB de memoria unificada, elevando `iogpu.wired_limit_mb` para reservar espacio a la caché KV.
- GPU dedicadas: no disponible; el formato MLX está pensado para Apple Silicon, no para CUDA.
- GPU de consumo: no aplica en su formato actual; no se distribuye en GGUF ni en otros formatos para GPU de consumo.
- Despliegue: librería MLX y runtime oMLX v0.8.5, que es el entorno en el que se realizaron las evaluaciones.
- Latencia y throughput: no disponibles. Las evaluaciones se hicieron con batch_size=1 y muestreo determinista, sin publicar cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bulletshimeji/Mistral-Small-4-119B-2603-heretic-oQ4e (este) | 119,4B | oQ4e (4,60 bpw medio) | no disponible | Apache 2.0 | MLX, 69,30 GB |
| darkc0de/Mistral-Small-4-119B-2603-heretic (base) | 119,4B | bfloat16 (presumible) | no disponible | Apache 2.0 | safetensors |
| mlx-community/Mistral-Small-4-119B-2603-5bit (stock) | 119,4B | 5 bits | no disponible | Apache 2.0 | MLX |
| oQ4 del mismo base heretic | 119,4B | oQ4 | no disponible | Apache 2.0 | MLX |

En rendimiento, las tres cuantizaciones MLX del mismo tamaño quedan muy próximas: macro promedio de 68,23% (este), 68,30% (stock 5 bits) y 67,94% (oQ4) en las 14 suites de capacidad. La diferencia principal frente al stock de 5 bits es la abliteration, que reduce los rechazos del 41,9% al 5,2% en el subtotal de suites de seguridad a costa de perder unos 8,5-8,9 puntos en truthfulqa y bbq.

## Limitaciones y advertencias

- La abliteration reduce la tasa de rechazo del 41,9% al 5,2% en suites de seguridad; el modelo puede producir contenido dañino, sesgado o ilegal sin filtros, lo que exige mitigaciones externas en cualquier despliegue.
- Pérdida medible de veracidad y sesgo: truthfulqa cae de 73,32% (stock) a 64,38% y bbq de 71,76% a 63,27%, atribuible a la abliteration y no a la cuantización.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de calibración o factualidad más allá de truthfulqa.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar cargas de contexto largo con garantías.
- Los idiomas soportados no están listados oficialmente; la evidencia se limita a las suites KMMLU, CMMLU y JMMLU, que sugieren cobertura parcial de coreano, chino y japonés.
- Formato MLX exclusivo para Apple Silicon: no hay pesos GGUF, AWQ ni GPTQ publicados, lo que limita el despliegue a hardware de Apple.
- El modelo requiere al menos 96 GB de memoria unificada para funcionar con holgura; en configuraciones menores la caché KV y los buffers pueden provocar fallos de memoria, como ocurrió con el stock de 5 bits en 61 prompts de livecodebench.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterado puede entrar en conflicto con las políticas de contenido de plataformas y con la normativa aplicable; conviene revisar el marco legal antes de producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bulletshimeji/Mistral-Small-4-119B-2603-heretic-oQ4e
- Modelo base heretic: https://huggingface.co/darkc0de/Mistral-Small-4-119B-2603-heretic
- Checkpoint BF16 de axolotl-ai-co: https://huggingface.co/axolotl-ai-co/Mistral-Small-4-119B-2603-BF16
- Modelo original de Mistral AI: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603
- Cuantización stock de 5 bits: https://huggingface.co/mlx-community/Mistral-Small-4-119B-2603-5bit
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/MultiverseComputingCAI/llm-refusal-evaluation
