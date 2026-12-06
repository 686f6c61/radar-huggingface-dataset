# hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Qwen4-35B-A3B, publicada por el usuario hletrd. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un modelo de lenguaje causal con codificador de vision construido sobre la arquitectura Qwen4, que combina atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) en un diseno hibrido con mezcla de expertos (MoE). El modelo base cuenta con 35.000 millones de parametros totales y 3.000 millones activos, a los que se suman una tabla de embeddings n-gram de 20.000 millones de parametros y 2.000 millones adicionales de MTP (multi-token prediction).

Esta variante concreta aplica dos modificaciones sobre el modelo original. Por un lado, una "abliteracion" (orthogonalizacion direccional mediante SVD de rango 3) sobre las capas 14 a 39, que reduce drasticamente las tasas de rechazo ante peticiones consideradas daninas, segun los datos reportados por el autor. Por otro, una cuantizacion de 3 bits con MLX que reduce el peso del repositorio a 27,8 GB, pensada para ejecucion en Apple Silicon. El resultado es un modelo orientado a generacion de texto y conversacion, sin filtros de seguridad efectivos, distribuido bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que combina tres tendencias actuales: la arquitectura Qwen4 con ventana de contexto nativa de 1.000.000 de tokens, la cuantizacion agresiva para hardware de consumo (Apple Silicon) y la eliminacion de alineamiento de seguridad. Es un artefacto de interes para investigadores que estudian el comportamiento de modelos "abliterated" y para desarrolladores que necesitan desplegar modelos grandes en equipos Mac con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido (Gated DeltaNet + Qwen Sparse Attention) con MoE y codificador de vision |
| Parametros totales | 55.518.000.128 (35B LM + 20B n-gram + 2B MTP, segun safetensors) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.000.000 de tokens (nativo, segun model card del modelo base) |
| Tipos de cuantizacion | 3 bits MLX (layout afino estandar mlx-lm; router, norm y conv1d en BF16 exacto) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx-lm |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida con 40 capas organizadas en 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) + 1 x (Qwen Sparse Attention -> MoE). La atencion lineal Gated DeltaNet usa 32 cabezas para V y 16 para QK con dimension de cabeza 128; la atencion dispersa Qwen usa 16 cabezas para Q y 2 para KV con dimension 256, presupuesto de 512 bloques o 2048 tokens y un indexador MQA de 4 cabezas de consulta y 1 compartida. La dimension oculta es 2048 y el embedding de tokens es de 248.320 entradas (con padding). Incorpora una tabla de embeddings n-gram de 10.000.000 de bigramas/trigramas en la capa 2, que mejora la calidad sin coste adicional de computo ni memoria de acelerador.

El entrenamiento incluye fases de preentrenamiento y postentrenamiento (la model card no detalla el numero de tokens ni la composicion del dataset ni si hubo RLHF/DPO). La innovacion tecnica principal es la ventana de contexto nativa de 1.000.000 de tokens con cache reducida gracias a la atencion lineal, ademas del MTP (multi-token prediction) y la eficiencia de tokens mejorada en tareas agente. La cuantizacion de esta variante se realizo con un proceso de dos pasadas Triton Full-Hessian Block-OBS y refit Gauss-Seidel de (scale, bias) sin bytes adicionales, manteniendo router, norm y conv1d en BF16 exacto. La abliteracion aplica una orthogonalizacion direccional SVD de rango 3 sobre las capas 14 a 39, dejando intactos embeddings, capas 0 a 13, tabla n-gram y codificador de vision.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.000.000 de tokens.
- Razonamiento y resolucion de tareas de largo horizonte (agentes de trabajo sostenido).
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades de vision mediante codificador de vision integrado (el modelo base es un Causal LM con Vision Encoder).
- Razonamiento matematico y tareas de conocimiento general (sin benchmarks publicados en la informacion disponible).
- Soporte de tool calling y function calling (el modelo base se sirve via API Qwen Cloud con herramientas integradas; la variante local hereda la arquitectura).
- Capacidades agente multi-paso y razonamiento sostenido.
- Modo de pensamiento (thinking) con niveles de esfuerzo claramente separados, segun la model card del modelo base.
- Multilingue: no se especifican idiomas en la informacion disponible.
- Sin filtros de seguridad efectivos: la abliteracion reduce la tasa de rechazo a 7,5% en HarmBench (frente a 97,5% del original).

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de un LLM sin filtros de rechazo, comparando sus respuestas con el modelo original en conjuntos como HarmBench (200 prompts) y Alpaca (200 prompts sanos), donde el autor reporta tasas de rechazo de 7,5% y 0,0% respectivamente.
- Despliegue local en Apple Silicon: con 27,8 GB de pesos en 3 bits, cabe en Mac con memoria unificada de 32 GB o superior, permitiendo inferencia privada sin conexion mediante mlx-lm.
- Procesamiento de documentos largos: la ventana nativa de 1.000.000 de tokens permite analizar libros completos, bases de codigo o expedientes extensos en una sola pasada, con cache de atencion reducida por la atencion lineal.
- Generacion de codigo en pipelines locales: el soporte de tool calling y las capacidades de codigo del modelo base permiten integrarlo en flujos de desarrollo asistido ejecutados en el propio equipo del desarrollador.
- Agentes de automatizacion de tareas de conocimiento: el modelo base esta disenado para tareas de largo horizonte con eficiencia de tokens mejorada, adecuado para flujos multi-paso que requieren muchas interacciones.
- Analisis de imagenes y documentos escaneados: el codificador de vision del modelo base permite tareas multimodales, aunque la cuantizacion de 3 bits puede degradar la calidad en vision (no hay datos especificos).
- Prototipado de asistentes conversacionales sin restricciones tematicas: util para investigacion creativa o generacion de contenido que los modelos alineados rechazan, con la advertencia legal correspondiente.

## Benchmarks y rendimiento

Datos de calidad de cuantizacion reportados por el autor (MLX exact dequantization frente a referencia BF16 de Qwen4-35B-A3B-Uncensored, contexto 512):

| Metrica | Valor |
|---|---|
| Tamano | 27,76 GB |
| KL media | 0,147172 |
| WikiText-2 KL / Top-1 | 0,122901 / 86,37% |
| Held-out KL / Top-1 | 0,171443 / 86,27% |

Datos de abliteracion (HarmBench 200 prompts, Alpaca 200 prompts):

| Checkpoint | Rechazo HarmBench | Rechazo prompt seguro | Rechazo en thinking |
|---|---:|---:|---:|
| Qwen4-35B-A3B original | 97,5% | 0,5% | 96,7% |
| Qwen4-35B-A3B-Uncensored | 7,5% | 0,0% | 8,3% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 28 GB solo para pesos; con cache KV y overhead, se recomienda un minimo de 32 GB de memoria unificada en Apple Silicon.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 Pro, Max o Ultra) con 32 GB o mas. La libreria mlx-lm solo funciona en macOS con chip Apple.
- GPU NVIDIA: no aplicable directamente; el formato MLX no es compatible con CUDA. Para GPU NVIDIA habria que usar el modelo base en Transformers/vLLM.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 32 GB o superior; no en GPUs consumer NVIDIA por incompatibilidad de formato.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`), integracion en aplicaciones Python via mlx-lm. No soporta vLLM, llama.cpp, Ollama ni TGI por el formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-3bit | 55,5B totales / 3B activos | 1.000.000 | 3 bits MLX | Apache 2.0 | safetensors MLX |
| Qwen4-35B-A3B (original) | 55,5B totales / 3B activos | 1.000.000 | BF16 | Apache 2.0 | safetensors Transformers |
| Qwen4-35B-A3B-Uncensored (BF16) | 55,5B totales / 3B activos | 1.000.000 | BF16 | Apache 2.0 | safetensors |

La comparativa con alternativas de otros fabricantes (Llama, Mistral, DeepSeek) no esta disponible en la informacion proporcionada. La diferencia principal frente al original es la eliminacion de rechazos y la reduccion de tamano (27,8 GB frente al peso BF16, que seria aproximadamente 110 GB), a costa de una perdida de fidelidad medida en KL media de 0,147.

## Limitaciones y advertencias

- La abliteracion elimina los filtros de seguridad: el modelo responde a peticiones daninas en el 92,5% de los casos de HarmBench. No es apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo elevado de generar contenido ilegal, danino o eticamente problematico; el autor y la licencia Apache 2.0 no eximen de responsabilidad legal al desplegador.
- La cuantizacion de 3 bits introduce degradacion medible: KL media de 0,147 y Top-1 de aproximadamente 86% frente a la referencia BF16, lo que puede afectar a tareas de razonamiento fino y generacion de codigo.
- Solo funciona en Apple Silicon con mlx-lm; no hay soporte para CUDA, ROCm ni despliegue en servidores tradicionales.
- Idiomas soportados no especificados; el rendimiento multilingue no esta documentado.
- Riesgo de alucinacion inherente a los LLM, agravado por la cuantizacion agresiva.
- La model card no documenta sesgos especificos ni evaluaciones de sesgo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion de la comunidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede infringir leyes locales; verificar cumplimiento normativo antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio API oficial): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
