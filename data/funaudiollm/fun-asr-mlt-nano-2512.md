# FunAudioLLM/Fun-ASR-MLT-Nano-2512

## Resumen

Fun-ASR-MLT-Nano-2512 es un modelo de reconocimiento automático del habla (ASR) multilingüe de tipo end-to-end desarrollado por FunAudioLLM, el equipo detrás del ecosistema FunASR. Con aproximadamente 800 millones de parámetros, cubre 31 idiomas con especial énfasis en lenguas de Asia Oriental y Sudoriental (chino, inglés, cantonés, japonés, coreano, vietnamita, indonesio, tailandés, malayo, filipino) además de árabe, hindi y un amplio conjunto de lenguas europeas.

El modelo se publica bajo licencia Apache 2.0 y está entrenado con cientos de miles de horas de audio, frente a las decenas de millones de horas del checkpoint base Fun-ASR-Nano-2512 (centrado en chino, inglés y japonés). Su relevancia actual radica en que ofrece una alternativa compacta y de código abierto a Whisper para transcripción multilingüe, con soporte de streaming, inferencia en tiempo real e integración con vLLM y la librería funasr.

La ficha se basa en la información publicada en la model card y en los metadatos del repositorio de Hugging Face. Los datos no documentados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | end-to-end ASR (detalles internos no disponibles) |
| Parametros totales | 800M (aproximadamente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 31: zh, en, yue, ja, ko, vi, id, th, ms, tl, ar, hi, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, pl, pt, ro, sk, sl, sv |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 4,0 GB, librería funasr) |

## Arquitectura y entrenamiento

La model card describe el modelo como un sistema ASR end-to-end de aproximadamente 800M de parámetros, sin detallar la arquitectura interna (tipo de encoder/decoder, mecanismo de atención o si emplea componentes híbridos). El checkpoint está entrenado con cientos de miles de horas de audio multilingüe, una cifra inferior a las decenas de millones de horas del checkpoint Fun-ASR-Nano-2512, que se centra en chino, inglés y japonés.

Entre las características técnicas declaradas destacan el soporte de streaming, la capacidad de funcionamiento en tiempo real y la integración con vLLM. El modelo se distribuye a través de la librería funasr y forma parte del ecosistema FunASR, que incluye VAD, restauración de puntuación, diarización de hablantes y ASR multi-hablante. No se documentan en la información disponible detalles sobre el dataset de entrenamiento (composición, proporción por idioma), ni sobre si se aplicaron técnicas de RLHF, DPO u otras optimizaciones posteriores.

## Capacidades

- Reconocimiento automático del habla multilingüe en 31 idiomas, con optimización específica para lenguas de Asia Oriental y Sudoriental.
- Control del idioma mediante el argumento `language`, que guía la transcripción con los pesos cargados; cambiarlo no cambia de checkpoint.
- Transcripción end-to-end sin necesidad de modelos auxiliares externos para la tarea principal.
- Soporte de streaming y funcionamiento en tiempo real.
- Integración con vLLM para despliegue de alto rendimiento.
- Compatibilidad con el ecosistema FunASR (VAD, puntuación, diarización).
- No se documentan capacidades de visión, audio más allá de ASR, tool calling ni agentes.

## Casos de uso

- Transcripción de reuniones y llamadas multilingües: el modelo puede procesar audio en cualquiera de los 31 idiomas soportados, lo que permite transcribir conversaciones mixtas en entornos corporativos internacionales sin cambiar de modelo.
- Subtitulado automático de vídeo: con soporte de streaming y tiempo real, es adecuado para generar subtítulos en directo o diferidos en plataformas de contenido con audiencia multilingüe.
- Atención al cliente por voz: integrado en pipelines de telefonía o VoIP, permite transcribir llamadas en tiempo real para alimentar sistemas de análisis, búsqueda o agentes conversacionales.
- Investigación en lingüística computacional: al cubrir 31 idiomas con un único checkpoint de 800M, facilita estudios comparativos de ASR y la creación de corpus transcritos en lenguas menos representadas.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en árabe, hindi, tailandés, vietnamita o lenguas europeas menos habituales.
- Análisis de medios y monitorización: transcripción masiva de audio de radio, podcasts o redes sociales para sistemas de búsqueda, moderación o inteligencia de mercado.
- Integración en pipelines de datos: combinado con el resto del ecosistema FunASR (VAD, diarización, puntuación), permite construir flujos completos de transcripción con separación de hablantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 800M de parámetros, la inferencia en precisión completa requeriría del orden de 3-4 GB de VRAM, aunque este dato no está confirmado por la documentación del modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: librería funasr y vLLM, según los tags y la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Fun-ASR-MLT-Nano-2512 | 800M | 31 | Apache 2.0 | Checkpoint multilingüe, cientos de miles de horas de entrenamiento |
| Fun-ASR-Nano-2512 | 800M | zh, en, ja (con dialectos y acentos) | Apache 2.0 | Checkpoint base, decenas de millones de horas de entrenamiento |
| Whisper (OpenAI) | no disponible en esta ficha | multilingüe | no disponible en esta ficha | Referenciado en los tags como alternativa |

La model card menciona Whisper como alternativa en los tags, pero no proporciona datos comparativos de rendimiento ni de especificaciones detalladas de los modelos de referencia.

## Limitaciones y advertencias

- El ruso queda fuera de las listas de idiomas publicadas para ambos modelos (Fun-ASR-MLT-Nano y Fun-ASR-Nano).
- El argumento `language` solo guía la transcripción con los pesos cargados; no permite cambiar de checkpoint.
- El alcance de idiomas difiere del checkpoint estándar Fun-ASR-Nano-2512, por lo que no son intercambiables.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- No se documentan limitaciones de longitud de contexto de audio.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del ecosistema FunASR y de los modelos auxiliares que se integren.
- No se dispone de datos de benchmarks que permitan evaluar el rendimiento frente a alternativas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/FunAudioLLM/Fun-ASR-MLT-Nano-2512
- ModelScope: https://modelscope.cn/models/FunAudioLLM/Fun-ASR-MLT-Nano-2512
- Repositorio Fun-ASR: https://github.com/QwenAudio/Fun-ASR
- Documentación FunASR: https://www.funasr.com/en/docs/
- Página principal FunASR: https://www.funasr.com/en/
- Repositorio FunASR: https://github.com/modelscope/FunASR
- SenseVoice: https://github.com/QwenAudio/SenseVoice
- FunClip: https://github.com/modelscope/FunClip
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/FunAudioLLM/Fun-ASR-Nano
- Checkpoint base Fun-ASR-Nano-2512: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Paper (arXiv): https://arxiv.org/abs/2509.12508
