# FunAudioLLM/Fun-ASR-MLT-Nano-2512

## Resumen

Fun-ASR-MLT-Nano-2512 es un modelo de reconocimiento automático del habla (ASR) de extremo a extremo, desarrollado por FunAudioLLM dentro del ecosistema FunASR. Es la variante multilingüe del checkpoint Nano, con 800 millones de parámetros, entrenado sobre cientos de miles de horas de audio y orientado a la transcripción en 31 idiomas, entre los que se incluyen chino, inglés, cantonés, japonés, coreano, vietnamita, indonesio, tailandés, malayo, filipino, árabe, hindi y una veintena de lenguas europeas.

El modelo resuelve el problema de la transcripción multilingüe de bajo coste computacional: frente a alternativas de mayor tamaño como Whisper large, apuesta por un checkpoint compacto de 800M que puede desplegarse en GPU de consumo y con soporte de streaming en tiempo real. Su relevancia inmediata radica en que la ficha publicada excluye explícitamente español, francés, alemán, italiano y ruso, lo que condiciona su adopción en mercados hispanohablantes y obliga a verificar el idioma destino antes de integrarlo.

La librería de referencia es FunASR, la licencia es Apache 2.0 y los pesos se distribuyen en un repositorio de aproximadamente 4,0 GB. El modelo se publicó en diciembre de 2025 y su ficha se ha actualizado en diciembre de 2026.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR de extremo a extremo (arquitectura interna no detallada en la información disponible) |
| Parametros totales | 800M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 31: zh, en, yue, ja, ko, vi, id, th, ms, tl, ar, hi, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, pl, pt, ro, sk, sl, sv |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 4,0 GB, librería funasr) |

## Arquitectura y entrenamiento

La información disponible describe el modelo como un sistema de reconocimiento del habla de extremo a extremo (end-to-end), con soporte declarado para streaming y uso en tiempo real. No se detalla en la ficha la arquitectura interna concreta (tipo de encoder, capas, mecanismo de atención ni si emplea decodificación especulativa). El checkpoint pertenece a la familia Fun-ASR-Nano, que incluye una variante base entrenada en chino, inglés y japonés y esta variante multilingüe (MLT).

El entrenamiento se realizó sobre cientos de miles de horas de audio multilingüe, según la tabla comparativa de la model card. En comparación, el checkpoint Fun-ASR-Nano base declara decenas de millones de horas. No se especifica la composición exacta del dataset, el uso de RLHF o DPO ni detalles del proceso de alineación. Sí se indica que el argumento de idioma guía la transcripción pero no cambia el checkpoint cargado, y que una transcripción correcta en modo automático no demuestra por sí sola soporte real para ese idioma.

## Capacidades

- Reconocimiento automático del habla en 31 idiomas, con foco en chino, inglés, cantonés, japonés y coreano, además de idiomas del sudeste asiático, árabe, hindi y lenguas europeas.
- Transcripción de extremo a extremo sin necesidad de un pipeline externo de alineación fonética.
- Soporte de streaming y orientación a reconocimiento en tiempo real según las etiquetas del modelo.
- Integrable en el ecosistema FunASR junto a VAD, puntuación y diarización de hablantes.
- Posible despliegue con vLLM, según la etiqueta correspondiente del modelo.
- No se documentan capacidades de traducción, subtitulado, emoción ni reconocimiento de eventos de audio en esta ficha.

## Casos de uso

- Transcripción de reuniones multilingües: el modelo cubre 31 idiomas con un único checkpoint de 800M, lo que permite transcribir llamadas o reuniones con participantes de distintos países sin levantar infraestructura distinta por idioma.
- Subtitulado de vídeo en streaming: su soporte declarado de streaming y su tamaño reducido lo hacen apto para generar subtítulos en directo en aplicaciones de vídeo, siempre que el idioma del contenido esté entre los 31 soportados.
- Atención al cliente con voz: se puede emplear como capa ASR en sistemas de call center para transcribir llamadas en chino, japonés o coreano y volcar el texto a un motor de análisis o a un LLM.
- Investigación lingüística en lenguas con pocos recursos: el modelo cubre irlandés, maltés, letón, lituano, estonio o esloveno, lo que lo convierte en una base razonable para corpus de transcripción en esas lenguas.
- Despliegue en entornos con recursos limitados: con 800 parámetros millonarios puede ejecutarse en una GPU de consumo, útil para prototipos, demos y despliegues en el borde.
- Integración en pipelines de datos de audio: combinado con VAD y puntuación de FunASR, sirve para procesar archivos por lotes y generar corpus de texto a partir de grabaciones.
- Evaluación cualitativa rápida mediante los espacios de demostración en Hugging Face Space, con ejemplos preparados en coreano, inglés, árabe y vietnamita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card incluye una sección de evaluación de rendimiento, pero los valores numéricos no estaban presentes en los datos proporcionados, por lo que no se reflejan aquí.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 800M de parámetros, un cálculo orientativo en fp16 ronda los 1,6 GB solo para pesos; en cuantizaciones de 8 o 4 bits bajaría a menos de 1 GB, pero no se han publicado tasas oficiales.
- GPU recomendadas: no disponibles en la información proporcionada.
- Node GPU de consumo: no se confirma en la ficha, aunque el tamaño de 800M es compatible con GPUs de consumo; no obstante, la model card no da cifras.
- Opciones de despliegue: librería FunASR; despliegue con vLLM según las etiquetas del modelo. Otros runtimes (llama.cpp, Ollama, TGI) no están documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fun-ASR-MLT-Nano-2512 | 800M | no disponible | 31 (sin es, fr, de, it, ru) | Apache 2.0 | Hugging Face, ModelScope |
| Fun-ASR-Nano-2512 | 800M | no disponible | zh, en, ja (con dialectos y acentos chinos) | no disponible | Hugging Face, ModelScope |
| Whisper large (referencia de la ficha) | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face |

## Limitaciones y advertencias

- El checkpoint **no cubre español**, ni francés, alemán, italiano o ruso. Para casos de uso en castellano no es adecuado.
- El argumento de idioma no conmuta el checkpoint: es necesario elegir el modelo correcto para cada lengua.
- Una transcripción correcta en modo automático no garantiza que el modelo soporte un idioma no listado.
- No hay datos publicados de sesgos, tasas de alucinación ni evaluación de acentos por idioma en la información disponible.
- La longitud de contexto y la duración máxima de audio no están documentadas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las dependencias transitivas del ecosistema FunASR.
- Para producción no se han publicado cifras de latencia, throughput ni pruebas de estabilidad en carga.

## Enlaces

- Hugging Face: https://huggingface.co/FunAudioLLM/Fun-ASR-MLT-Nano-2512
- ModelScope: https://modelscope.cn/models/FunAudioLLM/Fun-ASR-MLT-Nano-2512
- Repositorio FunASR: https://github.com/modelscope/FunASR
- Repositorio Fun-ASR: https://github.com/QwenAudio/Fun-ASR
- Repositorio SenseVoice: https://github.com/QwenAudio/SenseVoice
- Repositorio FunClip: https://github.com/modelscope/FunClip
- Documentación FunASR: https://www.funasr.com/en/docs/
- Página principal: https://www.funasr.com/en/
- Colección Fun-ASR: https://huggingface.co/collections/FunAudioLLM/fun-asr-6b300d7f4f5cdcc24f0ede59
- Demo coreano: https://funaudiollm-fun-asr-nano.hf.space/?demo=mlt-ko
- Demo inglés: https://funaudiollm-fun-asr-nano.hf.space/?demo=mlt-en
- Demo árabe: https://funaudiollm-fun-asr-nano.hf.space/?demo=mlt-ar
- Demo vietnamita: https://funaudiollm-fun-asr-nano.hf.space/?demo=mlt-vi
- Guía de CPU para árabe: https://github.com/QwenAudio/Fun-ASR/blob/main/docs/arabic.md
- Modelo base Fun-ASR-Nano-2512: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Paper asociado (arXiv): 2509.12508
