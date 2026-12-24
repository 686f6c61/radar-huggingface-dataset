# mammadsh/kokoro-82m-az

## Resumen

Kokoro-82M Azerbaijani (`mammadsh/kokoro-82m-az`) es un modelo de síntesis de voz (TTS) en azerbaiyano, fine-tuneado por el usuario `mammadsh` a partir de `hexgrad/Kokoro-82M` v1.0. Se trata de un modelo de 82 millones de parámetros con salida a 24 kHz mediante una arquitectura ISTFTNet y un estilo derivado de StyleTTS2, publicado bajo licencia Apache 2.0 y con la librería `kokoro`.

Su valor diferencial es doble: por un lado, incorpora siete voicepacks multilingües en azerbaiyano (4 voces femeninas y 3 masculinas, en formato de tensor `[510, 1, 256]` de Kokoro v1.0); por otro, añade un normalizador textual y G2P a IPA (`az_g2p.py`) determinista y bajo Apache 2.0, sin dependencias de eSpeak ni de código GPL. Esto permite un pipeline de TTS completamente abierto para una lengua de bajos recursos como el azerbaiyano.

El autor publica además réplicas con paridad verificada de resultados para Apple Silicon (MLX) y navegador offline (ONNX/WebGPU/WASM), lo que amplía su aplicabilidad desde servidores CUDA hasta entornos cliente sin conexión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS estilo StyleTTS2 con vocoder ISTFTNet, basada en `hexgrad/Kokoro-82M` v1.0 |
| Parámetros totales | 82 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (TTS; el autor recomienda chunks de hasta 400 tokens IPA) |
| Tipos de cuantización | fp16 y q4f16 en WebGPU; q8 en WebAssembly (réplica ONNX); pesos `.pth` (327 MB) y `.safetensors` en MLX |
| Idiomas soportados | Azerbaiyano (`az`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch), `.safetensors` (MLX/ONNX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Kokoro-82M: generador TTS basado en el enfoque de StyleTTS2 con vocoder ISTFTNet a 24 kHz, 82 M de parámetros y entrada fonética en IPA. El fine-tune en azerbaiyano mantiene la estructura `KModel` original (`kokoro-v1_0.pth`, 327 MB) y añade voicepacks en formato `[510, 1, 256]` compatibles con la versión v1.0.

El autor indica que el corpus de `af_sara` procede de un material con filtro lowpass de 8 kHz, lo que explica su mayor WER con el ASR-1. No se detalla en la información disponible el número total de horas ni la composición exacta del dataset de entrenamiento, salvo la referencia a un ancla de 26,2 h para la voz `af_sara`. Tampoco se documentan fases de RLHF o DPO; el pipeline es puramente supervisado sobre pares texto-audio con transcripción fonética.

Como innovación práctica destacable, el repositorio incluye un normalizador y G2P azerbaiyano (`az_g2p.py`) determinista, con soporte de números, fechas, monedas y ordinales, que convierte texto a IPA sin depender de eSpeak. El chunking automático (`chunk_az_text`) a 400 tokens IPA permite procesar textos largos sin perder coherencia.

## Capacidades

- Síntesis de voz en azerbaiyano a 24 kHz con siete voces (4 femeninas y 3 masculinas).
- Conversión de texto a IPA mediante G2P azerbaiyano determinista, con cobertura de números, fechas, monedas, ordinales y fonología de caracteres como `ə`, `ğ`, `ı`, `İ`, `ö`, `ş`, `ü`, `ç`.
- Control de velocidad (`speed=1.0` configurable en la llamada al modelo).
- Chunking automático de textos largos para evitar colapsos de audio.
- Multi-speaker: selección de voicepack mediante carga de tensor independiente.
- Ejecución en CPU (11,2× tiempo real), CUDA (124–135× RT en L40S), Apple Silicon vía MLX (18,8× RT) y navegador offline (WebGPU 17,8× RT fp16 / 18,6× RT q4f16; WASM 83,1 MB q8).
- No es un modelo de lenguaje: no incluye tool calling, agentes, razonamiento ni capacidades multimodales.

## Casos de uso

- Audiolibros y narración en azerbaiyano: el modelo sintetiza párrafos largos con `chunk_az_text` a 400 tokens IPA y voces naturales (UTMOS hasta 4,165 en `af_nigar`), adecuado para producción editorial.
- Atención al cliente por voz: integración en IVR o asistentes de telefonía para una lengua con pocos recursos, aprovechando los 7 voicepacks para personalizar la marca.
- Accesibilidad y lectores de pantalla: generación de habla en tiempo real en CPU (11,2× RT) para dispositivos sin GPU.
- Aplicaciones web offline en el navegador: la réplica ONNX con WebAssembly (83,1 MB q8) permite ofrecer TTS sin servidor ni conexión en portales de noticias o aplicaciones educativas en azerbaiyano.
- E-learning y cursos de idiomas: generación de audios de ejercicios con distintos acentos y géneros, usando voces masculinas y femeninas con adecuada fidelidad de hablante (similitud hasta 0,974).
- Doblaje y preproducción de vídeo: generación rápida de borradores de locución para sincronizar con guiones antes de grabar con locutor real.
- Sistemas embebidos y Apple Silicon: la variante MLX a 18,8× RT y RTF 0,053 permite TTS local en Mac sin dependencias de red.

## Benchmarks y rendimiento

Evaluación sobre 150 frases en azerbaiyano estrictamente no vistas, cubriendo categorías como `short`, `medium`, `long`, `question`, `exclamation`, números/fechas/monedas/ordinales y fonología de `ə/ğ/ı/İ/ö/ş/ü/ç`. Métricas: inteligibilidad con dos ASR independientes (`mammadsh/cohere-transcribe-2.0-nano-az` y Whisper-Turbo azerbaiyano), naturalidad UTMOS (`utmos22_strong`) y fidelidad de hablante con WavLM-SV.

| Voicepack | Género | UTMOS ↑ | WER ASR-1 ↓ | CER ASR-1 ↓ | WER ASR-2 ↓ | CER ASR-2 ↓ | Similitud de hablante ↑ | Audio defectuoso |
|---|---|---|---|---|---|---|---|---|
| `af_nigar` (recomendada femenina) | F | 4,165 | 0,78% | 0,15% | 0,96% | 0,19% | 0,9634 | 0/150 |
| `am_rashad` | M | 4,147 | 0,72% | 0,17% | 1,19% | 0,32% | 0,8778 | 0/150 |
| `am_elchin` (recomendada masculina) | M | 4,109 | 0,84% | 0,18% | 1,19% | 0,27% | 0,9307 | 0/150 |
| `af_aynur` | F | 4,108 | 1,01% | 0,26% | 1,01% | 0,26% | 0,9513 | 0/150 |
| `am_tural` | M | 4,087 | 0,96% | 0,18% | 1,13% | 0,28% | 0,8288 | 0/150 |
| `af_sara` | F | 3,994 | 4,78%* | 2,69%* | 1,37% | 0,31% | 0,9743 | 0/150 |
| `af_leyla` | F | 3,776 | 2,15% | 0,34% | 1,19% | 0,19% | 0,9654 | 0/150 |

\*El corpus original de `af_sara` tiene un filtro lowpass de 8 kHz que eleva el WER de ASR-1; con ASR-2 mantiene 1,37% WER y 0,31% CER.

En cuanto a rendimiento de inferencia: 124–135× tiempo real en L40S, 11,2× RT en CPU, 18,8× RT (RTF 0,053) en Apple Silicon, y 17,8× RT fp16 / 18,6× RT q4f16 (WebGPU) y 83,1 MB q8 (WASM) en navegador.

## Requisitos de hardware

- VRAM estimada para inferencia: los 327 MB de pesos (`kokoro-v1_0.pth`) caben en GPU consumer básica; con overhead de activaciones no suele superar aproximadamente 1 GB en fp32.
- GPU recomendadas del autor: L40S (124–135× RT). No se mencionan A100 ni H100, aunque por tamaño deberían ser válidos.
- Cabe en cualquier GPU consumer (RTX, GTX), en Apple Silicon (variante MLX) y en CPU; el autor reporta 11,2× RT en CPU.
- Opciones de despliegue: librería `kokoro` en Python (CPU/CUDA), `mlx-audio` en Apple Silicon, ONNX Runtime (WebGPU/WASM) en navegador offline.
- Latencia y throughput estimados: RTF 0,053 en Apple Silicon; 18,8× RT en MLX; 124–135× RT en L40S; 11,2× RT en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M Azerbaijani (`mammadsh/kokoro-82m-az`) | TTS azerbaiyano multi-hablante | 82 M | 24 kHz | Apache 2.0 | HF, PyTorch/MLX/ONNX |
| `hexgrad/Kokoro-82M` (base) | TTS multi idioma | 82 M | 24 kHz | Apache 2.0 | HF |
| `mammadsh/kokoro-82m-az-mlx` | Réplica MLX del anterior | 82 M | 24 kHz | Apache 2.0 | HF |
| `mammadsh/kokoro-82m-az-ONNX` | Réplica ONNX navegador | 82 M | 24 kHz | Apache 2.0 | HF |

La comparativa con otros sistemas TTS multilingües (por ejemplo, modelos basados en VITS o XTTS) no está documentada en la información disponible.

## Limitaciones y advertencias

- El modelo solo sintetiza azerbaiyano; no admite otros idiomas sin nuevo fine-tune.
- Riesgo de degradación en textos muy largos si no se aplica chunking (`chunk_az_text` con máximo de 400 tokens IPA).
- La voz `af_sara` procede de audio con filtro lowpass de 8 kHz, lo que penaliza su WER con ASR-1 y puede dar menor brillo percibido en agudos.
- No se reportan análisis de sesgo demográfico ni de género más allá de las 7 voces; se recomienda evaluar sesgo antes de desplegar en producción.
- No se dispone de información sobre alucinaciones en la generación de audio (omisiones o repeticiones inesperadas) más allá de las métricas WER/CER reportadas.
- Licencia Apache 2.0 permite uso comercial sin restricción, pero se debe verificar el cumplimiento de los términos del modelo base `hexgrad/Kokoro-82M`.
- Las métricas de naturalidad provienen de un set de 150 frases; pueden no representar dominios especializados (medicina, legal, técnico).
- No es un modelo de lenguaje: no gestiona diálogo, tool calling ni contexto conversacional; solo traduce texto a audio.

## Enlaces

- Repositorio Hugging Face (PyTorch): https://huggingface.co/mammadsh/kokoro-82m-az
- Variante Apple Silicon MLX: https://huggingface.co/mammadsh/kokoro-82m-az-mlx
- Variante ONNX para navegador: https://huggingface.co/mammadsh/kokoro-82m-az-ONNX
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- ASR azerbaiyano usado como verificador: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az
- G2P azerbaiyano `az_g2p.py`: incluido en el repositorio (`./az_g2p.py`)
