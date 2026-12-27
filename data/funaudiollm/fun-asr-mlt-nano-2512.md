# FunAudioLLM/Fun-ASR-MLT-Nano-2512

## Resumen

Fun-ASR-MLT-Nano-2512 es un modelo de reconocimiento automático del habla (ASR) de tipo extremo a extremo, desarrollado por FunAudioLLM dentro del ecosistema FunASR, que cubre 31 idiomas en un único checkpoint de 800 millones de parametros. Esta orientado a transcripcion multilingue en produccion, con soporte de streaming y ejecucion en tiempo real, y se posiciona como alternativa abierta a Whisper.

El modelo se entrenó con cientos de miles de horas de audio y hereda la arquitectura y las utilidades del toolkit FunASR (deteccion de actividad de voz, puntuacion, diarizacion de hablantes). Su relevancia actual radica en que combina cobertura lingüistica amplia (incluidos coreano, griego, portugues, arabe, hindi y varias lenguas europeas de menor recursos) con un tamano de 800M parametros y licencia Apache 2.0, lo que facilita su despliegue en infraestructura modesta.

La version "Nano" del checkpoint base Fun-ASR-Nano-2512 se centra en chino, ingles y japones; esta variante MLT amplia la cobertura a 31 idiomas y esta disponible tanto en Hugging Face como en ModelScope, con soporte de integracion en vLLM y en la libreria funasr.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR extremo a extremo del ecosistema FunASR) |
| Parametros totales | 800M |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 31: zh, en, yue, ja, ko, vi, id, th, ms, tl, ar, hi, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, pl, pt, ro, sk, sl, sv |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo Hugging Face de 4.0 GB, libreria funasr) |

## Arquitectura y entrenamiento

El modelo es un sistema ASR extremo a extremo de 800M de parametros integrado en la libreria funasr. La model card no detalla la arquitectura interna (transformer, conformer u otra), ni el tipo de decodificacion ni innovaciones tecnicas especificas; tampoco indica si se aplicaron tecnicas de RLHF o DPO, algo poco habitual en modelos ASR. Si se menciona que el sistema soporta streaming y ejecucion en tiempo real, y que es compatible con vLLM para el despliegue.

El entrenamiento empleo cientos de miles de horas de audio en los 31 idiomas cubiertos. El checkpoint base Fun-ASR-Nano-2512, con el mismo tamano de 800M, se entrenó con decenas de millones de horas centradas en chino (con 7 dialectos y 26 acentos regionales), ingles y japones, e incluye funciones de reconocimiento de letras de canciones y de rap. El argumento de idioma en la API guia la transcripcion con los pesos cargados, pero no cambia de checkpoint; el ruso queda fuera de las listas de idiomas publicadas para ambos modelos.

## Capacidades

- Transcripcion automatica del habla extremo a extremo en 31 idiomas, con deteccion de idioma mediante el argumento `language`.
- Soporte de streaming y transcripcion en tiempo real (tag `real-time`, `streaming`).
- Compatible con vLLM para servir el modelo en produccion.
- Integracion con el resto del ecosistema FunASR: VAD, restauracion de puntuacion, diarizacion de hablantes, emocion/eventos y LLM-ASR.
- Cobertura de idiomas asiaticos (zh, yue, ja, ko, vi, id, th, ms, tl, hi), arabe y un bloque amplio de lenguas europeas (incluidos griego, portugues, polaco, checo, sueco, irlandes, maltes, etc.).
- La variante base Fun-ASR-Nano-2512 anade reconocimiento de letras de canciones, rap y dialectos chinos; esta variante MLT no documenta esas capacidades adicionales.
- No se documentan capacidades de vision, audio generativo ni tool calling.

## Casos de uso

- Transcripcion de reuniones multilingues: el modelo puede procesar audio de participantes que hablan distintos idiomas europeos o asiaticos en un mismo flujo, seleccionando el idioma activo con el argumento `language` y aprovechando el soporte de streaming para subtitulado en vivo.
- Subtitulado en tiempo real para plataformas de video: gracias a su modo streaming y a los 800M de parametros, puede ejecutarse en servidores modestos y generar subtitulos en 31 idiomas sin depender de servicios en la nube.
- Atencion al cliente por voz: integrado con VAD y diarizacion del toolkit FunASR, permite segmentar llamadas, identificar hablantes y transcribir conversaciones en arabe, hindi, coreano o portugues, idiomas poco cubiertos por alternativas abiertas.
- Generacion de actas y busqueda sobre archivos de audio: transcripcion por lotes de grabaciones historicas en multiples idiomas para indexacion y busqueda semantica posterior, con la ventaja de una licencia Apache 2.0 que no restringe el uso comercial.
- Accesibilidad para contenido educativo: transcripcion de clases y conferencias en lenguas europeas de menor recursos (irlandes, maltes, estonio, lituano, etc.), donde Whisper u otros modelos abiertos tienen coberturas mas limitadas.
- Pipelines de analisis de medios: combinacion con FunClip y otras herramientas de FunASR para localizar fragmentos, cortar clips y generar transcripciones alineadas en produccion de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El checkpoint completo ocupa aproximadamente 4.0 GB en el repositorio de Hugging Face; con pesos de 800M de parametros, la inferencia en fp16 requiere del orden de 1.6-2 GB de memoria para los pesos, mas overhead de activaciones y del runtime.
- Cabe en GPUs de consumo como la RTX 4090, la RTX 3090 o incluso tarjetas con 8-12 GB de VRAM; la model card menciona una guia especifica para ejecucion en CPU con audio en arabe, lo que indica viabilidad en CPU.
- Para servir en produccion se recomienda vLLM (soportado segun los tags) o el propio runtime de funasr; tambien puede usarse a traves del toolkit FunASR y del espacio de demo en Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el modelo esta etiquetado como apto para tiempo real y streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fun-ASR-MLT-Nano-2512 | 800M | 31 | No disponible | Apache 2.0 | Hugging Face, ModelScope |
| Fun-ASR-Nano-2512 | 800M | zh, en, ja (mas dialectos chinos) | No disponible | Apache 2.0 (misma familia) | Hugging Face, ModelScope |
| Whisper (OpenAI) | No disponible en la informacion | Multilingue | No disponible | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El ruso queda explicitamente fuera de los idiomas soportados por ambos checkpoints de la familia Nano.
- El argumento `language` solo guia la transcripcion con los pesos cargados; no permite cambiar de checkpoint en tiempo de ejecucion.
- No se documentan sesgos conocidos en la model card; al ser un modelo entrenado con cientos de miles de horas de audio, es esperable un rendimiento desigual entre idiomas mayoritarios y lenguas de menor recursos, aunque no se aportan cifras.
- Riesgo de alucinacion en audio con ruido, musica o habla superpuesta: no se documentan mecanismos de mitigacion ni tasas de error por idioma.
- No se especifica la longitud maxima de audio procesable ni el contexto del modelo.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar los terminos de las dependencias del toolkit FunASR.
- La model card no detalla la arquitectura interna ni los formatos de cuantizacion, lo que limita la planificacion de despliegues con precision reducida.

## Enlaces

- Hugging Face: https://huggingface.co/FunAudioLLM/Fun-ASR-MLT-Nano-2512
- ModelScope: https://modelscope.cn/models/FunAudioLLM/Fun-ASR-MLT-Nano-2512
- Checkpoint base Fun-ASR-Nano-2512: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Repositorio Fun-ASR: https://github.com/QwenAudio/Fun-ASR
- Toolkit FunASR: https://github.com/modelscope/FunASR
- SenseVoice: https://github.com/QwenAudio/SenseVoice
- FunClip: https://github.com/modelscope/FunClip
- Documentacion FunASR: https://www.funasr.com/en/docs/
- Coleccion Fun-ASR en Hugging Face: https://huggingface.co/collections/FunAudioLLM/fun-asr-6b300d7f4f5cdcc24f0ede59
- Demo en Hugging Face Spaces: https://funaudiollm-fun-asr-nano.hf.space/
- Guia de audio en arabe con CPU: https://github.com/QwenAudio/Fun-ASR/blob/main/docs/arabic.md
- Paper asociado: https://arxiv.org/abs/2509.12508
