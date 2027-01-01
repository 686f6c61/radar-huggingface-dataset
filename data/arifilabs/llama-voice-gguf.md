# ArifiLabs/llama-voice-gguf

## Resumen

`ArifiLabs/llama-voice-gguf` no es un modelo de lenguaje generativo al uso, sino un repositorio índice y un paquete de descarga "todo en uno" (bundle) para la cadena de herramientas `llama-voice.cpp` de ArifiLabs. Contiene pesos en formato GGUF de 25 modelos de voz independientes organizados por etapa del pipeline (limpieza, detección de turno, STT, identificación de hablante y TTS) y sirve de respaldo a los comandos `llama-voice-cli --download lite` / `balanced` / `studio`.

Los metadatos del Hub indican 455.944.695 parámetros de pesos y un tamaño de repositorio de 2,5 GB, procedente de la suma de los múltiples GGUFs empaquetados. Su relevancia actual es doble: por un lado, permite desplegar voz local (VAD, transcripción, diarización y síntesis) sin Python y con verificación SHA-256; por otro, el propio autor anuncia su deprecación futura en favor de **Sada**, un motor de audio Vulkan de nueva implementación que sustituirá a `llama-voice.cpp` y moverá los modelos pequeños (menos de 300 MB) a pesos `F16`/`F32` sin cuantización.

El repositorio está bajo licencia Apache-2.0, tiene 3.303 descargas y 1 "like", y su última actualización es del 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un único modelo: bundle de 25 modelos de voz independientes (denoiser, VAD/EOT, STT Conformer y Whisper, diarización ResNet, TTS). El repo se etiqueta como `audio-to-audio` |
| Parametros totales | 455.944.695 (metadatos del Hub, suma de los pesos del bundle) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF `Q8_0` y `Q5_0` (en proceso de deprecación a favor de `F16`/`F32` en Sada) |
| Idiomas soportados | No disponible en la ficha del Hub. La model card menciona: inglés en Breeze-TTS-2, 14 idiomas en Cohere Transcribe, 99 idiomas en Whisper, 600+ en OmniVoice |
| Licencia | Apache-2.0 (licencia del metadato del repo). La model card indica licencias por submodelo, incluyendo Breeze-NC, MIT, BSD-2-Clause y OpenMDW-1.1 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura de un modelo propio ni datos de entrenamiento (tokens, composición del dataset, RLHF/DPO): es un paquete de distribución. Los submodelos que contiene abarcan familias heterogéneas: denoisers causales DPDFNet a 16/48 kHz, detectores de voz y fin de turno como SAVA (25,5 M parámetros) o Silero-VAD v5 (1,18 MiB), clasificadores de habla ambiental (Sidechat), sistemas STT como Cohere Transcribe 2.0 Nano y Whisper Large v3 Turbo (582 MiB, 99 idiomas), diarizadores con solapamiento como Nemotron-3 Diarization (hasta 8 hablantes) o WeSpeaker ResNet34-LM (12,7 MiB), y sintetizadores TTS como Kokoro-82M, Qwen3-TTS-12Hz, OmniVoice, Breeze-TTS-2 y Kale Nano.

La innovación técnica destacable no es de entrenamiento sino de ingeniería de despliegue: un runtime en C++ (`llama-voice.cpp v0.7.3`) que permite descargar solo los GGUFs necesarios con verificación SHA-256 sin dependencias de Python, y que según el autor logra entre 161x y 654x tiempo real en CPU con 0 MiB de GPU y 400 ms de AEC Bluetooth con auto-relock. El plan anunciado es migrar a **Sada**, un motor de audio Vulkan de nueva implementación (clean-room) que sustituirá a `llama-voice.cpp`.

## Capacidades

- Detección de actividad de voz (VAD) y predicción de fin de turno con 4 horizontes temporales (SAVA, Silero-VAD-v5).
- Separación y extracción de hablante objetivo en condiciones de solapamiento (VoxLock, 24 ms).
- Reducción de ruido causal a 16 kHz y 48 kHz con modo natural (DPDFNet, 5 variantes).
- Reconocimiento de voz (STT): Cohere Transcribe 2.0 Nano (14 idiomas), Cohere Transcribe 2.0 (2B), Whisper Large v3 Turbo y Tiny (99 idiomas), Moonshine Streaming Medium en inglés.
- Diarización de hasta 8 hablantes con solapamiento (Nemotron-3 Diarization) e identificación de hablante con VoicePrint (WeSpeaker, 0,00 % EER según la model card).
- Wake word hands-free 24/7 (openWakeWord) y clasificación de charla ambiental o de televisión (Sidechat).
- Síntesis de voz (TTS): Kokoro-82M con 54 voces, Qwen3-TTS-12Hz en streaming con modo `--instruct` (512 ms hasta el primer audio), OmniVoice con clonación zero-shot en 600+ idiomas y diseño de voz, Breeze-TTS-2 con marcadores `(laugh)`/`(sigh)`.
- Integración con el stack Wyoming y cadena audio-a-audio completa.
- No se documentan capacidades de razonamiento, generación de código, matemáticas ni visión: se trata de una cadena de voz, no de un LLM conversacional.

## Casos de uso

- Asistentes de voz para hogar inteligente: combinar DPDFNet-8 (denoising sin GPU) + SAVA (VAD/EOT) + Cohere Transcribe 2.0 Nano permite respuestas locales en menos de 200 ms sin depender de un LLM de texto local.
- Dictado y transcripción en portátiles sin GPU: Kokoro-82M (22,8x tiempo real) o Kale Nano (22,6 MiB, 91x en CPU) ofrecen transcripción y lectura de matemáticas y código en máquinas de 8 GB.
- Reuniones multiponente: Nemotron-3 Diarization (360,7x tiempo real en Vulkan) + WeSpeaker para verificación de hablantes permiten transcribir y etiquetar reuniones de hasta 8 participantes con solapamiento.
- Atención telefónica o VoIP: el bundle `balanced` (834 MiB) con AEC Bluetooth de 400 ms y extracción de hablante objetivo en 24 ms es adecuado para llamadas con ruido de fondo.
- Clonación de voz y creación de contenido: OmniVoice Q5_0 (414 MiB, ~4x tiempo real) clona cualquier hablante a partir de 5 segundos y admite acentos regionales en 600+ idiomas.
- Vídeos y pódcast en inglés con actuación: Breeze-TTS-2 + Overtone Base 48 kHz para frases naturales con marcadores de risa o suspiro y salida de 12 a 24 kHz.
- Sistemas embebidos y edge: Whisper Tiny (36,9 MiB) y Silero-VAD-v5 (1,18 MiB, 1.819x tiempo real) caben en dispositivos de 2-4 GB.
- Despliegue de pipelines de voz reproducibles en CI: `llama-voice-cli --download <pack>` descarga solo los GGUFs necesarios con verificación SHA-256 y sin Python.

## Benchmarks y rendimiento

La información disponible no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER, MOS) comparados con modelos externos. La model card sí reporta cifras del runtime propio:

| Metrica | Valor (fuente: model card) |
|---|---|
| Velocidad CPU del bundle (llama-voice.cpp v0.7.3) | 161x a 654x tiempo real con 0 MiB GPU |
| Kokoro-82M | 22,8x tiempo real |
| Kale Nano (22,6 MiB) | 91x tiempo real en CPU |
| Cohere Transcribe 2.0 Nano | 177x RT en Vulkan / 79x RT en CPU |
| Whisper Large v3 Turbo | 57,7x tiempo real |
| WeSpeaker ResNet34-LM | 0,00 % EER (VoicePrint) |
| Nemotron-3 Diarization | 360,7x RT en Vulkan / 140x en CPU |
| Qwen3-TTS-12Hz | 512 ms hasta el primer audio |
| SAVA (VAD + EOT) | 29,3x RT en una CPU de 1 núcleo |
| Silero-VAD-v5 | 1.819x tiempo real |

La página de benchmarks del proyecto (`arifilabs.com/llama-voice-cpp/benchmarks.html`) se menciona como referencia para comparar en vivo los 25 modelos, pero no se aportan valores detallados en la información proporcionada. No se han publicado resultados de benchmarks en la información disponible para métricas de calidad estándar.

## Requisitos de hardware

- VRAM: el bundle `lite` (485 MiB) es CPU-only; `balanced` (834 MiB) y `studio` (986 MiB) están pensados para uso con GPU opcional; los submodelos individuales van desde 1,18 MiB (Silero-VAD) hasta 582 MiB (Whisper Large v3 Turbo) y 2B en Cohere Transcribe 2.0.
- GPU recomendadas: según la model card, buena parte de la cadena funciona con 0 MiB de GPU; las variantes Vulkan (Cohere Nano, Nemotron Diarization, Moonshine Streaming) aceleran en GPUs con soporte Vulkan. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU consumer: sí, los modelos de menos de 300 MB (VAD, wake word, denoisers, WeSpeaker) caben en cualquier GPU consumer o incluso solo CPU; Whisper Turbo (582 MiB) y Cohere 2.0 (2B) requieren cuantización para GPUs de gama baja.
- Opciones de despliegue: `llama-voice.cpp` (CLI `llama-voice-cli`) como runtime principal, con integración Wyoming; compatible con archivos GGUF estándar, por lo que también aplican runtimes GGUF como llama.cpp. El motor **Sada** (Vulkan, clean-room) es el reemplazo anunciado.
- Latencia y throughput: según la model card, sub-200 ms en respuestas locales con el stack de hogar inteligente, 512 ms de TTFA en Qwen3-TTS-12Hz, 8,35 ms en Srota-Turn y 161x-654x tiempo real en CPU para el bundle completo.

## Comparativa con modelos similares

| Modelo / stack | Tipo | Tamano | Idiomas | Licencia | Observaciones |
|---|---|---|---|---|---|
| ArifiLabs/llama-voice-gguf | Bundle de 25 modelos de voz GGUF | 455,9M parámetros (2,5 GB de repo) | Según submodelo | Apache-2.0 (con submodelos de otras licencias) | Runtime C++ sin Python, CPU-only en pack lite |
| Whisper Large v3 Turbo (ArifiLabs/Whisper-Large-v3-Turbo-GGUF) | STT | 582 MiB | 99 | MIT | Solo transcripción; usada como fallback en este bundle |
| Cohere Transcribe 2.0 Nano (ArifiLabs) | STT | No disponible (parte del bundle) | 14 | Apache-2.0 | Default diario del stack; 177x RT en Vulkan |
| OmniVoice Q5_0 (ArifiLabs) | TTS con clonación | 414 MiB | 600+ | Apache-2.0 | Alternativa TTS del bundle; clonación zero-shot |
| Qwen3-TTS-12Hz (ArifiLabs) | TTS en streaming | No disponible | No disponible | Apache-2.0 | TTFA de 512 ms, modo `--instruct` |

No se dispone de comparativas con stacks de voz de otros proyectos (por ejemplo, pipelines basados en Whisper + Coqui o F5-TTS) en la información proporcionada, por lo que no se pueden dar cifras comparativas fiables.

## Limitaciones y advertencias

- **Deprecación anunciada**: el autor declara que `llama-voice.cpp` será sustituido por **Sada**, motor Vulkan clean-room, y que los ficheros `Q8_0` y `Q5_0` de este repo pasarán a estar deprecados. Los pesos pequeños se moverán a `F16`/`F32` sin cuantización. El repositorio se mantendrá como archivo histórico para no romper `llama-voice.cpp v0.7.3`.
- **Licencias heterogéneas**: aunque el metadato del repo dice Apache-2.0, la model card indica que varios submodelos tienen licencias distintas (MIT, BSD-2-Clause, OpenMDW-1.1 y Breeze-NC). El uso comercial de Breeze-TTS-2 puede estar restringido por su cláusula NC; hay que revisar cada submodelo antes de producción.
- **No es un LLM**: no tiene capacidades de razonamiento general, código ni visión; es una cadena de audio a audio. No se debe presentar como modelo conversacional.
- **Idiomas**: la ficha del Hub no lista idiomas; las coberturas (99, 14 o 600+ idiomas) dependen del submodelo elegido, no del bundle agregado.
- **Riesgo de alucinación**: los modelos STT pueden transcribir texto inexistente en silencios o ruido, especialmente en idiomas con pocos datos de entrenamiento; conviene combinar con VAD y verificación de hablante.
- **Sesgos**: no se documentan evaluaciones de sesgo por edad, género o acento; la clonación de voz (OmniVoice) puede replicar acentos y características de hablantes con consecuencias legales y éticas.
- **Benchmarks de calidad**: no hay métricas de WER ni MOS publicadas en la información disponible; las velocidades reportadas son del runtime del autor y no se han verificado de forma independiente.
- **Requisitos de almacenamiento**: aunque los packs pesan entre 485 MiB y 986 MiB, el repositorio completo son 2,5 GB; la descarga selectiva mediante la CLI es importante para evitar transferencias innecesarias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/llama-voice-gguf
- Proyecto GitHub `llama-voice.cpp`: https://github.com/ArifiLabs/llama-voice.cpp
- Página de benchmarks del proyecto: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Colección completa "Local Voice AI (GGUF)": https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Submodelos relevantes del bundle:
  - https://huggingface.co/ArifiLabs/DPDFNet-GGUF
  - https://huggingface.co/ArifiLabs/SAVA-GGUF
  - https://huggingface.co/ArifiLabs/Silero-VAD-v5-GGUF
  - https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF
  - https://huggingface.co/ArifiLabs/Whisper-Large-v3-Turbo-GGUF
  - https://huggingface.co/ArifiLabs/Nemotron-3-Diarization-GGUF
  - https://huggingface.co/ArifiLabs/WeSpeaker-ResNet34-LM-GGUF
  - https://huggingface.co/ArifiLabs/OmniVoice-GGUF
  - https://huggingface.co/ArifiLabs/Qwen3-TTS-12Hz-GGUF
  - https://huggingface.co/ArifiLabs/Breeze-TTS-2-GGUF
  - https://huggingface.co/ArifiLabs/Kokoro-82M-GGUF
