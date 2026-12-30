# manateelazycat/TinyASR-AIPod-HF

## Resumen

TinyASR-AIPod-HF es un paquete de artefactos de reconocimiento automático del habla (ASR) multilingüe empaquetado por el usuario manateelazycat para dispositivos Jetson AGX Thor y Jetson AGX Orin. No es un modelo entrenado desde cero por el autor: redistribuye pesos cuantizados de los modelos TinyASR upstream (con licencia Apache 2.0, repositorios `dkaraush/tinyasr` y `TelegramMessenger/TinyASR`), junto con utilidades de detección de actividad de voz (Silero VAD), identificación de idioma hablado (tinylid) y formateo de párrafos (tinypar).

El paquete está orientado a despliegue en el borde (edge) sobre hardware NVIDIA Jetson, con planes de codificación TensorRT específicos por plataforma (thor, orin-jp7, orin-jp6) para los idiomas principales (zh, en-ru-uk). La arquitectura subyacente es Zipformer, un codificador tipo transformer con decodificación eficiente, cuantizado para reducir huella de memoria. El repositorio ocupa 2,8 GB e incluye además archivos de runtime mínimo y un controlador relocalizable.

Su relevancia actual reside en que facilita ejecutar ASR multilingüe de baja latencia en dispositivos Jetson sin montar manualmente el pipeline completo (VAD + ASR + LID + formateo), algo poco común en repositorios de Hugging Face orientados a hardware embebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (codificador transformer eficiente para ASR), con planes TensorRT específicos por plataforma |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos cuantizados (los packs se distribuyen como `*.tzf.gz`); niveles concretos no disponibles |
| Idiomas soportados | zh, en, multilingual (planes TensorRT para zh y en-ru-uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | artefactos propietarios TinyASR (`*.tzf.gz`), ONNX (Silero VAD, `silero_vad.onnx.gz`), binarios (`tinylid.bin.gz`, `tinypar.tpar.gz`), planes TensorRT |
| Tamano del repositorio | 2,8 GB |
| Plataformas objetivo | Jetson AGX Thor, Jetson AGX Orin (JetPack 6 y 7) |
| Frameworks declarados | Rust, TensorRT |

## Arquitectura y entrenamiento

El modelo base es Zipformer, una arquitectura de reconocimiento de voz que emplea codificadores tipo transformer con atención reducida y jerarquía de escalas temporales, diseñada para obtener buena precisión con coste computacional bajo. Los pesos se distribuyen cuantizados y empaquetados en archivos `*.tzf.gz`, y para las plataformas Jetson se ofrecen planes TensorRT precompilados del codificador (`trt/<target>/`) para los idiomas zh y en-ru-uk, lo que evita la compilación en el dispositivo.

No se dispone de información en la model card sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones de entrenamiento. Sí se documenta que el pipeline incluye Silero VAD para segmentación de voz, `tinylid` para identificación del idioma hablado y `tinypar` para formateo en párrafos. El runtime se implementa en Rust y utiliza TensorRT para aceleración en GPU Jetson.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) multilingüe, con soporte declarado para chino, inglés y otros idiomas.
- Detección de actividad de voz mediante Silero VAD para segmentar audio y evitar transcripciones en silencio.
- Identificación del idioma hablado (LID) con `tinylid` para enrutar la transcripción al modelo o idioma adecuado.
- Formateo de párrafos y limpieza de transcripción con `tinypar`.
- Ejecución optimizada en Jetson AGX Thor y Jetson AGX Orin mediante planes TensorRT precompilados para zh y en-ru-uk.
- Empaquetado listo para despliegue: runtime mínimo por plataforma, controlador relocalizable y paquetes de arranque LPK.
- Soporte de audio en streaming no confirmado explícitamente en la model card; no disponible.

## Casos de uso

- Transcripción de reuniones en dispositivos Jetson AGX Orin: el paquete incluye VAD, ASR, LID y formateo, de modo que se puede desplegar un pipeline completo sin integrar componentes por separado.
- Asistentes de voz en el borde con hardware NVIDIA: los planes TensorRT precompilados reducen la latencia de arranque y permiten inferencia local sin depender de la nube.
- Subtitulado de vídeo multilingüe en zh/en: la detección de idioma hablado (`tinylid`) permite seleccionar el modelo correcto automáticamente en contenido mixto.
- Procesamiento de audio de vehículos o robots equipados con Jetson: el runtime en Rust y TensorRT está pensado para entornos con recursos limitados y requisitos de baja latencia.
- Anonimización o archivado de grabaciones: transcripción local para indexar audio sin enviar datos a servicios externos.
- Investigación en ASR eficiente: el repositorio sirve como referencia reproducible de empaquetado de TinyASR con VAD, LID y TensorRT para comparar estrategias de despliegue en edge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo declarado: NVIDIA Jetson AGX Thor y Jetson AGX Orin (JetPack 6 y JetPack 7 para Orin).
- VRAM estimada para inferencia: no disponible; el repositorio ocupa 2,8 GB, pero incluye artefactos de múltiples plataformas y no refleja el consumo de un modelo cargado.
- GPU de escritorio (A100, H100, RTX 4090): compatibilidad no confirmada; los planes TensorRT están compilados para Thor y Orin.
- Inclusión en GPU de consumo: no disponible.
- Opciones de despliegue: runtime mínimo en Rust con TensorRT incluido en el repositorio (`runtime-<target>-<version>.tar.gz`), controlador relocalizable y paquetes de arranque LPK. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Plataforma objetivo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyASR-AIPod-HF | Jetson AGX Thor/Orin (TensorRT) | zh, en, multilingual | Apache 2.0 | Hugging Face (este repo) |
| TinyASR upstream (`TelegramMessenger/TinyASR`) | general (CPU/GPU) | multilingual | Apache 2.0 | GitHub / paquetes upstream |
| Whisper (OpenAI) | general (CPU/GPU) | multilingual | MIT | Hugging Face / openai |
| Zipformer de terceros (p. ej. distribuciones Icefall) | general (CPU/GPU) | variable por modelo | Apache 2.0 (según repo) | Hugging Face / GitHub |

No se dispone de datos comparativos de rendimiento (WER, latencia) en la información proporcionada, por lo que la comparativa numérica no está disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo subyacente; se recomienda consultar los repositorios upstream (`dkaraush/tinyasr`, `TelegramMessenger/TinyASR`).
- Riesgo de alucinación en ASR: no hay datos publicados sobre tasas de error (WER) ni comportamiento en audio ruidoso.
- Cobertura lingüística: se declaran zh, en y multilingual, pero los planes TensorRT precompilados solo cubren zh y en-ru-uk; otros idiomas pueden requerir compilación adicional.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y conservación del aviso de licencia; el autor del empaquetado no añade restricciones adicionales en la model card.
- El repositorio es un empaquetado de artefactos upstream, no un modelo nuevo; la calidad depende de los modelos TinyASR originales.
- El despliegue está atado a plataformas Jetson específicas (Thor, Orin JP6/JP7); su uso en GPU de escritorio no está validado.
- El repositorio no tiene descargas ni likes en el momento de la consulta, y la documentación es mínima; conviene validar en producción antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/manateelazycat/TinyASR-AIPod-HF
- TinyASR (upstream, dkaraush): https://github.com/dkaraush/tinyasr
- TinyASR (upstream, TelegramMessenger): https://github.com/TelegramMessenger/TinyASR
