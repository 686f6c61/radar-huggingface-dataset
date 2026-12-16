# FunAudioLLM/Fun-ASR-MLT-Nano-2512

## Resumen

Fun-ASR-MLT-Nano-2512 es un modelo de reconocimiento automatico del habla (ASR) end-to-end, multilingue y de tipo "nano", desarrollado por FunAudioLLM (equipo vinculado al ecosistema FunASR/QwenAudio). Resuelve la transcripcion de audio en 31 idiomas con un checkpoint compacto de aproximadamente 800 millones de parametros, entrenado sobre cientos de miles de horas de audio, con optimizacion especifica para idiomas del este y sudeste asiatico.

Es relevante porque ofrece una alternativa abierta y ligera a Whisper para despliegues en tiempo real y streaming, con soporte de inferencia acelerada mediante vLLM, y se publica bajo licencia Apache 2.0, lo que facilita su uso comercial. El modelo forma parte del ecosistema FunASR, que integra ASR, VAD, puntuacion, diarizacion de hablantes y LLM-ASR.

La ficha se basa en la informacion publicada en Hugging Face y en la model card del autor; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR end-to-end (familia Fun-ASR-Nano); detalles internos de la arquitectura no disponibles |
| Parametros totales | Aproximadamente 800M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 31 idiomas: zh, en, yue, ja, ko, vi, id, th, ms, tl, ar, hi, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, pl, pt, ro, sk, sl, sv |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (libreria funasr; tamano del repo 4.0 GB) |

## Arquitectura y entrenamiento

Fun-ASR-MLT-Nano-2512 es un modelo de reconocimiento automatico del habla end-to-end de aproximadamente 800 millones de parametros. La model card no detalla la arquitectura interna (tipo de encoder/decoder, mecanismos de atencion ni si emplea componentes hibridos), por lo que ese dato se considera no disponible. El modelo se integra en la libreria `funasr` y se distribuye como checkpoint dentro del ecosistema FunASR.

El entrenamiento se realizo sobre cientos de miles de horas de audio, con optimizacion enfocada en idiomas del este y sudeste asiatico. El checkpoint base de la misma familia (Fun-ASR-Nano-2512) se entreno sobre decenas de millones de horas y cubre chino, ingles y japones, incluyendo 7 dialectos chinos y 26 acentos regionales; Fun-ASR-MLT-Nano amplia la cobertura a 31 idiomas. No se dispone de informacion sobre composicion exacta del dataset, tecnicas de RLHF/DPO ni innovaciones tecnicas especificas mas alla del soporte de streaming y la compatibilidad con vLLM.

## Capacidades

- Reconocimiento automatico del habla end-to-end en 31 idiomas, con optimizacion en idiomas del este y sudeste asiatico.
- Soporte de streaming y transcripcion en tiempo real (etiquetas del repositorio: `streaming`, `real-time`).
- Control de idioma mediante el argumento `language`, que guia la transcripcion con los pesos cargados (no cambia de checkpoint).
- Compatibilidad con inferencia acelerada mediante vLLM (etiqueta `vllm`).
- Integracion con el ecosistema FunASR: VAD, restauracion de puntuacion, diarizacion de hablantes y LLM-ASR.
- Capacidades especiales del checkpoint base de la familia (no confirmadas para este checkpoint MLT): reconocimiento de letras de canciones y reconocimiento de rap.
- No se menciona soporte de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones y llamadas multilingues: el modelo puede transcribir audio en cualquiera de los 31 idiomas soportados, con control explicito del idioma mediante el argumento `language`, lo que resulta util en entornos corporativos con equipos internacionales.
- Subtitulado y transcripcion de contenido audiovisual: con soporte de streaming y tiempo real, puede alimentar pipelines de subtitulado automatico para plataformas de video, aprovechando la cobertura de idiomas asiaticos y europeos.
- Atencion al cliente por voz: integrado en el ecosistema FunASR junto con VAD y diarizacion, permite segmentar y transcribir conversaciones multi-hablante en centros de contacto multilingues.
- Analisis de audio en tiempo real en dispositivos: al ser un modelo de aproximadamente 800M de parametros, es viable para despliegues con requisitos moderados de recursos, como transcripcion en directo de streams o notas de voz.
- Generacion de datos para entrenamiento de LLM: transcripcion masiva de audio en 31 idiomas para construir corpus de texto etiquetado, con la ventaja de una licencia Apache 2.0 que permite uso comercial.
- Investigacion en ASR multilingue: como referencia abierta y ligera para comparar con Whisper en tareas de reconocimiento en idiomas de bajos recursos (irlandes, maltes, estonio, etc.).
- Accesibilidad: transcripcion automatica de contenido hablado para personas con discapacidad auditiva, con soporte de multiples idiomas y despliegue en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con aproximadamente 800M de parametros, la inferencia en precision completa requeriria del orden de 3-4 GB de VRAM, y en cuantizacion de 8 bits o 4 bits podria reducirse a unos 1-2 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles; el modelo es compatible con vLLM, lo que sugiere despliegue en GPU de datacenter (A100, H100) o consumer de gama alta (RTX 4090).
- Cabe en GPU consumer: probablemente si, dado el tamano de 800M de parametros, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: libreria `funasr`, vLLM (etiqueta del repositorio); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fun-ASR-MLT-Nano-2512 | ~800M | No disponible | 31 | Apache 2.0 | Hugging Face, ModelScope |
| Fun-ASR-Nano-2512 | ~800M | No disponible | zh, en, ja (+ dialectos y acentos) | Apache 2.0 | Hugging Face, ModelScope |
| Whisper (OpenAI) | No disponible en la informacion | No disponible | Multilingue | No disponible en la informacion | No disponible en la informacion |

Nota: la comparativa con Whisper se menciona solo como referencia de categoria (el repositorio se etiqueta como `whisper-alternative`); no se dispone de datos detallados de parametros, contexto ni licencia de Whisper en la informacion proporcionada.

## Limitaciones y advertencias

- El argumento `language` solo guia la transcripcion con los pesos cargados; cambiarlo no conmuta entre checkpoints. Para chino, ingles y japones con dialectos y acentos regionales existe el checkpoint base Fun-ASR-Nano-2512.
- El ruso queda fuera de las listas de idiomas publicadas para ambos modelos.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion en transcripcion ni limitaciones de contexto.
- No se publican benchmarks ni requisitos oficiales de hardware, lo que dificulta la evaluacion previa al despliegue.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del ecosistema FunASR y las dependencias asociadas.
- No se detalla la arquitectura interna ni los formatos de cuantizacion disponibles, lo que limita la planificacion de despliegues optimizados.

## Enlaces

- Hugging Face: https://huggingface.co/FunAudioLLM/Fun-ASR-MLT-Nano-2512
- ModelScope: https://modelscope.cn/models/FunAudioLLM/Fun-ASR-MLT-Nano-2512
- Checkpoint base Fun-ASR-Nano-2512: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Repositorio Fun-ASR: https://github.com/QwenAudio/Fun-ASR
- Repositorio FunASR: https://github.com/modelscope/FunASR
- Documentacion FunASR: https://www.funasr.com/en/docs/
- Homepage: https://www.funasr.com/en/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/FunAudioLLM/Fun-ASR-Nano
- SenseVoice: https://github.com/QwenAudio/SenseVoice
- FunClip: https://github.com/modelscope/FunClip
- Paper (arXiv): https://arxiv.org/abs/2509.12508
