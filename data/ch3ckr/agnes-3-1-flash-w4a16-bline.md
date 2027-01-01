# ch3ckr/Agnes-3.1-Flash-W4A16-BLine

## Resumen

Agnes 3.1 Flash W4A16 B-Line Edition es una cuantización experimental del modelo multimodal Agnes-AI/Agnes-3.1-Flash, publicada por el usuario ch3ckr. Se trata de un checkpoint nativo para el motor de inferencia B-Line/Xenithium, optimizado específicamente para ejecutarse en una única GPU Intel Arc Pro B70 de 32 GB. No es un GGUF, ni un GPTQ/AWQ convencional, ni un checkpoint estándar de Transformers, lo que limita su portabilidad a otros ecosistemas de despliegue.

El modelo subyacente es un transformer de arquitectura MoE (Mixture of Experts) con 48 capas de decodificador y 256 expertos enrutados por capa, lo que suma 12.288 expertos en total. La cuantización aplica RTN INT4 con grupo de tamaño 128 a los expertos enrutados, mantiene las activaciones de los expertos en BF16 y cuantiza los embeddings PLE a INT8. El repositorio ocupa 50 GB e incluye el checkpoint cuantizado, dos drafters para decodificación especulativa (MTP nativo y una adaptación de DFlash2) y los informes de benchmarks medidos.

Su relevancia ahora es doble: por un lado, demuestra que es posible servir un modelo MoE multimodal con contexto de 262.144 tokens en una GPU de consumo profesional de 32 GB manteniendo todos los expertos residentes en memoria; por otro, documenta de forma reproducible el rendimiento de decodificación especulativa sobre hardware Intel Arc, un nicho con escasa literatura técnica pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas de decodificador, 256 expertos enrutados por capa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuración probada; el límite completo del modelo base no está validado) |
| Tipos de cuantizacion | INT4 RTN (grupo 128) en expertos enrutados, BF16 en activaciones de expertos, INT8 en embeddings PLE, INT8 en KV cache |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors nativo de B-Line/Xenithium (no compatible con GGUF, GPTQ, AWQ ni Transformers estándar) |

## Arquitectura y entrenamiento

El modelo base Agnes-3.1-Flash emplea una arquitectura MoE con 48 capas de decodificador y 256 expertos enrutados por capa, lo que da un total de 12.288 expertos. La cuantización de ch3ckr aplica RTN INT4 con grupo de tamaño 128 a los pesos de los expertos enrutados, mantiene las activaciones de los expertos en BF16 y cuantiza los embeddings PLE a INT8. La KV cache durante las pruebas se configuró en INT8. Todos los expertos enrutados permanecen residentes en la memoria de la GPU, lo que evita el offloading a RAM del host y permite decodificación rápida incluso con contexto largo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable de esta publicación es la adaptación experimental del drafter DFlash2: los pesos originales provienen de RadixArk/Qwen4-35B-A3B-Dflash2 y no se reentrenaron; únicamente se modificaron las capas de características objetivo de [19, 23, 27, 31, 35] a [27, 31, 35, 39, 43]. El drafter adaptado superó la suite de validación funcional local del autor, aunque esto no establece equivalencia en todas las cargas de trabajo.

## Capacidades

- Generación de texto multimodal (pipeline image-text-to-text): el modelo acepta entradas de imagen y texto.
- Razonamiento con esfuerzo seleccionable: el autor indica que el modelo soporta "selectable reasoning effort".
- Tool calling nativo y salida estructurada: la model card reporta 6/6 en tool calling y 3/3 en esquema JSON en la validación funcional.
- Decodificación especulativa: incluye drafter MTP nativo (profundidad 3) y drafter DFlash2 adaptado experimentalmente.
- Contexto largo: configuración probada de 262.144 tokens con recuperación de aguja (needle retrieval) 3/3.
- Capacidades de visión: probadas por separado en cargas de trabajo agénticas con herramientas de navegador; con visión activada se desactivan los grafos SYCL del motor.
- Repetibilidad: 6/6 en la suite de validación funcional local.

## Casos de uso

- Servicio de inferencia de texto de alto throughput en hardware Intel Arc: el modelo alcanza 324 tokens/s ponderados en decodificación y 452 tokens/s en cargas JSON sobre una única Arc Pro B70 de 32 GB, adecuado para entornos con GPU Intel donde no hay acceso a CUDA.
- Razonamiento sobre documentos largos: con 262.144 tokens de contexto probados y 5.678 tokens/s de prefill a 242.476 tokens, el modelo puede procesar contratos, informes o bases de código extensas en una sola pasada sin fragmentación.
- Agentes con tool calling y salida JSON estructurada: el modelo pasa 6/6 en tool calling y 3/3 en esquema JSON, lo que lo hace apto para pipelines de agentes que requieren respuestas parseables y llamadas a funciones.
- Generación de código en producción: el benchmark de categoría Code alcanza 362 tokens/s, el segundo más alto de la suite, adecuado para autocompletado y generación de código en entornos con latencia sensible.
- Razonamiento matemático: la categoría Math alcanza 410 tokens/s, útil para tutores o asistentes de resolución paso a paso donde el throughput importa.
- Procesamiento multimodal con herramientas de navegador: el autor probó cargas agénticas reales con visión activada, incluyendo herramientas de navegador, lo que permite automatización de tareas web con comprensión visual.
- Edición y resumen de texto: las categorías Edit (393 tokens/s) y Summary (263 tokens/s) hacen viable el uso en pipelines de reescritura y condensación de documentos.

## Benchmarks y rendimiento

Los benchmarks publicados son mediciones de rendimiento del motor B-Line sobre una Intel Arc Pro B70 32 GB con Core i9-12900K, 128 GB de RAM, TP1 y un único slot de inferencia. No son benchmarks de capacidad del modelo (MMLU, HumanEval, GSM8K); son métricas de throughput y validación funcional.

Comparativa de decodificación especulativa:

| Configuración | Decode mix (tok/s) | Agentic mix (tok/s) |
|---|---:|---:|
| Sin especulación | 119 | 119 |
| MTP nativo, profundidad 3 | 244 | 242 |
| DFlash2 adaptado | 324 | 291 |

Resultados por categoría con DFlash2 (visión desactivada, grafos SYCL activados):

| Categoría | Tokens/s |
|---|---:|
| Chat | 196 |
| Code | 362 |
| Reasoning | 286 |
| Math | 410 |
| Prose | 166 |
| JSON | 452 |
| Edit | 393 |
| Summary | 263 |

Rendimiento con contexto largo:

| Prueba | Resultado |
|---|---:|
| Prefill 32K | 6.031 tok/s |
| Prefill 242.476 tokens | 5.678 tok/s |
| Decodificación profunda 32K | 190 tok/s |
| Cold TTFT a 242.476 tokens | 42,7 s |

Validación funcional:

| Prueba | Resultado |
|---|---:|
| Calidad de respuesta | 33/34 (97,1%) |
| Tool calling | 6/6 |
| Esquema JSON | 3/3 |
| Recuperación de aguja | 3/3 |
| Repetibilidad | 6/6 |

El autor advierte explícitamente que la suite de validación funcional es pequeña y local, y no debe interpretarse como un benchmark general de inteligencia del modelo.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 50 GB, pero el checkpoint cuantizado con todos los expertos residentes requiere una GPU de 32 GB o superior; el autor lo probó en una Intel Arc Pro B70 de 32 GB con TP1.
- GPU recomendadas: Intel Arc Pro B70 32 GB (la única validada por el autor). No hay datos de ejecución en GPUs NVIDIA ni AMD.
- Cabe en consumer GPU: no hay evidencia de que quepa en GPUs de consumo convencionales de 24 GB o menos, dado el tamaño del repositorio y la necesidad de mantener los 12.288 expertos residentes en GPU.
- Opciones de despliegue: únicamente B-Line/Xenithium, mediante una imagen Docker compatible con el motor. No es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato de pesos.
- Latencia y throughput estimados: 324 tokens/s ponderados en decodificación con DFlash2, 362 tokens/s en código, 452 tokens/s en JSON; cold TTFT de 42,7 s para 242.476 tokens; prefill de 6.031 tokens/s a 32K.
- Host: el autor usó Intel Core i9-12900K con 128 GB de RAM.
- Nota sobre visión: con visión activada en GPU, el motor desactiva los grafos SYCL para evitar un problema de compatibilidad conocido con Level Zero, lo que reduce la velocidad de decodificación de texto.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables dentro de la documentación proporcionada. El formato de pesos es específico de B-Line/Xenithium y no hay datos de otros modelos del mismo tamaño o categoría evaluados en las mismas condiciones. No disponible.

## Limitaciones y advertencias

- Reproducibilidad limitada: el autor indica que las mediciones se tomaron con correcciones locales de compilación del motor B-Line, y que el rendimiento con otras revisiones del motor, drivers de GPU o hardware puede diferir. El motor es experimental y requiere validación en la máquina del usuario.
- Script de ejecución no garantizado: la imagen Docker por defecto referencia una imagen construida localmente, no necesariamente disponible de forma pública.
- Formato propietario: el checkpoint no es compatible con GGUF, GPTQ, AWQ ni Transformers estándar; requiere el motor B-Line.
- Contexto no validado por completo: se probaron 262.144 tokens, pero el límite completo anunciado por el modelo base no ha sido validado con esta cuantización.
- Drafter DFlash2 experimental: los pesos no se reentrenaron, solo se modificaron las capas de características objetivo; el autor advierte que esto no establece equivalencia en todas las cargas de trabajo.
- Visión y rendimiento: con visión activada en GPU se desactivan los grafos SYCL, reduciendo la velocidad de decodificación de texto.
- Ausencia de benchmarks de capacidad: no hay MMLU, HumanEval ni GSM8K; la suite de validación funcional es pequeña (33 pruebas) y el autor advierte que no debe interpretarse como benchmark general de inteligencia.
- Idiomas: no disponibles en la información proporcionada.
- Licencia: Apache 2.0 en el repositorio, con los archivos de licencia originales del modelo base incluidos; conviene verificar las condiciones del modelo base Agnes-AI/Agnes-3.1-Flash antes de uso comercial.
- Peso del repositorio: 50 GB, lo que implica requisitos de almacenamiento y transferencia considerables.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ch3ckr/Agnes-3.1-Flash-W4A16-BLine
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Pesos originales del drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Revisión de código del DFlash2: 162f0a55c9d0649a91eaf7d4514df15f6c5c95c8
