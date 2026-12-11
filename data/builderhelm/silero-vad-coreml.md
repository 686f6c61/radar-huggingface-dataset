# BuilderHelm/silero-vad-coreml

## Resumen

Silero VAD Core ML es una conversión reproducible a Core ML del detector de actividad de voz Silero VAD v6.2.1, desarrollada por BuilderHelm sobre el modelo original del equipo Silero. El modelo detecta presencia de voz en audio mono a 16 kHz y está optimizado para inferencia en dispositivo en Apple Silicon (macOS 14+ e iOS 15+), aprovechando la Neural Engine (ANE) y la GPU unificada de los chips M-series y A-series.

La arquitectura combina una etapa de preprocesado STFT con un codificador CNN de 4 capas y un decodificador LSTM. El modelo procesa ventanas de 256 ms que descompone en 8 tramas secuenciales de 512 muestras (32 ms), con una ventana de contexto rodante de 64 muestras, y agrega las probabilidades por trama mediante noisy-OR. El resultado es una probabilidad de voz por ventana, con estado LSTM explícito que permite streaming incremental con memoria constante.

Su relevancia radica en que ofrece paridad numérica exacta con la implementación PyTorch de referencia (drift de 0 muestras en 405 segmentos sobre una hora de audio) con un peso de tan solo ~1 MB y un footprint físico de 11,2 MB en memoria, lo que lo hace adecuado para gating de voz y pre-segmentación en pipelines de ASR y diarización en apps nativas de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | STFT + CNN encoder de 4 capas + LSTM decoder, ventana unificada de 256 ms con 8 tramas de 32 ms y agregacion noisy-OR |
| Parametros totales | no disponible (peso del artefacto ~1,0 MB en FP32/FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 ms por ventana (4.160 muestras de entrada: 64 de contexto + 4.096 actuales); streaming indefinido con estado LSTM de 128 dimensiones |
| Tipos de cuantizacion | FP32/FP16 MLProgram sin cuantizar (el autor indica que la cuantizacion no aporta ganancia significativa a este tamano) |
| Idiomas soportados | en (deteccion de voz; el modelo es agnostico al idioma en la practica, pero la model card declara solo ingles) |
| Licencia | MIT |
| Formato de pesos | `.mlmodelc` (bundle precompilado) y `.mlpackage` (MLProgram sin compilar) |

## Arquitectura y entrenamiento

El modelo es una conversion del checkpoint PyTorch de Silero VAD v6.2.1 (tag `v6.2.1`, commit `7e30209a3e901f9842f81b225f3e93d8199902b1`). La arquitectura original combina una transformada STFT sobre audio mono a 16 kHz con un codificador convolucional de 4 capas y un decodificador LSTM. En la version Core ML, la ventana de 256 ms se descompone en 8 tramas secuenciales de 512 muestras (32 ms) con una ventana de contexto rodante de 64 muestras, y las probabilidades por trama se agregan mediante noisy-OR (`1 - Π(1 - p_i)`).

El contrato de tensores expone `audio_input` de forma `[1, 4160]` en float32, junto con `hidden_state` y `cell_state` de forma `[1, 128]` que transportan el estado LSTM entre llamadas. Las salidas son `vad_output` (`[1, 1]`), `new_hidden_state` y `new_cell_state`. Este diseno permite streaming incremental con memoria O(1). No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el modelo se distribuye como artefacto de inferencia, no como receta de entrenamiento. La conversion se realizo con `torch==2.7.0`, `coremltools==9.0` y `xcrun coremlcompiler` (Xcode 27.2), y se documenta trazabilidad SHA-256 en `provenance.json`.

## Capacidades

- Deteccion de actividad de voz (VAD) sobre audio mono a 16 kHz, con salida de probabilidad de voz por ventana de 256 ms.
- Procesamiento de ficheros completos en modo offline con memoria de streaming constante.
- Procesamiento en streaming por chunks con eventos `speechStart` / `speechEnd` y configuracion de umbral y silencio minimo.
- Inferencia en dispositivo en Apple Silicon (ANE, GPU o CPU) mediante Core ML.
- Ejecucion de baja latencia y bajo footprint (11,2 MB fisicos en M5 segun el autor).
- No soporta tool calling, function calling, agentes, vision, audio generativo ni razonamiento multi-paso; es un clasificador binario/probabilistico de voz.
- Capacidad multilingue no declarada: la model card solo lista `en`, aunque la tarea de VAD es intrinsecamente independiente del idioma.

## Casos de uso

- Gating de voz en apps de ASR en iOS y macOS: el detector filtra silencio antes de enviar audio al reconocedor, reduciendo coste computacional y consumo energetico en el dispositivo.
- Pre-segmentacion para diarizacion: los rangos de voz detectados (`detectSpeech(file:)`) delimitan turnos de habla que alimentan un pipeline de speaker diarization.
- Llamadas VoIP y videoconferencia: activacion por voz y supresion de transmision en silencio usando el modo streaming con eventos `speechStart` / `speechEnd`.
- Asistentes de voz siempre activos: el modelo puede ejecutarse de forma continua en ANE con 11,2 MB de footprint, monitorizando el microfono sin agotar bateria ni memoria.
- Transcripcion de reuniones en local: deteccion de fragmentos con voz en grabaciones de una hora (2,53 s de proceso para 1 hora de audio en M5, 1.422x tiempo real) para recortar y transcribir solo lo relevante.
- Herramientas de accesibilidad: deteccion de actividad vocal para subtitulado en vivo o control por voz en apps nativas de Apple.
- Investigacion en procesamiento de audio: uso como baseline reproducible con paridad exacta frente a PyTorch para validar pipelines de VAD en entornos Apple.

## Benchmarks y rendimiento

Los datos publicados por el autor (Apple M5, build Release) son los siguientes:

| Carga de trabajo | Compute | Tiempo | Throughput | Peak RSS | Footprint fisico | Paridad vs. referencia |
|---|---|---|---|---|---|---|
| WAV de 1 hora (stream de fichero) | ANE | 2,53 s | 1.422x RT | 19,0 MB | 11,2 MB | 0 muestras de drift (405/405 segmentos) |
| `speech.wav` de 6,07 s | CPU / ANE | 4,46 ms | 1.362x RT | no disponible | no disponible | 0,00000000 de diferencia maxima de probabilidad |

El autor declara paridad muestra a muestra verificada en silencio, habla suave, enunciados cortos, habla multi-turno y una hora de audio continuo frente a PyTorch Silero v6.2.1. No se han publicado resultados de benchmarks comparativos con otros VAD (WebRTC VAD, Silero VAD en ONNX, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria: no aplica GPU dedicada; el modelo corre en Apple Silicon. Footprint fisico medido de 11,2 MB y peak RSS de 19,0 MB en M5.
- GPU recomendadas: Neural Engine o GPU integrada de chips Apple M-series y A-series; no requiere A100, H100 ni RTX.
- Cabe en cualquier dispositivo Apple con macOS 14+ o iOS 15+ que soporte Core ML.
- Opciones de despliegue: Core ML nativo, integrado mediante el paquete Swift `BuilderHelmAudio` (`SpeechDetector.load(computeUnits: .neuralEngine)`); tambien puede cargarse directamente como `.mlmodelc`/`.mlpackage` desde Swift o Python (coremltools).
- Latencia y throughput: 4,46 ms para 6,07 s de audio (1.362x RT) y 2,53 s para 1 hora de audio (1.422x RT) en M5, segun el autor.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / ventana | Parametros / tamano | Licencia | Plataforma |
|---|---|---|---|---|---|
| Silero VAD Core ML (este) | VAD STFT+CNN+LSTM | 256 ms por ventana, streaming indefinido | ~1,0 MB | MIT | Core ML (Apple Silicon) |
| Silero VAD v6.2.1 (original) | VAD STFT+CNN+LSTM | 256 ms por ventana | no disponible | MIT | PyTorch (CPU/GPU) |
| WebRTC VAD | VAD clasico basado en GMM | tramas de 10/20/30 ms | no disponible | BSD | Multiplataforma (C/C++) |

El modelo original de Silero y este artefacto Core ML comparten arquitectura y pesos; la diferencia es el runtime y la paridad verificada. WebRTC VAD es una alternativa clasica mas ligera pero con menor robustez en ruido y sin probabilidad calibrada. No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un detector de voz, no un modelo generativo: no produce transcripciones ni razonamiento; su salida es una probabilidad por ventana.
- La model card declara solo ingles como idioma; aunque la tarea de VAD es agnostica, no se han publicado evaluaciones en otros idiomas.
- La paridad reportada se ha medido en Apple M5 con build Release; el rendimiento en dispositivos mas antiguos (A-series, M1) puede diferir.
- Dependencia de Core ML y de las versiones de toolchain (`coremltools==9.0`, Xcode 27.2); cambios de version pueden alterar el comportamiento numerico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria independiente.
- Licencia MIT permisiva para uso comercial, pero conviene verificar la licencia del modelo base (`snakers4/silero-vad`, MIT) y citar al equipo Silero segun la model card.
- No se documentan sesgos especificos ni tasas de alucinacion (no aplica), pero como clasificador puede presentar falsos positivos en ruido no vocal y falsos negativos en habla muy suave.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/silero-vad-coreml
- Modelo base (GitHub): https://github.com/snakers4/silero-vad
- Modelo base en Hugging Face: https://huggingface.co/snakers4/silero-vad
- Autor de la conversion: https://huggingface.co/BuilderHelm
- Provenance (SHA-256 y toolchain): `provenance.json` en el repositorio
