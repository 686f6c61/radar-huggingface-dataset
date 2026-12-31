# limeshift-ai/limeshift-voice-asr-bg-v1

## Resumen
limeshift-voice-asr-bg-v1 es un modelo de reconocimiento automático de voz (ASR) especializado en búlgaro, desarrollado por limeshift-ai (limeshift.ai) mediante ajuste fino del modelo base openai/whisper-large-v3-turbo. Está orientado a transcripción precisa de audio en búlgaro con normalización de texto búlgara, puntuación y uso de mayúsculas, y se distribuye con licencia MIT bajo la etiqueta commercial-safe. Con 808.878.080 parámetros, ofrece la mejor precisión publicada entre los modelos abiertos de ASR para búlgaro según sus propios benchmarks.

El modelo resuelve la necesidad de transcripción de voz comercialmente utilizable en búlgaro, un idioma con pocos recursos y donde los modelos genéricos (Whisper turbo, Parakeet) presentan tasas de error elevadas. Su entrenamiento se realizó sobre 216,69 horas de voz búlgara auditada y multi-dominio más repetición de inglés. Se publica además un modelo TTS complementario (limeshift-ai/limeshift-voice-tts-bg-v1) bajo licencia Apache-2.0.

En el momento de su publicación (31 de diciembre de 2026) el repositorio acumula 0 descargas y 0 likes, lo que indica que se trata de un lanzamiento muy reciente sin validación externa todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (WhisperForConditionalGeneration) |
| Parametros totales | 808.878.080 (~809M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (ventana de audio de Whisper no declarada en la informacion) |
| Tipos de cuantizacion | Pesos publicados en bfloat16; no se detallan cuantizaciones GGUF/INT4/INT8 en la informacion |
| Idiomas soportados | búlgaro (bg), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,6 GB) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura encoder-decoder de Whisper, heredada de openai/whisper-large-v3-turbo, con 808.878.080 parámetros publicados en bfloat16. No se introduce una arquitectura nueva; el trabajo consiste en un ajuste fino completo sobre el modelo base para especializarlo en búlgaro.

El entrenamiento utilizó 216,69 horas (258,17 horas efectivas balanceadas) de voz búlgara auditada multi-dominio, junto con repetición de datos en inglés para preservar el comportamiento multilingüe del base. Se aplicó una técnica de Top-2 Model Soup (denominada soup_best) sobre los checkpoints de validación, entrenados en hardware Blackwell de 96 GB. La model card indica que no se emplearon datos con licencias no comerciales o académicas y que se incluye un license_ledger.json con hashes SHA-256 para auditar la procedencia del corpus. Además se publica un benchmark propio, BG-Speech-Bench v1.0, con normalizador bg_text_norm e intervalos de confianza bootstrap al 95% (400 remuestreos).

## Capacidades
- Transcripción de voz a texto en búlgaro con normalización búlgara (BG-Norm), puntuación y mayúsculas.
- Reconocimiento de entidades (Entity F1 superior al 92% según los benchmarks del autor).
- Transcripción en inglés (idioma secundario del modelo base, con repetición de datos para no degradarlo).
- Modelo de ASR de un solo paso para audio: recibe audio y devuelve texto; no es un modelo generativo de propósito general.
- Compatibilidad con el pipeline automatic-speech-recognition de Transformers (WhisperProcessor + WhisperForConditionalGeneration).
- Puntuación y casing F1 evaluados (84,54% Punct F1 y 93,96% Casing F1 en Common Voice 22.0 bg).
- No se declaran capacidades de vision, audio-no-voz, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso
- Transcripción automática de llamadas de atención al cliente en búlgaro: el modelo logra un WER BG-Norm del 8,6% en Common Voice 22.0 bg con 116 hablantes sin solapamiento con el entrenamiento, lo que permite generar actas y análisis post-llamada con calidad comercial.
- Sistemas de subtitulado y transcripción de contenido audiovisual en búlgaro: el modelo incluye puntuación (84,54% Punct F1) y casing (93,96% Casing F1), requisitos habituales para generar subtítulos legibles.
- Integración en plataformas de voz bajo licencia MIT: al ser commercial-safe y MIT, se puede desplegar en productos propietarios sin restricciones de uso comercial ni obligaciones de share-alike.
- Extracción de entidades en audio (nombres, fechas, cifras) para dominios legales o administrativos búlgaros: el Entity F1 de 96,09% en Common Voice 22.0 bg respalda pipelines de structured data extraction a partir de voz.
- Transcripción de audio en centros sanitarios o atención pública: el corpus multi-dominio y la normalización búlgara reducen errores de forma respecto al Whisper base (que pierde 53,2% de WER relativo frente a este fine-tune).
- Subtitulado en tiempo semi-real para contenido bilingüe búlgaro-inglés: el modelo acepta ambos idiomas, útil en entrevistas o contenido mixto donde se alterna búlgaro e inglés.
- Evaluación comparativa y benchmarking reproducible: la familia publica un benchmark (BG-Speech-Bench v1.0) y un ledger de auditoría que permite a terceros reproducir las métricas del autor.

## Benchmarks y rendimiento
Datos declarados por el autor en la model card (verificación marcada como "unverified" en el model-index). Todos los modelos se evaluaron con BG-Speech-Bench v1.0 (normalizador bg_text_norm, CI bootstrap al 95%).

### Mozilla Common Voice 22.0 bg, test oficial (N=3354, 5,18 h, 116 hablantes, sin solapamiento con entrenamiento)

| Modelo (commercial-safe) | BG-Norm WER (IC 95%) | BG-Norm CER | Raw WER | Entity F1 | Punct F1 | Casing F1 |
|---|---:|---:|---:|---:|---:|---:|
| openai/whisper-large-v3-turbo (zero-shot) | 18,36% (17,71–19,06%) | 4,55% | 26,34% | 93,38% | 74,46% | 87,36% |
| nvidia/parakeet-tdt-0.6b-v3 | 20,16% (19,39–20,98%) | 6,91% | 27,20% | 90,76% | 73,95% | 87,14% |
| limeshift.ai Whisper-BG (v1 prototype) | 11,07% (10,61–11,53%) | 2,52% | 16,94% | 95,35% | 83,45% | 92,91% |
| TelegramMessenger/TinyASR (bg-sr-hr-bs-sl-mk, INT4) | 10,88% (10,46–11,34%) | 2,59% | 18,80% | 94,78% | 78,12% | 90,27% |
| **limeshift-ai/limeshift-voice-asr-bg-v1** | **8,60%** (8,21–9,05%) | **1,95%** | **14,44%** | **96,09%** | **84,54%** | **93,96%** |

### Google FLEURS bg_bg, test oficial (N=658, 1,857 h)

| Modelo (commercial-safe) | BG-Norm WER (IC 95%) | BG-Norm CER | Raw WER | Entity F1 | Punct F1 | Casing F1 |
|---|---:|---:|---:|---:|---:|---:|
| openai/whisper-large-v3-turbo (zero-shot) | 13,33% (12,62–14,09%) | 3,73% | 18,44% | 87,03% | 84,72% | 88,88% |
| nvidia/parakeet-tdt-0.6b-v3 | 13,20% (12,41–14,05%) | 3,79% | 18,63% | 83,27% | 81,42% | 86,12% |
| limeshift.ai Whisper-BG (v1 prototype) | 10,51% (9,87–11,19%) | 2,97% | 15,31% | 89,84% | 86,47% | 90,11% |
| TelegramMessenger/TinyASR (bg-sr-hr-bs-sl-mk, INT4) | 9,37% (8,68–10,12%) | 2,78% | 14,21% | 89,29% | 85,33% | 88,95% |
| **limeshift-ai/limeshift-voice-asr-bg-v1** | **8,61%** (7,99–9,17%) | **2,41%** | **13,26%** | **92,09%** | **87,58%** | **91,19%** |

En la model card también se citan, sin tabla numérica detallada, valores de referencia de sakelariev/stenograf (9,63% en FLEURS) y GovorBG-Parakeet (10,66% en FLEURS). El autor reporta además la existencia de una comparativa gráfica de tradeoff de inferencia en Apple M4, cuyas cifras concretas no se detallan en la información.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: no disponible en la información proporcionada; por el tamaño de los pesos (~809M parámetros, repo de 1,6 GB en safetensors) el espacio de pesos ronda los 1,6 GB en bfloat16, a lo que se suman activaciones y caché.
- GPU recomendadas: no se indican modelos concretos; la model card menciona que el entrenamiento se realizó en hardware Blackwell de 96 GB y describe un escenario de inferencia en Apple M4 (MPS).
- Cabe en GPU de consumo: no se confirma en la información; el author no publica requisitos mínimos de VRAM para GPU de consumo.
- Opciones de despliegue: la model card únicamente muestra un quickstart con Transformers (WhisperForConditionalGeneration y WhisperProcessor), con selección automática de dispositivo CUDA/MPS/CPU y dtype bfloat16 en CUDA, float16 en MPS y float32 en CPU. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican valores numéricos. Solo se referencia una figura de tradeoff de inferencia en Apple M4 sin cifras en el texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BG-Norm WER FLEURS | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| limeshift-ai/limeshift-voice-asr-bg-v1 | 808.878.080 | No disponible | 8,61% | MIT | Hub (safetensors, 1,6 GB) |
| openai/whisper-large-v3-turbo (zero-shot) | No disponible en esta ficha (modelo base) | No disponible | 13,33% | MIT (según la model card) | Hub |
| nvidia/parakeet-tdt-0.6b-v3 | 600M (por el nombre del repo) | No disponible | 13,20% | No disponible en la información | Hub |
| TelegramMessenger/TinyASR (bg-sr-hr-bs-sl-mk, INT4) | No disponible | No disponible | 9,37% | No disponible en la información | Hub |
| sakelariev/stenograf | No disponible | No disponible | 9,63% (dato citado en la model card) | No disponible | Hub |
| GovorBG-Parakeet | No disponible | No disponible | 10,66% (dato citado en la model card) | No disponible | Hub |

En Common Voice 22.0 bg, el modelo ocupa también la primera posición (8,60% frente a 10,88% de TinyASR, 11,07% del prototipo Whisper-BG y 18,36% del Whisper base).

## Limitaciones y advertencias
- Los resultados de benchmarks son declarados por el autor y están marcados como "verified: false" en el model-index; no hay validación independiente.
- El modelo está especializado en búlgaro; el inglés solo se mantiene como idioma secundario mediante repetición de datos, y no se declaran otros idiomas.
- No se documenta la ventana de audio soportada ni el comportamiento en audios largos; verbatim de la model card queda truncado y no se confirma el mecanismo de chunking.
- La licencia MIT cubre los pesos, pero la model card incluye un license_ledger.json para auditar la procedencia del corpus; conviene revisarlo antes de uso comercial en sectores regulados.
- No se detallan requisitos de VRAM ni despliegue optimizado (vLLM, llama.cpp, Ollama, TGI), lo que limita el despliegue en producción sin trabajo adicional.
- Existe riesgo de alucinación inherente a la arquitectura Whisper, especialmente en silencios, ruido o acentos no vistos durante el entrenamiento; no se reportan métricas específicas sobre ese supuesto.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de reportes de errores.
- Existen benchmarks publicados por el autor con intervalos de confianza que sugieren mejoras estadísticamente significativas, pero el tamaño de muestra en FLEURS (N=658) y en Common Voice (N=3354) limita la generalización a dominios nuevos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/limeshift-ai/limeshift-voice-asr-bg-v1
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Web del autor: https://limeshift.ai
- Modelo TTS complementario: https://huggingface.co/limeshift-ai/limeshift-voice-tts-bg-v1
- Dataset citado Common Voice 22.0: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Dataset citado Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Repositorio citado TinyASR (referencia de comparación): no disponible como enlace directo en la información
- Paper técnico del modelo: no disponible en la información
- Demo pública: no disponible en la información
