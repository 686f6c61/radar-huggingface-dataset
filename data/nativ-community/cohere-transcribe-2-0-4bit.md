# nativ-community/cohere-transcribe-2.0-4bit

## Resumen

Cohere Transcribe 2.0 4-bit es una conversión cuantizada del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, publicada por la comunidad nativ-community (Neywa Labs Inc.) para su ejecución local en Apple Silicon mediante la librería MLX. El modelo original lo desarrolla Cohere Labs y esta versión mantiene la licencia Apache 2.0. Resuelve la transcripción de audio a texto con marcas de tiempo a nivel de palabra y selección automática de idioma, en 14 idiomas.

Técnicamente es un modelo de 2.147.268.983 parámetros (aproximadamente 2,15B) exportado en formato MLX safetensors con cuantización afín de 4 bits y tamaño de grupo 64 sobre los pesos lineales y de embedding elegibles. El resto de pesos principales permanece en BF16 y los dos cabezales de alineación se conservan en FP32, excluidos de la cuantización. El repositorio ocupa 1,6 GB.

Su relevancia radica en que permite ejecutar un sistema ASR multilingüe de calidad en hardware de consumo Apple sin depender de servicios en la nube, con soporte de dos modos de transcripción (verbatim y clean) y marcas de tiempo por palabra. Es una pieza útil para pipelines de subtitulado, actas de reuniones y procesamiento de audio en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere ASR v2 (transformer encoder-decoder para reconocimiento de voz, con cabezales de alineación) |
| Parametros totales | 2.147.268.983 (aprox. 2,15B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible como ventana de tokens; procesa audio en ventanas de 35 segundos |
| Tipos de cuantizacion | 4-bit affine con group size 64; pesos principales en BF16; cabezales de alineación en FP32 |
| Idiomas soportados | arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1.624 GB (1.623.814.260 bytes) |

## Arquitectura y entrenamiento

El modelo sigue la implementación Cohere ASR v2 de Transformers, que corresponde a una arquitectura de reconocimiento de voz encoder-decoder con cabezales de alineación dedicados a producir marcas de tiempo a nivel de palabra. Esta conversión no reentrena el modelo: parte del checkpoint original CohereLabs/cohere-transcribe-2.0 y aplica cuantización afín de 4 bits (group size 64) a los pesos lineales y de embedding elegibles, manteniendo el resto en BF16 y los cabezales de alineación en FP32 para preservar la precisión de las marcas temporales.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original. La inferencia en este port es greedy y secuencial, con segmentación de audio largo en ventanas de 35 segundos cortadas cerca de puntos de silencio. La validación realizada por el autor consiste en recargas con `strict=True` y pruebas funcionales de humo (transcripción verbatim y clean en inglés, una muestra larga en inglés y selección automática de español), no en un benchmark completo de precisión.

## Capacidades

- Transcripción de audio a texto en 14 idiomas con entrada a 16 kHz (remuestreo automático).
- Dos modos de transcripción: `verbatim` (texto literal, conserva muletillas y repeticiones) y `clean` (texto editado que elimina muletillas y repeticiones).
- Marcas de tiempo a nivel de palabra en segundos, relativas a la grabación original.
- Selección automática de idioma mediante `language="auto"` (no devuelve etiqueta del idioma detectado) o forzado mediante código de idioma.
- Procesamiento de audio largo mediante segmentación en ventanas de 35 segundos.
- Ejecución local en Apple Silicon a través de MLX y mlx-audio, con API Python y CLI.
- No implementa decodificación por lotes, beam search ni API independiente de alineación forzada.

## Casos de uso

- Subtitulado automático de vídeo: el modelo genera marcas de tiempo por palabra que se pueden convertir directamente en ficheros SRT o VTT, útil para plataformas de contenido que necesitan subtítulos sincronizados sin servicios externos.
- Actas y notas de reuniones: con el modo `clean` se obtiene texto legible sin muletillas, adecuado para resúmenes posteriores o indexación de conversaciones.
- Transcripción multilingüe en local: la selección automática de idioma permite procesar audios en cualquiera de los 14 idiomas soportados sin configurar el idioma manualmente, útil en entornos con contenido mixto.
- Procesamiento de audio confidencial: al ejecutarse en Apple Silicon sin conexión, es apto para entrevistas, grabaciones médicas o jurídicas donde no se permite enviar audio a la nube.
- Investigación en lingüística y análisis de corpus: el modo `verbatim` conserva disfluencias y repeticiones, lo que resulta valioso para estudiar el habla espontánea.
- Herramientas de accesibilidad: transcripción en tiempo casi real de charlas o clases en portátiles Mac, con integración en aplicaciones de toma de notas.
- Pipelines de datos para entrenamiento de modelos de voz: generación de transcripciones alineadas a nivel de palabra para construir datasets ASR o TTS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que las pruebas realizadas son comprobaciones funcionales de humo y no un benchmark de precisión, y que no se garantiza que las salidas cuantizadas sean idénticas a las del modelo original.

## Requisitos de hardware

- VRAM/unified memory estimada: el fichero de pesos ocupa 1,624 GB, pero el autor advierte que el tamaño del fichero no es una estimación de memoria pico; hay que sumar activaciones, buffers de audio y los cabezales de alineación en FP32.
- Hardware objetivo: Apple Silicon (Mac con chip M1, M2, M3 o M4 y sus variantes Pro/Max/Ultra). No está pensado para GPU NVIDIA ni CPU genérica.
- Memoria recomendada: al menos 8 GB de memoria unificada para el modelo y el runtime de MLX; 16 GB o más para mayor holgura con audios largos.
- Despliegue: MLX 0.32.4 y mlx-audio en la revisión validada (`git+https://github.com/Neywa-Labs/mlx-audio.git@972abd57...`), que incluye el soporte de Cohere ASR v2 (PR #1281). También disponible mediante CLI de mlx_audio.
- Latencia y throughput: no disponibles en la información proporcionada; la inferencia es greedy y secuencial, por lo que no hay decodificación por lotes que aumente el throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-4bit (este) | 2,15B | ventanas de 35 s de audio | 14 | Apache 2.0 | MLX, Apple Silicon |
| CohereLabs/cohere-transcribe-2.0 (original) | no disponible en la información | no disponible | 14 | Apache 2.0 | checkpoint original, sin cuantizar |
| Whisper large-v3 (referencia de la categoría) | no disponible en la información | ventanas de 30 s | multilingüe | MIT | múltiples backends (whisper.cpp, faster-whisper, etc.) |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La comparación con Whisper large-v3 se incluye como referencia de categoría, pero sus especificaciones exactas no forman parte de la documentación consultada.

## Limitaciones y advertencias

- Las pruebas de validación son funcionales (smoke tests), no un benchmark de precisión; no hay garantía de que las salidas cuantizadas igualen al modelo original.
- La selección automática de idioma no devuelve la etiqueta del idioma detectado, lo que dificulta auditar el resultado en flujos multilingües.
- No implementa decodificación por lotes, beam search ni API independiente de alineación forzada, lo que limita el throughput en producción.
- La inferencia es greedy y secuencial; el audio largo se corta en ventanas de 35 segundos, con posible pérdida de contexto en los bordes de segmento.
- Riesgo de alucinación inherente a los modelos ASR en audio con ruido, música o habla solapada; no se documentan sesgos específicos en la información disponible.
- Requiere hardware Apple Silicon y una revisión concreta de mlx-audio; no es portable a otros backends sin conversión adicional.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base y las condiciones de uso de los datos de audio procesados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/cohere-transcribe-2.0-4bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Colección de variantes: https://huggingface.co/collections/nativ-community/cohere-transcribe-2-6b16d7aef6acfa8e2e3e6e85
- MLX Audio (repositorio): https://github.com/Neywa-Labs/mlx-audio
- PR de soporte Cohere ASR v2: https://github.com/Neywa-Labs/mlx-audio/pull/1281
- Implementación de referencia en Transformers: https://github.com/huggingface/transformers/tree/main/src/transformers/models/cohere_asr_v2
- Nativ: https://runnativ.ai
