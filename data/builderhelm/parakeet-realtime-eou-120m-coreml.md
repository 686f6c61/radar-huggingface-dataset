# BuilderHelm/parakeet-realtime-eou-120m-coreml

## Resumen

Parakeet Realtime EOU 120M · Core ML es una conversión a Core ML del modelo NVIDIA Parakeet Realtime EOU 120M, un sistema de reconocimiento automático del habla (ASR) en inglés de 120 millones de parámetros basado en FastConformer cache-aware con arquitectura RNN-T. Lo publica BuilderHelm AI como artefacto listo para ejecutarse en Apple Silicon (macOS 14+ e iOS 17+) sobre CPU y Neural Engine, sin dependencias de servidores externos.

El modelo resuelve la transcripción en streaming de baja latencia con detección nativa de fin de turno mediante un token especial `<EOU>` (end-of-utterance), lo que lo hace adecuado para agentes de voz, subtitulado en directo y asistentes conversacionales en dispositivo. Se distribuye en tres perfiles de latencia autocontenidos (`160ms/`, `320ms/` y `1280ms/`), cada uno de aproximadamente 214 MB, y el perfil recomendado de 320 ms alcanza 68,6× tiempo real en un Apple M5 con 9,34 ms de latencia mediana por chunk.

Su relevancia actual radica en que permite ASR en tiempo real completamente local en hardware de consumo Apple, con paridad funcional respecto al modelo original de NVIDIA y sin coste de inferencia en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer cache-aware (encoder de 17 capas, d_model = 512) + RNN-T (decoder LSTM de 1 capa con 640 unidades ocultas + joint network) |
| Parámetros totales | 120 M (modelo base NVIDIA) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de streaming por perfil: 630 ms / 320 ms de shift en el perfil 320ms; 160 ms / 80 ms en el perfil 160ms; 1.280 ms / 1.280 ms en el perfil 1280ms) |
| Tipos de cuantización | no disponible (bundles Core ML compilados `.mlmodelc`; no se documenta cuantización explícita) |
| Idiomas soportados | inglés (`en`) |
| Licencia | NVIDIA Open Model License (`license: other`) |
| Formato de pesos | Core ML (`.mlmodelc`), vocabulario `vocab.json` (SentencePiece de 1.024 piezas) |

## Arquitectura y entrenamiento

El modelo es una conversión directa del checkpoint `nvidia/parakeet_realtime_eou_120m-v1` de NVIDIA a Core ML, manteniendo la arquitectura original: un encoder FastConformer cache-aware de 17 capas con `d_model = 512`, un decoder RNN-T consistente en una LSTM de una capa con 640 unidades ocultas y una red conjunta (joint network) con 1.027 clases de salida (1.024 tokens de vocabulario, `1024 = <EOU>`, `1025 = <EOB>` y `1026 = blank`). El encoder mantiene estado de loopback de atención y convolución entre chunks para permitir streaming continuo sin recálculo.

Los espectrogramas Mel (128 bins, 16 kHz) se calculan en el host mediante el framework Accelerate (`AudioMelSpectrogram`), replicando la paridad exacta con NeMo sin necesidad de un modelo preprocesador adicional. La conversión no modifica el vocabulario SentencePiece ni los pesos; el repositorio incluye `provenance.json` con los hashes SHA-256 del checkpoint original para trazabilidad. No se documentan en la información disponible los detalles del dataset de entrenamiento original de NVIDIA ni si hubo fases de RLHF o DPO (el modelo es ASR, por lo que estos métodos no aplican de forma estándar).

## Capacidades

- Reconocimiento automático del habla en inglés en modo streaming, con actualizaciones parciales y finales por chunk.
- Detección nativa de fin de turno (`<EOU>`) y de fin de bloque (`<EOB>`) mediante tokens especiales en la salida del joint network.
- Tres perfiles de latencia seleccionables según el compromiso entre latencia y throughput: 160 ms, 320 ms y 1.280 ms.
- Timestamps de tokens y debouncing determinista de `<EOU>` basado en tiempo de audio (gestionado por el SDK BuilderHelmAudio).
- Ejecución completamente en dispositivo sobre Apple Silicon (Neural Engine vía `CPU_AND_NE`), sin conexión a red.
- Integración con Swift mediante `LiveCaptioner` y sesiones de streaming con chunks PCM Float32 mono a 16 kHz.
- Sin soporte multilingüe: únicamente inglés.
- Sin capacidades de visión, audio generativo ni tool calling (es un modelo ASR puro).

## Casos de uso

- Subtitulado en directo en aplicaciones macOS e iOS: el perfil `320ms/` ofrece actualizaciones parciales cada 320 ms con 9,34 ms de latencia mediana por chunk en M5, adecuado para captioning en tiempo real de videollamadas o vídeos reproducidos localmente.
- Agentes de voz en dispositivo: la detección nativa de `<EOU>` permite cerrar turnos de conversación sin un VAD externo, reduciendo la latencia percibida en asistentes conversacionales que corren íntegramente en el Mac o iPhone del usuario.
- Dictado y transcripción de notas de reuniones: el perfil `1280ms/` maximiza el throughput para transcribir audio grabado o flujos casi en directo con menor coste por segundo procesado.
- Automatización de flujos de trabajo con comandos de voz: al ejecutarse sobre Neural Engine sin red, se puede integrar en apps de productividad que necesitan transcripción privada de audio sensible sin enviar datos a la nube.
- Accesibilidad: subtítulos en tiempo real para personas con discapacidad auditiva en aplicaciones nativas de Apple, con privacidad total al no salir el audio del dispositivo.
- Transcripción de contenido multimedia en pipelines locales: procesar archivos de audio o vídeo en lotes mediante el SDK Swift para generar transcripciones indexables con marcas temporales por token.
- Prototipado de interfaces conversacionales en iOS 17+: el perfil `160ms/` está pensado para agentes de voz de ultra baja latencia y captioning en vivo donde la respuesta rápida prima sobre la precisión máxima.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| WER (fixture de referencia) | 0,00 % | perfil `320ms/`, Apple M5 |
| Velocidad de inferencia | 68,6× tiempo real | perfil `320ms/`, Apple M5, `CPU_AND_NE` |
| Latencia mediana por chunk | 9,34 ms | perfil `320ms/`, Apple M5 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, WER sobre LibriSpeech u otros corpus estándar) en la información disponible. Los datos anteriores proceden de la validación del autor sobre un fixture de referencia concreto.

## Requisitos de hardware

- VRAM/RAM estimada: cada perfil ocupa aproximadamente 214 MB en disco (encoder ~203,6 MB, decoder 7,52 MB, joint 2,68 MB, vocabulario 0,02 MB); el repositorio completo pesa 0,6 GB.
- GPU recomendadas: Apple Silicon (M1 o superior). La validación actual se realizó en un Apple M5 con `CPU_AND_NE` (CPU + Neural Engine).
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon y en dispositivos iOS 17+ compatibles; no está pensado para GPUs NVIDIA ni CUDA.
- Opciones de despliegue: Core ML nativo en macOS 14+ e iOS 17+; SDK Swift BuilderHelmAudio para streaming; descarga de perfiles mediante `hf download`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo Core ML de ASR).
- Latencia y throughput: 9,34 ms de latencia mediana por chunk y 68,6× tiempo real en el perfil `320ms/` sobre M5. No se documentan métricas para los perfiles `160ms/` y `1280ms/`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / streaming | Idiomas | Licencia | Plataforma |
|---|---|---|---|---|---|
| Parakeet Realtime EOU 120M · Core ML | 120 M | Streaming por chunks (160/320/1280 ms) | inglés | NVIDIA Open Model License | Apple Silicon (Core ML) |
| nvidia/parakeet_realtime_eou_120m-v1 | 120 M | Streaming por chunks | inglés | NVIDIA Open Model License | NeMo / GPU NVIDIA |
| Whisper (small/base) | 39–244 M | No streaming nativo (ventanas de 30 s) | multilingüe | MIT | CPU/GPU, múltiples runtimes |

La comparativa con Whisper es orientativa: Whisper no ofrece streaming nativo ni detección de fin de turno, y su licencia MIT es más permisiva, pero no está optimizado para latencia por chunk en Neural Engine. No se dispone de datos de benchmarks comparativos publicados en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no es adecuado para transcripción multilingüe.
- La licencia NVIDIA Open Model License impone condiciones específicas para uso comercial y redistribución; es necesario revisar el texto completo antes de integrarlo en productos.
- El modelo está compilado exclusivamente para Core ML y Apple Silicon (macOS 14+, iOS 17+); no se puede ejecutar en GPUs NVIDIA, Linux ni Windows.
- El WER de 0,00 % reportado corresponde a un fixture de referencia concreto y no debe extrapolarse a condiciones reales de ruido, acentos o audio telefónico.
- Al ser un modelo ASR, puede producir transcripciones erróneas en audio con solapamiento de hablantes, ruido de fondo o vocabulario técnico poco representado.
- La detección de `<EOU>` puede requerir ajuste del parámetro `eouDebounceMilliseconds` según el caso de uso para evitar cortes prematuros o tardíos de turno.
- No se documentan sesgos específicos del modelo en la información disponible, aunque al estar entrenado principalmente con datos en inglés hereda los sesgos del corpus original de NVIDIA.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una conversión reciente sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/parakeet-realtime-eou-120m-coreml
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet_realtime_eou_120m-v1
- Perfil del autor en Hugging Face: https://huggingface.co/BuilderHelm
- SDK Swift BuilderHelmAudio: https://github.com/BuilderHelm/BuilderHelmAudio
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- ZenVoice (producto del autor): https://getzenvoice.com
- Descarga ZenVoice para Mac: https://getzenvoice.com/download
