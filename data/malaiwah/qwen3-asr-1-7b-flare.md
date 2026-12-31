# malaiwah/Qwen3-ASR-1.7B-FLARE

## Resumen

Qwen3-ASR-1.7B-FLARE es un núcleo de ejecución (runtime core) del modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-1.7B, empaquetado por el usuario malaiwah para el runtime Hyperflare (`flare`) de NVIDIA. No es un modelo nuevo: es una captura estática del pipeline completo de speech-to-text de Qwen3-ASR en 7 grafos CUDA, producida con la herramienta `ignition-audio` a partir del snapshot BF16 fijado en el commit `7278e1e70fe206f11671096ffdd38061171dd6e5`.

El núcleo encapsula el extractor de características mel y el codificador de audio (`Qwen3AsrAudioEncoder`), así como el decodificador de texto (`Qwen3AsrTextDecoder`), y expone dos interfaces compatibles con la API de OpenAI: `/v1/audio/transcriptions` para transcripción multilingüe y `/v1/chat/completions` con contenido `input_audio` para transcripción con contexto preactivado mediante instrucciones de sistema.

Su relevancia radica en el consumo de recursos: con los pesos BF16 completos (3,90 GiB) el modelo ocupa 4,91 GiB (`5 030 MiB`) de VRAM residente en una RTX PRO 6000 Blackwell, frente a los ~24 GiB que reserva por defecto una instancia de vLLM, con un arranque de 2,0 s y latencias de 155,9–201,8 ms para clips de 3,5–5,0 s. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: extractor GPU Whisper 128-Mel + `Qwen3AsrAudioEncoder` (BF16 + base DFT/mel FP32) y decodificador `Qwen3AsrTextDecoder` (Qwen3, 28 capas, 2 048 dim) |
| Parametros totales | 1,7B (denominación del modelo base; desglose por componente no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2 048 tokens (prefill en bloques de 1 024 tokens); ventana de audio de 30 s (480 000 muestras a 16 kHz); atención con ventana de 104 tokens (8,0 s) en el codificador de audio |
| Tipos de cuantizacion | BF16; `lm_head` ligado a `embed_tokens` para ahorrar 593,5 MiB. No se documentan otras cuantizaciones |
| Idiomas soportados | 30 idiomas canónicos Qwen3-ASR, 30 alias ISO-639-1 y 22 dialectos chinos / acentos ingleses (según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) + grafos CUDA estáticos del runtime `flare`; tamaño del repositorio 4,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un `Qwen3ASRForConditionalGeneration` capturado en 7 grafos CUDA estáticos (`init`, `restore`, `snapshot`, `resume`, `audio_encode`, `prefill_1024`, `decode_1`). La etapa de audio calcula espectrogramas log-mel Slaney de 128 bins a 16 000 Hz (`n_fft = 400`, `hop_length = 160`), con kernels DFT `Conv1d` periódicos de Hann estáticos que evitan el workspace de cuFFT. El codificador reduce ventanas de 100 frames (1,0 s) mediante tres capas `Conv2d(stride=2)`, lo que produce 13 tokens por segundo (hasta 390 tokens de audio por ventana de 30 s), y aplica 24 capas Transformer bidireccionales de 1 024 dimensiones con atención en ventana de 104 tokens (8,0 s) y un adaptador 1024 → 2048.

El decodificador de texto es un Qwen3 de 28 capas y 2 048 dimensiones, con 16 cabezas de consulta, 8 cabezas KV, QK-RMSNorm y un vocabulario de 151 936 tokens. Implementa inyección acumulativa de tokens suaves `<|audio_pad|>`, lo que permite tanto la transcripción pura como la transcripción condicionada por contexto en formato conversacional. Los pesos se derivan del checkpoint BF16 de `Qwen/Qwen3-ASR-1.7B` fijado en el commit indicado y se firman con la clave Ed25519 de publicación de `malaiwah`. No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Reconocimiento automático del habla multilingüe (speech-to-text) sobre audio de hasta 30 s por ventana de procesamiento.
- Detección automática de idioma, que emite el formato `language <Detected><asr_text><transcript>`.
- Transcripción con idioma explícito, que fuerza la salida limpia de texto sin prefijo de idioma.
- Priming de vocabulario mediante el parámetro `prompt` en `/v1/audio/transcriptions`.
- Transcripción condicionada por contexto a través de `/v1/chat/completions` con partes de contenido `input_audio` en formato WAV y mensajes `system` que priman vocabulario de dominio.
- Compatibilidad con la API de OpenAI para endpoints de transcripción y chat completions.
- Cobertura de 30 idiomas canónicos Qwen3-ASR, 30 alias ISO-639-1 y 22 dialectos chinos / acentos ingleses.
- No se documentan capacidades de visión, generación de texto general, tool calling ni razonamiento multi-paso en la información proporcionada.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo gestiona clips de hasta 30 s por ventana con detección de idioma automática, y la primitiva de vocabulario permite fijar nombres propios y terminología interna mediante `prompt`.
- Subtitulado y postproducción de audio: con latencias de 155,9–201,8 ms para clips de 3,5–5,0 s (~25x tiempo real), se puede transcribir en lotes con un consumo de 4,91 GiB de VRAM que cabe en una GPU de consumo.
- Servicios de voz para atención al cliente: la interfaz `/v1/chat/completions` con `input_audio` permite transcribir turnos de conversación manteniendo contexto de dominio en el mensaje `system`, integrándose en el mismo cliente que ya consume la API de OpenAI.
- Transcripción de audio con jerga técnica: en la prueba documentada con voz clonada en inglés de 8,48 s, la transcripción con contexto resolvió de forma determinista términos de dominio (`"Flair"` → `"Flare"`) en 273,6 ms (31x tiempo real).
- Despliegue en el borde o en hardware Blackwell de gama alta: el núcleo BF16 está orientado a SM120 (RTX 5070 12 GB, RTX 5080 16 GB, RTX 5090 32 GB, RTX PRO 6000 Blackwell 96 GB), lo que permite servir ASR en estaciones de trabajo sin reservas de VRAM de 24 GiB.
- Pipeline de ASR+TTS emparejado: el repositorio companion `malaiwah/Qwen3-TTS-12Hz-1.7B-Base-FLARE` y los servidores `qwen3-asr-server` y `qwen3-tts-server` con `--backend flare` permiten montar una cadena de voz bidireccional con la misma pila de ejecución.
- Evaluación e investigación en reconocimiento de habla: los grafos estáticos y la API documentada facilitan reproducir la latencia y el consumo de VRAM en distintos hardware, así como probar variantes de cuantización o empaquetado del mismo checkpoint base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay cifras de MMLU, HumanEval, GSM8K ni WER/WER por idioma). Sí se documentan métricas operativas medidas en la model card sobre una NVIDIA RTX PRO 6000 Blackwell con CUDA 13.2:

| Metrica | Valor | Condiciones |
|---|---|---|
| Arranque en frio a estado operativo | 2,0 s | VRAM residente 5 030 MiB (vs. ~24 GiB de reserva por defecto en vLLM) |
| Latencia extremo a extremo de `/v1/audio/transcriptions` | 155,9–201,8 ms | Clips de 3,5–5,0 s en inglés, chino, japonés y coreano (~25x tiempo real) |
| Latencia de `/v1/chat/completions` con primado de contexto | 273,6 ms | Clip de voz clonada de 8,48 s en inglés (31x tiempo real) |
| VRAM residente | 5 030 MiB (4,91 GiB) | Rama `gb202`, TP1 (`gb202-tp1`) |
| Pesos almacenados | 3,90 GiB | BF16 completo, embeddings ligados |

## Requisitos de hardware

- VRAM estimada para inferencia: 4,91 GiB (`5 030 MiB`) en BF16 con la rama `gb202` y TP1 documentada. Para otras cuantizaciones no hay datos disponibles.
- GPU recomendadas: RTX 5070 12 GB o superior, RTX 5080 16 GB, RTX 5090 32 GB y RTX PRO 6000 Blackwell 96 GB (SM120). Los grafos y kernels están orientados a sm_120 (Blackwell).
- Cabe en GPU de consumo: sí, en las RTX 50xx indicadas por el autor; no hay datos para arquitecturas anteriores como Ampere o Ada.
- Opciones de despliegue: runtime `flare`/Hyperflare con `flare download` y `flare run` sobre el fichero `model.safetensors`; servidor compatible con OpenAI mediante `malaiwah/qwen3-asr-server` con `--backend flare`; soporte de partes `input_audio` en `NVIDIA/hyperflare-inference@main` (PR `#1652`). No se documenta vLLM, llama.cpp, Ollama ni TGI para este núcleo.
- Latencia y throughput estimados: latencias de 155,9–201,8 ms para clips de 3,5–5,0 s y de 273,6 ms para un clip de 8,48 s; el throughput en peticiones concurrentes no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-FLARE (`malaiwah`) | 1,7B | 2 048 tokens, audio de 30 s | 155,9–201,8 ms en clips de 3,5–5,0 s; 5 030 MiB de VRAM | Apache-2.0 | Hugging Face y GitHub |
| Qwen/Qwen3-ASR-1.7B (base) | 1,7B | No disponible en la información | No disponible | Apache-2.0 | Hugging Face (commit `7278e1e70fe206f11671096ffdd38061171dd6e5`) |
| Qwen3-TTS-12Hz-1.7B-Base-FLARE (`malaiwah`) | 1,7B | No disponible | No disponible en la información | No disponible | Hugging Face |
| Otras alternativas de ASR de ~1,7B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de otros modelos de reconocimiento de habla equivalentes con los que establecer una comparación cuantitativa; la única comparación documentada es la reserva de VRAM frente a vLLM (~24 GiB) y la del núcleo FLARE frente a su propio checkpoint base.

## Limitaciones y advertencias

- El modelo es exclusivamente de ASR: no genera texto libre, no razona y no admite tool calling; su uso está limitado a transcripción de audio.
- La ventana de audio por forward está limitada a 30 s (480 000 muestras a 16 kHz) y el contexto de texto a 2 048 tokens, con prefill en bloques de 1 024; audios más largos requieren segmentación y ensamblado externos.
- El núcleo está orientado a `sm_120` (Blackwell): el despliegue en GPUs Ampere, Ada, Hopper o anteriores al Blackwell no está documentado y puede no ser viable.
- La cuantización disponible es únicamente BF16; no se documentan versiones cuantizadas para reducir VRAM.
- Toda cifra de latencia y arranque medida procede de un único hardware (NVIDIA RTX PRO 6000 Blackwell, CUDA 13.2) y de clips concretos; no se garantiza su traslado a otras configuraciones.
- Las métricas de calidad (tasa de error de palabra por idioma) no están publicadas; los 30 idiomas y 22 dialectos se anuncian como soportados pero sin evaluación en esta información.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado en la misma fecha (2026-12-31), por lo que la pista de uso en producción es nula.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero el núcleo requiere el runtime Hyperflare, cuyas condiciones de uso y compatibilidad no se detallan en la model card.
- Riesgo de alucinación: no se han publicado estudios sobre tasas de alucinación en transcripción; la detección automática de idioma y la salida con prefijos (`language ... <asr_text>`) deben parsearse en producción para evitar contaminación de la transcripción.
- El primado de vocabulario mostró corregir terminología (`"Flair"` → `"Flare"`), lo que implica que un prompt mal elegido puede alterar la transcripción; conviene validar el impacto en dominios sensibles.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/malaiwah/Qwen3-ASR-1.7B-FLARE
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- PR de soporte de `input_audio` en Hyperflare: https://github.com/NVIDIA/hyperflare-inference/pull/1652
- Servidor ASR compatible con OpenAI: https://github.com/malaiwah/qwen3-asr-server
- Servidor TTS compatible con OpenAI: https://github.com/malaiwah/qwen3-tts-server
- Interfaz web de gestión de clonación de voz: https://github.com/malaiwah/qwen3-tts-ui
- Núcleo TTS companion: https://huggingface.co/malaiwah/Qwen3-TTS-12Hz-1.7B-Base-FLARE
