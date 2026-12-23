# InterpreticAI/GALA-8-NVFP4

## Resumen

GALA-8-NVFP4 es una edicion de contexto largo del modelo multimodal Inkling 2 Mini, desarrollada y publicada por INTERPRETIC AI sobre el checkpoint base de Thinking Machines Lab. Su principal aportacion es la modificacion del mecanismo de KV cache en las capas de atencion completa, que reduce el consumo de memoria de 18 KiB a 2,25 KiB por token (una reduccion de 8x) sin evictar, podar ni aplicar ventanas a los tokens. El resultado es que un contexto de 1.048.576 tokens requiere 2,25 GiB de KV cache en lugar de 18 GiB, lo que permite ejecutar el millon de tokens en una unica RTX 5090 o incluso en una RTX 3090 de 24 GB.

El modelo es un MoE multimodal con entrada de imagen y texto, cuantizado en NVFP4 y MXFP8, que conserva los pesos expertos originales sin recuantizar. Incluye un modelo borrador DSpark para decodificacion especulativa y mantiene la precision del modelo original en las pruebas oficiales (GSM8K 96,74%, MMLU 79,00%, recuperacion needle 12/12 entre 250K y 1M tokens). Su relevancia actual reside en que habilita inferencia de contexto millonario en GPU de consumo con un throughput de prefill estable en torno a 15.000 tokens/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con atencion completa comprimida y capas de ventana deslizante (base: Inkling 2 Mini) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 para pesos expertos; KV cache comprimida a 2,25 KiB/token |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model-00001-of-00001.safetensors 20,24 GB; mtp.safetensors 0,64 GB) |

## Arquitectura y entrenamiento

GALA-8 parte de Inkling 2 Mini, un modelo MoE multimodal, y sustituye el mecanismo de KV de las capas de atencion completa por una representacion comprimida de 2,25 KiB por token. Las capas de ventana deslizante mantienen su buffer fijo de 1.024 tokens, cuyo tamano no crece con el contexto. El checkpoint conserva los pesos expertos en su formato original NVFP4 / MXFP8 sin recuantizar, y anade un modelo borrador DSpark (mtp.safetensors) para decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable es la compresion del KV cache de las capas de atencion completa, que multiplica por 8 la capacidad efectiva de contexto en GPU: en una RTX 3090 el cache pasa de 340.277 a 1.939.562 tokens, y en una RTX 5090 alcanza 1.747.493 tokens con DSpark activado.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Entrada de imagenes junto con texto en la misma conversacion.
- Contexto largo real de hasta 1.048.576 tokens sin eviccion ni ventanas.
- Recuperacion de informacion en contexto largo: 12/12 en pruebas needle entre 250K y 1M tokens.
- Razonamiento matematico (GSM8K 96,74%) y conocimiento general (MMLU 79,00%).
- Razonamiento multimodal (MMMU Pro 64,34% en configuracion estandar de 10 opciones).
- Decodificacion especulativa mediante el modelo borrador DSpark.
- Conversacion multi-turno (tag conversational).
- Compatibilidad con la API OpenAI a traves de vLLM con los parches de INTERPRETIC.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios y documentacion extensa: el modelo puede procesar prompts de hasta 1M tokens en una sola pasada, lo que permite cargar un codebase completo o cientos de documentos sin fragmentar ni perder contexto entre fragmentos.
- Revision de contratos y expedientes legales: con 2,25 GiB de KV para 1M tokens, se puede mantener un expediente completo en memoria en una RTX 3090 y consultar detalles concretos mediante recuperacion needle, que el modelo resuelve 12/12.
- Atencion al cliente con historial largo: la ventana de 1M tokens permite conservar conversaciones multi-turno de gran extension y documentacion de producto sin truncar, manteniendo coherencia entre turnos.
- Procesamiento de imagenes con contexto textual masivo: al ser image-text-to-text, admite flujos donde se combinan capturas, diagramas o paginas escaneadas con un gran corpus de texto de referencia en la misma peticion.
- Analisis de series temporales o logs de sistema: el prefill estable a ~15.000 tokens/s hasta 1M permite ingerir logs extensos en decenas de segundos (70,8 s para 1M tokens en RTX 5090) y responder preguntas sobre ellos.
- Despliegue en estaciones de trabajo con GPU de consumo: con una RTX 3090 de 24 GB se puede servir un contexto de 983K tokens con prefill de 5.885 tokens/s, habilitando asistentes locales sobre corpus privados sin salida a la nube.
- Evaluacion de modelos y benchmarking interno: el checkpoint sirve como referencia de contexto largo para comparar tecnicas de compresion de KV frente al modelo original con el mismo protocolo (temperature=1.0, top_p=0.95, DSpark on).

## Benchmarks y rendimiento

Resultados de precision en conjuntos de prueba oficiales completos, mismo protocolo para ambos modelos (temperature=1.0, top_p=0.95, DSpark activado):

| Benchmark | N | Inkling 2 Mini | GALA-8 |
|---|---:|---:|---:|
| GSM8K | 1.319 | 96,44% | 96,74% |
| MMLU (500 muestras) | 500 | 78,40% | 79,00% |
| CTI-MCQ | 500 | 72,00% | 73,60% |
| MMMU Pro (estandar, 10 opciones) | 1.730 | 65,72% | 64,34% |
| Needle retrieval, 250K-1M tokens | 12 | 12/12 | 12/12 |

Rendimiento de prefill en una RTX 5090 (32 GB), vLLM, peticion unica sin tokens en cache:

| Longitud de prompt | Inkling 2 Mini | GALA-8 |
|---|---:|---:|
| 4K | 17.089 tok/s | 19.019 tok/s (0,22 s) |
| 32K | 14.516 tok/s | 17.992 tok/s (1,8 s) |
| 128K | 8.396 tok/s | 16.786 tok/s (7,8 s) |
| 512K | no cabe | 15.947 tok/s (32,9 s) |
| 1M | no cabe | 14.824 tok/s (70,8 s) |

Rendimiento de prefill en una RTX 3090 (24 GB):

| Longitud de prompt | Inkling 2 Mini | GALA-8 |
|---|---:|---:|
| 32K | 6.512 tok/s | 5.332 tok/s (6,1 s) |
| 128K | 4.596 tok/s | 6.420 tok/s (20,4 s) |
| 256K | 3.306 tok/s | 6.310 tok/s (41,6 s) |
| 512K | no cabe | 6.129 tok/s (85,5 s) |
| 983K | no cabe | 5.885 tok/s (167,0 s) |

## Requisitos de hardware

- VRAM para pesos: el repositorio ocupa 20,9 GB (20,24 GB el modelo principal y 0,64 GB el borrador DSpark).
- VRAM para KV cache: 2,25 KiB por token; 2,25 GiB para 1M tokens, 0,28 GiB para 128K tokens.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB) para contexto completo de 1M tokens con DSpark; NVIDIA RTX 3090 (24 GB) para hasta 1.048.576 tokens con cache de 1.939.562 tokens.
- GPU de 12 GB / 16 GB: requieren la variante GALA-8-GGUF con el parche de llama.cpp de INTERPRETIC.
- Despliegue: exclusivamente vLLM v0.35.0 con los parches de INTERPRETIC (github.com/INTERPRETIC/gala-8-vllm). vLLM estandar, llama.cpp y MLX no pueden cargar este checkpoint.
- Throughput estimado: ~15.000 tokens/s de prefill en RTX 5090 hasta 1M tokens; ~6.000 tokens/s en RTX 3090 entre 128K y 983K tokens. En nueve prompts de 1.048.575 tokens consecutivos el rendimiento se mantiene entre 14.954 y 14.981 tokens/s.
- Latencia de primer token: 70,8 s para un prompt de 1M tokens en RTX 5090; 167,0 s para 983K en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KV por token | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GALA-8-NVFP4 | no disponible (MoE) | 1.048.576 | 2,25 KiB | Apache 2.0 | Hugging Face, vLLM parcheado |
| Inkling 2 Mini (FP8 KV) | no disponible (MoE) | 262.144 en RTX 5090; ~340K en RTX 3090 | 18 KiB | Apache 2.0 | Hugging Face, vLLM estandar |
| GALA-6 | no disponible (MoE) | no disponible | 2,75 KiB | Apache 2.0 | Hugging Face |
| GALA-8-GGUF | no disponible (MoE) | no disponible | no disponible | Apache 2.0 | Hugging Face, llama.cpp parcheado |

## Limitaciones y advertencias

- Requiere parches especificos de vLLM de INTERPRETIC; no funciona con vLLM estandar, llama.cpp ni MLX. El despliegue en produccion depende de mantener esos parches y la version vLLM v0.35.0.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo conserva el comportamiento del base Inkling 2 Mini.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue sin verificacion.
- Sesgos conocidos no documentados en la informacion proporcionada.
- Licencia Apache 2.0, pero sujeta a la politica de uso aceptable de Thinking Machines Lab, que puede imponer restricciones adicionales al uso comercial.
- La cuantizacion NVFP4/MXFP8 puede degradar ligeramente tareas de percepcion multimodal: MMMU Pro baja de 65,72% a 64,34%.
- El contexto de 1M tokens exige planificacion de memoria: aunque el KV comprimido es de 2,25 GiB, los pesos ocupan ~20,9 GB, por lo que en GPU de 24 GB el margen es ajustado.
- No se dispone de datos sobre tool calling, agentes o soporte de function calling; no asumir su disponibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/GALA-8-NVFP4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante GGUF: https://huggingface.co/InterpreticAI/GALA-8-GGUF
- Edicion anterior GALA-6: https://huggingface.co/InterpreticAI/GALA-6-NVFP4
- Parches vLLM: https://github.com/INTERPRETIC/gala-8-vllm
- Parches llama.cpp: https://github.com/INTERPRETIC/gala-8-llama.cpp
- Mediciones de referencia RTX 5090: https://github.com/mxfp0/Inkling-2-Mini-RTX-5090
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-
