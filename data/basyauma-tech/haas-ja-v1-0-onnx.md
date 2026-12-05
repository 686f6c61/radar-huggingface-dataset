# basyauma-tech/Haas-ja-v1.0-onnx

## Resumen

Haas-ja-v1.0-onnx es la conversión no oficial a formato ONNX del modelo de reconocimiento automático del habla (ASR) en japonés third-intelligence/Haas-ja-v1.0, desarrollado por Third Intelligence, Inc. La conversión la mantiene el usuario independiente basyauma-tech y no cuenta con el respaldo ni la aprobación del autor original. El objetivo es permitir la inferencia en CPU sin depender de NeMo, CUDA ni Triton, usando únicamente ONNX Runtime junto con numpy, sentencepiece, soundfile y soxr.

El modelo subyacente emplea una arquitectura FastConformer con decodificación TDT (Token-and-Duration Transducer) y está especializado en transcripción de audio en japonés. Se distribuye en dos variantes: fp32 (conversión del bf16 original a float32) e int8 (cuantización dinámica de ONNX Runtime), siendo fp32 la variante por defecto y la que cumple los criterios de precisión publicados. El repositorio ocupa aproximadamente 3,1 GB, con fp32 en torno a 2,46 GB e int8 alrededor de 0,62 GB.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar ASR japonés en hardware sin GPU, con métricas de precisión y velocidad medidas de forma reproducible sobre un Apple M5 Max. El paquete de inferencia asociado, haas-ja-local, gestiona la carga del modelo, el remuestreo a 16 kHz y la segmentación de audios largos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer), exportada a ONNX (opset 17) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 30 segundos por fragmento, con segmentación automática para audios más largos |
| Tipos de cuantización | fp32 (por defecto) e int8 (cuantización dinámica de ONNX Runtime) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx + encoder.onnx.data, decoder_joint.onnx), tokenizer.model (SentencePiece), preprocessor.npz |

## Arquitectura y entrenamiento

El modelo base es un FastConformer, una variante de Conformer con atención por bloques que reduce el coste computacional en secuencias de audio largas. La cabeza de decodificación es un transductor TDT, que predice conjuntamente tokens y duraciones, lo que permite emitir varios tokens por paso y acelera la inferencia frente a un transductor convencional. La exportación a ONNX mantiene dos redes separadas: el encoder, que recibe `audio_signal [B,128,T] float32` y `length [B] int64` y devuelve `outputs [B,1024,T'] float32` junto con `encoded_lengths [B] int64`, y el decodificador más la red de unión, que recibe el estado recurrente `input_states_1/2 [2,B,20480] float32` y produce logits de vocabulario de tamaño 3078 (3072 tokens más blank más 5 duraciones). Los estados recurrentes corresponden a un mecanismo KDA con estado 5×64×64 y a buffers de convolución corta q/k/v de 3×320×4.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos pertenecen al modelo original third-intelligence/Haas-ja-v1.0 y no se reproducen aquí. La conversión a ONNX no introduce reentrenamiento: fp32 es una conversión numérica del bf16 original y la comparación con la implementación de referencia en PyTorch (float32) muestra coincidencia de transcripción en las 650 emisiones de FLEURS, con errores máximos de 9,54e-07 en log-mel, 3,82e-06 relativo en la salida del encoder y 1,11e-06 relativo en la red de unión.

## Capacidades

- Transcripción de voz a texto en japonés a partir de audio de entrada en formatos compatibles con soundfile (WAV, FLAC y otros).
- Reconocimiento de habla continua con ventana de 30 segundos por fragmento y concatenación automática de resultados en audios más largos.
- Salida con marcas de tiempo a nivel de token mediante la opción `--json --timestamps`, con inicio y fin por token.
- Conversión interna a mono y remuestreo a 16 kHz mediante soxr, de modo que el usuario no necesita preprocesar el audio.
- Ejecución en CPU con ONNX Runtime, sin necesidad de GPU, CUDA, Triton ni torch.
- Control del número de hilos de ejecución (`--threads`) y selección de variante (`--variant fp32` o `int8`).
- No se documentan capacidades de tool calling, agentes, visión, audio más allá del ASR ni modo de razonamiento extendido; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas en japonés: el modelo procesa audio de cualquier duración mediante segmentación en fragmentos de 30 segundos, por lo que encaja en pipelines que reciben grabaciones largas y necesitan texto plano con marcas de tiempo.
- Subtitulado automático de vídeo en japonés: la salida con timestamps por token permite alinear el texto con la pista de audio y generar subtítulos con precisión temporal razonable.
- Búsqueda y archivado de contenido hablado: transcribir grandes volúmenes de audio para indexación posterior en motores de búsqueda o sistemas de gestión documental, aprovechando que el modelo corre en CPU y no requiere infraestructura GPU.
- Despliegue en entornos sin GPU: al funcionar solo con ONNX Runtime y dependencias ligeras, es adecuado para servidores modestos, portátiles o dispositivos edge donde no hay acelerador disponible.
- Verificación y control de calidad de transcripciones: la variante fp32 reproduce fielmente la implementación de referencia, lo que la hace útil como base para comparar otras salidas ASR o para auditorías de precisión.
- Procesamiento por lotes de archivos de audio en pipelines de datos: la CLI y la API permiten invocar la transcripción archivo a archivo con salida JSON de una línea por fichero, lo que facilita su integración en scripts de automatización.
- Investigación en ASR japonés: al estar bajo Apache 2.0 y con checksums publicados, sirve como referencia reproducible para experimentos con cuantización o comparativas de precisión.

## Benchmarks y rendimiento

Precisión medida sobre asr-ja-bench v1.1 con jacer v1.2.0, en tanto por ciento de CER (menor es mejor). FLEURS incluye 650 emisiones (2,36 horas) y JVNV 1.375 emisiones (3,33 horas). Ejecución en CPU de Apple M5 Max, lote 1, 8 hilos.

| Versión | Subconjunto | CER strict | CER flex | CER kana | Valor publicado (strict) | Diferencia (puntos) | Veredicto |
|---|---|---:|---:|---:|---:|---:|---|
| fp32 | FLEURS | 3,69 | 3,02 | 2,38 | 3,65–3,67 | +0,02 | Apto |
| fp32 | JVNV | 4,52 | 3,06 | 2,25 | 4,50–4,53 | 0,00 | Apto |
| int8 | FLEURS | 4,05 | 3,35 | 2,50 | 3,65–3,67 | +0,38 | No apto |
| int8 | JVNV | 4,43 | 3,16 | 2,33 | 4,50–4,53 | −0,07 | Apto |

El criterio de aptitud es una diferencia máxima de 0,3 puntos respecto al valor publicado, medido con NeMo, bf16 y H200. No se han medido JSUT, TEDxJP-10K ni SpeechBSD. El CER sobre audio largo empeora respecto al procesado por emisiones: un audio de 33,8 minutos concatenado de 150 emisiones de FLEURS da un CER strict fp32 de 4,1, superior al 4,1 por emisión individual.

Velocidad y memoria en CPU de Apple M5 Max, lote 1, sobre 647 emisiones de FLEURS (2,35 horas), excluyendo la carga del modelo y del audio.

| Versión | Hilos | RTFx mediana | RTFx total | RSS pico |
|---|---:|---:|---:|---:|
| fp32 | 4 | 72,4 | 72,7 | 3,24 GB |
| fp32 | 12 | 66,7 | 66,4 | 3,24 GB |
| int8 | 4 | 70,0 | 69,8 | 1,41 GB |
| int8 | 12 | 84,3 | 84,3 | 1,40 GB |

En la CLI, fp32 procesó 33,8 minutos (2.026,5 segundos) en 68 fragmentos con un tiempo total de 23,30 segundos incluyendo arranque y carga del modelo (RTFx 87,0) y un RSS máximo de 3,52 GB. La comparación con el RTFx publicado no es posible porque este se midió en H200 con lote 512.

## Requisitos de hardware

- VRAM: no aplica, el modelo está pensado para CPU. El consumo es de memoria RAM: aproximadamente 3,24 GB de RSS pico en fp32 y 1,40–1,41 GB en int8 durante la inferencia medida.
- GPU recomendadas: no se requieren. No se han publicado mediciones en GPU para esta conversión ONNX.
- Compatibilidad con GPU de consumo: irrelevante para el objetivo del paquete, que es la ejecución en CPU. No se documenta soporte de proveedores de ejecución distintos de `CPUExecutionProvider`.
- Opciones de despliegue: ONNX Runtime mediante el paquete haas-ja-local (`load_model`, `transcribe`, CLI `haas-ja-local transcribe`). No se ha verificado el funcionamiento en sherpa-onnx.
- Requisitos de software: Python >=3.12,<3.13, onnxruntime, numpy, sentencepiece, soundfile y soxr; no requiere torch.
- Latencia y throughput: RTFx de 66,4 a 84,3 según variante e hilos en Apple M5 Max. Con 4 hilos, fp32 alcanza 72,7 de RTFx total e int8 69,8; con 12 hilos, int8 sube a 84,3 mientras fp32 baja a 66,4. No se han medido velocidades en x86_64, Linux ni Windows.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto de audio | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Haas-ja-v1.0-onnx (esta ficha) | FastConformer + TDT, ONNX | Japonés | Fragmentos de 30 s con segmentación | Apache 2.0 | ONNX (fp32, int8) | Hugging Face, CPU |
| third-intelligence/Haas-ja-v1.0 | FastConformer + TDT (NeMo) | Japonés | No disponible en la información | Apache 2.0 (según modelo base) | Pesos NeMo/bf16 | Hugging Face |
| Alternativas ASR japonesas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks de modelos competidores que permitan una comparación cuantitativa fiable; por tanto, la comparativa se limita al modelo original y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Es una conversión no oficial: no está afiliada, aprobada ni respaldada por Third Intelligence, Inc., y el mantenimiento depende de un tercero.
- La variante int8 no cumple el criterio de precisión en FLEURS (CER strict 4,05 frente a 3,65–3,67 publicado, +0,38 puntos); el autor la describe como referencia y recomienda fp32 por defecto.
- El modelo tiende a omitir muletillas y no permite especificar la notación de kanji, kana o números en la salida.
- Puede generar palabras cortas espurias ante silencios o ruido.
- La segmentación de audios de más de 30 segundos degrada el CER: 4,1 en un audio concatenado de 33,8 minutos frente al rendimiento por emisión.
- Solo soporta japonés; no hay capacidades multilingües documentadas.
- Las mediciones de velocidad y precisión se han realizado únicamente en CPU de Apple M5 Max con macOS; no se han medido en x86_64, Linux ni Windows, y la precisión de int8 puede variar según el conjunto de instrucciones.
- El funcionamiento en sherpa-onnx no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de una conversión conviene revisar el aviso NOTICE y la licencia del modelo base antes de desplegar en producción.
- No se documentan sesgos específicos del modelo; al ser un ASR entrenado para japonés, la calidad puede variar según acento, dialecto y condiciones acústicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-onnx
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Repositorio de inferencia haas-ja-local: https://github.com/basyauma-tech/haas-ja-local
- Registro de verificación ONNX en Mac: https://github.com/basyauma-tech/haas-ja-local/blob/main/docs/verification/2026-11-08-mac-onnx.md
- Verificación de la implementación de referencia en PyTorch: https://github.com/basyauma-tech/haas-ja-local/blob/main/docs/verification/2026-11-08-mac-numerics.md
- Dataset de evaluación asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
- Herramienta de evaluación jacer: https://github.com/third-intelligence/jacer
