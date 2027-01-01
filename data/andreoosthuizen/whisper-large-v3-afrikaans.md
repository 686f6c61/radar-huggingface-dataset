# andreoosthuizen/whisper-large-v3-afrikaans

## Resumen

Whisper large-v3 para afrikáans es un adaptador LoRA desarrollado por André Oosthuizen que especializa el modelo de reconocimiento automático del habla openai/whisper-large-v3 en transcripción de afrikáans. El adaptador se entrenó sobre 46,7 horas de audio procedente de cultos de iglesias reformadas neerlandesas en Sudáfrica, con el objetivo de reducir la tasa de errores de palabra (WER) que el modelo base presenta en este idioma, donde tiende a confundirlo con el neerlandés.

El resultado declarado por el autor es un WER del 4,4 % en clips de 30 segundos y del 4,2 % en grabaciones completas, frente al 28,5 % y 25,5 % del modelo base sin adaptador. El adaptador añade solo 57,7 millones de parámetros entrenables (un 3,6 % del total del modelo) y el repositorio ocupa 0,2 GB, lo que permite desplegarlo sobre una GPU de consumo de 8 GB.

Es relevante para desarrolladores e investigadores que necesiten transcripción de alta precisión en afrikáans, un idioma con poca cobertura en modelos ASR generalistas, y muestra un caso práctico de ajuste eficiente mediante PEFT sobre un modelo grande de código abierto.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) con adaptador LoRA en todas las capas de atención y feed-forward de encoder y decoder |
| Parametros totales | No disponible de forma explícita; el adaptador añade 57,7 millones de parámetros entrenables (3,6 % del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos por fragmento (límite estándar de Whisper) |
| Tipos de cuantizacion | fp16 (el autor menciona conversión con `ct2-transformers-converter` a float16 para WhisperX) |
| Idiomas soportados | Afrikáans (af) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); modelo base en safetensors |

Datos adicionales del adaptador: rango LoRA 32, alpha 64, sin dropout.

## Arquitectura y entrenamiento

El adaptador se aplica sobre Whisper large-v3, un transformer encoder-decoder con atención estándar para procesamiento de audio. El entrenamiento utiliza LoRA sobre todas las capas de atención y feed-forward tanto del encoder como del decoder, con rango 32, alpha 64 y sin dropout. Solo se actualizaron 57,7 millones de parámetros, lo que representa el 3,6 % del modelo base.

Se entrenó durante 3 épocas (1050 pasos) con tamaño de lote 16, tasa de aprendizaje 2e-4 con 10 % de warm-up y decaimiento coseno, optimizador AdamW con weight decay 0,01, precisión fp16 y SpecAugment (enmascaramiento de tiempo y frecuencia de 0,05). El conjunto de entrenamiento son 5603 clips de 30 segundos (46,7 horas) extraídos de 60 vídeos. El WER de validación tras cada época fue del 6,41 %, 5,71 % y 5,41 % sobre 150 clips. Todo el entrenamiento consumió 1 hora y 50 minutos en una única RTX 2070 Super de 8 GB, con transformers 4.57.6, PEFT 0.18.1 y PyTorch 2.8.0.

## Capacidades

- Transcripción automática de voz en afrikáans mediante Whisper large-v3 especializado.
- Reducción notable de confusiones con el neerlandés (por ejemplo, `een` por `'n`, `leven` por `lewe`).
- Funcionamiento con pipeline `automatic-speech-recognition` de transformers y con WhisperX para grabaciones largas.
- Generación de transcripciones en texto plano y subtítulos mediante WhisperX.
- Compatible con procesamiento por lotes y chunking de 30 segundos.
- No soporta marcas de tiempo internas (el modelo se entrenó sin ellas; WhisperX aporta inicio y fin por bloque).
- No se documentan capacidades de traducción, tool calling, agentes ni visión.

## Casos de uso

- Transcripción de sermones y servicios religiosos en afrikáans: el modelo se entrenó específicamente sobre este dominio y logra un WER del 4,2 % en grabaciones completas, lo que permite generar actas o subtítulos de cultos con mínima revisión manual.
- Generación de subtítulos para vídeos en afrikáans: mediante WhisperX se obtienen marcas de inicio y fin por bloque de 30 segundos y salida en formato de subtítulos.
- Digitalización de archivo de audio en iglesias y comunidades afrikáans: el bajo coste computacional (una hora de audio en un minuto sobre una RTX 2070 Super) permite procesar horas de grabaciones históricas.
- Búsqueda y análisis de contenido audio: transcripciones en texto plano indexables para recuperar pasajes de sermones o charlas sin revisión exhaustiva.
- Integración en pipelines de transcripción para contenidos en afrikáans: con el pipeline de transformers y `chunk_length_s=30`, `batch_size=4` y `num_beams=2` se puede incorporar en servicios de procesado por lotes.
- Sistemas de accesibilidad para hablantes de afrikáans: conversión de audio a texto en entornos con recursos limitados, ya que cabe en GPU de 8 GB.
- Evaluación comparativa de técnicas PEFT aplicadas a ASR: el adaptador sirve como referencia reproducible de ajuste LoRA low-resource (108 minutos de entrenamiento, 0,2 GB).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre `andreoosthuizen/afrikaans-30s`, split test de 7 vídeos no usados en entrenamiento:

| Modelo | WER en clips de 30 s (5,1 h) | WER en grabaciones completas (4,6 h) |
|---|---|---|
| Whisper large-v3 sin adaptador | 28,5 % | 25,5 % |
| Con este adaptador | 4,4 % | 4,2 % |

Medición con WhisperX (beam size 2) y con `'n` permitido; puntuación y mayúsculas no cuentan como errores. Hasta 1,5 puntos del error provienen de escribir números como dígitos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB para el ejemplo de inferencia con transformers en fp16 (adaptador fusionado con `merge_and_unload()`).
- GPU recomendadas: RTX 2070 Super de 8 GB es la utilizada por el autor; GPUs A100, H100 o RTX 4090 son compatibles pero sobredimensionadas para este caso.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 6-8 GB en fp16.
- Opciones de despliegue: transformers con PEFT, WhisperX (Conversión CT2 con `ct2-transformers-converter --quantization float16`). No se mencionan vLLM, Ollama ni TGI.
- Rendimiento reportado: sobre RTX 2070 Super (8 GB), WhisperX transcribe una hora de audio en aproximadamente un minuto. El entrenamiento completo requirió 1 hora y 50 minutos en la misma GPU.
- Requisito extra: `ffmpeg` instalado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización |
|---|---|---|---|---|
| openai/whisper-large-v3 | No disponible en la información | 30 s por fragmento | Apache 2.0 | Multilingüe general; WER 25,5-28,5 % en afrikáans |
| andreoosthuizen/whisper-large-v3-afrikaans (este) | Base + 57,7 M entrenables (3,6 %) | 30 s por fragmento | CC-BY-4.0 | Afrikáans; WER 4,2-4,4 % |
| Otros modelos ASR en afrikáans | No disponible | No disponible | No disponible | No disponible |

El modelo base es la única alternativa documentada en la información proporcionada; no se han publicado comparativas frente a otros modelos ASR especializados.

## Limitaciones y advertencias

- La palabra `'n` requiere un paso adicional: Whisper bloquea por defecto el token 922 (inicio de `'n`), casi un 2 % de las palabras del corpus. Hay que eliminar ese token de `suppress_tokens` para que el modelo pueda escribirlo.
- Estilo de salida sin puntuación y en minúsculas, salvo nombres propios como Here, God o Jesus.
- Entrenado sobre un solo tipo de habla: servicios de dos congregaciones reformadas neerlandesas (NG) en Sudáfrica. Los mismos hablantes pueden aparecer en entrenamiento y test, por lo que el WER empeorará en otros ponentes, temáticas, dialectos o condiciones de grabación no evaluadas.
- Sin marcas de tiempo internas; para subtítulos debe usarse WhisperX, que aporta inicio y fin por bloque y requiere `--no_align` porque no existe modelo de alineación para afrikáans.
- Riesgo de alucinación: no se documentan evaluaciones específicas, pero persiste el riesgo típico de Whisper en silencios o audio ruidoso.
- Licencia CC-BY-4.0: uso comercial permitido, pero se exige atribución al autor.
- El modelo base está bajo Apache 2.0; el adaptador añade la obligación de atribución de CC-BY-4.0.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación de terceros sobre los resultados.

## Enlaces

- [Hugging Face: andreoosthuizen/whisper-large-v3-afrikaans](https://huggingface.co/andreoosthuizen/whisper-large-v3-afrikaans)
- [Modelo base: openai/whisper-large-v3](https://huggingface.co/openai/whisper-large-v3)
- [Dataset: andreoosthuizen/afrikaans-30s](https://huggingface.co/datasets/andreoosthuizen/afrikaans-30s)
- [WhisperX](https://github.com/m-bain/whisperX)
