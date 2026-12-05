# mlboydaisuke/whisper-large-v3-turbo-CoreAI-official

## Resumen

Whisper large-v3-turbo Core AI es una conversión del modelo de reconocimiento automático de voz Whisper large-v3-turbo de OpenAI (809 millones de parámetros) al formato `.aimodel` del runtime Core AI de Apple, que sustituye a Core ML en iOS 27 y macOS 27. El paquete lo publica el usuario mlboydaisuke a partir de la receta oficial de Apple incluida en el repositorio coreai-models, con una modificación clave: el decodificador se traza con una ventana fija de 128 tokens en lugar de un único paso de decodificación, lo que permite una transcripción autorregresiva real sobre el runtime estándar sin parchear el motor.

El modelo base es un encoder-decoder transformer entrenado por OpenAI para transcripción multilingüe en 100 idiomas con detección automática de lengua. La versión turbo reduce el decodificador a 4 capas (frente a 32 del large-v3 original), lo que rebaja el coste de inferencia manteniendo la calidad del encoder. El bundle empaqueta los pesos en float16 y añade tokenizer y variantes por plataforma (macOS, iOS y un bundle AOT para el chip h18p).

La relevancia de esta ficha es práctica: demuestra cómo ejecutar ASR de calidad en dispositivo (iPhone 17 Pro, Apple Silicon) sin depender de la nube, con una latencia de aproximadamente 0,18 s por token gracias a que la forma constante del grafo permite compilar MPSGraph una sola vez. El repositorio ocupa 6,5 GB e incluye los binarios `.aimodel` listos para usar con el kit de integración CoreAIKit 0.8.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), exportado a formato `.aimodel` de Core AI |
| Parametros totales | 809 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de decodificacion fija de 128 tokens; ventana de audio de 30 s por segmento (estandar Whisper) |
| Tipos de cuantizacion | Float16 (unico formato publicado en el bundle) |
| Idiomas soportados | 100 idiomas con deteccion automatica de lengua (segun el modelo base) |
| Licencia | MIT |
| Formato de pesos | `.aimodel` (main.mlirb + main.hash + metadata.json), con variantes macos/, ios/ e ios-h18p/ |
| Tamano del repositorio | 6,5 GB |
| Runtime | Core AI (iOS 27 / macOS 27), sucesor de Core ML |
| Libreria | coreai |
| Modelo base | openai/whisper-large-v3-turbo |

## Arquitectura y entrenamiento

El modelo base Whisper large-v3-turbo es un transformer encoder-decoder con atención estándar. El encoder procesa espectrogramas mel de 30 segundos y el decodificador genera tokens de texto de forma autorregresiva. La variante turbo reduce el decodificador a 4 capas para acelerar la inferencia, manteniendo el encoder del large-v3. OpenAI entrenó el modelo con datos de audio supervisados a gran escala (680 000 horas en la versión large-v3) y con detección de idioma integrada.

La conversión a Core AI parte de la receta oficial `models/whisper/export.py` de Apple, que traza el modelo con `decoder_input_ids` de forma `[1, 1]`, es decir, un único paso de decodificación sin caché KV. Ese grafo no puede ejecutarse de forma autorregresiva porque cada paso pierde el contexto previo. La modificación introducida en este bundle consiste en trazar el decodificador con una ventana fija de 128 tokens (`decoder_input_ids: [1, 128]`), rellenando el buffer hasta 128 posiciones y leyendo los logits en la última posición real. Como la autoatención es causal, el token real en la posición k nunca atiende al relleno, de modo que la lectura es exacta. Al ser una forma constante, MPSGraph compila una sola vez, lo que reduce el coste de aproximadamente 15 s/token (exportación dinámica) a unos 0,18 s/token. El resto de la receta es la de Apple y funciona sobre el runtime estándar sin parches.

## Capacidades

- Transcripción de voz a texto (ASR) en 100 idiomas con detección automática de idioma.
- Procesamiento de audio en ventanas de 30 segundos, con capacidad de segmentación para audios más largos.
- Salida de texto con idioma detectado (`result.language`) además de la transcripción.
- Ejecución en dispositivo sobre GPU o Neural Engine mediante Core AI.
- Integración con CoreAIKit 0.8.0 mediante una API de una línea (`CoreAI.transcribe(audioURL)`) o mediante `KitTranscriber`.
- Captura de micrófono a 16 kHz mono Float a través de `MicRecorder` del kit.
- Soporte de entrada de audio en formatos wav, m4a y mp3 (convertidos a PCM 16 kHz mono).
- No dispone de tool calling, function calling, agentes ni capacidades multimodales más allá del audio de entrada.

## Casos de uso

- Transcripción de reuniones en local: la app puede grabar audio del micrófono con `MicRecorder`, segmentarlo en ventanas de 30 segundos y transcribir cada segmento con el modelo, sin enviar datos a la nube. Adecuado por la detección automática de idioma y la licencia MIT.
- Subtitulado de vídeo en iOS o macOS: integrado en una app de edición, el modelo genera texto con marcas de tiempo por segmento de 30 s, suficiente para subtítulos en 100 idiomas sin conexión.
- Dictado por voz en aplicaciones de productividad: la API `CoreAI.transcribe(audioURL)` permite añadir dictado a una app con una sola llamada, con descarga del modelo en el primer uso (~1,6 GB en Mac, ~3,2 GB en iPhone).
- Notas de voz transcritas en el dispositivo: el modelo cabe en un iPhone 17 Pro y procesa audio en local, lo que evita problemas de privacidad y dependencia de red en apps de notas.
- Accesibilidad: transcripción en tiempo real de conversaciones para personas con discapacidad auditiva, aprovechando la latencia de ~0,18 s/token y la ejecución en el Neural Engine.
- Análisis de llamadas o entrevistas en macOS: un CLI (`transcribe-cli`) puede procesar lotes de archivos wav/m4a/mp3 en modo headless para generar transcripciones y detectar el idioma de cada archivo.
- Investigación en ASR en dispositivo: sirve como referencia reproducible para comparar recetas de exportación (ventana fija frente a dinámica) y medir throughput en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (WER, MMLU, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son de latencia de decodificación:

| Metrica | Valor |
|---|---|
| Latencia por token (ventana fija 128) | ~0,18 s/token |
| Latencia por token (exportacion dinamica) | ~15 s/token |
| Aceleracion relativa | ~83x |
| Dispositivo de referencia de la demo | iPhone 17 Pro |
| Tamano de descarga en Mac | ~1.623 MB |
| Tamano de descarga en iPhone | ~3.235 MB |

## Requisitos de hardware

- VRAM/almacenamiento: el bundle ocupa 6,5 GB en el repositorio; la descarga en el primer uso es de ~1.623 MB en Mac y ~3.235 MB en iPhone.
- GPU recomendadas: Apple Silicon (M-series) para macOS; iPhone 17 Pro (chip h18p) para la variante AOT `ios-h18p/`. No se documenta soporte para GPU NVIDIA ni AMD.
- Cabe en hardware de consumo Apple: sí, en iPhone 17 Pro y en Macs con Apple Silicon. No aplica a GPU de escritorio convencionales.
- Opciones de despliegue: runtime Core AI (iOS 27 / macOS 27), CoreAIKit 0.8.0 vía Swift Package Manager, app Transcribe (GUI + CLI) y `transcribe-cli` para modo headless.
- Latencia y throughput: ~0,18 s/token en decodificación con ventana fija de 128 tokens; el rendimiento global depende de la longitud del audio y del dispositivo.
- Requisitos de build: Xcode 27A266a (según `.xcode-pin` del release), `DEVELOPER_DIR` apuntando a Xcode 27. Compilar en Release; en Debug el trabajo por token es ~3x más lento.
- Entitlement en iOS: `com.apple.developer.kernel.increased-memory-limit`; `NSMicrophoneUsageDescription` solo si se graba audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Runtime / disponibilidad |
|---|---|---|---|---|---|
| Whisper large-v3-turbo Core AI (este) | 809 M | Ventana fija 128 tokens, audio 30 s | 100 | MIT | Core AI (iOS 27 / macOS 27), `.aimodel` |
| openai/whisper-large-v3-turbo | 809 M | Ventana 448 tokens, audio 30 s | 100 | MIT | PyTorch, Transformers, disponible en HF |
| Whisper large-v3 (original) | 1.550 M | Ventana 448 tokens, audio 30 s | 100 | MIT | PyTorch, Transformers, disponible en HF |
| MLX Whisper (referencia en Apple Silicon) | 809 M (turbo) | Variable | 100 | MIT | MLX, Apple Silicon |

La comparativa se limita a parámetros, contexto, idiomas y licencia; no hay datos de WER ni de calidad comparada en la información disponible. La diferencia principal frente al modelo original es el formato de pesos (`.aimodel` frente a safetensors/PyTorch) y el runtime (Core AI frente a PyTorch/MLX), no la arquitectura.

## Limitaciones y advertencias

- Solo se publica en float16; no hay variantes cuantizadas a 4 u 8 bits en el bundle, lo que limita el ahorro de memoria en dispositivos con poca RAM.
- La ventana de decodificación es fija de 128 tokens; audios que requieran transcripciones más largas por segmento deben trocearse en ventanas de 30 segundos.
- El modelo base Whisper es conocido por alucinaciones en audio silencioso, ruidoso o con música; no se documenta mitigación específica en esta conversión.
- Sesgos del modelo base: el entrenamiento de Whisper presenta disparidades de WER entre idiomas y acentos, con peor rendimiento en lenguas de bajos recursos.
- Dependencia estricta del runtime Core AI (iOS 27 / macOS 27) y de Xcode 27; no es portable a otros runtimes sin reconversión.
- El repositorio no incluye una model card con evaluación de calidad ni métricas de WER; el autor solo documenta el cambio de trazado y la latencia.
- La licencia MIT del bundle se hereda del modelo base, pero el uso del runtime Core AI está sujeto a los términos de Apple.
- El paquete tiene 0 likes y 268 descargas en el momento de la consulta; es un artefacto de comunidad, no una publicación oficial de Apple ni de OpenAI.
- No se dispone de información sobre el proceso de entrenamiento adicional, fine-tuning ni datos de evaluación propios de esta conversión.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/whisper-large-v3-turbo-CoreAI-official
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio oficial de recetas Core AI de Apple: https://github.com/apple/coreai-models
- CoreAIKit 0.8.0: https://github.com/john-rocky/coreai-kit
- Ejemplo ChatDemo: https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo
- Ejemplo Transcribe: https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/Transcribe
- QuickStart.swift: https://github.com/john-rocky/coreai-kit/blob/0.8.0/Examples/Transcribe/Sources/QuickStart.swift
- Cookbook: https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md
- Benchmark Apple Silicon LLM: https://github.com/john-rocky/apple-silicon-llm-bench
- DeviceMark (leaderboard on-device): https://devicemark.github.io/
