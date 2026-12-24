# bodhan-ai/indic-transcribe-core

## Resumen
bodhan-ai/indic-transcribe-core es un modelo de reconocimiento automatico del habla (ASR) multilingue especializado en lenguas de la India, desarrollado por bodhan-ai sobre la base de nvidia/canary-1b-v2. Su proposito es transcribir audio en mas de veinte idiomas del subcontinente indio, incluyendo escenarios de alternancia y mezcla de codigos (code-switching y code-mixing) y la identificacion del idioma hablado. La arquitectura FastConformer, con aproximadamente 1.220 millones de parametros, emplea el tokenizer y las convenciones del ecosistema NVIDIA NeMo/Canary y se distribuye mediante la libreria transformers.

La relevancia actual del modelo radica en el escaso soporte comercial de ASR de calidad para lenguas autoctonas indias poco representadas, como santali, bodo o maithili. El disponible de indic-transcribe-core amplia la cobertura linguistica del ASR abierto con pesos en formato safetensors, aunque el acceso al repositorio esta restringido mediante aceptacion de condiciones en Hugging Face. Es un modelo de 1B de parametros, lo que lo situa en la categoria de ASR de base optimizado para despliegue en produccion con GPUs moderadas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (Canary, NVIDIA NeMo) |
| Parametros totales | 1.222.553.584 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, as, bn, brx, doi, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur, bho, bhb (26 idiomas) |
| Licencia | other |
| Formato de pesos | safetensors; codigo personalizado (NeMo/Canary) |
| Tamano del repositorio | 9.8 GB |
| Acceso | restringido (gated, requiere aceptar condiciones) |
| Fecha de creacion | 2026-08-19 |
| Ultima actualizacion | 2026-12-24 |
| Descargas | 14.258 |
| Likes | 104 |

## Arquitectura y entrenamiento
El modelo parte de nvidia/canary-1b-v2, un encoder-decoder basado en FastConformer con capacidad de transcripcion multilingue y de traduccion, disenado por NVIDIA para NeMo. bodhan-ai realiza un ajuste fino (fine-tune) sobre este checkpoint para el dominio indio, incorporando el tokenizer y las etiquetas de language identification propios del modelo Canary. Los metadatos del Hub indican la presencia de codigo personalizado (custom_code) y el uso de la libreria transformers con pipeline automatic-speech-recognition, asi como la etiqueta indic_canary.

No se dispone de informacion en las fuentes proporcionadas sobre el numero de horas de audio empleadas en el ajuste fino, la composicion exacta del corpus, si se aplicaron tecnicas de RLHF, DPO o aprendizaje por refuerzo, ni detalles sobre la estrategia de entrenamiento o regularizacion. Los pesos totales declarados (~1,22 B) coinciden con el tamano del checkpoint base canary-1b-v2, lo que sugiere que no se anadieron parametros adicionales durante el fine-tuning.

## Capacidades
- Transcripcion automatica del habla en 26 idiomas (ingles, hindi, bengali, tamil, telugu, marathi, urdu, nepalí, sánscrito, santali, bodo, maithili, entre otros).
- Reconocimiento en escenarios de code-switching y code-mixing, es decir, audio en el que se alternan o mezclan idiomas dentro de la misma intervencion.
- Identificacion automatica del idioma hablado (language identification), util para enrutar llamadas o clasificar audios multilingues.
- Capacidad de traduccion implicita heredada del modelo base canary-1b-v2 (transcripcion y traduccion), aunque no se detalla en la informacion disponible si el fine-tune preserva dicha capacidad.
- Emision de transcripciones con marcas de idioma (etiquetas canary) integradas en la salida.
- Integracion nativa con el pipeline automatic-speech-recognition de transformers y con el ecosistema NVIDIA NeMo.
- No se dispone de informacion sobre tool calling, capacidades de agente, vision o audio mas alla de ASR.

## Casos de uso
- Atencion al cliente multilingue en la India: el modelo puede transcribir llamadas en las que el usuario alterna hindi, english y bengali, lo que permite enrutar las consultas al operador correspondiente o alimentar un motor de analisis de sentimiento.
- Subtitulado automatico de medios locales: generacion de subtitulos para videos en tamil, telugu o marathi, con transcripcion directa sin necesidad de segmentar manualmente por idioma.
- Sistemas de actas legislativas o judiciales en regiones bilingues: transcripcion de sesiones que combinan hindi con urdu, sánscrito o nepalí, manteniendo la marca de idioma en la salida.
- Transcripcion de llamadas de emergencia y servicios publicos: la identificacion de idioma permite priorizar el despacho en zonas rurales donde se hablan lenguas poco representadas como santali, bodo o maithili.
- Generacion de datasets de habla para entrenar o evaluar sistemas downstream: el modelo puede producir transcripciones etiquetadas por idioma sobre corpus sin anotaciones, acelerando la creacion de recursos lingüisticos.
- Pipelines de moderacion de audio y analisis de contenido en redes sociales: la transcripcion multilingue con marcas de idioma permitiria clasificar contenido de forma automatica en un contexto de contenido multiidioma.
- Documentacion clinica dictada y asistencia a la transcripcion medica en regiones con varios idiomas locales, donde la ventana de audio del modelo permite procesar consultas largas por turnos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precision BF16/FP16: aproximadamente 2,4-3 GB para los pesos (1,22 B x 2 bytes) mas memoria para activaciones y buffers de atencion; se recomienda al menos 8 GB para operacion comoda en batch pequeno.
- GPU recomendadas: NVIDIA A10G, A100, H100 para produccion; RTX 4090 o L4 como alternativa; RTX 3060/4070 en modo cuantizado o con batch reducido podrian servir para desarrollo, aunque los datos concretos de VRAM no estan publicados.
- Cabe en GPU de consumo: si, en GPUs como RTX 4090 (24 GB) con holgura, y presumiblemente en RTX 3060 12 GB para inferencia puntual.
- Opciones de despliegue: el modelo usa NeMo/Canary y transformers (custom_code), por lo que el despliegue puede realizarse via transformers con pipeline automatic-speech-recognition o via NVIDIA NeMo. No se dispone de informacion sobre soporte especifico de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bodhan-ai/indic-transcribe-core | ~1,22 B | no disponible | 26 (focus India) | other | gated |
| nvidia/canary-1b-v2 | ~1,22 B | no disponible | multilingue (base) | no disponible en esta ficha | publico en Hugging Face |
| Whisper large-v3 (OpenAI) | ~1,55 B | 30 s por segmento (no disponible exacto) | ~99 | MIT | publico |
| ai4bharat IndicWav2Vec / IndicConformer | ~0,1-0,6 B | no disponible | ~22 lenguas indias | MIT (IndicConformer) | publico |

La comparativa detallada de rendimiento (WER, CER) no esta disponible en la informacion proporcionada. Los datos de licencia de nvidia/canary-1b-v2 deben consultarse directamente en el repositorio del modelo base.

## Limitaciones y advertencias
- Licencia "other" (no es Apache 2.0 ni MIT): antes de cualquier uso comercial es imprescindible revisar la licensia del repositorio y las condiciones asociadas al modelo base nvidia/canary-1b-v2.
- El repositorio esta restringido (gated): el acceso requiere aceptar condiciones en Hugging Face y puede implicar restricciones adicionales de uso.
- La informacion disponible no documenta la distribucion del dataset de ajuste fino, por lo que no se puede evaluar el sesgo por dominio (por ejemplo, sobrerrepresentacion de algunos idiomas o acentos).
- El modelo es de tipo ASR, no de lenguaje general: no dispone de capacidades de razonamiento, tool calling ni agentes.
- Riesgo de alucinacion acotado pero no nulo en ASR: en segmentos silenciosos o con ruido pueden aparecer palabras inexistentes, especialmente en idiomas con menos datos de ajuste.
- La calidad por idioma es presumiblemente desigual: idiomas mayoritarios como hindi o english suelen tener mejor cobertura que santali, bodo o maithili.
- Requiere codigo personalizado (custom_code) y dependencias NeMo; la compatibilidad con stacks como vLLM no esta garantizada.
- No se han publicado resultados de benchmarks que permitan garantizar su calidad en produccion.
- La etiqueta "region:us" en el Hub no implica restricciones geograficas adicionales conocidas.

## Enlaces
- [Hugging Face: bodhan-ai/indic-transcribe-core](https://huggingface.co/bodhan-ai/indic-transcribe-core)
- Modelo base: [nvidia/canary-1b-v2](https://huggingface.co/nvidia/canary-1b-v2) (referenciado en los metadatos del Hub)
- No se han encontrado articulos, papers, blogs o repositorios adicionales en la informacion proporcionada.
