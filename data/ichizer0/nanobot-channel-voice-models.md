# iChizer0/nanobot-channel-voice-models

## Resumen

`iChizer0/nanobot-channel-voice-models` no es un modelo de lenguaje, sino un repositorio de artefactos de voz empaquetados para el proyecto `nanobot-channel-voice`. Contiene cabezas de detección de palabra de activación (wake-word) de openWakeWord, modelos de reconocimiento de voz (Whisper en formato RKNN para RV1126B), modelos de síntesis de voz (MMS-TTS, Matcha en varias configuraciones) y utilidades de detección de actividad de voz (VAD). El repositorio actúa como índice de pesos con checksums (`weights-index.json`) que el runtime `nanobot-voice` consume para descargar paquetes completos y verificables.

El objetivo es facilitar el despliegue de un canal de voz completo en hardware embebido, principalmente el SoC Rockchip RV1126B, con variantes ONNX para CPU y variantes RKNN híbridas para NPU. Cada entrada del índice incluye procedencia, checksums y avisos de licencia específicos del artefacto upstream, ya que las licencias son heterogéneas (CC-BY-NC-SA-4.0, CC-BY-NC-4.0, Apache-2.0, MIT, GPL-3.0, términos específicos de LJSpeech y DataBaker).

Es relevante ahora porque demuestra un patrón de distribución reproducible para pipelines de voz en el borde: paquetes inmutables, alias de compatibilidad para renombrados de claves y validación post-subida. El tamaño del repositorio es de 1,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: openWakeWord (melspectrogram + embedding + cabeza de frase), Whisper (STT), MMS-TTS, Matcha (TTS, acústica + Vocos), VAD |
| Parametros totales | no disponible (depende de cada artefacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 estático (entradas RKNN RV1126B); ONNX sin cuantización declarada |
| Idiomas soportados | no disponible en metadatos; por artefactos: inglés (MMS-TTS, LJSpeech, openWakeWord), chino mandarín (DataBaker), bilingüe zh-en (icefall Matcha) |
| Licencia | other; cada entrada tiene su propia licencia en `weights-index.json` |
| Formato de pesos | ONNX, RKNN, NPY (`mel_filters.npy`), TAR.BZ2 (`espeak-ng-data.tar.bz2`) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: distribuye artefactos upstream convertidos y validados. Las cabezas de wake-word de openWakeWord se empaquetan en dos variantes. La variante ONNX incluye los tres grafos originales de la versión v0.5.1 (`melspectrogram.onnx`, `embedding_model.onnx` y la cabeza de frase) más un sidecar de frase. La variante RV1126B es híbrida: cabeza de frase en ONNX, frontend mel implementado en Python con la matriz congelada `mel_filters.npy` de 257x32 y embedding estático en RKNN fp16. El `melspectrogram.rknn` convertido no se distribuye porque su salida numérica en RV1126B es incorrecta, lo que constituye una decisión técnica documentada de control de calidad.

Para TTS, el repositorio incluye MMS-TTS en inglés, Matcha para chino (DataBaker), Matcha para LJSpeech y una entrada bilingüe zh-en derivada de `csukuangfj/matcha-icefall-zh-en` con Vocos a 16 kHz, dividida en un split estático fp16 para RV1126B. Esta entrada bilingüe incluye el paquete `espeak-ng-data` upstream (355 archivos verificados con sha256) como archivo extraíble, con la nota de que es exactamente el emparejamiento de entrenamiento y no requiere fijar versión de espeak-ng. La estabilidad del índice se garantiza con inmutabilidad de bytes por URL y alias deprecados durante dos generaciones del índice.

## Capacidades

- Detección de palabra de activación para cuatro frases oficiales de openWakeWord: `alexa`, `hey-jarvis`, `hey-mycroft` y `hey-rhasspy`.
- Reconocimiento de voz (STT) mediante Whisper, con variante `stt/whisper/base/rknn.rv1126b`.
- Síntesis de voz (TTS) con MMS-TTS en inglés, Matcha en chino mandarín, Matcha sobre LJSpeech y Matcha bilingüe zh-en con Vocos.
- Detección de actividad de voz (VAD) como componente del pipeline.
- Descarga y verificación de paquetes mediante CLI `nanobot-voice` con índice configurable por variable de entorno.
- Verificación de integridad por checksum sha256 y detección de corrupción o caché obsoleta.
- Gestión de dependencias compartidas en `models/*/_shared/`, no seleccionables como claves de modelo.
- Soporte de extracción automática de archivos comprimidos marcados con `"extract": true` en el índice.

## Casos de uso

- Asistente por voz en dispositivos embebidos con RV1126B: el pipeline completo (wake-word, VAD, STT, TTS) se despliega en la NPU con paquetes fp16 estáticos, adecuado para hardware con recursos limitados.
- Activación por palabra clave en altavoces inteligentes: las cabezas de openWakeWord permiten cuatro frases preentrenadas sin entrenamiento adicional, con variante ONNX para hosts con CPU.
- Transcripción local de audio con Whisper base: útil en escenarios de privacidad donde el audio no debe salir del dispositivo.
- Síntesis de voz en inglés para interfaces de accesibilidad: MMS-TTS ofrece una ruta directa con licencia CC-BY-NC-4.0, válida para proyectos no comerciales.
- Síntesis bilingüe chino-inglés en kioscos o terminales de atención: la entrada icefall Matcha cubre ambos idiomas con un frontend eSpeak incluido y verificado.
- Reproducibilidad de despliegues en flota de dispositivos: el índice inmutable con checksums permite validar que todos los nodos ejecutan exactamente los mismos bytes, con alias para migraciones de claves.
- Integración en pipelines CI/CD de firmware: la CLI `nanobot-voice fetch --yes` permite automatizar la provisión de artefactos con verificación de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los artefactos están orientados a inferencia en NPU (RV1126B) y CPU (ONNX), no a GPU de escritorio.
- GPU recomendadas: no aplica para las variantes RKNN; las variantes ONNX pueden ejecutarse en CPU o en hosts con soporte ONNX Runtime.
- Cabe en consumer GPU: no disponible; el diseño apunta a hardware embebido.
- Opciones de despliegue: runtime `nanobot-channel-voice` con CLI `nanobot-voice`; ONNX Runtime para las variantes CPU; NPU Rockchip RV1126B para las variantes RKNN; Whisper base en formato RKNN para STT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | nanobot-channel-voice-models | openWakeWord (upstream) | sherpa-onnx | Whisper (upstream) |
|---|---|---|---|---|
| Tipo | Índice de artefactos de voz | Detección de wake-word | Toolkit STT/TTS | Modelo STT |
| Formatos | ONNX, RKNN, NPY | ONNX | ONNX | PyTorch, ONNX, GGML |
| Hardware objetivo | RV1126B, CPU | CPU | CPU, embebido | GPU, CPU |
| Licencia | other (por entrada) | CC-BY-NC-SA-4.0 en cabezas | Apache-2.0 (mayoría) | MIT |
| Disponibilidad | Hugging Face, 0 descargas | Repositorio establecido | Repositorio establecido | Amplia |

La comparación es aproximada porque el repositorio agrega artefactos de varios proyectos en lugar de competir con un modelo único.

## Limitaciones y advertencias

- Las cabezas de openWakeWord son CC-BY-NC-SA-4.0: uso no comercial y share-alike; no son modelos de wake-word sin restricciones.
- MMS-TTS en inglés es CC-BY-NC-4.0: solo uso no comercial.
- La entrada DataBaker está sujeta a los términos no comerciales del corpus.
- La entrada LJSpeech requiere revisar la licencia del dataset y los términos de Matcha, Vocos y sherpa-onnx.
- El paquete `espeak-ng-data` es GPL-3.0, lo que puede afectar a la distribución del producto que lo incorpore.
- El repositorio no concede licencia adicional más allá de los términos de cada artefacto upstream.
- No se distribuye `melspectrogram.rknn` por salida numérica incorrecta en RV1126B; usar la ruta Python mel + `mel_filters.npy`.
- La entrada bilingüe requiere una versión de `nanobot-channel-voice` con frontend estático `zh-en-lexicon` y soporte eSpeak `en-us`; plugins antiguos instalan el archivo comprimido sin extraer.
- Los metadatos de Hugging Face no declaran idiomas soportados; la cobertura lingüística debe inferirse de cada artefacto.
- Riesgo de alucinación y sesgos: no disponible para este repositorio; aplican los sesgos de los modelos upstream (Whisper, MMS-TTS, Matcha).
- Sin descargas ni likes registrados: ausencia de validación comunitaria en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/iChizer0/nanobot-channel-voice-models
- Repositorio del runtime: https://github.com/iChizer0/nanobot-channel-voice
- Índice de pesos: https://huggingface.co/iChizer0/nanobot-channel-voice-models/resolve/main/weights-index.json
- Documento de layout de openWakeWord: `OPENWAKEWORD_WEIGHTS_LAYOUT.md` (en el repositorio)
- Guía de migración: `MIGRATION.md` (en el repositorio)
- openWakeWord upstream: no disponible en la información proporcionada
- Matcha icefall zh-en: https://huggingface.co/csukuangfj/matcha-icefall-zh-en
- sherpa-onnx: no disponible en la información proporcionada
