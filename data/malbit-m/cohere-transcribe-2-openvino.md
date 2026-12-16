# Malbit-M/Cohere-Transcribe-2-OpenVINO

## Resumen

Cohere-Transcribe-2-OpenVINO es la conversión a formato OpenVINO IR del modelo CohereLabs/cohere-transcribe-2.0, un sistema de reconocimiento automático del habla (ASR) de 2.000 millones de parámetros desarrollado y entrenado por Cohere y Cohere Labs. La conversión, realizada por Malbit-M, no es una publicación oficial de Cohere: se limita a transformar y comprimir los pesos publicados en grafos optimizados para inferencia con OpenVINO.

El modelo resuelve transcripción multilingüe con marcas de tiempo a nivel de palabra y alineamiento forzado (forced alignment) independiente. Su arquitectura es encoder-decoder con un cabezal de alineamiento adicional de dos componentes (CTC a 80 ms y refinamiento de fronteras a 10 ms), lo que permite obtener timestamps precisos tanto sobre transcripciones generadas como sobre texto dado.

Es relevante porque ofrece una alternativa cuantizada (INT8/FP16) y portable a motores de inferencia en CPU y aceleradores Intel, con soporte para 14 idiomas y licencia Apache-2.0, lo que facilita su integración en pipelines de producción sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer con cabezal de alineamiento (CTC + refinamiento de fronteras) |
| Parametros totales | 2B (según model card del autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada máxima de 35 s de audio por ventana) |
| Tipos de cuantizacion | INT8 (matrices del encoder, asimétrica por canal) + FP16 (decoder) + FP32 (cabezal de alineamiento); variante FP16 completa |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (grafos `encoder`, `decoder`, `alignment`); repo de 6,6 GB |

## Arquitectura y entrenamiento

El modelo base es un encoder-decoder de tipo transformer para ASR. El encoder procesa características log-mel de 128 bins (ventana de 10 ms, audio mono a 16 kHz) y produce representaciones de contexto cruzado (`cross_key`, `cross_value`) junto con estados ocultos específicos para el cabezal de alineamiento (`timestamp_hidden`, `boundary_hidden`). El decoder es stateful, con caché KV reordenable mediante `beam_idx`, y genera logits sobre un vocabulario de 16.384 tokens.

El cabezal de alineamiento es FP32 y combina dos salidas: `word_timestamp_logits` (CTC a 80 ms sobre un tokenizador de alineamiento) y `word_boundary_logits` (refinamiento de inicio y fin a 10 ms). Esto habilita marcas de tiempo por palabra tanto en transcripciones generadas como en alineamiento forzado sobre texto externo. La conversión se realizó con OpenVINO 2026.4.1 y NNCF 3.4.0, manteniendo normas, convoluciones y sesgos en FP32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Transcripción automática del habla multilingüe en 14 idiomas.
- Marcas de tiempo a nivel de palabra sobre transcripciones generadas.
- Alineamiento forzado independiente sobre texto proporcionado por el usuario.
- Decodificación greedy y búsqueda por haz (beam search) con reordenación de caché KV.
- Modos de transcripción `verbatim` y `clean`.
- Prompting de idioma explícito o automático mediante el token `<|unklang|>`.
- Procesamiento offline (no streaming) con ventanas de hasta 35 s de audio.
- No incluye diarización de hablantes.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo genera texto con marcas de tiempo por palabra, lo que facilita la navegación y el resumen posterior en aplicaciones de actas o notas.
- Subtitulado y sincronización de vídeo: el alineamiento forzado sobre guiones existentes permite ajustar subtítulos a la locución con precisión de 10 ms en fronteras.
- Indexación y búsqueda de archivos de audio: los timestamps por palabra permiten construir índices temporales para localizar fragmentos concretos en grabaciones largas.
- Atención al cliente con grabaciones: transcripción multilingüe de llamadas para análisis de calidad y extracción de entidades, aprovechando el soporte de 14 idiomas.
- Pipelines de accesibilidad: generación de transcripciones y subtítulos en entornos con CPU Intel o aceleradores OpenVINO, sin requerir GPU.
- Alineamiento de corpus para investigación: uso del cabezal de alineamiento para forzar correspondencias entre audio y transcripciones de referencia en estudios lingüísticos o de evaluación ASR.
- Procesamiento en el borde (edge): la variante INT8 reduce el consumo de memoria y permite desplegar transcripción en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repo: 6,6 GB, lo que orienta el requisito de almacenamiento y memoria según la variante elegida (INT8 o FP16).
- VRAM/RAM estimada: no disponible de forma explícita; la variante INT8 reduce el peso del encoder y la FP16 el del decoder, por lo que la huella es inferior a la del modelo base de 2B en FP32.
- GPU recomendadas: no disponible; el formato OpenVINO está orientado a CPU Intel, iGPU y aceleradores compatibles con OpenVINO.
- Cabe en GPU de consumo: no disponible de forma confirmada; el tamaño del repo (6,6 GB) sugiere que puede caber en GPUs con 8-12 GB en cuantización INT8, pero no hay datos oficiales.
- Opciones de despliegue: OpenVINO Runtime y OpenVINO GenAI; `openvino_genai.ASRPipeline` no reconoce esta arquitectura, por lo que el llamante debe orquestar encoder, decoder y cabezal de alineamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere-Transcribe-2-OpenVINO | 2B | 35 s por ventana | 14 | Apache-2.0 | OpenVINO IR |
| CohereLabs/cohere-transcribe-2.0 | 2B | 35 s por ventana | 14 | Apache-2.0 | Pesos originales |
| Whisper large-v3 | no disponible en la informacion | no disponible | multilingüe | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo upstream no emite etiqueta de idioma detectado en modo automático (`<|unklang|>`).
- Es un modelo offline (no streaming); no apto para transcripción en tiempo real continua sin segmentación previa.
- No incluye diarización de hablantes.
- Ventana máxima de 35 s por entrada, lo que exige segmentar audios largos.
- Riesgo de alucinación en pasajes con ruido, silencios o audio de baja calidad, inherente a modelos ASR generativos.
- Sesgos de idioma y acento heredados del entrenamiento del modelo base; no se detallan en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero esta conversión no está afiliada ni respaldada por Cohere; conviene revisar `LICENSE` y `NOTICE`.
- `openvino_genai.ASRPipeline` no soporta esta arquitectura de forma nativa, lo que requiere integración manual del pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/Malbit-M/Cohere-Transcribe-2-OpenVINO
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
