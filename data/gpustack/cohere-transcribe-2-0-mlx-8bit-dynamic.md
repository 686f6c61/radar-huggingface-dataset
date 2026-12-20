# gpustack/Cohere-Transcribe-2.0-MLX-8bit-dynamic

## Resumen

Cohere-Transcribe-2.0-MLX-8bit-dynamic es una cuantizacion dinamica de 8 bits del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0, publicada por el equipo de gpustack en formato MLX nativo para Apple Silicon. El checkpoint conserva la arquitectura original cohere_asr_v2 y esta pensado para ejecutarse con Genie, un motor de reconocimiento de voz de un solo binario que enruta kernels Metal y expone una API compatible con OpenAI.

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR de la familia Cohere en Macs con Apple Silicon sin necesidad de GPU NVIDIA, reduciendo el peso de los tensores a aproximadamente 2,17 GiB mediante cuantizacion affine con group_size 64. El repositorio ocupa 2,3 GB y se distribuye en un unico shard de safetensors, con licencia Apache 2.0 heredada del modelo base.

Al tratarse de una cuantizacion derivada y no de un modelo entrenado desde cero, las capacidades, el contexto y los idiomas soportados son los del modelo base CohereLabs/cohere-transcribe-2.0, cuyos detalles completos no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | cohere_asr_v2 (modelo base CohereLabs/cohere-transcribe-2.0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit dinamica (preset q8-dynamic, affine, group_size 64, metodo rtn); modulos preservados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 1 shard, ~2,17 GiB de pesos) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo CohereLabs/cohere-transcribe-2.0, identificado en el pipeline como automatic-speech-recognition y con arquitectura cohere_asr_v2. La cuantizacion aplica empaquetado affine estandar de MLX con group_size 64 y metodo rtn (round-to-nearest) sobre las proyecciones cuantificables, mientras que se preservan en BF16 las normas, el preprocesador (preprocessor.featurizer.*), el modulo encoder.pre_encode.*, depthwise_conv, batch_norm, aux_ctc.*, token_embedding y encoder_bridge. Los tensores cuantizados se almacenan en safetensors alineados a cabecera de 64 bytes sin claves de relleno virtual.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas del modelo base mas alla de la propia cuantizacion dinámica de 8 bits aplicada en esta variante.

## Capacidades

- Reconocimiento automatico del habla (ASR) en audio, segun el pipeline_tag automatic-speech-recognition.
- Generacion de transcripciones con marcas de tiempo a nivel de palabra (word-level timestamps) cuando se usa con Genie.
- Endpoint encoder-only de alineaciones (POST /v1/audio/alignments) en Genie, orientado a alinear audio y texto.
- Compatibilidad con la API OpenAI POST /v1/audio/transcriptions, incluyendo response_format=verbose_json y timestamp_granularities[]=word.
- Ejecucion nativa en Apple Silicon mediante MLX y kernels Metal / Metal 4 enrutados por hardware.
- Ingesta de audio en Rust puro (pure-Rust audio ingress) a traves de Genie.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling, agentes, vision, audio de salida o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones en local en un Mac con Apple Silicon: el checkpoint de 8 bits (~2,17 GiB) permite servir el modelo con `genie serve` y transcribir audio sin enviar datos a la nube, con marcas de tiempo por palabra utiles para actas y busquedas.
- Subtitulado y generacion de SRT/VTT: usando `genie transcribe --timestamps word` se obtienen timestamps a nivel de palabra que se pueden convertir directamente en subtitulos sincronizados.
- Integracion en pipelines existentes compatibles con OpenAI: el endpoint POST /v1/audio/transcriptions con response_format=verbose_json permite sustituir llamadas a la API de OpenAI Whisper por un servicio local sin cambiar el codigo cliente.
- Alineacion forzada de transcripciones: el endpoint encoder-only POST /v1/audio/alignments de Genie sirve para alinear texto conocido con audio, util en verificacion de locuciones o en la sincronizacion de guiones.
- Prototipado de asistentes de voz en macOS: al ejecutarse como servicio en segundo plano (`genie start`) con API HTTP local, se puede conectar a aplicaciones de escritorio o agentes que necesiten ASR de baja latencia en el propio equipo.
- Evaluacion de modelos ASR en investigacion: al ser una cuantizacion de 8 bits del modelo base, permite medir la degradacion introducida por la cuantizacion frente al checkpoint original en tareas de transcripcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: aproximadamente 2,17 GiB de pesos en 8 bits, mas overhead de runtime MLX y buffers de audio; el repo completo ocupa 2,3 GB.
- GPU recomendadas: Apple Silicon exclusivamente (MLX); no esta pensado para GPU NVIDIA. Requiere macOS 14.0+ compatible, con macOS 26.0+ recomendado.
- Cabe en consumer hardware: si, en cualquier Mac con Apple Silicon con memoria unificada suficiente para 2,17 GiB de pesos mas el overhead del runtime.
- Opciones de despliegue: Genie (recomendado por el autor), instalable via `npm install -g --ignore-scripts @gpustack/genie` o `pnpm add -g --ignore-scripts @gpustack/genie`; requiere Node.js 18+. Modos `genie serve` (primer plano), `genie start`/`stop`/`ps`/`logs` (servicio en segundo plano) y `genie transcribe` (one-shot).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpustack/Cohere-Transcribe-2.0-MLX-8bit-dynamic | no disponible (~2,17 GiB en 8 bits) | no disponible | no disponible | Apache 2.0 | Hugging Face, MLX/Genie |
| CohereLabs/cohere-transcribe-2.0 (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones MLX del mismo modelo base | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa se limita a la relacion con el modelo base.

## Limitaciones y advertencias

- Es una cuantizacion de 8 bits: puede introducir degradacion en la precision de transcripcion frente al modelo base en BF16, especialmente en audio ruidoso o con acentos marcados; no se han publicado mediciones de esta degradacion.
- Exclusivo de Apple Silicon: depende de MLX y de Genie; no es ejecutable en GPU NVIDIA ni en CPU generica con las herramientas recomendadas por el autor.
- Requisitos de entorno: macOS 14.0+ compatible (macOS 26.0+ recomendado) y Node.js 18+ para instalar Genie.
- Idiomas soportados no disponibles: no se puede confirmar la cobertura multilingue a partir de la informacion proporcionada.
- Longitud de contexto no disponible: se desconoce la duracion maxima de audio procesable en una sola peticion.
- Riesgo de alucinacion en ASR: como todo modelo de transcripcion, puede generar texto plausible en segmentos de silencio o audio ininteligible; no hay datos publicados sobre tasas de error.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0 y de Genie antes de desplegar en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Cohere-Transcribe-2.0-MLX-8bit-dynamic
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Genie (motor de reconocimiento de voz para Apple Silicon): https://github.com/gpustack/genie
