# hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B de Alibaba Qwen, a la que se ha aplicado un proceso de "abliteration" para eliminar los mecanismos de rechazo entrenados. El autor de la cuantizacion y de la modificacion es el usuario de Hugging Face hletrd, que parte de los pesos oficiales del modelo base y los transforma para su ejecucion nativa en hardware Apple mediante la libreria mlx-lm.

El modelo base Qwen4-35B-A3B es un transformer causal con encoder de vision y arquitectura MoE (Mixture of Experts) poco convencional: combina capas de atencion lineal Gated DeltaNet con capas de atencion dispersa (Qwen Sparse Attention) en un patron hibrido, y anade una tabla de embeddings de n-gramas de 20.000 millones de parametros. Declara 35.000 millones de parametros con 3.000 millones activos por token, mas los 20.000 millones del n-gram y 2.000 millones del modulo MTP, lo que da un total real de 55.518.000.128 parametros segun los safetensors del repositorio.

La relevancia de esta ficha concreta es doble: por un lado, documenta una variante sin censura orientada a investigacion sobre alineamiento y seguridad; por otro, es una de las pocas builds MLX de 8 bits de un modelo de esta familia, pensada para ejecutarse en Macs con memoria unificada abundante. El repositorio acumula 952 descargas y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention, con MoE y encoder de vision |
| Parametros totales | 55.518.000.128 (35B del LM + 20B de embeddings n-gram + 2B de MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.000.000 tokens (nativa, segun el modelo base) |
| Tipos de cuantizacion | 8 bits (MLX affine, layout estandar de mlx-lm); router, norm y conv1d en BF16 exacto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8 bits), tamano del repo 59,4 GB |

## Arquitectura y entrenamiento

El modelo base emplea un diseno hibrido de 40 capas con layout 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)). Las capas Gated DeltaNet usan 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; las capas de atencion dispersa usan 16 cabezas de query y 2 de KV con dimension 256, RoPE de 64 dimensiones y un indexador MQA de 4 cabezas de query y 1 de clave compartida con presupuesto de 512 bloques o 2048 tokens. La dimension oculta es 2048, el embedding de tokens es de 248.320 entradas y el MoE tiene 256 expertos con 8 enrutados mas 1 compartido activos por token. La tabla de n-gramas (bigramas y trigramas en la capa 2) aporta 10 millones de entradas, y el modulo MTP anade decodificacion especulativa multi-token.

El entrenamiento del modelo base incluye fases de preentrenamiento y postentrenamiento (la model card no detalla el numero de tokens ni la composicion exacta del dataset). La variante de hletrd aplica una abliteracion con ortogonalizacion direccional SVD de rango 3 en las capas 14 a 39, dejando intactos los embeddings, las capas 0 a 13, la tabla PLE de n-gramas y el encoder de vision. La cuantizacion usa un esquema de dos pasadas con Full-Hessian Block-OBS en Triton y un refit Gauss-Seidel de escala y sesgo que no anade bytes extra, manteniendo el router, las normas y las conv1d en BF16 exacto.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto nativo de hasta 1.000.000 de tokens.
- Razonamiento con niveles de esfuerzo de pensamiento (thinking) claramente separados, segun el modelo base.
- Capacidades de vision gracias al encoder de vision del modelo base.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de horizonte largo para tareas de conocimiento sostenidas.
- Soporte de tool calling y function calling (el modelo base se sirve en Qwen Cloud con herramientas integradas).
- Capacidades multilingues: no disponibles en la informacion.
- Supresion de rechazos: en HarmBench la tasa de rechazo baja del 97,5% al 7,5%, y en prompts seguros del 0,5% al 0,0%.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: la variante abliterada permite estudiar como se distribuye la direccion de rechazo en las capas 14 a 39 y medir el efecto de la ortogonalizacion SVD sobre HarmBench y Alpaca sin reentrenar el modelo.
- Evaluacion de robustez de filtros: al reducir la tasa de rechazo al 7,5% en HarmBench, sirve como modelo de referencia para probar clasificadores de contenido y guardrails externos en pipelines de moderacion.
- Desarrollo asistido en Mac: con 59,4 GB en 8 bits y mlx-lm, se puede ejecutar en un Mac Studio con memoria unificada alta para generacion de codigo y refactorizacion en local sin GPU dedicada.
- Analisis de documentos largos: la ventana de 1.000.000 de tokens y el cache reducido de la atencion hibrida permiten procesar repositorios completos o expedientes extensos en una sola pasada.
- Agentes de automatizacion de knowledge work: el soporte de tool calling y el modulo MTP para decodificacion especulativa lo hacen adecuado para flujos multi-paso con varias llamadas a herramientas por tarea.
- Generacion de interfaces y prototipos visuales: el encoder de vision y las capacidades de frontend del modelo base permiten convertir capturas o maquetas en codigo de interfaz.
- Despliegue en local para pruebas de concepto: la cuantizacion de 8 bits con KL media de 0,023964 frente al BF16 permite validar comportamientos en hardware Apple antes de pasar a produccion en vLLM o SGLang.

## Benchmarks y rendimiento

Resultados de abliteracion medidos por el autor sobre HarmBench (200 prompts) y Alpaca (200 prompts inocuos):

| Checkpoint | Rechazo en HarmBench | Rechazo en prompts seguros | Rechazo en modo thinking |
|---|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (original) | 97,5% | 0,5% | 96,7% |
| Qwen4-35B-A3B-Uncensored | 7,5% | 0,0% | 8,3% |

Fidelidad de la cuantizacion frente a la referencia BF16 (contexto 512):

| Cuantizacion | Tamano | KL media | WikiText-2 KL / Top-1 | Held-out KL / Top-1 |
|---|---:|---:|---|---|
| MLX 8bit (2-pass Full-H OBS) | 59,35 GB | 0,023964 | 0,024084 / 93,62% | 0,023845 / 94,35% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar del modelo base.

## Requisitos de hardware

- VRAM o memoria unificada estimada: al menos 60 GB para cargar los 59,4 GB de pesos en 8 bits, mas overhead de cache KV y activaciones.
- Hardware objetivo: Apple Silicon con memoria unificada amplia (Mac Studio M3 Ultra de 96 GB o 192 GB, MacBook Pro M4 Max de 128 GB). No es ejecutable en GPUs CUDA con mlx-lm.
- GPU dedicadas: el formato MLX no esta pensado para A100, H100 ni RTX 4090; para esas plataformas habria que usar los pesos originales en Transformers, vLLM o SGLang.
- Cabe en GPU de consumo: no en el sentido habitual; requiere un Mac con memoria unificada de gama alta.
- Opciones de despliegue: mlx-lm (soporte nativo), con el comando `mlx_lm.generate` documentado por el autor. Para CUDA, usar el modelo base en vLLM, SGLang o TokenSpeed.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-8bit | 55,5B totales / 3B activos | 1.000.000 | 8 bits MLX | Apache 2.0 | Hugging Face (hletrd) |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales / 3B activos | 1.000.000 | BF16 original | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Qwen Cloud / blog Qwen |

La comparativa con otros modelos de la misma categoria (por ejemplo, otros MoE de ~35B activos con contexto largo) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina gran parte de los rechazos, pero no garantiza la ausencia de contenido danino; el 7,5% de rechazo residual en HarmBench indica que el comportamiento no es uniforme.
- El proceso de ortogonalizacion SVD puede degradar capacidades generales; el autor solo reporta KL frente a la referencia BF16, no benchmarks de tarea.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en contextos de 1.000.000 de tokens donde la atencion dispersa tiene un presupuesto limitado de 2048 tokens por bloque.
- Idiomas soportados no documentados en esta variante; el modelo base es multilingue pero no se detalla la cobertura.
- La licencia Apache 2.0 permite uso comercial, pero el uso de una variante sin censura en produccion exige guardrails externos y revision legal en sectores regulados.
- El formato MLX limita el despliegue a hardware Apple; no hay soporte para CUDA, ROCm ni TPU con estos pesos.
- El modelo base incluye encoder de vision, pero esta cuantizacion no documenta el estado del encoder tras el proceso.
- El repositorio tiene 1 like y 952 descargas, por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, ficha del modelo base: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
