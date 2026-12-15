# lm-kit/cohere-transcribe-2.0-lmk

## Resumen

Cohere Transcribe 2.0 LMK es una conversión al formato LM-Kit (archivos `.lmk` y GGUF) del modelo de reconocimiento automático de voz Cohere Transcribe 2.0 de Cohere Labs. El paquete lo publica lm-kit e incluye el decodificador, el codificador de audio y los pesos de alineación de palabras, lo que permite transcripción con marcas temporales a nivel de palabra y alineación forzada sobre texto ya existente. El repositorio contiene los metadatos de 83.901.440 parámetros de pesos y un tamaño total de 5,6 GB para el conjunto de archivos publicados.

El modelo resuelve dos tareas relacionadas: transcripción de voz a texto en 14 idiomas y alineación forzada de transcripciones. Frente a otros formatos GGUF de solo decodificador, esta conversión mantiene las cabezas CTC, de frontera y el tokenizador de alineación del checkpoint original dentro del codificador, de modo que un único archivo LMK cubre transcripción limpia, transcripción estándar y alineación temporal.

Es relevante ahora porque el ecosistema GGUF y LM-Kit permite ejecutar un modelo ASR multilingüe en local con cuantización Q8_0 y archivos de 2,31 GB (versión completa) o 504 MB (versión Nano), sin depender de servicios en la nube. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio + decodificador tipo transformer con cabezas CTC, de frontera y tokenizador de alineación (detalles internos no disponibles) |
| Parametros totales | 83.901.440 (metadatos del Hub para los pesos publicados) |
| Parametros activos | No disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (archivos LMK y GGUF publicados) |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | LMK (`.lmk`) y GGUF (decodificador + `mmproj` de codificador de audio) |

## Arquitectura y entrenamiento

La información disponible describe un pipeline de dos componentes: un codificador de audio y un decodificador, ambos empaquetados en el archivo LMK. El codificador incluye la cabeza CTC, la cabeza de frontera y el tokenizador de alineación procedentes de los checkpoints originales de Cohere Labs. Esta combinación es la que habilita la transcripción con marcas temporales de palabra y la alineación forzada de un texto dado sobre un audio.

No se han publicado en la información proporcionada detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas concretas del entrenamiento. La conversión a GGUF se basa en las publicaciones de ggml-org para Transcribe 2 y Transcribe 2 Nano, y la versión LMK contiene los mismos archivos GGUF que esas conversiones. Existe también una variante Nano del modelo base, con un archivo LMK Q8_0 de 504 MB frente a los 2,31 GB de la versión completa.

## Capacidades

- Reconocimiento automático de voz (speech-to-text) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Marcas temporales a nivel de palabra mediante la opción `EnableWordTimestamps` de la API `SpeechToText`.
- Modo de transcripción limpia (`SpeechTranscriptMode.Clean`) que omite muletillas y repeticiones.
- Alineación forzada: método `Align(audio, transcriptText, idioma)` para asignar tiempos a una transcripción existente.
- Compatibilidad con la API de transcripción de LM-Kit One, con los parámetros `transcript_mode=clean` y el campo `transcript` para texto aportado.
- Carga desde ID de catálogo (`cohere-transcribe-2.0` o `cohere-transcribe-2.0-nano`) o desde una ruta local `.lmk`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- No se mencionan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso; el modelo es específicamente de transcripción y alineación.

## Casos de uso

- Subtitulado y transcripción de vídeo o audio: el modelo genera texto y marcas temporales por palabra, lo que permite construir ficheros de subtítulos sincronizados sin post-procesado de alineación adicional.
- Alineación forzada de guiones o transcripciones existentes: con `Align(audio, transcriptText, idioma)` se pueden obtener tiempos precisos para un texto ya redactado, útil en doblaje, locución y verificación de contenidos.
- Actas y notas de reuniones multilingües: la cobertura de 14 idiomas y el modo de transcripción limpia reducen muletillas y repeticiones en grabaciones de conversaciones largas.
- Transcripción local en aplicaciones de escritorio: el archivo Nano de 504 MB en Q8_0 permite integrar ASR en aplicaciones .NET mediante LM-Kit sin enviar audio a servicios externos.
- Procesamiento por lotes de archivos de audio: la API `WaveFile` y `SpeechToText` permite recorrer directorios de grabaciones y generar transcripciones con marcas temporales de forma programática.
- Atención al cliente y análisis de llamadas: la transcripción con tiempos por palabra facilita la búsqueda y el análisis de segmentos concretos en grabaciones de soporte.
- Accesibilidad: generación de transcripciones y subtítulos para contenidos en los 14 idiomas soportados, con despliegue en servidor o en local según el tamaño del archivo elegido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; como referencia, los archivos Q8_0 ocupan 2,31 GB (versión completa) y 504 MB (versión Nano), por lo que el consumo de memoria será del orden del tamaño del archivo más el overhead del runtime.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por tamaño de archivo, la versión Nano Q8_0 (504 MB) es la candidata para equipos con poca VRAM, pero no hay datos oficiales de requisitos.
- Opciones de despliegue: runtime de LM-Kit con soporte de archivos de voz LMK (API `LMKit.Model`, `LMKit.Speech`, `LMKit.Media.Audio`); LM-Kit One (playground Transcribe); runtimes que cargan dos archivos GGUF (decodificador + `mmproj` del codificador de audio); endpoints compatibles según la etiqueta del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 LMK (este) | 83.901.440 (metadatos) | No disponible | 14 | Apache 2.0 | LMK, GGUF | Incluye marcas temporales y alineación forzada |
| Cohere Transcribe 2.0 Nano LMK | No disponible | No disponible | 14 | Apache 2.0 | LMK, GGUF | Archivo Q8_0 de 504 MB frente a 2,31 GB |
| CohereLabs/cohere-transcribe-2.0 (original) | No disponible | No disponible | 14 | Apache 2.0 | Checkpoint original | Modelo base del que deriva esta conversión |
| ggml-org/cohere-transcribe-2.0-GGUF | No disponible | No disponible | 14 | Apache 2.0 | GGUF | Conversión GGUF de referencia para el decodificador |

No se dispone de datos de benchmarks ni de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- No hay datos publicados de benchmarks, latencia ni throughput en la información disponible, por lo que el rendimiento real no está verificado.
- La longitud de contexto y la duración máxima de audio soportada no están documentadas.
- La cobertura lingüística se limita a los 14 idiomas listados; no se indica el nivel de calidad por idioma.
- El modelo está orientado exclusivamente a transcripción y alineación; no se documentan capacidades de generación de texto libre, razonamiento ni tool calling.
- Requiere un runtime de LM-Kit con soporte de archivos de voz LMK; en runtimes GGUF de dos archivos hay que mantener emparejados el decodificador y el `mmproj` del codificador correspondiente.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de Cohere Labs y de las conversiones GGUF de ggml-org.
- Riesgo de alucinación y sesgos: no hay información específica publicada en la model card proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lm-kit/cohere-transcribe-2.0-lmk
- Modelo base Cohere Transcribe 2: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Cohere Transcribe 2 Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversión GGUF de referencia (Transcribe 2): https://huggingface.co/ggml-org/cohere-transcribe-2.0-GGUF
- Conversión GGUF de referencia (Nano): https://huggingface.co/ggml-org/cohere-transcribe-2.0-nano-GGUF
- Archivos LMK citados en la model card: `cohere-transcribe-2.0-Q8_0.lmk` (2,31 GB) y `cohere-transcribe-2.0-nano-Q8_0.lmk` (504 MB)
- Archivos GGUF citados en la model card: `cohere-transcribe-2.0-Q8_0.gguf`, `mmproj-cohere-transcribe-2.0-Q8_0.gguf`, `cohere-transcribe-2.0-nano-Q8_0.gguf`, `mmproj-cohere-transcribe-2.0-nano-Q8_0.gguf`
