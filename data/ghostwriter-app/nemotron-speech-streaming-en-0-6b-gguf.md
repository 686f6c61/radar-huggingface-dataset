# ghostwriter-app/nemotron-speech-streaming-en-0.6b-gguf

## Resumen

Nemotron Speech Streaming EN 0.6B es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por NVIDIA, publicado originalmente bajo el identificador `nvidia/nemotron-speech-streaming-en-0.6b`. La versión aquí descrita es una conversión a formato GGUF realizada por el usuario `ghostwriter-app` para su uso con el runtime `transcribe.cpp`. El modelo resuelve el problema de la transcripción de voz en tiempo real con puntuación y capitalización, empleando una arquitectura cache-aware que permite procesar audio en modo streaming sin perder calidad respecto al modo offline.

Técnicamente se trata de un encoder FastConformer (variante de Conformer) con un decoder transducer RNN-T, con 618 millones de parámetros totales y una ventana de atención cache-aware de `att_context_size=[70, 13]`, lo que equivale a fragmentos de 1,12 segundos. Esto lo hace adecuado para aplicaciones de baja latencia donde el audio llega de forma continua, como subtitulado en directo o asistentes de voz.

La relevancia de esta conversión radica en que permite ejecutar un modelo ASR de calidad competitiva (WER del 2,31 % en LibriSpeech test-clean) en hardware de consumo mediante cuantización GGUF, con soporte para CPU, Metal y Vulkan, y con un tamaño que baja hasta los 475 MB en Q4_K_M. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una publicación muy reciente o de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer cache-aware con decoder RNN-T (transducer) |
| Parametros totales | 618.079.745 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de atención cache-aware `att_context_size=[70, 13]` (1,12 s por fragmento); no aplica contexto de texto |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | inglés (`en`) |
| Licencia | NVIDIA Open Model License (`nvidia-open-model-license`) |
| Formato de pesos | GGUF (runtime `transcribe.cpp`) |

## Arquitectura y entrenamiento

El modelo es un encoder FastConformer, una variante eficiente del Conformer que combina convoluciones y auto-atención, acoplado a un decoder RNN-T (Recurrent Neural Network Transducer) que realiza decodificación greedy. La innovación principal es la máscara de atención cache-aware con `att_context_size=[70, 13]`, que preserva el contexto de 1,12 segundos de extremo a extremo y permite operar tanto en modo offline como en streaming sin recalcular el estado completo. La conversión GGUF mantiene esta máscara intacta, según indica la model card.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables típicamente a ASR). La model card upstream menciona que el checkpoint fue actualizado el 12 de marzo de 2026 y entrenado sobre corpus más amplios que la versión de enero de 2026. La conversión se realizó desde el commit upstream `ef3bf40` (fijado el 2026-05-11) y se validó contra la referencia NeMo en el commit `12f1076` de `transcribe.cpp`.

## Capacidades

- Transcripción de voz a texto en inglés con puntuación y capitalización automáticas.
- Modo streaming cache-aware (fragmentos de 1,12 s) y modo offline con el mismo checkpoint.
- Generación de timestamps a nivel de token (`timestamps: token`).
- Ejecución en CPU, Metal (Apple Silicon) y Vulkan (GPU integradas/AMD) mediante `transcribe.cpp`.
- No soporta traducción (`translate: false`).
- No soporta detección de idioma (`lang_detect: false`).
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo puramente ASR).
- No dispone de capacidades de visión, audio generativo ni modo thinking.

## Casos de uso

- Subtitulado en directo: el modo streaming cache-aware con fragmentos de 1,12 s permite generar subtítulos con latencia baja en retransmisiones o videollamadas, manteniendo la puntuación.
- Transcripción de reuniones: el modo offline con WER del 2,31 % en LibriSpeech test-clean es adecuado para volcar grabaciones completas con alta fidelidad y timestamps por token.
- Asistentes de voz locales: al caber en 475 MB (Q4_K_M) y ejecutarse en CPU o Metal, puede integrarse en aplicaciones de escritorio o móviles sin depender de la nube.
- Dictado por voz en editores de texto: la capitalización y puntuación automáticas reducen la necesidad de post-procesado, y el modo streaming permite feedback en tiempo real.
- Indexación y búsqueda de archivos de audio: la transcripción con timestamps a nivel de token facilita alinear fragmentos de audio con texto para motores de búsqueda.
- Análisis de llamadas de atención al cliente: la transcripción offline por lotes permite procesar grandes volúmenes de audio en CPU con throughput medido (RTF 32,84 en M4 Max con CPU, 215,97 con Metal).
- Prototipado en hardware modesto: con RTF 13,57 en CPU Ryzen 4750U y 27,14 en Vulkan, es viable en portátiles sin GPU dedicada para pruebas y demos.

## Benchmarks y rendimiento

| Benchmark | F32 | F16 | Q8_0 | Q6_K | Q5_K_M | Q4_K_M |
|---|---:|---:|---:|---:|---:|---:|
| WER LibriSpeech test-clean (offline, %) | 2,31 | 2,31 | 2,31 | 2,29 | 2,34 | 2,38 |
| WER FLEURS EN (%) | no disponible | no disponible | 6,43 | no disponible | no disponible | no disponible |

| Métrica de velocidad | CPU | Metal | Vulkan |
|---|---:|---:|---:|
| RTF en Apple M4 Max | 32,84 | 215,97 | no disponible |
| RTF en AMD Ryzen 4750U | 13,57 | no disponible | 27,14 |

Notas: la referencia F32 es 2,31 %; NVIDIA reporta 2,32 % en el mismo split con `att_context_size=[70, 13]` sin puntuación ni capitalización. Las cifras de WER en LibriSpeech corresponden al split completo test-clean (2.620 enunciados), batch size 1, sin timestamps. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en F32, 1,3 GB en F16, 750 MB en Q8_0 y 500 MB en Q4_K_M (tamaños de archivo como cota superior práctica).
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon) o Vulkan (AMD/Intel); no se requiere A100 ni H100 para inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de memoria libre; también funciona enteramente en CPU.
- Opciones de despliegue: `transcribe.cpp` (runtime oficial de esta conversión); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan esta arquitectura ASR.
- Latencia y throughput: RTF de 32,84 (CPU M4 Max), 215,97 (Metal M4 Max), 13,57 (CPU Ryzen 4750U) y 27,14 (Vulkan Ryzen 4750U). Un RTF superior a 1 indica procesamiento más rápido que tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/streaming | WER LibriSpeech test-clean | Licencia | Formato |
|---|---|---:|---:|---|---|
| Nemotron Speech Streaming EN 0.6B (este) | 618 M | cache-aware 1,12 s | 2,31 % (F32) | NVIDIA Open Model License | GGUF |
| Whisper large-v3 | ~1.550 M | offline (no streaming nativo) | no disponible en esta ficha | MIT | safetensors, GGUF, etc. |
| Parakeet TDT 0.6B (NVIDIA) | ~600 M | offline | no disponible en esta ficha | NVIDIA Open Model License | NeMo, safetensors |

La comparación con Whisper y Parakeet se ofrece como referencia de categoría; no se dispone en la información proporcionada de sus cifras exactas de WER ni de sus especificaciones completas, por lo que los datos de esas filas deben verificarse en sus respectivas model cards. La ventaja diferencial de este modelo es el modo streaming cache-aware nativo y su tamaño reducido en GGUF.

## Limitaciones y advertencias

- Solo soporta inglés; no transcribe otros idiomas ni detecta el idioma automáticamente.
- No soporta traducción: la salida es únicamente el texto transcrito en inglés.
- Riesgo de alucinación en audio con ruido, música o habla solapada; el WER de 6,43 % en FLEURS indica degradación fuera del dominio de lectura limpia.
- El WER se degrada ligeramente con cuantizaciones agresivas (2,38 % en Q4_K_M frente a 2,31 % en F32), aunque la diferencia es pequeña.
- La licencia NVIDIA Open Model License impone condiciones para uso comercial; es necesario revisar los términos completos antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-09; es una conversión de terceros, no oficial de NVIDIA, por lo que la validación y el mantenimiento dependen de `ghostwriter-app`.
- Requiere audio de entrada a 16 kHz mono WAV; es necesario remuestrear con ffmpeg u otra herramienta.
- No dispone de tool calling, agentes ni razonamiento multi-paso; no debe confundirse con un LLM.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ghostwriter-app/nemotron-speech-streaming-en-0.6b-gguf
- Modelo base en Hugging Face: https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b
- Commit upstream de referencia: https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b/commit/ef3bf40
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/12f1076
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/nemotron-speech-streaming-en-0.6b.md
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Paper FastConformer (arXiv:2305.05084): https://arxiv.org/abs/2305.05084
- Paper RNNT (arXiv:2312.17279): https://arxiv.org/abs/2312.17279
- Rama del checkpoint de enero 2026: https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b/tree/nemotron-speech-streaming-jan2026
