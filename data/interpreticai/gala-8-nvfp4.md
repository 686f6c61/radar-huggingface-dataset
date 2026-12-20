# InterpreticAI/GALA-8-NVFP4

## Resumen

GALA-8-NVFP4 es una edicion de contexto largo del modelo multimodal Inkling 2 Mini, desarrollada y publicada por INTERPRETIC AI sobre el checkpoint base de Thinking Machines. Mantiene la arquitectura MoE, el codificador de vision y los pesos de expertos en formato NVFP4/MXFP8 sin recuantizar, pero sustituye el mecanismo de KV cache de las capas de atencion completa por un esquema comprimido propietario. El resultado es una reduccion de 8x en memoria KV: 2,25 KiB por token frente a 18 KiB del modelo original con KV en FP8.

La relevancia practica es que un contexto completo de 1.048.576 tokens ocupa 2,25 GiB de KV de atencion completa, lo que permite ejecutarlo en una unica RTX 3090 de 24 GB con 1,94 millones de tokens de capacidad en cache GPU, sin eviccion, pruning ni ventanas deslizantes. El prefill se mantiene en torno a 6.000 tokens/s hasta 983K tokens, frente a la degradacion del modelo original y su incapacidad para cargar 512K en esa GPU.

El checkpoint incluye soporte de entrada de imagen, modelo borrador DSpark para decodificacion especulativa y una ventana de contexto de 1.048.576 tokens. Requiere parches propios de vLLM para su layout de KV; la variante GGUF con parche de llama.cpp esta disponible por separado para GPUs de 12 GB y 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atencion completa y capas de ventana deslizante; KV cache comprimido en capas de atencion completa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 en pesos de expertos; KV cache comprimido a 2,25 KiB/token |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo principal 20,24 GB + `mtp.safetensors` 0,64 GB) |

## Arquitectura y entrenamiento

GALA-8-NVFP4 parte de Inkling-2-Mini de Thinking Machines, un modelo MoE multimodal con pipeline `image-text-to-text`. INTERPRETIC AI modifica unicamente el mecanismo de KV de las capas de atencion completa: el cache pasa de 18 KiB por token (Inkling 2 Mini con KV FP8) a 2,25 KiB por token, una reduccion de 8,0x. Las capas de ventana deslizante conservan su buffer fijo de 1.024 tokens, cuyo tamano no crece con el contexto. No se evicta, poda ni aplica ventana al resto de tokens: todos permanecen en cache.

Los pesos de expertos mantienen el formato NVFP4/MXFP8 original y no se han recuantizado. El checkpoint incluye el modelo de lenguaje, el codificador de vision y los pesos de atencion comprimida en un unico safetensors de 20,24 GB, mas un modelo borrador DSpark de 0,64 GB para decodificacion especulativa. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos no estan disponibles. La innovacion tecnica destacable es el esquema de compresion de KV que permite contexto de 1M en una GPU consumer de 24 GB con prefill estable.

## Capacidades

- Generacion de texto conversacional y razonamiento multimodal (entrada de imagen y texto).
- Procesamiento de contexto largo de hasta 1.048.576 tokens con recuperacion tipo needle verificada entre 250K y 1M tokens (12/12).
- Razonamiento matematico (GSM8K 96,74%) y conocimiento general (MMLU 79,00%).
- Comprension multimodal evaluada en MMMU Pro (64,34%).
- Decodificacion especulativa mediante el modelo borrador DSpark incluido en el repositorio.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo de razonamiento con etiquetas think.
- Idiomas soportados: no disponible.

## Casos de uso

- Analisis de repositorios y documentacion extensa: con 1M tokens de contexto y prefill estable a ~6.000 tokens/s, el modelo puede ingerir codebases completos o manuales tecnicos en una sola pasada sin chunking ni recuperacion externa, manteniendo todos los tokens en cache.
- Revision de contratos y expedientes legales largos: la ventana de 1M tokens permite cargar conjuntos de documentos completos y hacer preguntas de recuperacion exacta, con needle retrieval verificado hasta 1M tokens.
- Atencion al cliente con historial prolongado: conversaciones multi-turno con contexto de cientos de miles de tokens caben en una RTX 3090 (1,94M tokens de capacidad KV), lo que evita perder informacion de interacciones previas.
- Procesamiento de imagenes con contexto textual asociado: el pipeline image-text-to-text permite combinar capturas, diagramas o documentos escaneados con texto largo en una misma peticion.
- Generacion asistida en pipelines con decodificacion especulativa: el borrador DSpark acelera la generacion en despliegues vLLM con parches de INTERPRETIC, adecuado para entornos de inferencia de baja latencia en GPU unica.
- Evaluacion e investigacion de mecanismos de KV comprimido: el checkpoint sirve como referencia reproducible para estudiar el equilibrio entre compresion de cache, velocidad de prefill y precision en tareas de contexto largo.
- Despliegue en estaciones de trabajo con GPU consumer: al caber un contexto de 1M en 24 GB, es viable ejecutar tareas de contexto largo en hardware no de datacenter, incluida la variante GGUF en GPUs de 12 GB y 16 GB.

## Benchmarks y rendimiento

Resultados publicados en la model card, con el mismo protocolo para ambos modelos (`temperature=1.0`, `top_p=0.95`, DSpark activado):

| Benchmark | N | Inkling 2 Mini | GALA-8-NVFP4 |
|---|---:|---:|---:|
| GSM8K | 1.319 | 96,44% | 96,74% |
| MMLU (500 muestras) | 500 | 78,40% | 79,00% |
| CTI-MCQ | 500 | 72,00% | 73,60% |
| MMMU Pro (estandar, 10 opciones) | 1.730 | 65,72% | 64,34% |
| Needle retrieval, 250K-1M tokens | 12 | 12/12 | 12/12 |

Rendimiento de prefill en una RTX 3090 (24 GB) con vLLM:

| Longitud de prompt | Inkling 2 Mini | GALA-8-NVFP4 | Aceleracion |
|---|---:|---:|---:|
| 128K | 28,5 s (4.596 tok/s) | 20,4 s (6.420 tok/s) | 1,40x |
| 256K | 79,3 s (3.306 tok/s) | 41,6 s (6.310 tok/s) | 1,91x |
| 512K | no cabe | 85,5 s (6.129 tok/s) | - |
| 983K | no cabe | 167,0 s (5.885 tok/s) | - |

Capacidad de KV en una RTX 3090: 340.277 tokens para Inkling 2 Mini frente a 1.939.562 tokens para GALA-8-NVFP4; contexto maximo que cabe, unos 340K frente a 1.048.576 tokens.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 20,9 GB (20,24 GB de safetensors principal + 0,64 GB del borrador DSpark). En una RTX 3090 de 24 GB el checkpoint completo con contexto de 1M cabe, segun los datos de la model card.
- GPU recomendadas: RTX 3090 (24 GB) es la GPU de referencia en las mediciones publicadas; no se aportan datos para A100, H100 ni otras GPUs de datacenter.
- GPU consumer: si, en RTX 3090 de 24 GB con vLLM parcheado. La variante GALA-8-GGUF esta pensada para GPUs de 12 GB y 16 GB con llama.cpp parcheado.
- Opciones de despliegue: vLLM con los parches de INTERPRETIC AI para el layout de KV (obligatorio; vLLM estandar no carga el checkpoint). llama.cpp y MLX estandar no son compatibles con este checkpoint; para llama.cpp debe usarse GALA-8-GGUF con su parche.
- Latencia y throughput: prefill de ~6.000 tokens/s en RTX 3090 con vLLM, estable entre 128K y 983K tokens (6.420, 6.310, 6.129 y 5.885 tokens/s respectivamente). No se publican cifras de decodificacion.

## Comparativa con modelos similares

| Modelo | Contexto | KV por token (atencion completa) | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Inkling 2 Mini (FP8 KV) | 1M nominal, ~340K en RTX 3090 | 18 KiB | Apache 2.0 | safetensors, vLLM estandar |
| GALA-6-NVFP4 | 1M | 2,75 KiB | Apache 2.0 | safetensors, vLLM parcheado |
| GALA-8-NVFP4 | 1.048.576 | 2,25 KiB | Apache 2.0 | safetensors, vLLM parcheado |
| GALA-8-GGUF | no disponible | no disponible | Apache 2.0 | GGUF, llama.cpp parcheado |

Frente a Inkling 2 Mini, GALA-8 reduce el KV 8,0x, multiplica por 5,7 la capacidad de tokens en cache en una RTX 3090 y mantiene o mejora la precision en GSM8K, MMLU y CTI-MCQ, con una ligera bajada en MMMU Pro (64,34% frente a 65,72%). Frente a GALA-6, la reduccion de KV pasa de 6,55x a 8,0x. No se dispone de datos de parametros totales ni activos para comparar tamanos.

## Limitaciones y advertencias

- Requiere parches propios de vLLM para el layout de KV; vLLM estandar, llama.cpp y MLX no pueden cargar este checkpoint. Los parches de vLLM se anuncian en github.com/INTERPRETIC, pero la model card indica que se publicaran, sin confirmar disponibilidad actual.
- La variante GGUF con parche de llama.cpp es la via indicada para ejecutar hoy en 12 GB o 16 GB.
- Ligera perdida de precision en MMMU Pro respecto al modelo base (64,34% frente a 65,72%).
- Riesgo de alucinacion no cuantificado en la informacion disponible; como modelo generativo de contexto largo, conviene validar respuestas en tareas de recuperacion.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue.
- Sesgos conocidos no documentados en la model card.
- Licencia Apache 2.0, pero sujeta a la politica de uso aceptable de Thinking Machines Lab enlazada en la model card.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Sin datos publicados de latencia de decodificacion ni de throughput de generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/GALA-8-NVFP4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante GGUF: https://huggingface.co/InterpreticAI/GALA-8-GGUF
- Edicion anterior GALA-6: https://huggingface.co/InterpreticAI/GALA-6-NVFP4
- Repositorio de parches vLLM: https://github.com/INTERPRETIC
- Parche llama.cpp para GALA-8: https://github.com/INTERPRETIC/gala-8-llama.cpp
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Sitio de INTERPRETIC AI: https://interpretic.ai
