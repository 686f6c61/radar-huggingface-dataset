# AXERA-TECH/Fun-ASR-Nano-2512-AX8860-llama.cpp

## Resumen

Fun-ASR-Nano-2512-AX8860-llama.cpp es una adaptación del modelo de reconocimiento automático de voz Fun-ASR-Nano-2512 de FunAudioLLM, empaquetada por AXERA-TECH para su ejecución sobre la NPU de cuatro núcleos del SoC AX8860 mediante una bifurcación de llama.cpp con el backend ggml-axera. El modelo combina un codificador de audio de 70 capas SAN-M con un adaptador de 2 capas y un decodificador de lenguaje basado en Qwen3-0.6B, sumando 596 millones de parámetros según los metadatos del Hub (la model card lo describe como 0,8B).

El problema que resuelve es la transcripción de voz en tiempo real en hardware de borde: sobre la NPU del AX8860 alcanza un RTF de 0,024 a 0,031 en el núcleo encoder+LLM y de 0,055 a 0,061 en modo HTTP extremo a extremo, con una velocidad de decodificación de 162 a 176 tokens por segundo y un consumo de CMM de 2.300 MB sobre 48.128 MB disponibles (4,8 %). Soporta chino, inglés, japonés y cantonés.

Su relevancia actual radica en que permite desplegar un ASR de calidad conversacional en un SoC de borde con NPU integrada, sin GPU dedicada, con binarios estáticos AArch64 y servidor compatible con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio SAN-M de 70 capas + adaptador de 2 capas + decodificador LLM Qwen3-0.6B (híbrido audio-LLM) |
| Parametros totales | 596.049.920 (metadatos del Hub); la model card indica 0,8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (`c4096`); chunk de audio de hasta 30 s (`FUNASR_CHUNK_SEC=30`) |
| Tipos de cuantizacion | Audio BF16 (residuos FP32) en NPU y LLM MXFP8 en NPU; GGUF del LLM en BF16; mmproj en BF16 (448 MB) o Q8_0 (242 MB) |
| Idiomas soportados | Chino (zh), inglés (en), japonés (ja), cantonés (yue) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`fun-asr-nano-2512-bf16.gguf`, `mmproj-*.gguf`) y kernels NPU propietarios `.axmodel` |

## Arquitectura y entrenamiento

La arquitectura es un sistema híbrido de reconocimiento de voz: un codificador de audio SAN-M de 70 capas más un adaptador de 2 capas que proyecta las representaciones de audio al espacio del decodificador de lenguaje Qwen3-0.6B. La model card describe explícitamente esta composición y la organización de kernels: `fun_asr_nano_audio_enc_bf16_npu4.axmodel` (1,2 MB) para el codificador y adaptador, `fun_asr_nano_prefill256_mx8_c4096_npu4.axmodel` (1,8 MB) para el prefill y `fun_asr_nano_decode_g28_mx8_lm8_c4096_npu4.axmodel` (6,2 MB) para decodificación y `lm_head` fusionado.

No se han publicado en la información disponible detalles sobre el corpus de entrenamiento (número de tokens, composición del dataset ni si se aplicó RLHF o DPO). La innovación técnica destacable de esta ficha es la cuantización MXFP8 en la NPU junto con la fusión de `lm_head`, que permite velocidades de decodificación de 162 a 176 tokens por segundo, y la verificación de precisión frente al host PyTorch FP32: el `audio.enc` obtiene un coseno de 0,9895 a 0,9998, con 11 de 12 tokens por encima de 0,9982.

## Capacidades

- Transcripción de voz a texto en chino, inglés, japonés y cantonés.
- Procesamiento de chunks de audio de hasta 30 segundos, con decodificación automática de `.wav`, `.mp3` y `.flac` mediante `miniaudio` integrado en llama.cpp (sin necesidad de `ffmpeg` en el dispositivo).
- Inferencia sobre NPU AX8860 de 4 núcleos con kernels `.axmodel` y backend ggml-axera.
- Modo servidor compatible con la API de OpenAI (`llama-server`) y cliente HTTP de biblioteca estándar (`client.py`).
- Interfaz de línea de comandos (`llama-mtmd-cli`) y completado de texto (`llama-completion`).
- Inferencia determinista con `--temp 0 --top-k 1`, con resultados verificados en `bench.sh`.
- No se menciona soporte de tool calling, agentes, visión ni modos de razonamiento en la información disponible.

## Casos de uso

- Transcripción en tiempo real en dispositivos de borde: el RTF de 0,0236 a 0,0309 en el núcleo permite transcribir audio de 5 a 7 segundos en 130 a 225 ms sobre la NPU del AX8860, adecuado para subtitulado o dictado en tiempo real.
- Asistentes de voz embebidos multilingües: al cubrir chino, inglés, japonés y cantonés, el modelo puede alimentar asistentes conversacionales en dispositivos que operen en mercados asiáticos.
- Servicio ASR autoalojado con API de OpenAI: `llama-server` expone un endpoint compatible que permite integrar la transcripción en aplicaciones existentes sin cambios de cliente.
- Procesamiento de llamadas o reuniones por lotes: la CLI `llama-mtmd-cli` permite transcribir archivos `.mp3`/`.wav`/`.flac` de hasta 30 segundos por chunk en un flujo automatizable con `bench.sh`.
- Despliegue en cajas o equipos industriales con SoC AX8860: con 2.300 MB de CMM y binarios estáticos AArch64, el modelo encaja en entornos sin GPU y con memoria compartida limitada.
- Validación de precisión frente a referencia FP32: el archivo `ref/host_golden_summary.json` permite comparar salidas del dispositivo con la referencia PyTorch host para controles de calidad de regresión.
- Transcripción con variante cuantizada para arranque en frío rápido: el mmproj Q8_0 reduce la codificación de 824,8 ms a 529,3 ms en `zh.mp3`, útil en servicios con arranques frecuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER) en la información disponible. Se incluyen, en su lugar, las métricas de rendimiento y precisión publicadas por el autor:

| Metrica | Valor |
|---|---|
| RTF (nucleo enc+LLM) | 0,0234–0,031 sobre los cuatro idiomas de muestra |
| RTF (HTTP extremo a extremo) | 0,0551–0,0609 |
| Velocidad de decodificacion | 162,4–176,5 tok/s en estado estable |
| Cos de audio.enc frente a FP32 del host | 0,9895–0,9998 (11/12 tokens > 0,9982) |
| Uso de CMM | 2.300 MB / 48.128 MB (4,8 %) |
| Latencia del nucleo (`zh.mp3`, 5,62 s) | 132,6 ms |
| Latencia del nucleo (`en.mp3`, 7,18 s) | 220,4 ms |
| Latencia del nucleo (`ja.mp3`, 7,22 s) | 223,2 ms |
| Latencia del nucleo (`yue.mp3`, 5,18 s) | 148,0 ms |
| Codificacion con mmproj BF16 (448 MB) | 818,4–824,8 ms |
| Codificacion con mmproj Q8_0 (242 MB) | 529,3–544,7 ms |

## Requisitos de hardware

- Plataforma objetivo: SoC AXERA AX8860 con NPU de 4 núcleos, SDK `ax_sys V0.13.1` verificado.
- Memoria: 2.300 MB de CMM sobre 48.128 MB totales (4,8 %), por lo que el modelo es muy ligero en memoria.
- GPU dedicada: no disponible; el modelo está diseñado para ejecutarse en la NPU del AX8860, no en GPU de consumo.
- Formatos de pesos: `fun-asr-nano-2512-bf16.gguf` (1,2 GB) y `mmproj` de 448 MB (BF16) o 242 MB (Q8_0); el repositorio completo ocupa 2,0 GB.
- Despliegue: binarios estáticos AArch64 `llama-mtmd-cli`, `llama-server` y `llama-completion`, con `run.sh`, `client.py` y `bench.sh`; requiere `-np 1` en el backend AXERA.
- Latencia y rendimiento estimados: RTF de 0,0234 a 0,0309 en núcleo, 0,0551 a 0,0609 por HTTP, con decodificación de 162 a 176 tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fun-ASR-Nano-2512-AX8860-llama.cpp | 596 M (metadatos; 0,8B en la model card) | 4096 tokens, chunks de 30 s | zh, en, ja, yue | Apache-2.0 | Hugging Face, runtime para NPU AX8860 |
| FunAudioLLM/Fun-ASR-Nano-2512 | no disponible | no disponible | no disponible | no disponible | Modelo base en Hugging Face |
| Fun-MLT-Nano-2512 | no disponible | no disponible | incluye coreano y otros (según la model card) | no disponible | Mencionado en la model card |

No se dispone de datos comparativos de benchmarks frente a estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en chino, inglés, japonés y cantonés; el autor advierte que el coreano (`audio/ko.mp3`) produce transcripción en kana tanto en el dispositivo como en el host FP32/BF16, y recomienda usar Fun-MLT-Nano-2512 para coreano.
- La ventana de contexto está limitada a 4096 tokens y el audio debe segmentarse en chunks de hasta 30 segundos.
- El backend AXERA requiere `-np 1` en `llama-server`; no se especifica comportamiento con mayor paralelismo.
- Los kernels `.axmodel`, el backend ggml-axera y las bifurcaciones de llama.cpp y ax-dsl-kernels proceden de un repositorio de terceros (`ZY-2012`), con el riesgo de mantenimiento que implica; el repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta.
- La cuantización MXFP8 del LLM en la NPU reduce la precisión frente a FP32; la evaluación publicada solo cubre el coseno del codificador de audio, no el WER ni la exactitud de transcripción a nivel de palabra.
- No se han publicado datos de sesgo, tasa de alucinación ni evaluación de robustez en ruido.
- La licencia Apache-2.0 permite uso comercial, pero los binarios y kernels específicos de AXERA pueden estar sujetos a condiciones adicionales del fabricante no detalladas en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Fun-ASR-Nano-2512-AX8860-llama.cpp
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Bifurcación de llama.cpp: https://github.com/ZY-2012/llama.cpp/tree/fun-asr-nano
- Bifurcación de ax-dsl-kernels: https://github.com/ZY-2012/ax-dsl-kernels/tree/fun-asr-nano
