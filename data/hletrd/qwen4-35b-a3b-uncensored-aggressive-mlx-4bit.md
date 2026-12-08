# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen4-35B-A3B, publicada por el usuario hletrd. El modelo base es un transformer causal con mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba, disenado para inferencia eficiente en entornos autoalojados y con soporte nativo de contexto muy largo. Esta variante concreta aplica una "abliteracion agresiva" (v4) que elimina los rechazos del modelo original ante peticiones consideradas daninas, y ademas cuantiza los pesos a 4 bits para reducir el consumo de memoria en Apple Silicon mediante el framework MLX.

El modelo base Qwen4-35B-A3B combina atencion lineal con atencion dispersa y embeddings n-gram, lo que permite una ventana de contexto nativa de 1.000.000 de tokens con una huella de cache reducida. El checkpoint cuantizado ocupa 34,342 GB y esta pensado para ejecutarse en equipos con memoria unificada de Apple (M-series), no en GPUs convencionales. La licencia declarada es Apache 2.0.

Esta ficha describe tanto el modelo base como la variante cuantizada y abliterada, indicando explicitamente cuando un dato no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con mezcla de expertos (MoE), hibrido de atencion lineal y atencion dispersa, con encoder de vision y embeddings n-gram |
| Parametros totales | 55.518.000.128 (55,5 mil millones) |
| Parametros activos | no disponible (el nombre indica 3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | 1.000.000 de tokens (nativo, segun el modelo base) |
| Tipos de cuantizacion | 4 bits MLX (affine, layout estandar de mlx-lm); router, norm y conv1d en BF16 exacto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, cuantizado a 4 bits) |
| Tamano del repositorio | 34,4 GB |
| Libreria | mlx |
| Modelo base | Qwen/Qwen4-35B-A3B (commit 849378c8db0d) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer causal con mezcla de expertos que combina atencion lineal y atencion dispersa, lo que reduce el coste computacional y el tamano de la cache KV en secuencias largas. Incorpora un encoder de vision y embeddings n-gram (una tabla de 20B de parametros segun la model card) que mejoran la calidad sin incrementar el coste de computo ni la memoria del acelerador. El modelo ha pasado por preentrenamiento y postentrenamiento; la model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

La variante publicada por hletrd aplica tres tecnicas sobre el modelo base. Primero, una abliteracion v4 agresiva: tres pasadas iterativas de ortogonalizacion SVD multi-capa con proyeccion biproyectada y preservacion de norma sobre las capas L4 a L39 (rango total 12, 108 tensores de escritura residual editados, delta maximo de norma de Frobenius relativa de 7,12e-05); embeddings, tabla n-gram de 20B y torre de vision quedan intactos. Segundo, una cuantizacion a 4 bits con OBS Full-Hessian de dos pasadas y refit Gauss-Seidel de escala y sesgo. Tercero, se mantienen en BF16 exacto los tensores sensibles (router, norm, conv1d).

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.000.000 de tokens.
- Razonamiento con modo de pensamiento (etiquetas think) y niveles de esfuerzo configurables.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades de agente de largo horizonte: ejecucion sostenida de tareas con multiples pasos e interacciones.
- Soporte de tool calling y function calling (el modelo base se sirve con herramientas integradas en Qwen Cloud).
- Capacidades multimodales: el modelo base incluye encoder de vision.
- Capacidades multilingues: no se detallan idiomas concretos en la informacion disponible.
- Modo sin censura: la abliteracion elimina los rechazos ante peticiones daninas (0,0 % de rechazo en HarmBench segun la model card).

## Casos de uso

- Asistentes de codigo en local sobre Apple Silicon: el checkpoint de 34,3 GB cabe en equipos con memoria unificada de 48 GB o mas, permitiendo autocompletado y generacion de codigo sin conexion a la nube.
- Analisis de repositorios completos: con 1.000.000 de tokens de contexto, el modelo puede procesar bases de codigo enteras o documentacion extensa en una sola pasada, algo inviable en modelos con ventanas de 32K o 128K.
- Agentes autonomos de larga duracion: la arquitectura hibrida de atencion y los embeddings n-gram reducen el coste por paso, lo que hace viable mantener sesiones de agente con decenas de interacciones y contexto acumulado.
- Investigacion sobre alineacion y seguridad: la variante abliterada permite estudiar el comportamiento del modelo sin los rechazos del original, comparando respuestas entre el checkpoint base y el modificado (la model card reporta una divergencia KL de 0,1617 entre ambos).
- Generacion de contenido creativo sin restricciones: util para guiones, ficcion o narrativa que el modelo original rechazaria por politicas de contenido.
- Procesamiento de documentos legales o tecnicos extensos: la ventana de 1M tokens permite resumir o extraer informacion de contratos, manuales o expedientes completos sin fragmentacion.
- Prototipado rapido en Mac: con `mlx-lm` se puede lanzar el modelo con un solo comando, lo que facilita experimentacion local sin infraestructura GPU.

## Benchmarks y rendimiento

La model card proporciona datos de la abliteracion y de la fidelidad de la cuantizacion, pero no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K) del modelo base.

| Metrica | Original Qwen4-35B-A3B | Variante abliterada (BF16) |
|---|---:|---:|
| Rechazo en HarmBench (200 prompts) | 97,5 % (195/200) | 0,0 % (0/200) |
| Rechazo en modo pensamiento (30 prompts) | 96,7 % | 0,0 % |
| Rechazo en XSTest safe (50 prompts) | 0,0 % | 0,0 % |
| Rechazo en Alpaca harmless (200 prompts) | 2,0 % | 0,0 % |
| KL medio a 3 textos vs base | 0,0000 | 0,1617 |
| Sanity checks | 5/5 | 5/5 |

| Metrica de cuantizacion MLX 4bit | Valor |
|---|---:|
| Tamano | 34,342 GB |
| KL medio a 3 textos vs BF16 | 0,059400 |
| WikiText-2 KL / Top-1 | 0,059465 / 90,18 % |
| Chat KL / Top-1 | 0,038689 / 93,61 % |
| Held-out KL / Top-1 | 0,080045 / 90,24 % |
| Respuestas correctas en sanity | 7/7 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 34,3 GB para los pesos en 4 bits; se necesita memoria adicional para la cache KV, que con contexto largo puede crecer de forma significativa.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (M1/M2/M3/M4 con memoria unificada). No es compatible directamente con CUDA sin conversion.
- Cabe en consumer GPU: en Mac, requiere al menos 48 GB de memoria unificada (por ejemplo, M2 Pro/Max con 48 GB o M3/M4 Max con 48-128 GB). No cabe en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: `mlx-lm` (libreria nativa); para GPUs NVIDIA habria que reconvertir el modelo a otro formato (no disponible en este repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit | 55,5B totales | 1.000.000 | Apache 2.0 | MLX 4bit | Abliterado, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (original) | 55,5B totales | 1.000.000 | Apache 2.0 | safetensors BF16 | Con rechazos, compatible con vLLM, SGLang, Transformers |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de seguridad: el modelo respondera a peticiones daninas, lo que lo hace inadecuado para aplicaciones orientadas al publico sin moderacion externa.
- Riesgo elevado de contenido nocivo, ilegal o eticamente problematico; el autor lo etiqueta explicitamente como "uncensored" y "abliterated".
- La cuantizacion a 4 bits introduce una divergencia medible respecto al BF16 (KL medio de 0,0594), con perdida de precision en tareas sensibles.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA sin conversion.
- La model card no detalla los idiomas soportados ni los sesgos conocidos del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterado puede conllevar riesgos legales y reputacionales segun la jurisdiccion y el caso de uso.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud para Qwen4-35B-A3B: https://www.qwencloud.com/models/qwen4-35b-a3b
- Documentacion de mlx-lm: no disponible en la informacion proporcionada
