# ditord/whisper-large-v3-turbo-armenian-ct2-int8

## Resumen

`ditord/whisper-large-v3-turbo-armenian-ct2-int8` es una conversión a CTranslate2 en precisión int8 del modelo Whisper Large v3 Turbo ajustado para reconocimiento automático del habla en armenio. Lo publica el usuario ditord y deriva del fine-tuning de Chillarmo/Movses Movsesyan sobre `openai/whisper-large-v3-turbo`, entrenado con el conjunto Common Voice 20 en armenio. El objetivo es ofrecer el mismo modelo en un formato optimizado para faster-whisper, reduciendo el peso de 3,1 GB a 780 MB sin reentrenamiento.

La relevancia práctica está en el despliegue: frente a la versión original en transformers, esta copia int8 se integra directamente en faster-whisper sobre CPU o GPU NVIDIA, con un coste de precisión moderado en una comprobación pequeña (CER de 3,8 % frente a 3,3 % del float32 original en 20 clips de una frase). Es un modelo especializado exclusivamente en armenio, no multilingüe, pensado para transcripción de audio corto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) Large v3 Turbo, convertido a CTranslate2 |
| Parametros totales | no disponible (hereda la arquitectura de Whisper Large v3 Turbo; el dato exacto no figura en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por pasada (caracteristica de Whisper) |
| Tipos de cuantizacion | int8 (CTranslate2); el modelo base dispone tambien de variantes MLX float16, 8-bit y 4-bit |
| Idiomas soportados | hy (armenio) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (model.bin / formato binario de CTranslate2), compatible con faster-whisper |

## Arquitectura y entrenamiento

Se trata de Whisper Large v3 Turbo, un transformer encoder-decoder orientado a reconocimiento automático del habla, afinado para armenio por Chillarmo sobre el conjunto `Chillarmo/common_voice_20_armenian` (CC0). El fine-tuning se realizó sobre frases cortas individuales de Common Voice, lo que condiciona el comportamiento en audio largo (ver limitaciones). No consta en la información disponible el número de tokens de entrenamiento ni detalles del proceso de optimización.

Este repositorio no añade entrenamiento: es una conversión de formato y precisión mediante `tools/convert_model.py` de `ditord/youtube-transcriber`, que transforma los pesos del modelo afinado a CTranslate2 con cuantización int8 para su uso con faster-whisper. La conversión reduce el tamaño de 3,1 GB a 780 MB manteniendo el modelo prácticamente intacto según la comprobación publicada.

## Capacidades

- Reconocimiento automático del habla en armenio (código de idioma `hy`).
- Transcripción de audio corto de alta precisión (CER de 3,8 % y WER de 24,4 % en una muestra de 20 frases de Common Voice 20).
- Integración con faster-whisper, incluido filtro VAD (`vad_filter=True`) para segmentar audio.
- Despliegue en CPU con `compute_type="int8"` o en GPU NVIDIA con `compute_type="int8_float16"`.
- Transcripción en modo sin marcas de tiempo, recomendado por el autor para las piezas segmentadas.
- No soporta otros idiomas ni tareas distintas de la transcripción de voz armenia.

## Casos de uso

- Transcripción de audio corto en armenio para subtitulado o archivado: el modelo rinde con CER de 3,8 % en frases cortas, por lo que encaja en pipelines que reciben grabaciones de una o pocas frases.
- Aplicación de transcripción de vídeos de YouTube en armenio: el propio autor incluye la segmentación por pausas en `youtube-transcriber` (`engines.py`, `speech_pieces`), lo que permite procesar audio largo troceándolo en piezas de ~10 s.
- Servicio de voz a texto en servidor Linux o Docker sin GPU: con int8 y 780 MB puede ejecutarse en CPU x86 con faster-whisper, útil para cargas moderadas.
- Integración en un asistente o bot que reciba mensajes de voz en armenio: la latencia de una pieza corta en CPU es de decenas de milisegundos a segundos según hardware (42,7 s para 55 s de audio en Apple M5 con CPU).
- Generación de subtítulos para videos corporativos o educativos en armenio, troceando previamente con VAD y transcribiendo sin timestamps.
- Evaluación o prototipado de ASR en armenio para investigación: 780 MB facilitan desplegar y comparar variantes (int8, MLX 8-bit, float16) con la misma API de faster-whisper.

## Benchmarks y rendimiento

Comprobación de conversión sobre 20 frases de una sola oración del split de test de Common Voice 20 Armenio, frente al modelo float32 original:

| Version | Tamano | CER % | WER % |
|---|---|---|---|
| original (float32, transformers) | 3.1 GB | 3.3 | 22.0 |
| MLX float16 | 1.5 GB | 3.9 | 25.0 |
| MLX 8-bit | 824 MB | 3.9 | 26.2 |
| MLX 4-bit | 442 MB | 4.5 | 25.0 |
| CTranslate2 int8 (faster-whisper) | 780 MB | 3.8 | 24.4 |

Prueba de audio largo (55 s de voz, 8 frases de test de Common Voice concatenadas), segmentando por pausas y transcribiendo sin timestamps:

| Setup | CER % | Tiempo de transcripcion (Apple M5) |
|---|---|---|
| original, transformers en MPS, bloques de 30 s | 8.9 | 21.8 s |
| MLX 4-bit, segmentado por pausas | 4.7 | 3.5 s |
| MLX 8-bit, segmentado por pausas | 5.1 | 4.2 s |
| float16, transformers en MPS, segmentado por pausas | 4.5 | 12.4 s |
| CTranslate2 int8, CPU, segmentado por pausas | 5.5 | 42.7 s |

Los resultados completos del modelo original están en la model card de `ditord/whisper-large-v3-turbo-armenian`.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0.8 GB (780 MB); la inferencia con int8 en GPU requiere aproximadamente 1-2 GB de VRAM considerando el overhead de runtime.
- GPU recomendadas: cualquier NVIDIA con CUDA compatible con CTranslate2 (`compute_type="int8_float16"`); no se especifican modelos concretos.
- GPU de consumo: cabe en GPU de gama media y en integradas con poca VRAM; también funciona en CPU x86 con `compute_type="int8"`, aunque el rendimiento de referencia en Apple M5 con CPU es de 42,7 s para 55 s de audio.
- Opciones de despliegue: faster-whisper (CTranslate2) sobre CPU o CUDA, en Linux, Docker o servidores NVIDIA. El autor indica explícitamente que no es un formato transformers ni MLX.
- Latencia y throughput: 42,7 s de tiempo de transcripción para 55 s de audio en CPU (Apple M5), según el benchmark del autor; no se publican cifras para GPU.

## Comparativa con modelos similares

| Modelo | Tamano | CER / WER (muestra 20 frases, CV20 hy) | Licencia | Disponibilidad |
|---|---|---|---|---|
| CTranslate2 int8 (este repo) | 780 MB | 3.8 / 24.4 | Apache 2.0 | Hugging Face, faster-whisper |
| Original float32 (`ditord/whisper-large-v3-turbo-armenian`) | 3.1 GB | 3.3 / 22.0 | Apache 2.0 | Hugging Face, transformers |
| MLX 8-bit | 824 MB | 3.9 / 26.2 | Apache 2.0 | Hugging Face, MLX (Apple Silicon) |
| MLX 4-bit | 442 MB | 4.5 / 25.0 | Apache 2.0 | Hugging Face, MLX (Apple Silicon) |

No se han publicado comparativas en la información disponible frente a otros modelos ASR de armenio distintos de la familia Whisper.

## Limitaciones y advertencias

- Entrenado con frases cortas de Common Voice: con ventanas de 30 s que contienen varias frases, tiende a transcribir la primera y detenerse, perdiendo texto. El autor recomienda segmentar el audio en piezas de ~10 s o menos (por ejemplo, con VAD de faster-whisper) y transcribir sin timestamps.
- Especializado solo en armenio (`hy`): no es un modelo multilingüe y no debe usarse para otros idiomas.
- La comprobación de calidad se basa en una muestra pequeña (20 frases) y no sustituye a una evaluación completa; el WER del 24,4 % indica margen de error en palabras.
- Es una conversión de formato, no un reentrenamiento: cualquier sesgo o limitación del modelo original se hereda.
- No soporta marcas de tiempo fiables en modo segmentado, según las indicaciones del autor.
- Licencia Apache 2.0, compatible con uso comercial, pero conviene verificar la licencia del modelo base y del fine-tuning de origen (Chillarmo/Movses Movsesyan, Apache 2.0).
- Repositorio recién creado (0 descargas, 0 likes en el momento de la ficha): no hay validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ditord/whisper-large-v3-turbo-armenian-ct2-int8
- Modelo base afinado (Copia de ditord): https://huggingface.co/ditord/whisper-large-v3-turbo-armenian
- Fine-tuning original: https://huggingface.co/Chillarmo/whisper-large-v3-turbo-armenian
- Modelo base de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/Chillarmo/common_voice_20_armenian
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- App de transcripcion del autor: https://github.com/ditord/youtube-transcriber
