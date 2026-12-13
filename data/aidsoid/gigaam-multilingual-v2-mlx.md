# aidsoid/GigaAM-Multilingual-v2-mlx

## Resumen

GigaAM-Multilingual-v2-mlx es una conversión nativa a Apple MLX del modelo de reconocimiento automático del habla (ASR) `ai-sage/GigaAM-Multilingual-v2`, desarrollado originalmente por Salute Developers (Sber). Se trata de un sistema ASR multilingüe que cubre 21 idiomas más un modo automático, con especial énfasis en ruso y otras lenguas de la órbita postsoviética, pero con cobertura relevante de idiomas europeos como español, francés, alemán, italiano, neerlandés, polaco y portugués.

La arquitectura es un encoder Zapformer de 25 capas con acondicionamiento FiLM y una cabeza RNN-T de tipo SentencePiece con 4027 clases. El modelo suma 771 353 916 parámetros activos y unos 1,5 GB en safetensors. La conversión a MLX elimina por completo la dependencia de PyTorch en tiempo de ejecución, lo que permite ejecutar inferencia eficiente en Apple Silicon (M1/M2/M3/M4) sin necesidad de capas de compatibilidad.

Su relevancia actual radica en dos factores: por un lado, ofrece streaming causal en tiempo real con paquetes de 160, 320 y 640 ms, timestamps a nivel de palabra y VAD opcional implementado también en MLX puro; por otro, demuestra que es posible portar un ASR de producción a MLX manteniendo paridad numérica con PyTorch (diferencia media absoluta en el encoder inferior a 6,8e-6) y ganando un orden de magnitud en velocidad sobre CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (encoder de 25 capas, 1024 / 1280 @2x / 1024, activaciones SwishL/SwishR) con FiLM en capas 3, 7, 11, 15, 19, 23 y fusión tardía residual FP32 (1152 -> 2048 -> 1024); cabeza RNN-T SentencePiece de 4027 clases |
| Parametros totales | 771 353 916 parámetros activos (612 tensores de encoder/FiLM en float16, 15 tensores de cabeza y condicionamiento de idioma en float32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; procesa audio de duración variable (validado con clips de 19 s y audio de 22 minutos) |
| Tipos de cuantizacion | float16 y float32 (soportados por el runtime MLX); no se documentan cuantizaciones de 4 u 8 bits |
| Idiomas soportados | 21 + auto: ru, en, kk (alias kz), ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt; admite mezclas ponderadas y listas por batch |
| Licencia | MIT |
| Formato de pesos | safetensors (~1,5 GB), librería mlx |

## Arquitectura y entrenamiento

El modelo base es un ASR de tipo encoder-decoder con encoder Zapformer, una variante de transformer con capas de atención y convolución diseñada para secuencias de audio largas. La conversión a MLX replica fielmente la rama `rnnt` del modelo original: 25 capas de encoder con dimensiones 1024 / 1280 @2x / 1024, activaciones SwishL y SwishR, acondicionamiento FiLM en seis capas concretas y una fusión tardía residual en FP32 que proyecta 1152 -> 2048 -> 1024. La cabeza de decodificación es un RNN-T con vocabulario SentencePiece de 4027 clases y `max_symbols_per_step=3`.

El condicionamiento por idioma se implementa mediante tensores específicos en float32 (15 tensores de cabeza y language-conditioning), lo que permite seleccionar idioma en tiempo de inferencia, cambiar de idioma en mitad de un stream (reseteando el estado) o combinar idiomas con pesos. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; esos detalles corresponden al modelo original `ai-sage/GigaAM-Multilingual-v2` y no se reproducen aquí. La innovación técnica destacable del port es la paridad numérica con PyTorch (diferencia media absoluta en encoder <= 6,8e-6, máxima <= 2,8e-4) y la implementación de VAD Conformer en MLX puro, sin dependencias de PyTorch.

## Capacidades

- Transcripción ASR full-context y en modo batch con longitudes variables.
- Streaming causal en tiempo real con paquetes de 160, 320 y 640 ms.
- Timestamps a nivel de palabra.
- Detección de actividad de voz (VAD) opcional implementada en MLX puro.
- Selección de idioma por inferencia: modo `auto`, idioma único, mezclas de igual peso (`"ru-en"`), mezclas ponderadas (`{"ru": 0.7, "en": 0.3}`) y listas por batch.
- Cambio dinámico de idioma en mitad de un stream (resetea el estado del stream).
- Cobertura de 21 idiomas, con foco en ruso, kazajo, kirguís, uzbeko, bielorruso, bashkir, tártaro, georgiano, armenio, turcomano, azerí y tayiko, además de inglés, francés, español, alemán, italiano, neerlandés, polaco y portugués.
- Ejecución sin PyTorch en tiempo de ejecución, solo con MLX.
- Interfaz Python (`load_model`, `transcribe`, `create_stream`) y CLI (`gigaam-mlx`).

## Casos de uso

- Transcripción de reuniones y actas: el modelo procesa audio largo (validado con 22 minutos) con VAD para segmentar y timestamps por palabra, lo que permite generar actas alineadas con hablantes y marcas temporales en portátiles Apple Silicon.
- Subtitulado en directo: el streaming causal con paquetes de 320 ms y latencia de ~30,9 ms por paquete en FP16 permite generar subtítulos casi en tiempo real en una M2 Max sin GPU dedicada.
- Asistentes de voz locales en macOS/iOS: al no depender de PyTorch y ejecutarse sobre MLX, se integra en apps nativas de Apple con un consumo de memoria contenido (2,34 GB de pico en FP16 para 22 minutos de audio).
- Transcripción multilingüe de contenido europeo: la cobertura de es, fr, de, it, nl, pl y pt permite transcribir pódcasts o vídeos en varios idiomas con un solo modelo, seleccionando idioma por fichero o por batch.
- Análisis de llamadas de atención al cliente: la mezcla ponderada de idiomas (`{"ru": 0.7, "en": 0.3}`) y el cambio dinámico en stream sirven para conversaciones con code-switching, habituales en soporte técnico internacional.
- Investigación en ASR multilingüe: la paridad numérica con PyTorch y la implementación MLX pura permiten reproducir experimentos y comparar latencias entre backends sin reescribir pipelines.
- Pipelines de datos a gran escala en estaciones Apple: el throughput de ~157x tiempo real en FP16 (8,43 s para 22 minutos) hace viable transcribir lotes grandes de audio en un solo equipo.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en Apple Silicon M2 Max:

| Escenario | FP16 | FP32 | Referencia PyTorch CPU |
|---|---|---|---|
| Clip de 19,0 s | 0,131 s (~146x tiempo real) | 0,147 s (~129x) | 2,007 s (~9,5x) |
| Streaming 320 ms (paquetes de 320 ms) | 30,9 ms/paquete (~10,3x) | 34,3 ms/paquete (~9,2x) | No disponible |
| Streaming 320 ms (paquetes de 200 ms) | 19,2 ms/paquete | 21,9 ms/paquete | No disponible |
| Audio completo de 22 min con VAD (1319,4 s, warmed) | 8,43 s (~157x, pico 2,34 GB) | 9,93 s (~133x, pico 4,65 GB) | No disponible |

Paridad con PyTorch: diferencia media absoluta en encoder <= 6,8e-6 (máxima <= 2,8e-4) y texto decodificado, timestamps y deltas de streaming (160/320/640 ms) idénticos en los modos `auto`, `ru`, `en` y `ru-en`. No se han publicado resultados de benchmarks estándar (WER, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: ~1,5 GB para los pesos; pico de 2,34 GB en FP16 y 4,65 GB en FP32 procesando 22 minutos de audio con VAD y batch_size=4.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El modelo está pensado exclusivamente para MLX, por lo que no aplica a A100, H100 ni RTX 4090 sin reconversión.
- Cabe en cualquier Mac con Apple Silicon; los 2,34 GB de pico en FP16 son asumibles incluso en configuraciones de 8 GB de memoria unificada.
- Opciones de despliegue: `gigaam-mlx` (Python y CLI), instalable vía `pip install git+https://github.com/aystream/gigaam-mlx.git`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son runtimes para LLM, no para este ASR).
- Latencia y throughput: ~146x tiempo real en FP16 para clips cortos, ~157x para audio largo con VAD, y ~30,9 ms por paquete en streaming de 320 ms en M2 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Streaming | Licencia | Runtime |
|---|---|---|---|---|---|
| GigaAM-Multilingual-v2-mlx | 771 M | 21 + auto | Sí (160/320/640 ms) | MIT | MLX (Apple Silicon) |
| Whisper large-v3 (OpenAI) | ~1550 M | ~99 | No nativo (por chunks) | MIT | PyTorch, CTranslate2, whisper.cpp |
| Whisper small (OpenAI) | ~244 M | ~99 | No nativo | MIT | PyTorch, whisper.cpp |
| GigaAM-Multilingual-v2 (original) | 771 M | 21 + auto | Sí | MIT | PyTorch |

La comparación con Whisper es la más habitual en ASR multilingüe: Whisper cubre más idiomas y tiene ecosistema más amplio, pero no ofrece streaming causal nativo ni timestamps por palabra tan directos, y su ejecución en Apple Silicon requiere conversiones (whisper.cpp, MLX Whisper). GigaAM-Multilingual-v2-mlx prioriza idiomas de la órbita postsoviética y un subconjunto europeo, con streaming nativo y VAD integrado. No se dispone de comparativas de WER entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un port de inferencia: no se documentan datos de entrenamiento, composición del dataset ni procesos de alineación (RLHF/DPO) en la información disponible.
- El modelo está limitado a Apple Silicon por depender de MLX; no se puede desplegar en GPU NVIDIA o AMD sin reconversión.
- La cobertura de 21 idiomas no incluye muchos idiomas asiáticos, africanos o amerindios; para esos casos hay que recurrir a otros modelos.
- No se publican métricas de calidad (WER/CER) en la información disponible, por lo que la evaluación de precisión por idioma queda pendiente de validación propia.
- El cambio dinámico de idioma en streaming resetea el estado del stream, lo que puede producir discontinuidades si se abusa de la función.
- El modelo está pensado para ASR; no realiza traducción, diarización de hablantes ni comprensión semántica.
- Licencia MIT permite uso comercial, pero conviene revisar la licencia del modelo base `ai-sage/GigaAM-Multilingual-v2` y del repositorio `salute-developers/GigaAM` para confirmar compatibilidad en productos derivados.
- Al ser un mirror de `aystream/GigaAM-Multilingual-v2-mlx` en la revisión `7b1658a9`, la disponibilidad futura depende del mantenedor original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidsoid/GigaAM-Multilingual-v2-mlx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Mirror original: https://huggingface.co/aystream/GigaAM-Multilingual-v2-mlx
- Repositorio del port MLX: https://github.com/aystream/gigaam-mlx
- Repositorio del modelo original: https://github.com/salute-developers/GigaAM
- App que aloja el mirror: https://awnsy.com
