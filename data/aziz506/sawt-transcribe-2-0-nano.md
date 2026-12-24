# aziz506/sawt-transcribe-2.0-nano

## Resumen
Sawt Transcribe 2.0 Nano es un modelo de reconocimiento automático del habla (ASR) de tipo encoder-decoder derivado de CohereLabs/cohere-transcribe-2.0-nano. La variante la publica el autor independiente aziz506 como parte de la suite "Sawt Studio", orientada a transcripción de árabe, con especial atención al dialecto saudí y a la alternancia de código árabe-inglés.

El modelo cuenta con 456.018.823 parámetros (~450 M) y una ventana de contexto larga, en el orden de decenas de segundos de audio. Es relevante porque combina una licencia permisiva Apache 2.0 con soporte para 14 idiomas, detección automática de idioma (`language=None`), marcas de tiempo por palabra a una resolución de 10 ms y capacidad para generar subtítulos en SRT y VTT. Además, se distribuye en dos formatos: safetensors para `transformers` 5.27 o superior y GGUF cuantizado para CPU y equipos de gama media.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de tipo transformer (ASR audiovisual según el modelo base cohere-transcribe 2.0 Nano; configuración detallada no disponible) |
| Parámetros totales | 456.018.823 (~450 M) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en términos de tokens; ventana de audio por chunk definida por el procesador (valor exacto no publicado) |
| Tipos de cuantización | safetensors en precisión nativa (~0,91 GB), GGUF Q4_K_M (~335 MB), GGUF Q8_0 (~528 MB) |
| Idiomas soportados | ar, en, fr, de, es, it, pt, nl, pl, el, zh, ja, ko, vi (14 idiomas; árabe y dialecto saudí con alternancia de código) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del modelo base CohereLabs/cohere-transcribe-2.0-nano, un sistema ASR de tipo encoder-decoder pensado para transcripción multilingüe. Sawt Transcribe 2.0 Nano no modifica la arquitectura: redistribuye los pesos en dos formatos (safetensors para PyTorch y GGUF convertidos desde handy-computer/transcribe.cpp, manteniendo los marcadores temporales de 10 ms).

Entre las innovaciones destacables documentadas por el autor están la selección automática de idioma (14 lenguas), dos modos de transcripción ("clean" y "verbatim") y marcas temporales por palabra a 10 ms, necesarias para exportar subtítulos SRT y VTT. La información sobre datos de entrenamiento, número de tokens, composición del dataset y si se aplicó RLHF o DPO no está disponible en la documentación publicada; proviene, en su caso, del modelo base de Cohere Labs y no del repositorio de aziz506.

## Capacidades
- Transcripción automática del habla en 14 idiomas: etc, árabe, inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, griego, chino, japonés, coreano y vietnamita.
- Detección automática de idioma (`language=None`), útil en audios mezclados o sin pre-etiquetado.
- Soporte específico para árabe con dialecto saudí y alternancia de código árabe-inglés.
- Marcas temporales por palabra a 10 ms y exportación directa a SRT y VTT para subtitulado.
- Dos modos de transcripción: modo "clean" (texto limpio, sin disfluencias) y modo "verbatim" (transcripción literal, incluyendo muletillas).
- Inferencia por chunks con seguimiento del índice `audio_chunk_index` para audio largo.
- Compatible con la API OpenAI Whisper API Server de Sawt Studio.
- No se mencionan en la documentación capacidades de razonamiento, generación de texto, código o visión fuera del ámbito ASR.

## Casos de uso
- Subtitulado automático de vídeos en árabe y dialecto saudí: el modelo produce marcas de tiempo por palabra a 10 ms y exporta SRT/VTT directamente, evitando post-procesar timestamps.
- Transmisión de audio en producción: la API compatible con Whisper puede desplegarse detrás de clientes existentes que envían audio y reciben texto.
- Atención al cliente en árabe saudí con mezcla de inglés: la detección automática de idioma y el soporte de code-switching permiten transcribir llamadas reales sin forzar una única lengua.
- Documentación de reuniones y reuniones técnicas multilingües: el modo verbatim conserva muletillas y cambios de hablante cuando se combina con diarización externa; el modo clean produce texto listo para actas.
- Transcripción en equipos de gama media o sin GPU: la versión GGUF Q4_K_M (~335 MB) corre en CPU con llama.cpp o en Mac y Windows de gama media, adecuada para aplicaciones de escritorio.
- Procesamiento de archivos de audio largos: la inferencia por chunks y el índice `audio_chunk_index` permiten procesar horas de audio sin cargar todo el audio a la vez.
- Investigación y desarrollo local: la licencia Apache 2.0 permite adaptaciones y ajustes finos sobre este modelo para tareas de ASR específicas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entorno a 1 GB en safetensors en FP16 (pesos de ~0,91 GB más overhead de activación y KV cache), y menos de 500 MB en GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; se mencionan A100, H100 y RTX 4090 como opciones sobredimensionadas, pero también funciona en portátiles con GPU de gama media.
- Cabe en GPU de consumo: sí; en concretamente RTX 4060, RTX 3060, RTX 3090/4090 y GPUs integradas en Apple Silicon.
- También es ejecutable en CPU pura con GGUF Q4_K_M o Q8_0.
- Opciones de despliegue: `transformers >= 5.27.0`, `llama.cpp` (`llama serve -hf ggml-org/cohere-transcribe-2.0-nano-GGUF`), Sawt Studio (UI y CLI con lanzadores para Windows, macOS y Linux), servidor compatible con OpenAI Whisper API.
- Latencia y throughput: no se han publicado valores concretos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Sawt Transcribe 2.0 Nano | ~456 M | No disponible | 14 (con árabe/dialecto saudí) | Apache 2.0 | safetensors, GGUF |
| CohereLabs/cohere-transcribe-2.0-nano (base) | ~456 M | No disponible | 14 | Apache 2.0 | safetensors |
| Whisper large-v3 (alternativa citada) | ~1,55 B | 30 s por chunk | 99 | MIT | safetensors, GGUF, etc. |
| Whisper medium | ~769 M | 30 s por chunk | 99 | MIT | safetensors, GGUF, etc. |

Nota: los parámetros de Whisper large-v3 y medium son de referencia; no se dispone de resultados de benchmarks que permitan comparar calidad de transcripción en la información proporcionada. La ventaja diferencial de Sawt Transcribe 2.0 Nano es el enfoque en árabe saudí con alternancia de código y la disponibilidad de GGUF cuantizado con marcas temporales de 10 ms.

## Limitaciones y advertencias
- No hay benchmarks publicados; la calidad de transcripción en la mayoría de los 14 idiomas no se puede verificar con datos objetivos.
- La ventana de contexto en términos de audio no está documentada; audios largos deben trocearse en chunks con `audio_chunk_index`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; es una publicación reciente con adopción aún no demostrada en producción.
- Depende de `transformers >= 5.27.0`, lo que puede excluir entornos con versiones anteriores.
- La licencia Apache 2.0 permite uso comercial, pero el autor original de los pesos es Cohere Labs; conviene citar atribución a ambos: Cohere Labs y aziz506 como distribuidor.
- La transcripción de dialectos árabes distintos del saudí no está avalada explícitamente; el soporte declarado es árabe general y saudí.
- Riesgo de alucinación habitual en modelos ASR en segmentos con ruido, música o silencios largos; no se han publicado análisis específicos.
- La cuantización GGUF Q4_K_M puede degradar la precisión en audio ruidoso o en idiomas con poca representación en el modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/aziz506/sawt-transcribe-2.0-nano
- Repositorio GitHub de Sawt Studio: https://github.com/aziz-506/sawt-studio
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/aziz506/sawt-studio
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio transcribe.cpp (conversión GGUF): https://github.com/handy-computer/transcribe.cpp
- Referencia GGUF de llama.cpp: `ggml-org/cohere-transcribe-2.0-nano-GGUF` (vía `llama serve -hf`)
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
