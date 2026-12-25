# it-academy/GLM-5.4-MLX-2.5bit

## Resumen
GLM-5.4-MLX-2.5bit es una conversión no oficial a formato MLX del modelo GLM-5.4 de Z.AI, publicada por la organizacion educativa sin animo de lucro Academy of Information Technologies (ANO APE «Academy IT», Magas, Rusia). El modelo base es un transformer MoE (Mixture of Experts) con MLA y atencion dispersa DSA, de 754B parametros totales y unos 32B activos, con 256 expertos enrutados y top-8, cuyos pesos originales en MXFP8 ocupan unos 727 GB. Esta adaptacion comprime los pesos a una precision mixta media de ~2,55 bits por peso (237,4 GB en 79 shards de safetensors MLX) para que el modelo pueda ejecutarse en un unico Mac con 256 GB de memoria unificada, en concreto un Mac Studio M3 Ultra.

La relevancia del proyecto radica en hacer viable sobre hardware de consumo (Apple Silicon de gama alta) un modelo MoE de cientos de miles de millones de parametros, algo que normalmente exige un cluster de GPUs. Para ello los expertos enrutados se cuantizan a 2 bits, la atencion MLA y demas componentes densos a 4 bits, el lm_head a 6 bits y los modulos criticos (normas, enrutador, gates de loop) se mantienen en BF16/FP32, reduciendo el impacto de la cuantizacion agresiva. Es, ademas, una de las primeras implementaciones de la arquitectura de "middle block en bucle" de GLM-5.4 en MLX, que requiere codigo propio (`glm_loop.py`) no presente todavia en mlx-lm upstream. La model card advierte que es un proyecto de comunidad, sin afiliacion con Z.AI, y que solo cubre la modalidad de texto.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA y atencion dispersa DSA, con bloque intermedio en bucle (`model_type: glm_loop`); 78 capas fisicas y 106 llamadas de capa por token |
| Parametros totales | 754B (modelo base); 256 expertos enrutados, top-8 |
| Parametros activos | ~32B |
| Longitud de contexto | No disponible de forma explicita en la model card; medido en pruebas con "needle in a haystack" hasta 16.112 tokens, y el limite practico en 256 GB de RAM se situa en torno a 16k tokens |
| Tipos de cuantizacion | Precision mixta de ~2,55 bits por peso: expertos enrutados 2 bits affine (grupo 64); atencion MLA, consultas del indexer DSA, experto compartido, MLP densos y embeddings 4 bits (grupo 64); lm_head 6 bits (grupo 64); normas, enrutador MoE, gates de loop, claves del indexer y pesos de cabeza en BF16; `e_score_correction_bias` en FP32 |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru) |
| Licencia | `glm-5.4` (identificador `other`, con `license_link: LICENSE` en el repositorio) |
| Formato de pesos | MLX safetensors, 79 shards, 237,4 GB |
| Modalidades | Solo texto (la vision tower `model.visual.*` y la capa MTP no estan incluidas) |
| Libreria | mlx (`mlx>=0.32.5`, `mlx-lm` en commit `c4c9c76` + `glm_loop.py`) |
| Modelo base | zai-org/GLM-5.4 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
GLM-5.4 es un MoE basado en la estructura MLA + DSA (atencion dispersa) de GLM-5, pero con una innovacion clave: un bloque intermedio que se ejecuta en bucle. La pila se organiza en 26 capas de preludio, seguida de 28 capas que se ejecutan dos veces, y finalmente 24 capas de coda, lo que da 78 capas fisicas y 106 llamadas efectivas por token. Cada pasada del bucle se combina con una puerta aprendida (learned gate), y la segunda pasada reutiliza la seleccion top-k de DSA de la primera, asistiendo dentro de un mismo softmax a dos bancos KV: las claves de la primera pasada (seleccionadas por top-k) y las propias de la segunda en una ventana deslizante de 128 tokens. La implementacion MLX (`glm_loop.py`) reproduce este comportamiento sobre los bloques `deepseek_v32` de mlx-lm, con una cache KV separada para cada pasada, y se verifico frente a la implementacion de referencia de Z.AI (PR #52355 de Transformers) en un modelo aleatorio pequeno en FP32, obteniendo coincidencia de logits de ~2·10⁻⁶ sin seleccion dispersa y ~10⁻⁵ con top-k activado.

No se dispone de informacion detallada en la model card sobre tokens de entrenamiento, composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en el modelo base. En cuanto al proceso de conversion, los pesos MXFP8 originales (~727 GB) se transforman capa por capa a MLX mediante `scripts/convert_glm54.py`, tarea que tarda unos 13 minutos en un M3 Ultra. La cuantizacion es mixta (mixture-of-precision): 2 bits para los expertos enrutados por su volumen dominante, 4 bits para los componentes densos y de atencion, 6 bits para el lm_head y BF16/FP32 para los modulos sensibles (normas, enrutador, gates), de modo que los errores de cuantizacion se concentran donde impactan menos.

## Capacidades
- Generacion de texto conversacional y razonamiento en modo "thinking": el template de chat abre siempre la respuesta con etiquetas think y no ofrece un conmutador para desactivarlo.
- Control de profundidad de razonamiento mediante el parametro `reasoning_effort` (valores `low`, `high`, `max`; el default del template es `max`).
- Generacion de codigo (Python) y resolucion de operaciones aritmeticas basicas, con pequenos deslices factuales y de codigo documentados en las pruebas del autor.
- Capacidades multilingues en ingles, chino y ruso; la model card reporta respuestas coherentes en los tres idiomas.
- Atencion a contextos largos para recuperacion de informacion (pruebas "needle in a haystack" superadas a 4.060 y 16.112 tokens).
- Servidor compatible con la API de OpenAI mediante `mlx_lm.server`, lo que facilita integraciones existentes.
- No dispone de capacidades de vision ni de audio en esta conversion (la vision tower no esta incluida).
- No se documenta en la model card soporte explicito de tool calling ni de uso como agente multi-paso.

## Casos de uso
- Inferencia local de un MoE de 754B en una sola estacion Apple Silicon: el caso central del proyecto, permitiendo ejecutar en un Mac Studio M3 Ultra 256 GB un modelo que en MXFP8 (~727 GB) exigiria un cluster de GPUs.
- Asistente de programacion en local para desarrollo en Python: responde consultas de codigo y aritmetica, y puede servirse mediante `mlx_lm.server` para que editores y herramientas CLI se conecten por la API OpenAI-compatible sin enviar codigo a la nube.
- Razonamiento con presupuesto de computo ajustable: fijando `reasoning_effort: low` el modelo responde mas rapido a preguntas conversacionales, y con `high`/`max` se usa para problemas matematicos o de analisis mas profundos.
- Recuperacion de informacion en documentos largos (hasta ~16k tokens en 256 GB): las pruebas "needle in a haystack" a 4k y 16k tokens confirman que puede localizar fragmentos concretos en contextos extensos, util para analisis de contratos o informes.
- Traduccion y generacion multilingue RU/ZH/EN: el modelo cubre los tres idiomas de forma nativa, adecuado para equipos que operan en esos mercados sin recurrir a servicios externos.
- Laboratorio de investigacion sobre cuantizacion extrema de MoE: el repositorio incluye scripts de conversion y de validacion (`convert_glm54.py`, `check_glm54.py`), utiles para estudiar el impacto de 2 bits en expertos enrutados.
- Evaluacion de arquitecturas con bloque en bucle: `glm_loop.py` sirve como referencia implementada en MLX para comparar frente a la referencia en PyTorch de Transformers.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta mediciones propias de rendimiento y pruebas cualitativas:

| Prueba | Resultado |
|---|---|
| Preguntas cortas (ruso, ingles, codigo Python, aritmetica) | respuestas coherentes; aritmetica y explicacion del transformer correctas; pequenos deslices factuales y de codigo |
| Needle in a haystack, 4.060 tokens | encontrado |
| Needle in a haystack, 16.112 tokens | encontrado |
| Velocidad de generacion | 15,6-18 tokens/s |
| Procesamiento de prompt | ~139 tokens/s a 4k tokens, ~86 tokens/s a 16k tokens |
| Memoria pico | 238 GB (prompts cortos), 244 GB (4k), 257 GB (16k) |
| Tiempo de carga | 23 s (pesos ya en cache de pagina) |

Mediciones realizadas en un Mac Studio M3 Ultra de 512 GB (el autor no dispone de una unidad de 256 GB; las cifras de pico indican lo que necesitaria una de 256 GB), macOS 27.2, mlx 0.32.5, mlx-lm `c4c9c76` + `glm_loop.py`, decodificacion greedy y `reasoning_effort: low`.

## Requisitos de hardware
- Memoria: Apple Silicon con 256 GB de memoria unificada como minimo. Los pesos ocupan 237 GB (221 GiB de los 256 GiB disponibles). En un Mac de 512 GB se midio un pico de 238 GB con prompts cortos, 244 GB a 4k tokens y 257 GB a 16k tokens.
- Ajuste de memoria GPU: es necesario elevar el limite (`sudo sysctl iogpu.wired_limit_mb=250000`), ya que macOS reserva por defecto ~75% de la RAM para la GPU; con ese valor quedan ~12 GiB para macOS y conviene cerrar otras aplicaciones grandes. Los contextos muy superiores a ~16k tokens no caben en 256 GB.
- GPU recomendadas: no aplica CUDA; el proyecto es exclusivo de Apple Silicon. Requiere GPU integrada de un SoC Apple M-series con al menos 256 GB de memoria unificada (Mac Studio M3 Ultra). No cabe en ninguna GPU de consumo con VRAM independiente (RTX 4090, 5090, A100 80 GB, H100) tal cual, porque el peso total es de 237 GB.
- Opciones de despliegue: `mlx` >= 0.32.5 y `mlx-lm` desde git en commit `c4c9c76`, anadiendo manualmente `mlx_lm_models/glm_loop.py` al directorio de modelos de mlx-lm. Servidor OpenAI-compatible con `python -m mlx_lm.server`. LM Studio no esta soportado todavia (depende de que el soporte de GLM-5.4 entre en mlx-lm upstream). No disponible en vLLM, llama.cpp, Ollama ni TGI por el formato MLX y la arquitectura personalizada.
- Latencia y throughput: 15,6-18 tokens/s de generacion y ~139 tokens/s de preprocesado a 4k (bajando a ~86 tokens/s a 16k) en M3 Ultra. El tiempo de carga es de 23 s con pesos en cache de pagina.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato / precision | Licencia | Disponibilidad en 256 GB |
|---|---|---|---|---|---|
| it-academy/GLM-5.4-MLX-2.5bit | 754B totales / ~32B activos | ~16k practico en 256 GB | MLX safetensors, ~2,55 bits | glm-5.4 (`other`) | Si, en Mac con 256 GB |
| it-academy/GLM-5.4-MLX-4.6bit | 754B totales / ~32B activos | No disponible | MLX safetensors, ~4,6 bits | glm-5.4 (`other`) | No: requiere Mac de 512 GB |
| zai-org/GLM-5.4 (original) | 754B totales / ~32B activos | No disponible | MXFP8 (~727 GB) | glm-5.4 | No en un solo equipo: requiere cluster de GPUs |
| Otros MoE de clase ~700B en 2-bit | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados de benchmarks comparativos frente a otros modelos de la misma categoria, por lo que la comparativa se limita a los datos de tamano, formato, licencia y viabilidad de despliegue.

## Limitaciones y advertencias
- Proyecto no oficial: no es una version de Z.AI, sino una conversion de comunidad; no existe soporte ni validacion oficial de Z.AI.
- Cuantizacion de 2 bits en los expertos enrutados: el propio autor advierte que es una compresion fuerte y documenta errores en pruebas cortas ("small factual and code slips") en preguntas factuales y de codigo, aun manteniendo fluidez y seguimiento de instrucciones.
- Solo texto: la vision tower (`model.visual.*`) y la capa MTP estan excluidas, por lo que no hay capacidades multimodales.
- Razonamiento obligatorio: el template de chat siempre abre la respuesta con etiquetas think y no existe un conmutador para desactivarlo; hay que dejar espacio en `max_tokens` para el razonamiento, ya que la respuesta final viene despues de la etiqueta de cierre think. El valor por defecto es `max`, que produce razonamientos largos.
- Contexto practico limitado por memoria: los prompts muy largos no caben en 256 GB; el pico medido a 16k tokens es de 257 GB, por encima incluso de la memoria unificada de una maquina de 256 GB.
- Idiomas: solo en, zh y ru; no se declara soporte de espanol ni de otros idiomas, con posible degradacion en ellos.
- Licencia `glm-5.4` (identificador `other`): hay que revisar el archivo `LICENSE` del repositorio antes de uso comercial; no se detallan aqui las restricciones especificas.
- Dependencias fragiles: requiere `mlx-lm` en un commit concreto de git y copiar manualmente `glm_loop.py` al paquete; la integracion en LM Studio no esta disponible y la inclusion en mlx-lm upstream esta pendiente.
- Riesgo de alucinacion no cuantificado: no hay benchmarks estandar ni evaluaciones de factualidad publicadas para esta conversion.
- Hilos de conversacion precisa: dado el volumen de RAM consumido, no es posible ejecutar una segunda instancia del modelo en la misma maquina de 256 GB.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/it-academy/GLM-5.4-MLX-2.5bit
- Conversion de mayor calidad (4,6 bits): https://huggingface.co/it-academy/GLM-5.4-MLX-4.6bit
- Modelo base oficial: https://huggingface.co/zai-org/GLM-5.4
- Implementacion de referencia en Transformers (PR #52355): https://github.com/huggingface/transformers/pull/52355
- Repositorio mlx-lm (commit de referencia `c4c9c76`): https://github.com/ml-explore/mlx-lm
- Organizacion autora (Academy of Information Technologies / ANO APE «Academy IT»): https://ingacademy.ru/
- Version rusa de la model card: README.ru.md dentro del propio repositorio
