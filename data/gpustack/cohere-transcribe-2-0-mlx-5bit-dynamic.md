# gpustack/Cohere-Transcribe-2.0-MLX-5bit-dynamic

## Resumen

gpustack/Cohere-Transcribe-2.0-MLX-5bit-dynamic es una cuantizacion dinamica de precision mixta en 5 bits, nativa de MLX, del modelo de reconocimiento automatico del habla (ASR) CohereLabs/cohere-transcribe-2.0 (arquitectura interna identificada como `cohere_asr_v2`). Lo publica el usuario gpustack, que mantiene la herramienta Genie, un motor de reconocimiento de voz para Apple Silicon. El objetivo es ofrecer una version del modelo base optimizada para ejecutarse en chips de Apple mediante el framework MLX, reduciendo el peso de los tensores a aproximadamente 1,67 GiB en un unico shard.

La relevancia practica de esta ficha radica en que permite desplegar un sistema ASR de calidad en hardware de consumo Apple Silicon (Mac con macOS 14.0 o superior), con soporte para marcas de tiempo a nivel de palabra y una API compatible con OpenAI (`POST /v1/audio/transcriptions`). Al estar bajo licencia Apache 2.0, es apta para uso comercial sin restricciones significativas, siempre que se respete la atribucion correspondiente.

La informacion disponible no incluye detalles sobre el numero de parametros del modelo base, la longitud de contexto de audio, los idiomas soportados ni resultados de benchmarks. Esta ficha documenta exclusivamente lo que aparece en la model card y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_asr_v2` (modelo base CohereLabs/cohere-transcribe-2.0); cuantizacion MLX affine con `group_size = 64` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5-bit dinamica de precision mixta (preset `q5-dynamic`): 5-bit `Q5G64` en proyecciones base, 8-bit `Q8G64` en 376 modulos con override, BF16 preservado en norms, featurizer, pre_encode, depthwise_conv, batch_norm, aux_ctc, token_embedding y encoder_bridge |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con cabecera alineada a 64 bytes, empaquetado affine MLX (`rtn`, `group_size = 64`), 1 shard, ~1,67 GiB |

## Arquitectura y entrenamiento

El modelo base es CohereLabs/cohere-transcribe-2.0, un sistema de reconocimiento automatico del habla cuya arquitectura interna se identifica como `cohere_asr_v2`. La model card no detalla la arquitectura exacta del encoder o decoder, ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifica si se trata de un transformer puro, un modelo hibrido o una variante con atencion lineal.

La innovacion destacable de este checkpoint concreto es el esquema de cuantizacion: cuantizacion dinamica de precision mixta en 5 bits con `group_size = 64` y metodo `rtn` (round-to-nearest), aplicada sobre MLX. Se preservan en BF16 los modulos sensibles a la precision (norms, featurizer del preprocesador, `encoder.pre_encode`, `depthwise_conv`, `batch_norm`, `aux_ctc`, `token_embedding` y `encoder_bridge`), y se elevan a 8 bits 376 modulos adicionales (`pointwise_conv1`, `pointwise_conv2`, `linear_k`, `linear_out`, `linear_q`, `linear_v` y otros). El resto de proyecciones permanece en 5 bits. Los tensores cuantizados usan empaquetado affine estandar de MLX en safetensors con cabecera alineada a 64 bytes, sin claves de padding virtual, y con overrides de precision por modulo en `config.json`.

## Capacidades

- Reconocimiento automatico del habla (ASR) a partir de audio, con salida de texto.
- Marcas de tiempo a nivel de palabra (`timestamp_granularities[]=word`), segun la model card y la API de Genie.
- Endpoint compatible con OpenAI `POST /v1/audio/transcriptions` con `response_format=verbose_json`.
- Endpoint adicional solo-encoder `POST /v1/audio/alignments` (alineamiento de audio).
- Ejecucion nativa en Apple Silicon mediante MLX, con kernels Metal / Metal 4 enrutados por hardware a traves de Genie.
- Ingesta de audio en Rust puro dentro de Genie (no es una capacidad del modelo en si, sino de la herramienta recomendada).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling, agentes, razonamiento multi-paso, vision, audio generativo o modo thinking: no disponibles; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones y entrevistas en local: el checkpoint (~1,67 GiB) cabe en memoria unificada de un Mac con Apple Silicon y permite transcribir audio con marcas de tiempo por palabra mediante `genie transcribe --timestamps word`, sin enviar datos a la nube.
- Subtitulado y generacion de transcripciones con timestamps: el endpoint `POST /v1/audio/transcriptions` con `response_format=verbose_json` y `timestamp_granularities[]=word` devuelve la informacion necesaria para construir ficheros de subtitulos alineados temporalmente.
- Integracion en pipelines existentes compatibles con OpenAI: al exponer una API equivalente a la de Whisper en OpenAI, se puede sustituir el cliente sin reescribir el codigo de integracion, apuntando a `http://127.0.0.1:8000`.
- Servicio de transcripcion en segundo plano en estaciones de trabajo Mac: `genie start` levanta el servicio en background con gestion de PID, endpoint y logs (`genie ps`, `genie logs -f`, `genie stop`), adecuado para un uso continuado en una maquina de desarrollo.
- Alineamiento de audio con texto existente: el endpoint `POST /v1/audio/alignments` (solo encoder) permite obtener alineamientos entre audio y transcripciones ya disponibles, util en post-procesado de corpus o verificacion de calidad.
- Prototipado de aplicaciones de voz en macOS: al requerir solo Node.js 18+ y un Mac Apple Silicon con macOS 14.0+, es una via de bajo coste para validar productos de voz antes de escalar a infraestructura GPU en la nube.
- Procesamiento por lotes en local: la ejecucion one-shot (`genie transcribe ... sample.wav --timestamps word`) permite encadenar transcripciones en scripts sin levantar un servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 1,67 GiB de pesos en 5-bit dinamico (1 shard). La memoria total necesaria para inferencia (activaciones, buffers de audio, overhead de MLX) no esta cuantificada en la informacion disponible.
- GPU recomendadas: Apple Silicon exclusivamente. La model card indica que el checkpoint es MLX-native y esta pensado para Apple Silicon; no se mencionan GPUs NVIDIA (A100, H100, RTX 4090) ni ROCm.
- Cabe en hardware de consumo: si, en Mac con chip Apple Silicon. No se especifica el minimo de memoria unificada; la model card solo exige macOS 14.0+ (recomendado macOS 26.0+) y Node.js 18+ para Genie.
- Opciones de despliegue: Genie (recomendado, `npm install -g --ignore-scripts @gpustack/genie`), con modos `genie serve`, `genie start` y `genie transcribe`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un checkpoint MLX, las alternativas fuera de MLX no estan soportadas segun la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpustack/Cohere-Transcribe-2.0-MLX-5bit-dynamic | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (MLX, Apple Silicon) |
| CohereLabs/cohere-transcribe-2.0 (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Whisper (variantes de OpenAI) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |

La informacion proporcionada solo permite comparar el checkpoint cuantizado con su modelo base: el primero ocupa ~1,67 GiB en 5-bit dinamico y esta orientado a MLX/Apple Silicon; el segundo es el modelo original sin cuantizar. No hay datos suficientes para comparar con otras familias ASR (Whisper, etc.) en parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al ser un modelo ASR, conviene validar transcripciones en dominios especializados o audio ruidoso, pero no hay datos especificos.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no esta disponible; la longitud maxima de audio por peticion tampoco se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: el checkpoint es MLX-native y esta pensado para Apple Silicon; no se ha validado en GPUs NVIDIA ni en otros runtimes. La model card recomienda Genie como motor, aunque no lo declara obligatorio. La cuantizacion a 5 bits con overrides de 8 bits en 376 modulos puede introducir degradacion respecto al modelo base, pero no se aportan metricas de calidad.
- El recuento de parametros del repositorio figura como no verificado en los metadatos; no se debe inferir tamano de pesos ni VRAM a partir de el. El tamano del repo es 1,8 GB.
- El checkpoint se publico el 2026-12-19 y no registra descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Cohere-Transcribe-2.0-MLX-5bit-dynamic
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Genie (motor recomendado): https://github.com/gpustack/genie
