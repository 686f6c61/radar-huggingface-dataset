# litert-community/Zipformer-medium-CR-CTC-LiteRT

## Resumen

Zipformer-medium-CR-CTC-LiteRT es un modelo de reconocimiento automatico del habla (ASR) en ingles, empaquetado en formato LiteRT (.tflite) para ejecucion en dispositivos moviles y de borde. Lo publica la comunidad litert-community a partir del checkpoint oficial de la receta LibriSpeech de icefall (k2), concretamente `Zengwei/icefall-asr-librispeech-zipformer-medium-cr-ctc-20241018`, convertido para que todos los operadores del grafo sean compatibles con la GPU de LiteRT (ML Drift), sin fallback a CPU y sin FFT interna.

El modelo emplea la arquitectura Zipformer2 (familia k2/icefall, paper arXiv:2310.11230) con cabecera CTC y decodificacion greedy sobre un vocabulario BPE de 500 tokens. Con 64 millones de parametros y 132 MB en fp16, alcanza un WER de 2,12 en test-clean y 4,62 en test-other de LibriSpeech con decodificacion greedy, lo que lo situa en un punto de equilibrio muy competitivo entre tamano y precision para inferencia en el dispositivo.

Su relevancia actual radica en que demuestra ASR de calidad investigacion ejecutandose integramente en GPU movil: una ventana fija de 16 segundos se transcribe en 156 ms en un Pixel 8a (RTF aproximado de 0,01), y el repo incluye las tres variantes CR-CTC (small, medium, large) con firmas de entrada/salida identicas, de modo que son intercambiables sin cambios en la aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 (k2/icefall) con Conv2dSubsampling y cabecera CTC lineal |
| Parametros totales | 64 M (variante medium) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana fija de 16 s de audio (fbank [1, 1600, 80]); salida CTC de 398 frames a 25 Hz |
| Tipos de cuantizacion | fp16 (unico formato publicado en el repo) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (.tflite) para LiteRT CompiledModel GPU; vocabulario en tokens.txt y bpe.model |
| Entrada | fbank kaldi de 80 mel [1, 1600, 80] mas 4 sesgos de mascara aditivos [1,796], [1,398], [1,199], [1,100] |
| Salida | logits CTC crudos [1, 398, 500] a 25 Hz, blank id 0 |
| Frecuencia de muestreo | 16 kHz mono, PCM en rango [-1, 1] float |
| Tamano del repo | 0,5 GB |
| Variantes incluidas | small (23 M, 46 MB, WER 2,57/5,95), medium (64 M, 132 MB, WER 2,12/4,62), large (148 M, 298 MB, WER 2,03/4,37) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zipformer de icefall: un encoder con subsampling convolucional (Conv2dSubsampling) seguido de seis stacks Zipformer2 que operan a tasas de frame internas decrecientes (50 Hz, 25 Hz y subdivisiones posteriores), combinando atencion con convoluciones y mecanismos de downsampling por etapas. Sobre la representacion del encoder se aplica una capa lineal que proyecta a logits CTC sobre un vocabulario BPE de 500 tokens. La innovacion CR-CTC (consistency-regularized CTC) del checkpoint base anade regularizacion de consistencia entre augmentaciones durante el entrenamiento, lo que mejora la robustez de la decodificacion greedy.

El entrenamiento se realizo con la receta oficial de LibriSpeech de icefall sobre el corpus LibriSpeech (960 horas de audio en ingles leido), con decodificacion greedy CTC como referencia de evaluacion. La conversion a LiteRT reorganiza el grafo para eliminar operadores no soportados por la GPU: el log_softmax se traslada al host (el argmax greedy no se ve afectado), el enmascaramiento de padding se pliega dentro del grafo como sesgos de atencion aditivos (0 para frame real, -1000 para padding) a cada tasa de frame interna, y no queda ninguna FFT dentro del modelo. El fbank kaldi se calcula en el host con `torchaudio.compliance.kaldi.fbank` con dither=0, snip_edges=False y high_freq=-400.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre audio de 16 kHz mono, con ventana fija de 16 segundos.
- Decodificacion CTC greedy con detokenizacion BPE integrada en el host (vocabulario de 500 tokens, marcador de palabra ▁).
- Ejecucion integra en GPU via LiteRT CompiledModel (ML Drift), sin fallback a CPU en el grafo.
- Interoperabilidad entre variantes: small, medium y large comparten firmas de entrada/salida identicas y son intercambiables en la misma aplicacion.
- Soporte de enmascaramiento de padding para audio mas corto de 16 segundos, mediante sesgos aditivos por tasa de frame.
- Despliegue en Android (Kotlin, CompiledModel), Python (ai_edge_litert Interpreter) y navegador (LiteRT.js con WebGPU).
- No soporta tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento; es exclusivamente un modelo ASR.

## Casos de uso

- Subtitulado en tiempo real en Android: con RTF aproximado de 0,01 en un Pixel 8a (156 ms para una ventana de 16 s), el modelo permite transcribir audio de microfono por ventanas deslizantes y mostrar subtitulos con latencia inferior a 200 ms.
- Dictado por voz offline en aplicaciones moviles: al ejecutarse integramente en la GPU del dispositivo, no requiere conexion ni envio de audio a servidores, lo que simplifica el cumplimiento de privacidad.
- Transcripcion de notas de voz y reuniones en el borde: la ventana fija de 16 s encaja con la segmentacion natural de intervenciones cortas; el padding con log(1e-10) permite procesar fragmentos mas breves sin reentrenamiento.
- Procesamiento por lotes en Raspberry Pi 5: con 763 ms p50 en CPU/XNNPACK a 4 hilos, es viable para transcripcion diferida de archivos en dispositivos de bajo consumo.
- Transcripcion en navegador sin backend: LiteRT.js con WebGPU sobre Chromium permite 25,2 ms p50 en un M4 Max, habilitando aplicaciones web de dictado que no salen del cliente.
- Preprocesado de pipelines de voz en servidores: el modelo puede actuar como primer paso de ASR en sistemas de analitica de llamadas o moderacion de audio, con la variante large (WER 2,03/4,37) cuando la precision prima sobre el coste.
- Prototipado de investigacion en ASR: las tres variantes con interfaz comun facilitan experimentos de compromiso precision/latencia sin reescribir el codigo de integracion.

## Benchmarks y rendimiento

Resultados publicados en la model card (WER sobre LibriSpeech con decodificacion greedy CTC):

| Variante | Parametros | Tamano | WER test-clean | WER test-other | Pixel 8a, ventana 16 s |
|---|---|---|---|---|---|
| zipformer_ctc_small_fp16 | 23 M | 46 MB | 2,57 | 5,95 | 124 ms |
| zipformer_ctc_fp16 (medium) | 64 M | 132 MB | 2,12 | 4,62 | 156 ms |
| zipformer_ctc_large_fp16 | 148 M | 298 MB | 2,03 | 4,37 | 220 ms |

Latencia medida en otros dispositivos (edge-compat):

| Entorno | Variante | Latencia p50 |
|---|---|---|
| Raspberry Pi 5, LiteRT 2.2.0.dev20260804, CPU/XNNPACK, 4 hilos | medium | 763 ms |
| Raspberry Pi 5, mismo entorno | large | 1055 ms |
| Raspberry Pi 5, mismo entorno | small | 606 ms |
| Chromium 151 en M4 Max, LiteRT.js 2.5.3, WebGPU | medium | 25,2 ms |
| Chromium 151 en M4 Max, LiteRT.js 2.5.3, WebGPU | large | 41,2 ms |
| Chromium 151 en M4 Max, LiteRT.js 2.5.3, WebGPU | small | 14,1 ms |

Nota: la model card advierte que la salida en WebGPU difiere de la de CPU (diferencia relativa maxima de 8,1e+04 para medium, 2,7e+04 para large y 1,1e+04 para small), un caveat relevante para produccion. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) por tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada: 132 MB de pesos en fp16 para la variante medium; el grafo completo con buffers intermedios requiere un presupuesto adicional no especificado en la informacion disponible.
- GPU moviles: Pixel 8a validado (156 ms para 16 s de audio, unos 19 ms de encolado).
- GPU de escritorio: funciona en Apple M4 Max via WebGPU en navegador (25,2 ms p50); no se han publicado mediciones en A100, H100 ni RTX 4090.
- CPU: Raspberry Pi 5 con XNNPACK a 4 hilos (763 ms p50 para medium); cabe en cualquier CPU moderna, aunque no se detallan requisitos minimos.
- Cabe en GPU consumer: si, dado el tamano de 132 MB, aunque las pruebas publicadas se centran en GPU movil, WebGPU en navegador y CPU de borde.
- Opciones de despliegue: LiteRT CompiledModel con acelerador GPU en Android (Kotlin), ai_edge_litert Interpreter en Python, LiteRT.js 2.5.3 con WebGPU en navegador y CPU/XNNPACK. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Throughput y latencia: RTF aproximado de 0,01 en Pixel 8a GPU; 14,1 a 41,2 ms p50 en WebGPU sobre M4 Max segun variante; 606 a 1055 ms p50 en Raspberry Pi 5 CPU segun variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech (clean/other) | Licencia | Formato |
|---|---|---|---|---|---|
| Zipformer-medium-CR-CTC-LiteRT (este) | 64 M | ventana 16 s | 2,12 / 4,62 | Apache 2.0 | TFLite (LiteRT GPU) |
| Zipformer-large-CR-CTC-LiteRT (misma familia) | 148 M | ventana 16 s | 2,03 / 4,37 | Apache 2.0 | TFLite (LiteRT GPU) |
| Zipformer-small-CR-CTC-LiteRT (misma familia) | 23 M | ventana 16 s | 2,57 / 5,95 | Apache 2.0 | TFLite (LiteRT GPU) |
| Whisper (variantes de tamano pequeno/medio) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de benchmarks de modelos alternativos de otras familias, por lo que la comparativa cuantitativa con Whisper, wav2vec2 u otros sistemas ASR queda como no disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha entrenado ni evaluado en otros idiomas.
- Ventana fija de 16 segundos: audio mas largo debe segmentarse externamente y audio mas corto se rellena con frames log(1e-10), lo que introduce coste constante por invocacion.
- El preprocesado fbank debe replicarse exactamente en el host (dither=0, snip_edges=False, high_freq=-400, waveform en [-1, 1] float); escalar a rango int16 degrada la transcripcion.
- La salida en WebGPU difiere de la de CPU (diferencias relativas maximas de hasta 8,1e+04 en medium), lo que puede alterar transcripciones en produccion si se cambia de backend.
- Riesgo de alucinacion y errores en audio con ruido, acentos no nativos o dominio distinto de LibriSpeech (lectura limpia), no cuantificado en la informacion disponible.
- Sesgos demograficos y de acento no documentados en la model card; el corpus LibriSpeech tiene una distribucion conocida de hablantes de ingles estadounidense.
- Solo se publica cuantizacion fp16; no hay versiones int8 ni GGUF en el repo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los ficheros de vocabulario deben conservar los avisos de atribucion correspondientes.
- El repo tiene 136 descargas y 1 like, con actualizacion reciente; no hay evidencia de validacion extensa en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Zipformer-medium-CR-CTC-LiteRT
- Modelo base: https://huggingface.co/Zengwei/icefall-asr-librispeech-zipformer-medium-cr-ctc-20241018
- Paper de Zipformer: https://arxiv.org/abs/2310.11230
- Registro de mediciones edge-compat (medium): https://github.com/john-rocky/edge-compat/blob/main/cards/zipformer-medium-cr-ctc__zipformer_ctc_fp16/CARD.md
- Registro de mediciones edge-compat (large): https://github.com/john-rocky/edge-compat/blob/main/cards/zipformer-medium-cr-ctc__zipformer_ctc_large_fp16/CARD.md
- Registro de mediciones edge-compat (small): https://github.com/john-rocky/edge-compat/blob/main/cards/zipformer-medium-cr-ctc__zipformer_ctc_small_fp16/CARD.md
