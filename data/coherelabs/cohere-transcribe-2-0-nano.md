# CohereLabs/cohere-transcribe-2.0-nano

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) de pesos abiertos desarrollado por Cohere y Cohere Labs. Con 456 millones de parametros, es la version reducida de Cohere Transcribe 2 y comparte con este las mismas funcionalidades: transcripcion en 14 idiomas, marcas de tiempo a nivel de palabra, deteccion automatica del idioma y alineacion forzada. Su licencia Apache 2.0 lo hace apto para uso comercial sin restricciones adicionales.

El modelo emplea una arquitectura encoder-decoder basada en Conformer: un encoder FastConformer con embeddings posicionales rotatorios, normalizacion QK, SwiGLU y RMSNorm extrae representaciones acusticas, mientras que un decoder Transformer ligero con atencion de consultas agrupadas genera los tokens. Dos cabezas auxiliares sobre el encoder se encargan de la temporizacion de palabras con resolucion de 10 ms.

Su relevancia actual radica en que supera en promedio, en los 14 idiomas soportados, al modelo anterior cohere-transcribe-03-2026 con una cuarta parte de los parametros, lo que lo convierte en una opcion eficiente para despliegues en produccion con requisitos de latencia y coste ajustados. Esta disponible de forma nativa en transformers (Python 3.11+) y es compatible con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder basada en Conformer (encoder FastConformer con RoPE, QK normalization, SwiGLU y RMSNorm; decoder Transformer ligero con grouped-query attention) |
| Parametros totales | 456.018.823 (~450M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio en segmentos de hasta 35 s; audio mas largo se divide automaticamente en puntos de silencio y se reensambla |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 14: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita, chino (mandarin) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder Conformer. El encoder FastConformer incorpora embeddings posicionales rotatorios (RoPE), normalizacion QK, activaciones SwiGLU y RMSNorm para extraer representaciones acusticas a partir de espectrogramas log-Mel de 16 kHz. El decoder es un Transformer ligero con atencion de consultas agrupadas que genera los tokens de transcripcion. Dos cabezas pequenas sobre el encoder se encargan de la temporizacion de palabras.

El entrenamiento se realizo desde cero con un objetivo supervisado de entropia cruzada sobre los tokens de salida. Para las dos cabezas de marcas de tiempo se emplearon CTC con riesgo de Bayes y entropia cruzada binaria. La model card no especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset. El modelo soporta dos modos de transcripcion (verbatim y clean) y deteccion automatica del idioma o seleccion manual.

## Capacidades

- Reconocimiento automatico del habla en 14 idiomas con transcripcion de audio a texto.
- Marcas de tiempo a nivel de palabra con resolucion de 10 ms.
- Alineacion forzada (forced alignment) de transcripciones a audio.
- Deteccion automatica del idioma hablado, o seleccion manual entre los 14 codigos disponibles.
- Dos modos de transcripcion: verbatim (conserva muletillas y repeticiones) y clean.
- Procesamiento de audio desde ruta local, URL o array mono a 16 kHz; el audio multicanal se promedia a mono.
- Division automatica de audio largo (>35 s) en puntos de silencio y reensamblado mediante audio_chunk_index.
- Decodificacion greedy por defecto, con soporte de busqueda por haces (num_beams).
- Integracion nativa en transformers con AutoModelForSpeechSeq2Seq y AutoProcessor.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo gestiona audio de cualquier duracion dividiendolo en segmentos de 35 s y reensamblando la salida, con marcas de tiempo para atribuir intervenciones.
- Subtitulado y subtitulos automaticos: las marcas de tiempo a nivel de palabra (10 ms) permiten generar subtitulos sincronizados para video en los 14 idiomas soportados.
- Atencion al cliente y centros de contacto: transcripcion de llamadas con deteccion automatica del idioma y modo clean para alimentar sistemas de analitica y control de calidad.
- Generacion de datos de entrenamiento para TTS y otros modelos de voz: la alineacion forzada y las marcas de tiempo facilitan la creacion de corpus paralelos audio-texto.
- Investigacion linguistica y sociolinguistica: el modo verbatim conserva muletillas y repeticiones, util para analisis del habla espontanea.
- Accesibilidad: transcripcion en tiempo casi real de contenido audiovisual para personas con discapacidad auditiva, desplegable en infraestructura propia por su licencia Apache 2.0.
- Despliegue en el borde o en hardware modesto: con 456M de parametros y 0,9 GB de repo, es viable en GPUs de consumo y en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la informacion disponible. La model card indica unicamente que el modelo supera en promedio, en los 14 idiomas, al modelo anterior cohere-transcribe-03-2026 con una cuarta parte de sus parametros, pero no se proporcionan cifras concretas de WER ni de otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 456M de parametros en precision completa (fp16/bf16) el peso ronda 0,9 GB, por lo que la VRAM necesaria es modesta.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; modelos como RTX 4090, A100 o H100 ofrecen amplio margen para lotes grandes y alta concurrencia.
- Cabe en GPU de consumo: si, gracias a su tamano reducido (repo de 0,9 GB).
- Opciones de despliegue: transformers (nativo, Python 3.11+), endpoints compatibles; la model card menciona una seccion de serving y alta concurrencia, aunque los detalles no se incluyen en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Marcas de tiempo | Licencia | Notas |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano | ~450M | 14 | Si (palabra, 10 ms) | Apache 2.0 | Version reducida, supera al modelo anterior en promedio |
| cohere-transcribe-2.0 | No disponible | 14 | Si | No disponible | Version mayor con las mismas funcionalidades |
| cohere-transcribe-03-2026 | No disponible | No disponible | No disponible | No disponible | Version anterior, superada por Nano en promedio |

No se dispone de datos de benchmarks comparativos con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni evaluaciones de equidad; se recomienda auditar el rendimiento por variedad dialectal y acento antes de usarlo en produccion.
- Riesgo de alucinacion en audio con ruido, solapamiento de voces o musica de fondo; la transcripcion puede inventar palabras en segmentos ambiguos.
- El audio se procesa en segmentos de hasta 35 s; la division en puntos de silencio puede fallar en audio continuo sin pausas claras.
- Solo cubre 14 idiomas; no soporta otros idiomas ni cambios de codigo intra-utterance de forma explicita.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones de los datasets de entrenamiento si se redistribuye el modelo.
- El soporte en transformers requiere Python 3.11+ y una version del repositorio principal; la integracion estable llegara en la proxima release.
- No se han publicado cifras de WER por idioma en la informacion disponible, lo que dificulta la comparacion objetiva con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo mayor (Cohere Transcribe 2): https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Version anterior: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
