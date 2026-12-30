# mammadsh/cohere-transcribe-2.0-nano-az

## Resumen

`mammadsh/cohere-transcribe-2.0-nano-az` es un modelo de reconocimiento automático del habla (ASR) para azerbaiyano, afinado por el usuario `mammadsh` a partir de `CohereLabs/cohere-transcribe-2.0-nano` (con el modelo turco `ekremcet/cohere-transcribe-2.0-nano-tr` como base intermedia). Con 472,76 millones de parámetros de pesos en el Hub, está orientado a transcripción de voz en azerbaiyano con salida en alfabeto latino, mayúsculas, minúsculas y signos de puntuación.

Resuelve un problema concreto: la disponibilidad de ASR ligero y preciso para una lengua de recursos medios como el azerbaiyano, mediante un ajuste fino sobre unas 929,4 horas únicas de audio limpiado (986,5 horas efectivas tras limpieza por NLL) procedentes de pódcasts, entrevistas, radio, audiolibros, noticias y habla leída. Es relevante ahora porque alcanza un WER del 11,78 % en FLEURS-az (test) con decodificación beam=4 y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones.

El proyecto incluye además builds derivadas para despliegue en Apple Silicon (MLX 8 bits) y en navegador (ONNX con WebGPU/WASM), lo que facilita la ejecución local y en el cliente sin infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (`cohere_asr_v2`, familia Cohere Transcribe 2.0) |
| Parametros totales | 472,76 millones (según metadatos del Hub; la model card cita 456 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (modelo principal); 8 bits MLX en `mammadsh/cohere-transcribe-2.0-nano-az-mlx-8bit`; ONNX `q4f16` y `q4` en `mammadsh/cohere-transcribe-2.0-nano-az-ONNX` |
| Idiomas soportados | Azerbaiyano (`az`); modo de idioma `az` y modo `auto` (`<|unklang|>`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); variantes MLX y ONNX |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura FastConformer de la familia Cohere Transcribe 2.0 (`cohere_asr_v2`), un codificador convolucional acoplado a un decodificador de tipo transformer para transcripción de voz. El ajuste fino parte de `CohereLabs/cohere-transcribe-2.0-nano` y de una variante turca (`ekremcet/cohere-transcribe-2.0-nano-tr`), lo que aporta una base multilingüe previa antes de la especialización en azerbaiyano.

El entrenamiento emplea unas 929,4 horas únicas (986,5 horas efectivas tras limpieza por NLL) de audio azerbaiyano deduplicado y sin solapamiento con los conjuntos de evaluación, procedente de pódcasts, entrevistas conversacionales, radio, retransmisiones, audiolibros y habla leída, combinando corpus públicos como FLEURS-az, WorldSpeech, Common Voice 22.0 y varios conjuntos de TTS/ASR de la comunidad. En la versión v3 se añadieron 208,2 horas de audio conversacional con consenso de doble docente (79 212 clips de 505 pódcasts, entrevistas, debates, encuestas callejeras y clases universitarias) y 64,0 horas únicas adicionales de corpus limpiados. Se aplicó aumento acústico realista: reverberación por respuesta al impulso de sala (RT60 de 0,15 a 0,85 s, p=0,30), ruido de color/rosa y música de fondo (SNR de 4 a 24 dB, p=0,35), perturbación de velocidad conversacional (0,88× a 1,25×, p=0,65), ganancia de micrófono de portátil (-18 dB a +6 dB), telefonía a 8 kHz y preservación de turnos cortos. El entrenamiento usa EMA en FP32 (0,9994) y un promedio de pesos (souping) de tres checkpoints seleccionado en dev (`ema_ep1_end + ema_ep3_end + ep1_end`).

Se entrenó con dos modos de idioma: 70 % `<|az|>` y 30 % `<|unklang|>` (`auto`), y con modos de prompt `clean` y `verbatim`. No se menciona RLHF ni DPO en la información disponible; el ajuste es supervisado sobre transcripciones.

## Capacidades

- Transcripción de voz a texto en azerbaiyano con alfabeto latino completo (Ə ə Ğ ğ I ı İ i Ö ö Ş ş Ü ü Ç ç), mayúsculas y puntuación natural.
- Modo de idioma explícito `az` y modo automático `auto` (`<|unklang|>`), con precisión equivalente (12,57 % frente a 12,54 % WER greedy en FLEURS-az test).
- Dos modos de prompt: `clean` y `verbatim`, con rendimiento prácticamente idéntico (12,57 % frente a 12,56 % WER greedy en FLEURS-az test).
- Robustez ante condiciones acústicas reales: ruido de fondo, reverberación, habla rápida, grabaciones de micrófono de portátil y audio telefónico a 8 kHz.
- Gestión de turnos cortos conversacionales (0,35 a 2,0 s) sin bucles de repetición en la evaluación declarada (0 loops en `conv_short`).
- Decodificación greedy y beam search (beam=4), con throughput medido en A100 y Apple Silicon.
- No se declaran capacidades de traducción, diarización, marcas de tiempo a nivel de palabra, tool calling, agentes, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Transcripción de pódcasts y entrevistas en azerbaiyano: el modelo se entrenó específicamente con audio conversacional de pódcast y radio, por lo que transcribe turnos largos y coloquiales con puntuación natural y un throughput de 184 a 203× tiempo real en greedy sobre A100.
- Subtitulado y transcripción de retransmisiones de noticias: el benchmark declarado de `news_broadcast` mejora hasta un 7,46 % WER en v3, lo que lo hace adecuado para generar transcripciones de boletines y programas informativos con revisión humana ligera.
- Dictado y asistencia por voz en aplicaciones azerbaiyanas: con 472 M de parámetros y soporte de audio telefónico a 8 kHz, se puede integrar en apps móviles y de escritorio para convertir voz en texto sin depender de servicios en la nube.
- Servicio de transcripción en el navegador: la build ONNX con `q4f16` (399 MB) y WebGPU/WASM permite transcribir localmente en el cliente, útil para aplicaciones con requisitos de privacidad o sin conectividad estable.
- Procesamiento por lotes de archivos de audio de larga duración: la decodificación greedy a más de 180× tiempo real en A100 reduce el coste por hora de audio en pipelines de archivado de audiolibros, clases y conferencias.
- Búsqueda y accesibilidad sobre archivos de audio: al generar transcripciones puntuadas y con mayúsculas, se pueden indexar contenidos de radio, universidades o archivos públicos para búsqueda textual y subtítulos de accesibilidad.
- Transcripción en dispositivos Apple: la build MLX de 8 bits (539 MB) ofrece de 75 a 85× tiempo real en Mac, adecuada para aplicaciones de escritorio con procesamiento totalmente local.
- Preprocesamiento para entrenamiento de otros modelos: las transcripciones pueden servir como etiquetas iniciales para corpus de habla azerbaiyana con revisión posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados externamente). Evaluación con normalización Unicode NFC, minúsculas específicas del azerbaiyano (İ→i, I→ı), eliminación de puntuación y `max_new_tokens=512` sobre NVIDIA A100 SXM4.

| Conjunto de evaluación | Decodificación | WER | CER |
|---|---|---|---|
| FLEURS Azerbaijani (test) | beam=4 | 11,78 % | 3,53 % |
| FLEURS Azerbaijani (test) | greedy | 12,57 % | 3,91 % |
| WorldSpeech Azerbaijani (dev, 524 clips, URL-disjoint) | beam=4 | 11,11 % | 5,27 % |
| WorldSpeech Azerbaijani (dev, 524 clips, URL-disjoint) | greedy | 11,27 % | 5,28 % |

La model card añade, fuera del bloque `model-index`, resultados de v3 frente a la versión anterior: WER de FLEURS-az test con beam=4 de 12,68 % a 11,78 % (-0,90 pp), y WER global de 28,28 % a 20,24 % en un benchmark conversacional/ruidoso/de difusión de 360 clips (0 bucles de repetición), con una mejora de 63,76 % a 38,11 % WER en el subconjunto `noisy_reverb_fast` (100 clips) y de 10,99 % a 7,46 % en `news_broadcast` (60 clips). Throughput declarado en A100 SXM4: 184–203× tiempo real en greedy y 64–76× en beam=4; en MLX 8 bits sobre Apple Silicon, 75–85× tiempo real.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 0,93–0,95 GB solo para pesos (472,76 M de parámetros); con activaciones y decodificación por lotes, se recomienda reservar 2–4 GB.
- Con cuantización: la build MLX de 8 bits ocupa 539 MB; la build ONNX ocupa 399 MB (`q4f16`) o 544 MB (`q4`).
- GPU recomendadas: NVIDIA A100 SXM4 es la plataforma de referencia de los benchmarks; el tamaño permite ejecutar en cualquier GPU con 2–4 GB de VRAM (T4, L4, RTX 3060 en adelante).
- Cabe con holgura en GPU de consumo y en Apple Silicon: con menos de 1 GB de pesos en 8 bits, es apto para portátiles y equipos de escritorio.
- Opciones de despliegue: `transformers` (library_name declarado) y `cohere_asr_v2`; build MLX para Apple Silicon y build ONNX con WebGPU/WASM para navegador. El modelo tiene la etiqueta `endpoints_compatible` en el Hub. No se indica compatibilidad explícita con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 184–203× tiempo real (greedy) y 64–76× (beam=4) en A100 SXM4; 75–85× tiempo real en MLX 8 bits sobre Apple Silicon. No se detalla el hardware exacto de esta última medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mammadsh/cohere-transcribe-2.0-nano-az` | 472,76 M | No disponible | WER 11,78 % (FLEURS-az test, beam=4); 11,11 % (WorldSpeech az dev, beam=4) | Apache 2.0 | Hub de Hugging Face; builds MLX y ONNX |
| `CohereLabs/cohere-transcribe-2.0-nano` | No disponible en la información | No disponible | No disponible | No disponible en la información | Hub de Hugging Face |
| `ekremcet/cohere-transcribe-2.0-nano-tr` | No disponible en la información | No disponible | No disponible | No disponible en la información | Hub de Hugging Face |
| Otros ASR para azerbaiyano (Whisper, Wav2Vec 2.0, etc.) | No disponible en la información | No disponible | No disponible en la información | No disponible | No disponible |

No se dispone de resultados comparativos con modelos alternativos de ASR en azerbaiyano en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks declarados en el `model-index` aparecen con `verified: false`; son mediciones del autor y no han sido verificadas de forma independiente.
- El rendimiento cae de forma notable en condiciones acústicas difíciles: aunque `noisy_reverb_fast` mejora hasta un 38,11 % WER, sigue siendo un error elevado para uso sin revisión humana.
- Los turnos conversacionales muy cortos (0,35 a 2,0 s) mantienen un WER del 43,56 %, insuficiente para transcripción fiable sin contexto.
- El modelo está especializado exclusivamente en azerbaiyano (`az`); no se documenta soporte para mezcla de idiomas ni traducción.
- Aunque se reportan 0 bucles de repetición en el benchmark declarado, no se documenta el comportamiento del modelo en audios muy largos, música sin voz o silencios prolongados.
- No se detalla la composición de hablantes, género o acentos del corpus; existe riesgo de sesgo hacia los dominios sobrerrepresentados (pódcast, radio, habla leída).
- No se proporcionan datos sobre alucinación en segmentos no verbales ni sobre precisión en nombres propios, siglas o entidades.
- La licencia Apache 2.0 permite uso comercial sin restricciones, siempre que se conserve el aviso de licencia; deben verificarse las condiciones de los corpus de entrenamiento subyacentes (Common Voice, FLEURS, WorldSpeech y conjuntos de la comunidad) si se redistribuye el modelo o derivados.
- La longitud máxima de audio procesable no está documentada; la model card menciona `max_new_tokens=512` en evaluación, lo que puede limitar transcripciones de audio muy largo en una sola pasada.
- Las builds MLX y ONNX son artefactos separados; su rendimiento no está reportado con la misma profundidad que el modelo principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az
- Build MLX 8 bits (Apple Silicon): https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az-mlx-8bit
- Build ONNX (WebGPU/WASM): https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az-ONNX
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Base intermedia turca: https://huggingface.co/ekremcet/cohere-transcribe-2.0-nano-tr
- Conjunto FLEURS-az: https://huggingface.co/datasets/LocalDoc/fleurs-azerbaijani-asr
- Conjunto WorldSpeech: https://huggingface.co/datasets/disco-eth/WorldSpeech
- Common Voice 22.0: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- No se han proporcionado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
