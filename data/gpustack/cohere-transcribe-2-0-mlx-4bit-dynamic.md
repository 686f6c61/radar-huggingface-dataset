# gpustack/Cohere-Transcribe-2.0-MLX-4bit-dynamic

## Resumen

`gpustack/Cohere-Transcribe-2.0-MLX-4bit-dynamic` es una cuantizacion dinamica de precision mixta de 4 bits del modelo de reconocimiento automatico del habla `CohereLabs/cohere-transcribe-2.0` (arquitectura `cohere_asr_v2`), publicada por GPUStack en formato MLX para Apple Silicon. El objetivo es ofrecer una version del modelo base que pueda ejecutarse de forma local en Macs con chip Apple, reduciendo el peso de los pesos a aproximadamente 1,38 GiB en un unico shard de safetensors.

La cuantizacion emplea empaquetado afín estandar de MLX (`group_size = 64`, metodo `rtn`) con cabeceras alineadas a 64 bytes y sobrescrituras de precision por modulo en `config.json`: las proyecciones de atencion y MLP se mantienen en 8 bits, las convoluciones y proyecciones auxiliares en 6 bits, y el resto de proyecciones cuantificadas en 4 bits, mientras que normas, featurizador, `pre_encode`, `depthwise_conv`, `batch_norm`, `aux_ctc`, `token_embedding` y `encoder_bridge` se conservan en BF16.

Su relevancia actual radica en que permite desplegar ASR de Cohere en hardware de consumo Apple con un motor nativo (Genie) que expone endpoints compatibles con la API de OpenAI (`/v1/audio/transcriptions` y `/v1/audio/alignments`), incluyendo marcas de tiempo a nivel de palabra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_asr_v2` (modelo ASR con encoder, bridge y decoder; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit dinamica de precision mixta (Q4G64 base, Q6G64 y Q8G64 por modulo, BF16 preservado), `group_size = 64`, metodo `rtn` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 1 shard, cabeceras alineadas a 64 bytes) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base `CohereLabs/cohere-transcribe-2.0`, identificado con la arquitectura `cohere_asr_v2`. La model card del checkpoint cuantizado no detalla la arquitectura interna del modelo original (numero de capas, dimensiones, mecanismo de atencion, ni si combina encoder CTC con decoder autoregresivo), aunque la presencia de modulos como `encoder.pre_encode.*`, `pointwise_conv1`, `pointwise_conv2`, `depthwise_conv`, `batch_norm`, `encoder_bridge` y `aux_ctc.*` indica un diseno de tipo encoder-convolucional con bridge hacia un decoder y una cabeza CTC auxiliar.

No se dispone de informacion sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, horas de audio, tecnicas de alineacion o ajuste fino. Tampoco se documenta si hubo entrenamiento multilingue ni que idiomas cubre. La innovacion tecnica destacable de este checkpoint concreto es la cuantizacion dinamica de precision mixta por modulo: se preservan en BF16 las capas sensibles (normas, featurizador, convoluciones depthwise, embeddings y bridge) y se asignan 8, 6 o 4 bits segun el tipo de proyeccion, con 88 sobrescrituras a 8 bits y 288 a 6 bits sobre la base de 4 bits.

## Capacidades

- Reconocimiento automatico del habla (ASR) a partir de audio, con pipeline `automatic-speech-recognition`.
- Marcas de tiempo a nivel de palabra mediante el endpoint `/v1/audio/alignments` (encoder-only) y la opcion `--timestamps word` de Genie.
- Salida en formato `verbose_json` con granularidad de marcas de tiempo configurable.
- Exposicion como servicio compatible con la API de OpenAI (`POST /v1/audio/transcriptions`).
- Ejecucion nativa en Apple Silicon mediante MLX y el motor Genie, con kernels Metal / Metal 4 enrutados por hardware.
- Ingesta de audio en Rust puro dentro de Genie (no es una capacidad del modelo en si, sino del runtime recomendado).
- No se documentan capacidades de traduccion, diarizacion de hablantes, tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Transcripcion local en Mac: un desarrollador puede transcribir grabaciones de reuniones o notas de voz sin enviar audio a la nube, ejecutando `genie transcribe` sobre ficheros WAV con pesos de ~1,38 GiB en un unico shard.
- Servicio de transcripcion autoalojado compatible con OpenAI: al exponer `POST /v1/audio/transcriptions`, cualquier cliente que ya hable con la API de Whisper puede redirigirse a Genie cambiando la URL base, sin reescribir integraciones.
- Generacion de subtitulos con marcas de tiempo por palabra: el endpoint `/v1/audio/alignments` y `timestamp_granularities[]=word` permiten construir ficheros de subtitulos sincronizados para video o podcasts.
- Procesado por lotes en estaciones de trabajo Apple: `genie start` en segundo plano con `genie ps` y `genie logs -f` facilita dejar el servicio corriendo y alimentarlo desde scripts de transcripcion masiva.
- Prototipado de pipelines de voz en local: investigadores que necesitan iterar sobre ASR sin coste de API ni dependencia de conectividad pueden usar el checkpoint con MLX directamente en Python.
- Integracion en herramientas de accesibilidad o toma de notas: transcripcion en tiempo casi real en el propio portatil para dictado o actas, aprovechando que el modelo cabe holgadamente en memoria unificada de un Mac moderno.
- Evaluacion comparativa de cuantizaciones: al ser una variante 4-bit dinamica del modelo base, sirve para medir la perdida de calidad frente al checkpoint original en tareas concretas de transcripcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1,38 GiB de pesos en 4 bits dinamicos (1 shard de 1,5 GB de tamano de repo); el pico real de memoria depende de la longitud del audio y del runtime, dato no disponible.
- GPU recomendadas: Apple Silicon exclusivamente (MLX). La model card indica macOS 14.0+ compatible y macOS 26.0+ recomendado; no se especifica un chip minimo (M1, M2, M3, M4).
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon; no es ejecutable en GPUs NVIDIA o AMD con este formato.
- Opciones de despliegue: Genie (`npm install -g --ignore-scripts @gpustack/genie`), con subcomandos `serve`, `start`, `ps`, `logs`, `stop` y `transcribe`; tambien uso directo con la libreria `mlx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requisitos adicionales del runtime: Node.js 18+ para instalar Genie.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base (parametros, contexto, idiomas) que permitan una comparativa cuantitativa fiable con alternativas como Whisper o Parakeet. La unica comparacion documentada es frente al propio modelo original:

| Modelo | Formato | Cuantizacion | Tamano de pesos | Licencia | Hardware |
|---|---|---|---|---|---|
| gpustack/Cohere-Transcribe-2.0-MLX-4bit-dynamic | MLX safetensors | 4-bit dinamica mixta (Q4/Q6/Q8 + BF16) | ~1,38 GiB | apache-2.0 | Apple Silicon |
| CohereLabs/cohere-transcribe-2.0 | no disponible | sin cuantizar | no disponible | apache-2.0 | no disponible |

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a CPU x86 sin reconvertir.
- La cuantizacion a 4 bits introduce perdida de precision potencialmente medible en audio ruidoso o con acentos; no se han publicado evaluaciones de calidad (WER) de esta variante.
- La model card no documenta idiomas soportados, por lo que no se puede asumir cobertura multilingue ni un rendimiento concreto en castellano.
- No se documentan sesgos del modelo base ni tasas de alucinacion en transcripcion.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y sin validacion comunitaria.
- El modelo base es `apache-2.0`, lo que permite uso comercial, pero conviene verificar las condiciones del modelo original antes de desplegar en produccion.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano real de los pesos ni el consumo de memoria.
- El runtime recomendado (Genie) requiere Node.js 18+ y macOS 14.0+; versiones antiguas de macOS no estan soportadas.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Cohere-Transcribe-2.0-MLX-4bit-dynamic
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Motor Genie: https://github.com/gpustack/genie
