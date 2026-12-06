# ghostwriter-app/Fun-ASR-MLT-Nano-2512-gguf

## Resumen

Fun-ASR-MLT-Nano-2512-gguf es una conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) FunAudioLLM/Fun-ASR-MLT-Nano-2512, publicada por ghostwriter-app para su uso con el motor transcribe.cpp. Se trata de un modelo de transcripción de voz offline que cubre 31 idiomas, con optimización específica para lenguas de Asia Oriental y Sudoriental (chino, inglés, cantonés, japonés, coreano, vietnamita, indonesio, tailandés, malayo y filipino), además de árabe, hindi y 19 lenguas europeas.

El modelo combina un codificador de audio SenseVoiceEncoderSmall congelado, un adaptador de audio de 2 capas y una cabeza LLM Qwen3-0.6B, sumando aproximadamente 800 millones de parámetros entrenables. Recibe audio WAV mono a 16 kHz y emite texto transcrito con normalización inversa de texto (ITN) activada por defecto.

Su relevancia radica en que ofrece cobertura multilingüe amplia en un paquete compacto (desde 557 MB en Q4_K_M) ejecutable en CPU y GPU de consumo mediante transcribe.cpp, con un WER de 1,71% en LibriSpeech test-clean en BF16. No soporta streaming, traducción ni marcas de tiempo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Audio-LLM: SenseVoiceEncoderSmall (congelado) + adaptador de audio de 2 capas + Qwen3-0.6B (decodificación greedy) |
| Parámetros totales | 829.791.840 (~800 M entrenables) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 31: zh, en, yue, ja, ko, vi, id, th, ms, tl, ar, hi, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, pl, pt, ro, sk, sl, sv |
| Licencia | funasr-model-license-v1.1 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Fun-ASR-Nano-2512: un codificador de audio SenseVoiceEncoderSmall congelado que extrae representaciones acústicas, un adaptador de audio de 2 capas que proyecta esas representaciones al espacio del LLM, y una cabeza Qwen3-0.6B que genera el texto mediante decodificación greedy. La entrada es audio WAV mono a 16 kHz y la salida es texto plano.

Según la model card del autor, el modelo se entrenó sobre un corpus multilingüe de "cientos de miles de horas", inferior al de la variante Nano estándar ("decenas de millones"). La conversión GGUF se realizó a partir del commit upstream cf67a93 (fijado el 2026-05-06) y se validó contra la referencia FunASR en el commit f094d28 de transcribe.cpp. La normalización inversa de texto (ITN) está activada por defecto para producir mayúsculas, puntuación y dígitos legibles; puede desactivarse con `--no-itn`.

## Capacidades

- Transcripción de voz offline en 31 idiomas, con foco en lenguas de Asia Oriental y Sudoriental.
- Detección automática de idioma (`lang_detect: true`) y selección explícita de idioma (`explicit_language_selection: true`).
- Normalización inversa de texto (ITN) activada por defecto: mayúsculas, puntuación y dígitos.
- Entrada de audio WAV mono a 16 kHz; salida de texto plano.
- Sin streaming (`streaming: false`).
- Sin traducción (`translate: false`).
- Sin marcas de tiempo (`timestamps: none`).
- No soporta tool calling ni razonamiento multi-paso (es un modelo ASR).

## Casos de uso

- Transcripción de reuniones y entrevistas multilingües: el modelo cubre 31 idiomas y detecta el idioma automáticamente, lo que permite procesar grabaciones de equipos distribuidos sin configurar el idioma manualmente.
- Subtitulado offline de contenido audiovisual: dado que procesa WAV mono a 16 kHz y emite texto con ITN (puntuación y mayúsculas), resulta adecuado para generar subtítulos legibles en pipelines de postproducción, aunque sin marcas de tiempo.
- Atención al cliente y análisis de llamadas: la transcripción de audio a texto permite alimentar sistemas de análisis de sentimiento o búsqueda sobre grabaciones, ejecutándose en CPU (RTF 5,47 en Ryzen 4750U con Q8_0) sin necesidad de GPU.
- Aplicaciones de dictado y notas de voz en escritorio: el tamaño reducido (557 MB en Q4_K_M) y la ejecución en CPU y Metal (RTF 11,33 en CPU y 25,82 en Metal en M4) permiten integración en aplicaciones locales de escritorio.
- Investigación lingüística y corpus multilingües: la cobertura de 31 idiomas, incluidas lenguas con pocos recursos como irlandés, maltés o estonio, facilita la creación de corpus transcritos, aunque con calidades muy dispares según el idioma.
- Procesamiento por lotes en servidores sin GPU: al soportar Vulkan (RTF 8,84 en Ryzen 4750U) y CPU, puede desplegarse en infraestructura heterogénea para transcripción masiva de archivos de audio.

## Benchmarks y rendimiento

WER/CER en FLEURS (cuantización Q8_0):

| Idioma | Métrica | Valor |
|---|---|---|
| en | WER | 5,02 |
| id | WER | 7,32 |
| vi | WER | 8,22 |
| ms | WER | 9,11 |
| fil | WER | 14,29 |
| pt | WER | 22,23 |
| hi | WER | 23,07 |
| ar | WER | 25,88 |
| nl | WER | 42,36 |
| cs | WER | 48,70 |
| lv | WER | 52,14 |
| pl | WER | 52,34 |
| bg | WER | 55,78 |
| da | WER | 55,94 |
| sk | WER | 60,13 |
| et | WER | 61,09 |
| fi | WER | 65,77 |
| hr | WER | 67,52 |
| ro | WER | 67,83 |
| sv | WER | 71,60 |
| sl | WER | 72,73 |
| lt | WER | 75,25 |
| mt | WER | 89,25 |
| ga | WER | 95,78 |
| el | WER | 100,43 |
| hu | WER | 110,75 |
| ja | CER | 2,10 |
| ko | CER | 5,41 |
| th | CER | 7,28 |
| zh | CER | 7,33 |
| yue | CER | 8,39 |

WER en LibriSpeech test-clean según cuantización (2.620 enunciados, batch 8, sin timestamps, hint `en`, decodificado en CUDA):

| Cuantización | WER |
|---|---|
| BF16 | 1,71% |
| F16 | 1,71% |
| Q8_0 | 1,72% |
| Q6_K | 1,66% |
| Q5_K_M | 1,74% |
| Q4_K_M | 1,80% |

Rendimiento (RTF, factor de tiempo real):

| Plataforma | Backend | RTF |
|---|---|---|
| M4 | CPU | 11,33 |
| M4 | Metal | 25,82 |
| M4 Max | CPU | 19,54 |
| M4 Max | Metal | 70,03 |
| Ryzen 4750U | CPU | 5,47 |
| Ryzen 4750U | Vulkan | 8,84 |

La línea base de referencia FunASR 1.3.1 con ITN en el mismo manifiesto es 1,71% (IC 95% [1,55%, 1,89%]); el port BF16 de transcribe.cpp coincide dentro de -0,01 puntos porcentuales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño de archivo va de 557 MB (Q4_K_M) a 1,67 GB (BF16/F16), por lo que la memoria necesaria es del orden del tamaño del archivo más overhead de runtime.
- GPU recomendadas: no se especifican modelos concretos; los benchmarks se midieron en Apple M4, M4 Max y AMD Ryzen 4750U.
- Cabe en GPU de consumo: sí, dado el tamaño reducido (desde 557 MB en Q4_K_M).
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`), con backends CPU, Metal y Vulkan.
- Latencia y throughput: RTF de 5,47 (CPU Ryzen 4750U) a 70,03 (Metal M4 Max); valores superiores a 1 indican procesamiento más rápido que tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Fun-ASR-MLT-Nano-2512-gguf (este) | ~830 M | 31 | No disponible | funasr-model-license-v1.1 | GGUF |
| Fun-ASR-Nano-2512 | ~800 M (entrenables) | No disponible | No disponible | No disponible | No disponible |
| Whisper (variantes) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- No soporta streaming: procesa archivos completos, no audio en tiempo real.
- No realiza traducción: solo transcribe en el idioma detectado o seleccionado.
- No genera marcas de tiempo.
- Calidad muy desigual según el idioma: WER superiores al 100% en húngaro (110,75) y griego (100,43) en FLEURS, frente a 5,02 en inglés.
- El WER en LibriSpeech (1,71%) es solo en inglés; la fortaleza del modelo es la cobertura multilingüe, no la precisión en inglés.
- Riesgo de alucinación y errores en audio con ruido, acentos o dominio específico; no se han publicado evaluaciones en dominios como médico o legal.
- Licencia funasr-model-license-v1.1: es necesario revisar los términos para uso comercial, ya que no es una licencia permisiva estándar.
- Entrenado sobre un corpus menor que la variante Nano estándar ("cientos de miles de horas" frente a "decenas de millones"), lo que puede afectar a la robustez en idiomas de bajos recursos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; validación limitada a la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ghostwriter-app/Fun-ASR-MLT-Nano-2512-gguf
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-ASR-MLT-Nano-2512
- Commit upstream: https://huggingface.co/FunAudioLLM/Fun-ASR-MLT-Nano-2512/commit/cf67a93
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación: https://github.com/handy-computer/transcribe.cpp/tree/f094d28
- Licencia: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
- Paper: https://arxiv.org/abs/2509.12508
