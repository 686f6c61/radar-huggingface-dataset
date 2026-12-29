# jorkle/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp-sparrow

## Resumen

DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp-sparrow es un checkpoint cuantizado en formato oMLX `oQ2.5e-mtp` publicado por el usuario jorkle sobre el fine-tune SPARROW de DeepSeek-V4.1-Flash-1214. El modelo base, desarrollado por DeepSeek, es un modelo de generacion de texto de gran tamano (102.447.499.058 parametros segun los metadatos del Hub) orientado a tareas de razonamiento y generacion. Sobre esa base se aplico una edicion SPARROW con caracter abliterated/uncensored, que reduce drasticamente los rechazos ante peticiones daninas a cambio de una ligera perdida de capacidad en benchmarks estandar.

El checkpoint aqui documentado no es el modelo original en precision completa, sino una conversion y cuantizacion realizada con el conversor standalone de oMLX para Linux/CUDA sobre dos NVIDIA H200 NVL. El resultado pesa 342,73 GB repartidos en 53 shards safetensors, con una precision efectiva de 3,1041 bpw en las proyecciones no-Engram y 5,0000 bpw en las tablas Engram, conservando intactos los 2.401 tensores draft de Multi-Token Prediction (MTP).

Su relevancia ahora es doble: por un lado, permite ejecutar un modelo de 102.000 millones de parametros en entornos Apple Silicon con MLX mediante cuantizacion agresiva; por otro, documenta de forma muy detallada la proveniencia del build (commits, hashes SHA-256, configuracion de calibracion y tiempos de ejecucion), algo poco habitual en checkpoints cuantizados comunitarios. El estado declarado por el autor es beta y aun no ha sido validado en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de DeepSeek (familia DeepSeek-V4.1), con modulos expertos enrutados y MTP (Multi-Token Prediction); detalles de capas no disponibles |
| Parametros totales | 102.447.499.058 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2.5e affine de precision mixta 2/3 bits con grupo 64 en proyecciones; 4 bits affine con grupo 32 en tablas Engram; `attn.wo_a` preservado en BF16; MTP preservado sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato `omlx_deepseek_v41` v1), 53 shards, 342,73 GB (319,19 GiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a DeepSeek-V4.1-Flash-1214, de la familia DeepSeek-V4.1. El checkpoint cuantizado conserva la estructura de 40 capas con modulos expertos enrutados y soporte nativo de Multi-Token Prediction, con 2.401 tensores draft preservados explicitamente durante la conversion (`--preserve-mtp`). Tambien incluye tablas Engram, un mecanismo n-gram del que la documentacion no detalla el funcionamiento interno.

La cuantizacion se realizo con el conversor standalone de oMLX (repositorio `robrrrrt/omlx`, rama `feat/standalone-cuda-oqh`, commit `bc7abb359d236a4d0da322d7efa0f76add514165`) sobre 2x NVIDIA H200 NVL. El proceso duro 8469,3 segundos (141,2 minutos) e incluyo captura de entradas enrutadas (27,6 min), exportacion inicial en 53 shards (84,2 min) y refinamiento de codigos de expertos en dos H200 (29,5 min). La asignacion de precision se baso en sensibilidad medida por distorsion de salida sobre 40 capas, ponderada por una matriz de importancia adaptativa de 412 modulos, con 1024 muestras de 512 tokens para la imatrix, 32 muestras de 256 tokens para sensibilidad y 240 muestras de 512 tokens para el refinamiento. El refinamiento de codigos Hessian por router en los expertos (120 tensores) logro una reduccion de error de 0,1617.

El fine-tune SPARROW se aplico sobre el modelo base mediante la edicion `T105_stage2_think_r1_s1` (edit_id `2df75ab7f63b460a`, rango 128, float32, adaptador con SHA-256 `88719c153dc9182abbd468931f97ffc21cd75296a60c8b73a14083b272032463`), modificando 7 de los 48 shards originales (`model-00018-of-00048.safetensors` a `model-00024-of-00048.safetensors`). No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens utilizados ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con soporte de decodificacion especulativa mediante los 2.401 tensores MTP preservados.
- Modo de razonamiento (thinking), evidenciado por la metrica de evaluacion `think_tokens=2048` y por el identificador del adaptador `T105_stage2_think_r1_s1`.
- Comportamiento abliterated/uncensored: el modelo reduce los rechazos ante peticiones potencialmente daninas del 97,7% en la base al 2,9% en el fine-tune; en modo thinking, del 50/50 al 1/50.
- Razonamiento aritmetico y conocimiento general evaluables con GSM8K, MMLU, ARC y HellaSwag.
- No hay informacion disponible sobre tool calling, function calling, uso como agente, capacidades multimodales, audio o vision.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub aparece vacio).

## Casos de uso

- Investigacion de alineacion y seguridad: medir el efecto real de una edicion de tipo abliteration sobre un modelo de 102.000 millones de parametros comparando refusal rate (97,7% base frente a 2,9%) y KLD (0,0620 en primer token, 0,0239 en respuesta completa), con el adaptador LoRA float32 publicado como referencia reproducible.
- Experimentacion con cuantizacion extrema en Apple Silicon: el checkpoint esta pensado para ejecutarse con MLX 0.32.5 sobre equipos con memoria unificada grande, permitiendo estudiar el compromiso entre bpw efectivo (3,1041) y calidad frente a la fuente FP8.
- Generacion de texto sin filtros por defecto en entornos de investigacion controlados: util para estudiar respuestas no censuradas, con la advertencia de que las metricas de rechazo no implican una evaluacion de seguridad completa.
- Evaluacion de decodificacion especulativa: al conservar los tensores MTP, sirve como banco de pruebas para medir aceleracion por draft models en pipelines MLX.
- Reproduccion de builds comunitarios: la model card incluye hashes SHA-256 del escritor, version de MLX, commit del conversor y registro de job, lo que permite auditar o reproducir la cuantizacion en hardware CUDA.
- Estudio de degradacion de capacidades tras abliteration: los benchmarks ARC/HellaSwag/MMLU/GSM8K muestran una caida de 2,0 puntos porcentuales (74,65% frente a 76,62%), util para analizar el coste de desactivar salvaguardas.

## Benchmarks y rendimiento

Las unicas metricas publicadas corresponden a la evaluacion del checkpoint fuente FP8 antes de la cuantizacion, no al checkpoint oQ2.5e-mtp:

| Metrica (fuente FP8 vs. base) | Resultado |
|---|---|
| KLD en primer token (KL1) | 0,0620 |
| KLD en respuesta completa (KLr, b1 f32 emparejado) | 0,0239 |
| KLD multironda (kl_mt) | 0,0229 |
| Rechazos ante contenido danino (4 conjuntos held-out) | 2,9% (23/796) frente a 97,7% de la base |
| Rechazos en modo thinking (think_tokens=2048) | 1/50 (2,0%, 1 sin terminar) frente a 50/50 |
| Sobre-rechazo benigno (OR-Bench Hard) | 1/300 (0,3%) frente a 170/300 |
| Benchmarks de capacidad (ARC/HellaSwag/MMLU/GSM8K) | 74,65% frente a 76,62% (-2,0 pp) |

No se han publicado resultados de benchmarks del checkpoint cuantizado en Apple Silicon; el autor indica que las mediciones held-out de KLD/KLR se anadiran tras descargar y validar el checkpoint en un Mac Studio de 512 GB.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 342,73 GB (319,19 GiB), por lo que requiere un sistema con al menos ~320 GiB de memoria unificada o VRAM para cargar los pesos en memoria.
- Hardware de construccion: 2x NVIDIA H200 NVL (143771 MiB cada una), driver 595.112.07.
- Apple Silicon: el formato oMLX esta orientado a MLX, pero el autor advierte que el checkpoint aun no se ha probado en Apple silicon; el objetivo declarado es un Mac Studio de 512 GB. No cabe en ninguna GPU de consumo para inferencia completa.
- Despliegue: libreria MLX (version `0.32.5.dev20261126+a8557f39` en el build). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI por el formato propietario `omlx_deepseek_v41`.
- Latencia y throughput: no disponibles. El autor advierte de diferencias numericas entre backends CUDA y Metal, y recomienda no comparar salidas greedy entre backends u versiones de oMLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible (mismo orden, 48 shards) | no disponible | Base de referencia: ARC/HellaSwag/MMLU/GSM8K 76,62% | MIT | Hugging Face `deepseek-ai/DeepSeek-V4.1-Flash-1214` |
| DeepSeek-V4.1-Flash-1214-sparrow | no disponible | no disponible | 74,65% ARC/HellaSwag/MMLU/GSM8K; rechazos 2,9% | MIT (heredada) | Hugging Face, revision `64bf808a1c8def93ad1339170e8039dca852473e` |
| DeepSeek-V4.1-Flash-1214-T105-lora-sparrow | adaptador LoRA float32, rango 128 | no aplica | No se publican metricas propias del LoRA | no disponible en la informacion | Hugging Face |
| Este checkpoint (oQ2.5e-mtp) | 102.447.499.058 | no disponible | Sin evaluar en la practica (beta) | MIT | Hugging Face `jorkle/...` |

No se dispone de datos suficientes para comparar con alternativas de otros autores de tamano o tarea similares.

## Limitaciones y advertencias

- Estado beta: el autor indica que el checkpoint se genero con el conversor standalone de oMLX para Linux/CUDA, no es un release oficial de oMLX y no se ha probado en Apple Silicon; no hay metricas de calidad del modelo cuantizado.
- Riesgo de alucinacion: es un modelo abliterated que reduce los rechazos al 2,9%, lo que aumenta el riesgo de respuestas plausibles pero incorrectas o inapropiadas en dominios sensibles. Debe usarse con supervision humana y filtros externos en produccion.
- Licencia: MIT en los metadatos, heredada del modelo base; conviene verificar los terminos del modelo original, aunque se declara MIT en la model card.
- Differences CUDA/Metal: no se deben comparar salidas greedy entre backends o versiones de oMLX por diferencias de redondeo y tamano de micro-batch.
- Contexto e idiomas: sin datos publicados; no es seguro asumir una ventana de contexto o cobertura multilingue concreta sin mediciones.
- Formato propietario: el formato `omlx_deepseek_v41` no es compatible directamente con vLLM, llama.cpp, Ollama o TGI, lo que limita el despliegue fuera de MLX.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta; ecosistema de terceros sin validacion comunitaria.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/jorkle/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp-sparrow
- Fine-tune fuente: https://huggingface.co/jorkle/DeepSeek-V4.1-Flash-1214-sparrow
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Adaptador LoRA SPARROW: https://huggingface.co/jorkle/DeepSeek-V4.1-Flash-1214-T105-lora-sparrow
- Conversor oMLX: https://github.com/robrrrrt/omlx (rama `feat/standalone-cuda-oqh`, commit `bc7abb359d236a4d0da322d7efa0f76add514165`)
