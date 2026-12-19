# FunAudioLLM/Fun-ASR-MLT-Nano-2512

## Resumen

Fun-ASR-MLT-Nano-2512 es un modelo de reconocimiento automático del habla (ASR) end-to-end y multilingüe desarrollado por FunAudioLLM, el equipo detrás del ecosistema FunASR. Con aproximadamente 800 millones de parámetros, cubre 31 idiomas —con optimización específica para lenguas de Asia Oriental y Sudoriental— y está entrenado sobre cientos de miles de horas de audio. Se publica bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en productos propios.

El modelo resuelve el problema de la transcripción de voz multilingüe con un único checkpoint ligero, evitando mantener modelos separados por idioma. A diferencia de la variante base Fun-ASR-Nano-2512 (centrada en chino, inglés y japonés con dialectos y acentos regionales), esta versión MLT amplía la cobertura a 31 idiomas, incluyendo coreano, griego, portugués, árabe, hindi y varias lenguas europeas. Su tamaño compacto y el soporte de streaming y despliegue con vLLM lo hacen relevante para aplicaciones en tiempo real y entornos con recursos limitados.

La ficha se basa en la información disponible en Hugging Face y en la model card del autor; los datos no publicados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR end-to-end (detalles internos de la arquitectura no disponibles) |
| Parametros totales | Aproximadamente 800M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 31: zh, en, yue, ja, ko, vi, id, th, ms, tl, ar, hi, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, pl, pt, ro, sk, sl, sv |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 4,0 GB; librería funasr) |

## Arquitectura y entrenamiento

La model card describe el modelo como un sistema de reconocimiento del habla end-to-end, con soporte de streaming y despliegue mediante vLLM. No se detallan en la información disponible la arquitectura interna concreta (tipo de encoder/decoder, mecanismos de atención o innovaciones específicas), ni la composición exacta del dataset de entrenamiento. Sí se indica que el entrenamiento se realizó sobre cientos de miles de horas de audio, una escala menor que las decenas de millones de horas empleadas en el checkpoint base Fun-ASR-Nano-2512, lo que es coherente con su enfoque multilingüe más amplio pero con menor profundidad por idioma.

El modelo incorpora control de idioma mediante un argumento de configuración (`lan`), que guía la transcripción con los pesos cargados. La model card advierte de que cambiar este argumento no permite cambiar de checkpoint: el modelo MLT debe usarse para los 31 idiomas publicados, y el ruso queda explícitamente fuera de las listas de idiomas de ambos modelos. No se mencionan en la información disponible detalles sobre RLHF, DPO u otras técnicas de ajuste.

## Capacidades

- Reconocimiento automático del habla end-to-end en 31 idiomas, con optimización en lenguas de Asia Oriental y Sudoriental (chino, coreano, japonés, vietnamita, indonesio, tailandés, malayo, filipino, etc.).
- Soporte de streaming, adecuado para transcripción en tiempo real.
- Control de idioma mediante el argumento `lan` para guiar la transcripción.
- Integración con el ecosistema FunASR (ASR, VAD, puntuación, diarización de hablantes, verificación de hablante, ASR multi-hablante).
- Compatible con despliegue mediante vLLM según las etiquetas del repositorio.
- No se documentan en la información disponible capacidades de traducción, visión, audio-a-audio ni tool calling.

## Casos de uso

- Transcripción de reuniones y llamadas multilingües: el modelo puede procesar audio en cualquiera de los 31 idiomas soportados con un único checkpoint, lo que simplifica el pipeline cuando los participantes hablan lenguas distintas (por ejemplo, coreano y portugués en una misma sesión).
- Subtitulado y accesibilidad en vídeo: con soporte de streaming, es adecuado para generar subtítulos en directo o diferidos en plataformas de contenido con audiencia internacional, especialmente en mercados de Asia Sudoriental.
- Atención al cliente por voz: integrado en sistemas de telefonía o asistentes virtuales, permite transcribir consultas en tiempo real en idiomas como tailandés, indonesio o vietnamita sin desplegar modelos separados por idioma.
- Análisis de contenido en redes sociales y medios: transcripción masiva de vídeos y pódcast en múltiples idiomas para indexación, búsqueda y moderación, aprovechando el tamaño compacto de 800M para procesar grandes volúmenes.
- Sistemas de notas y actas automáticas: combinado con VAD y puntuación del ecosistema FunASR, permite segmentar y transcribir grabaciones largas en entornos corporativos multilingües.
- Investigación lingüística y creación de corpus: el modelo puede emplearse para transcribir grabaciones de campo en lenguas menos representadas (gaélico irlandés, maltés, esloveno, etc.) y generar corpus anotados.
- Integración en pipelines de CI/CD de datos de audio: mediante vLLM y la librería funasr, puede desplegarse como servicio de transcripción en infraestructura propia para procesos batch o en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 800M de parámetros, la inferencia en precisión completa (FP32) requeriría del orden de 3,2 GB de pesos, y en FP16/BF16 aproximadamente 1,6 GB, más el overhead de activaciones y buffers de audio (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no especificadas en la información disponible; por tamaño, el modelo es apto para GPUs de consumo como RTX 3090 o RTX 4090, así como para GPUs de datacenter (A100, H100) en despliegues de alto throughput.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-8 GB de VRAM, aunque el dato no está confirmado en la documentación.
- Opciones de despliegue: librería funasr (nativa), vLLM (según las etiquetas del repositorio), y despliegue en ModelScope; no se mencionan explícitamente llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fun-ASR-MLT-Nano-2512 | ~800M | No disponible | 31 | Apache 2.0 | Hugging Face, ModelScope |
| Fun-ASR-Nano-2512 | ~800M | No disponible | zh, en, ja (+ dialectos y acentos) | Apache 2.0 | Hugging Face, ModelScope |
| Whisper (variantes) | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

La comparativa con Whisper se menciona únicamente porque el repositorio incluye la etiqueta "whisper-alternative"; no se dispone de datos concretos de parámetros, contexto ni licencia de Whisper en la información proporcionada, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- El ruso queda explícitamente fuera de las listas de idiomas publicadas para ambos modelos (Fun-ASR-Nano y Fun-ASR-MLT-Nano).
- El argumento de idioma (`lan`) solo guía la transcripción; cambiarlo no conmuta entre checkpoints. Para los 31 idiomas hay que usar este checkpoint MLT, no el base.
- El entrenamiento se realizó sobre cientos de miles de horas, menos que el checkpoint base (decenas de millones de horas), por lo que el rendimiento por idioma podría ser inferior en chino, inglés y japonés respecto a Fun-ASR-Nano-2512.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones de longitud de audio en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del ecosistema FunASR y las dependencias asociadas.
- No se especifican requisitos de hardware ni latencias, lo que obliga a validar el rendimiento en el entorno de producción concreto.
- La fecha de actualización del repositorio (2026-12-16) es posterior a la fecha de creación (2025-12-15); conviene verificar la versión de pesos descargada.

## Enlaces

- Hugging Face: https://huggingface.co/FunAudioLLM/Fun-ASR-MLT-Nano-2512
- ModelScope: https://modelscope.cn/models/FunAudioLLM/Fun-ASR-MLT-Nano-2512
- Repositorio Fun-ASR: https://github.com/QwenAudio/Fun-ASR
- Repositorio FunASR: https://github.com/modelscope/FunASR
- Documentación FunASR: https://www.funasr.com/en/docs/
- Página principal FunASR: https://www.funasr.com/en/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/FunAudioLLM/Fun-ASR-Nano
- Checkpoint base Fun-ASR-Nano-2512: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- SenseVoice: https://github.com/QwenAudio/SenseVoice
- FunClip: https://github.com/modelscope/FunClip
- Paper (arXiv): https://arxiv.org/abs/2509.12508
