# BuilderHelm/Silero-VAD-CoreML

## Resumen

Silero VAD CoreML es una conversión a Core ML del detector de actividad de voz Silero VAD v6.2.1, desarrollado originalmente por el equipo de Silero (snakers4) y empaquetado para Apple Silicon por BuilderHelm AI. El modelo resuelve la detección de voz en audio de 16 kHz mono, ejecutándose de forma local en el Neural Engine de los chips Apple, sin necesidad de conexión a red ni de infraestructura de servidor.

La conversión unifica en un único grafo Core ML 8 tramas secuenciales de 512 muestras (32 ms cada una), con una ventana de contexto móvil de 64 muestras y agregación de probabilidad mediante noisy-OR. Esto permite procesar bloques de 256 ms en una sola llamada de inferencia, con estado LSTM explícito (hidden y cell state de 128 dimensiones) que se propaga entre llamadas para streaming continuo.

Es relevante para desarrolladores de macOS e iOS que necesitan segmentación de voz en tiempo real con huella de memoria mínima: el bundle compilado ocupa 1,01 MB y alcanza 1.423× tiempo real en un Mac con chip M5 bajo `CPU_AND_NE`. La licencia MIT del proyecto original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | STFT + encoder CNN de 4 capas + decoder LSTM (unified Core ML MLProgram) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 ms por llamada (4.160 muestras de audio: 64 de contexto + 4.096 actuales) |
| Tipos de cuantizacion | FP32 / FP16 (MLProgram); no se documentan otras precisiones |
| Idiomas soportados | en (deteccion de voz independiente del idioma en la practica) |
| Licencia | MIT |
| Formato de pesos | `.mlmodelc` compilado (1,01 MB) y `.mlpackage` portable (0,99 MB) |
| Frecuencia de muestreo | 16 kHz mono |
| Estado interno | LSTM con hidden state `[1, 128]` y cell state `[1, 128]` |
| Entradas | `audio_input [1, 4160]`, `hidden_state [1, 128]`, `cell_state [1, 128]` |
| Salidas | `vad_output [1, 1]`, `new_hidden_state [1, 128]`, `new_cell_state [1, 128]` |
| Plataformas | macOS 14+, iOS 15+, Apple Silicon |
| Modelo base | snakers4/silero-vad v6.2.1 |

## Arquitectura y entrenamiento

El modelo es una conversión directa del checkpoint TorchScript de Silero VAD v6.2.1, sin reentrenamiento ni ajuste fino. La arquitectura original combina una transformada de corto tiempo (STFT) con un encoder convolucional de 4 capas y un decoder LSTM que mantiene estado recurrente entre ventanas. La conversión a Core ML despliega 8 tramas de 512 muestras (32 ms) de forma secuencial dentro de un único grafo, con una ventana de contexto móvil de 64 muestras, y agrega las probabilidades por trama mediante noisy-OR (`1 - Π(1 - p_i)`) para producir una única probabilidad de voz para la ventana de 256 ms.

El modelo base Silero VAD fue entrenado por el equipo de Silero con un corpus multilingüe de audio de voz y no voz; los detalles exactos del dataset, número de tokens de audio y proceso de entrenamiento no se documentan en la información disponible de esta conversión. La innovación técnica de este empaquetado es la unificación del grafo y la exposición explícita del estado LSTM como tensores de entrada y salida, lo que permite streaming con estado sin recálculo y sin deriva de fronteras (0 muestras de drift en 405/405 segmentos de un WAV de 1 hora, según la model card).

## Capacidades

- Detección de actividad de voz (VAD) binaria y probabilística sobre audio de 16 kHz mono.
- Inferencia en streaming con estado LSTM persistente entre llamadas (chunks de 4.096 muestras = 256 ms).
- Procesamiento de ficheros completos en memoria acotada O(1) mediante escaneo secuencial.
- Ejecución en el Neural Engine de Apple Silicon bajo `CPU_AND_NE`.
- API Swift de alto nivel a través de BuilderHelmAudio (`SpeechDetector`, `SpeechSegmentationConfig`, eventos de inicio y fin de habla).
- Segmentación con umbral configurable y duración mínima de silencio configurable.
- Verificación de integridad SHA-256 por fichero y caché local offline en el SDK.
- No soporta generación de texto, código, matemáticas, visión ni tool calling: es un modelo puramente acústico de clasificación.

## Casos de uso

- Transcripción con segmentación previa: usar el VAD para recortar regiones de habla antes de pasar el audio a un motor ASR, reduciendo coste y latencia al evitar procesar silencios. Adecuado por su velocidad de 1.423× tiempo real y su huella de 11,2 MB.
- Asistentes de voz en macOS/iOS: detección de inicio y fin de habla en el micrófono en tiempo real con estado LSTM persistente, integrable en apps Swift mediante BuilderHelmAudio.
- Reuniones y notas de voz: escaneo de ficheros WAV de larga duración en memoria O(1), generando rangos de habla con 0 muestras de deriva de fronteras.
- Diarización y análisis de llamadas: preprocesado que aísla turnos de habla para posteriores etapas de identificación de hablante o análisis de sentimiento.
- Filtrado de ruido y silencios en pipelines de audio: eliminación de segmentos no hablados antes de codificación o almacenamiento, con umbral y silencio mínimo ajustables.
- Aplicaciones de accesibilidad: activación por voz y detección de habla en dispositivos sin conexión, aprovechando la ejecución local en el Neural Engine.
- Subtitulado en directo en el dispositivo: segmentación de flujo de micrófono en chunks de 256 ms para alimentar un ASR local sin enviar audio a la nube.

## Benchmarks y rendimiento

Los datos publicados en la model card se refieren a paridad y rendimiento de la conversión, no a benchmarks académicos de VAD (como mAP o AUC sobre datasets estándar), que no se proporcionan.

| Metrica | Ambito | Resultado |
|---|---|---|
| Paridad de decisión PyTorch vs Core ML | 32 chunks (silencio, ruido, voz) | 0 discrepancias; diferencia máxima de probabilidad 0,0015 en fixture de voz |
| Deriva de fronteras | WAV de 1 hora, 405 segmentos | 0 muestras de deriva en 405/405 segmentos |
| Velocidad de procesado | WAV de 1 hora, `CPU_AND_NE`, M5 | 1.423× tiempo real (2,53 s de tiempo real) |
| Huella física pico | WAV de 1 hora | 11,2 MB pico físico; 19,0 MB pico RSS |
| Tamano del bundle | Compilado / portable | 1,01 MB `.mlmodelc` / 0,99 MB `.mlpackage` |

No se han publicado resultados de benchmarks académicos de VAD (mAP, AUC, F1 sobre datasets de referencia) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en memoria unificada de Apple Silicon. Huella física pico de 11,2 MB y RSS pico de 19,0 MB durante el procesado de 1 hora de audio.
- GPU/acceleradores: Apple Neural Engine (ANE) en chips Apple Silicon (validado en M5). También ejecutable en CPU y GPU mediante Core ML.
- Compatibilidad consumer: sí, en cualquier Mac con Apple Silicon (M1 en adelante) y en dispositivos iOS 15+ compatibles.
- Sistemas operativos: macOS 14+ e iOS 15+.
- Opciones de despliegue: Core ML nativo (`.mlmodelc`), SDK BuilderHelmAudio en Swift, integración en apps macOS/iOS. No aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 2,53 s para procesar 1 hora de audio en M5 bajo `CPU_AND_NE` (1.423× tiempo real); latencia por chunk de 256 ms no documentada de forma explícita.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / ventana | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| Silero VAD CoreML (este) | VAD, conversión Core ML | 256 ms por llamada | MIT | Apple Silicon (ANE) | Bundle 1,01 MB, 1.423× tiempo real en M5 |
| Silero VAD v6.2.1 (original) | VAD, PyTorch/TorchScript | Ventana configurable (32 ms por trama) | MIT | Multiplataforma (CPU/GPU) | Modelo base; sin optimización para ANE |
| WebRTC VAD | VAD clásico (GMM) | Tramas de 10/20/30 ms | BSD | Multiplataforma | Muy ligero, menor robustez en ruido |
| no disponible | — | — | — | — | No se dispone de datos de otros VAD convertidos a Core ML en la información proporcionada |

## Limitaciones y advertencias

- Solo procesa audio de 16 kHz mono; otras frecuencias requieren remuestreo previo.
- La etiqueta de idioma es `en`, aunque el VAD es en la práctica independiente del idioma; no se documenta validación multilingüe específica.
- Es un clasificador acústico: no transcribe, no genera texto y no ofrece tool calling ni razonamiento.
- El rendimiento publicado se validó en un Mac con M5; en dispositivos iOS o chips anteriores el throughput puede diferir y no se documenta.
- La ventana de 256 ms y el estado LSTM de 128 dimensiones limitan la resolución temporal; fronteras muy próximas pueden requerir ajuste de umbral y silencio mínimo.
- Riesgo de falsos positivos en ruido no estacionario o música; la model card solo reporta paridad, no métricas de error sobre datasets de referencia.
- Licencia MIT: permite uso comercial, pero se debe conservar el aviso de copyright y la atribución al proyecto Silero original.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta; es un empaquetado reciente (creado el 2026-12-11) sin adopción comunitaria documentada.
- Dependencia del SDK BuilderHelmAudio para la integración Swift de alto nivel; el uso directo de Core ML requiere gestionar manualmente el estado LSTM entre llamadas.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/Silero-VAD-CoreML
- Perfil del autor: https://huggingface.co/BuilderHelm
- Repositorio BuilderHelmAudio (SDK Swift): https://github.com/BuilderHelm/BuilderHelmAudio
- Modelo base Silero VAD: https://github.com/snakers4/silero-vad
- Checkpoint base v6.2.1: https://github.com/snakers4/silero-vad/tree/v6.2.1
- Web del autor (ZenVoice): https://getzenvoice.com
- Descarga ZenVoice para Mac: https://getzenvoice.com/download
