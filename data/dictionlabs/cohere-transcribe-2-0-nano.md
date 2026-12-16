# DictionLabs/cohere-transcribe-2.0-nano

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos con 456 millones de parámetros, desarrollado por Cohere y Cohere Labs. Su función principal es transcribir audio en 14 idiomas, con detección automática del idioma, marcas de tiempo a nivel de palabra y la opción de generar transcripciones literales o limpias.

El modelo emplea una arquitectura encoder-decoder basada en Conformer: un encoder FastConformer con embeddings posicionales rotatorios, normalización QK, SwiGLU y RMSNorm, junto con un decoder Transformer ligero con atención de consultas agrupadas. Dos cabezas adicionales sobre el encoder proporcionan las marcas de tiempo. Es el hermano menor de Cohere Transcribe 2, con las mismas capacidades pero una cuarta parte de los parámetros, y supera en promedio a la versión anterior (cohere-transcribe-03-2026) en los 14 idiomas.

Su relevancia radica en que ofrece un modelo ASR compacto (0,9 GB en el repositorio), con licencia Apache 2.0 y soporte nativo en Transformers a partir de la versión 5.27.0, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder basado en Conformer (encoder FastConformer + decoder Transformer ligero con GQA) |
| Parametros totales | 456.018.823 (~450M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el audio superior a 35 s se divide automáticamente en puntos de silencio y se recompone) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 14: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino mandarin |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder de tipo Conformer. El encoder es un FastConformer que incorpora embeddings posicionales rotatorios (RoPE), normalización QK, activaciones SwiGLU y RMSNorm para extraer representaciones acústicas. El decoder es un Transformer ligero con atención de consultas agrupadas (GQA) que genera los tokens de texto. Dos cabezas pequeñas sobre el encoder se encargan de las marcas de tiempo de las palabras, con una resolución de 10 ms obtenida en la misma pasada del encoder.

El entrenamiento se realizó desde cero con un objetivo de entropía cruzada supervisada sobre los tokens de salida. Las dos cabezas de marcas de tiempo se entrenaron con pérdida CTC de riesgo bayesiano y entropía cruzada binaria. La entrada es una forma de onda de audio convertida a espectrograma log-Mel; los archivos y URL se remuestrean a 16 kHz y el audio multicanal se promedia a mono. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Transcripción de voz a texto en 14 idiomas, con detección automática del idioma o selección manual.
- Generación de transcripciones en dos modos: literal (conserva muletillas y repeticiones) o limpia.
- Marcas de tiempo a nivel de palabra con resolución de 10 ms, mediante dos cabezas sobre el encoder.
- Alineación forzada (forced alignment) de transcripciones con el audio.
- Segmentación automática de audio superior a 35 segundos en puntos de silencio, con recomposición mediante `audio_chunk_index`.
- Decodificación greedy por defecto, con opción de búsqueda por haz (`num_beams`).
- Soporte nativo en Hugging Face Transformers (v5.27.0 o superior, Python 3.11+).
- Compatible con endpoints de Hugging Face.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo gestiona audio largo dividiéndolo automáticamente en segmentos de hasta 35 segundos y recomponiendo el resultado, lo que permite transcribir conversaciones completas con marcas de tiempo por palabra.
- Subtitulado y generación de SRT: las marcas de tiempo a nivel de palabra con resolución de 10 ms permiten construir subtítulos sincronizados sin necesidad de un alineador externo.
- Atención al cliente por voz: con detección automática de idioma y 14 idiomas soportados, puede transcribir llamadas multilingües y alimentar sistemas de análisis de calidad o búsqueda en grabaciones.
- Análisis de contenido audiovisual: transcripción de pódcast, vídeos o material de archivo para indexación y búsqueda textual, aprovechando la salida limpia que elimina muletillas.
- Sistemas de accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva, con un modelo de 450M parámetros que cabe en hardware modesto.
- Alineación forzada en pipelines de datos: uso del modelo como forced aligner para sincronizar transcripciones existentes con audio en corpus de entrenamiento o evaluación.
- Procesamiento por lotes en servidores: al soportar Transformers y ofrecer inferencia batched de alto rendimiento, es adecuado para transcribir grandes volúmenes de audio de forma offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que el modelo supera en promedio a cohere-transcribe-03-2026 en los 14 idiomas con una cuarta parte de los parámetros, pero no se proporcionan cifras concretas (WER, MMLU u otras métricas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 456M parámetros en precisión de 16 bits, la estimación razonable ronda 1-2 GB de VRAM, aunque no hay datos oficiales.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; por tamaño (0,9 GB de repositorio), es plausible que quepa en GPU de consumo, pero no se confirma en la documentación.
- Opciones de despliegue: Transformers (v5.27.0+, Python 3.11+) para inferencia offline; la model card menciona una sección de "Serving and high-throughput inference" para servicio online e inferencia batched, sin detallar las herramientas concretas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano | ~450M | No disponible (segmentos de 35 s) | 14 | Apache 2.0 | Hugging Face, Transformers |
| Cohere Transcribe 2.0 | No disponible (hermano mayor) | No disponible | 14 | No disponible en la informacion | Hugging Face |
| cohere-transcribe-03-2026 | No disponible (superior a 450M, segun la model card) | No disponible | 14 | No disponible en la informacion | Hugging Face |

La model card indica que Nano supera en promedio a cohere-transcribe-03-2026 en los 14 idiomas con una cuarta parte de sus parámetros. No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no documentado; como todo modelo ASR, puede generar transcripciones incorrectas en audio con ruido o acentos no representados.
- Limitaciones de contexto o idioma: el audio superior a 35 segundos se divide automáticamente en puntos de silencio, lo que puede afectar a la coherencia en grabaciones con pausas escasas. Solo se soportan 14 idiomas; el resto no están cubiertos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales.
- Caveats para producción: el modelo requiere Transformers v5.27.0 o superior y Python 3.11+; no se documentan tipos de cuantización ni requisitos de hardware oficiales. Las descargas y likes en Hugging Face son 0 en el momento de la consulta, lo que sugiere un modelo recién publicado sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/DictionLabs/cohere-transcribe-2.0-nano
- Modelo hermano (Cohere Transcribe 2): https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Versión anterior (cohere-transcribe-03-2026): https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
