# andreoosthuizen/whisper-large-v3-afrikaans-lora-v2

## Resumen
Whisper large-v3 afrikaans LoRA v2 es un adaptador LoRA sobre el modelo base openai/whisper-large-v3, publicado por André Oosthuizen para tareas de reconocimiento automático del habla en afrikáans. El modelo está pensado específicamente para mejorar la precisión de Whisper large-v3 en predicaciones y servicios religiosos en afrikáans. Se trata de un adaptador PEFT (rank 32, alpha 64) que entrena 57,7 millones de parámetros, aproximadamente el 3,6 % del modelo base. El repo tiene 0,2 GB y está almacenado en formato safetensors.

La pertinencia de este modelo reside en su reducción drástica del error: sin el adaptador, Whisper large-v3 obtiene un 28,5 % de WER en fragmentos de 30 segundos; con el adaptador, el WER baja al 4,4 %. El modelo se entrenó sobre 46,7 horas de audio de 60 vídeos (5.603 fragmentos de 30 segundos) del dataset andreoosthuizen/afrikaans-30s, y su licencia CC-BY-4.0 permite uso comercial con atribución.

El modelo base es un transformer encoder-decoder de Whisper large-v3; el adaptador está diseñado para fusionarse con el modelo base y usarse con transformers o WhisperX. Su limitación principal es que el entrenamiento se restringió a un dominio muy concreto (servicios de dos congregaciones NG de Sudáfrica), lo que reduce su generalización a otros hablantes o condiciones acústicas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3 (transformer encoder-decoder) con adaptador LoRA sobre todas las capas de atención y feed-forward del encoder y del decoder |
| Parametros totales | 57,7 millones de parámetros entrenados en el adaptador (3,6 % del modelo base). Número total de parámetros del modelo base: no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos por fragmento; WhisperX permite procesar grabaciones largas por bloques de hasta 30 segundos |
| Tipos de cuantizacion | fp16 en el adaptador; conversión a CTranslate2 float16 para WhisperX. Otras cuantizaciones no disponibles |
| Idiomas soportados | af (afrikáans) |
| Licencia | CC-BY-4.0 (el modelo base es Apache 2.0) |
| Formato de pesos | safetensors (adaptador PEFT LoRA); convertible a CTranslate2 |

## Arquitectura y entrenamiento
El adaptador se aplica sobre el modelo openai/whisper-large-v3, un transformer encoder-decoder. Concretamente, se entrena LoRA en todas las capas de atención y feed-forward del encoder y del decoder, con rank 32, alpha 64 y sin dropout. El número de pesos entrenados asciende a 57,7 millones, un 3,6 % del total del modelo base.

El entrenamiento se realizó durante 3 épocas (1.050 pasos), con batch size 16, learning rate 2e-4 con un 10 % de warm-up y decaimiento coseno, AdamW, weight decay 0,01, precisión fp16 y SpecAugment (máscara temporal y de frecuencia de 0,05). Se usó una única RTX 2070 Super de 8 GB durante 1 hora y 50 minutos, con transformers 4.57.6, PEFT 0.18.1 y PyTorch 2.8.0. El WER de validación tras cada época (150 clips) fue de 6,41 %, 5,71 % y 5,41 %, respectivamente. No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades
- Transcripción automática de voz en afrikáans con un WER de 4,4 % en fragmentos de 30 segundos y de 4,2 % en grabaciones completas.
- Generación de subtítulos y marcas de tiempo aproximadas (inicio y fin de cada bloque de hasta 30 segundos) cuando se usa con WhisperX.
- Manejo de grabaciones largas por fragmentación (chunking) con WhisperX.
- Reducción del sesgo hacia el neerlandés típico de Whisper large-v3 en afrikáans (por ejemplo, "een" por "'n" o "leven" por "lewe").
- Salida de texto sin puntuación y en minúsculas, salvo nombres como Here, God y Jesus.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la transcripción.
- Capacidad multilingüe: solo afrikáans (af).

## Casos de uso
- Transcripción de predicaciones y servicios religiosos en afrikáans: el adaptador reduce el WER del 28,5 % al 4,4 % en fragmentos de 30 segundos, lo que hace viable usar Whisper para transcripciones fiables de sermones completos con WhisperX.
- Generación automática de subtítulos en afrikáans: WhisperX guarda la transcripción como texto plano y como subtítulos, con marcas de inicio y fin de cada bloque de hasta 30 segundos.
- Procesamiento por lotes de archivos de audio largos en producción: en una RTX 2070 Super de 8 GB, WhisperX transcribe una hora de audio en aproximadamente un minuto, lo que permite procesar archivos completos con un coste computacional bajo.
- Archivado y búsqueda de contenido hablado en afrikáans: la reducción de errores en palabras clave ("'n" aparece en casi el 2 % de las palabras del dataset) mejora la calidad de la transcripción para sistemas de indexación.
- Investigación lingüística sobre afrikáans hablado: el adaptador corrige el sesgo hacia el neerlandés y produce transcripciones más fieles a las variantes reales del afrikáans.
- Despliegue en hardware de consumo: gracias a que el adaptador es pequeño y al uso de fp16/CTranslate2, se puede integrar en aplicaciones locales con una GPU de 8 GB, como demuestra el entrenamiento e inferencia del autor.
- Adaptación a dominios concretos: el método y los hiperparámetros (LoRA rank 32, alpha 64, 3 épocas) sirven como plantilla para afinar Whisper large-v3 en otros dialectos o dominios en menos de dos horas con una GPU modesta.

## Benchmarks y rendimiento
| Modelo | WER en clips de 30 s (5,1 h) | WER en grabaciones completas (4,6 h) |
|---|---|---|
| Whisper large-v3 sin este adaptador | 28,5 % | 25,5 % |
| Whisper large-v3 con este adaptador | 4,4 % | 4,2 % |

- Medido con WhisperX, beam size 2 y con "'n" permitido. La puntuación y las mayúsculas no cuentan como errores.
- Como máximo, 1,5 puntos de los errores proceden de escribir números con dígitos.
- El modelo base tiende a retroceder al neerlandés (por ejemplo, "een" por "'n" y "leven" por "lewe").
- Validación por época (150 clips): 6,41 %, 5,71 % y 5,41 %.
- Renderizado en RTX 2070 Super de 8 GB con WhisperX: una hora de audio en aproximadamente un minuto.

## Requisitos de hardware
- El adaptador pesa 0,2 GB; al fusionarse con Whisper large-v3 en fp16 se recomiendan al menos 6 GB de VRAM (el ejemplo del autor indica unos 6 GB).
- GPU recomendadas: RTX 2070 Super de 8 GB (validada por el autor), RTX 3060/4060 de 8 GB o superiores, A100/H100 no necesarias. No es imprescindible una GPU de gama alta.
- Cabe en GPU de consumo de 8 GB: RTX 2070 Super, RTX 3060 Ti, RTX 4060, RTX 3070, RTX 4070, etc.
- Opciones de despliegue:
  - transformers + PEFT con `PeftModel.from_pretrained` y `merge_and_unload()` (aproximadamente 6 GB de VRAM).
  - WhisperX (CTranslate2) para archivos largos: conversión a `ct2-transformers-converter` con cuantización float16.
  - `--no_align` obligatorio en WhisperX, porque no existe modelo de alineación para afrikáans.
- Latencia y throughput: una hora de audio transcrita en aproximadamente un minuto con WhisperX en RTX 2070 Super de 8 GB (batch_size 8, beam_size 2).
- Precauciones: si no se usa con WhisperX, se debe eliminar el token 922 de `suppress_tokens` para permitir la palabra "'n".

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | WER afrikáans | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper large-v3 + este adaptador LoRA v2 | Adaptador: 57,7 M (3,6 % del base) | 30 s por bloque (WhisperX: archivos largos) | 4,4 % (clips 30 s); 4,2 % (completos) | CC-BY-4.0 | Hugging Face (grande:andreoosthuizen) |
| Whisper large-v3 (sin adaptador) | No disponible en la información proporcionada | 30 s por bloque (WhisperX: archivos largos) | 28,5 % (clips 30 s); 25,5 % (completos) | Apache 2.0 | Hugging Face (openai/whisper-large-v3) |
| Otras adaptaciones LoRA de Whisper para afrikáans | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre otros modelos específicos para afrikáans para una comparativa completa.

## Limitaciones y advertencias
- El token que inicia "'n" está bloqueado por defecto en Whisper: hay que eliminar el token 922 de `suppress_tokens`. "'n" representa casi el 2 % de las palabras del dataset.
- Estilo de salida sin puntuación y en minúsculas, salvo nombres propios como Here, God y Jesus.
- Sesgo de dominio: entrenado solo con servicios de dos congregaciones NG de Sudáfrica. Los mismos hablantes pueden aparecer en entrenamiento y test, por lo que se esperan más errores con otros hablantes, temas, dialectos o condiciones de grabación no probados.
- Sin marcas de tiempo nativas: el modelo se entrenó sin timestamps; solo WhisperX aporta inicio y fin de bloques de hasta 30 segundos.
- No hay modelo de alineación para afrikáans en WhisperX, por lo que es obligatorio usar `--no_align`.
- La licencia CC-BY-4.0 permite uso comercial con atribución; el modelo base es Apache 2.0.
- Riesgo de alucinación y de salida en neerlandés propia de Whisper large-v3, aunque el adaptador lo reduce en el dominio de entrenamiento.
- El modelo solo soporta afrikáans (af); no se han probado otros idiomas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/andreoosthuizen/whisper-large-v3-afrikaans-lora-v2
- Dataset: https://huggingface.co/datasets/andreoosthuizen/afrikaans-30s
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- WhisperX: https://github.com/m-bain/whisperX
