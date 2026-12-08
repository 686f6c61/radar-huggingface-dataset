# espnet/ami_esp2_s2t_whisper_small_sot

## Resumen

El modelo `espnet/ami_esp2_s2t_whisper_small_sot` es un sistema de reconocimiento automático del habla (ASR) multi-hablante desarrollado por el equipo de ESPnet (autor del checkpoint: `chuang14`). Se trata de un ajuste fino de Whisper small sobre el corpus AMI (Augmented Multi-party Interaction), orientado a la transcripción de reuniones con múltiples participantes. El modelo emplea la técnica de serialized output training (SOT), que genera una única secuencia de transcripción en la que los cambios de hablante se marcan con el símbolo `????`, evitando la necesidad de un módulo separado de diarización.

El modelo se distribuye empaquetado con ESPnet3 y requiere el sistema `esp2_s2t` de dicha versión, introducido en el PR #6767 del repositorio oficial. La entrada debe ser audio mono a 16 kHz y el modelo procesa como máximo 30 segundos por inferencia, por lo que es necesario segmentar grabaciones más largas. La salida incluye marcas de tiempo de Whisper al inicio y final de cada segmento de habla.

Con 45 descargas y un tamaño de repositorio de 1.0 GB, se trata de un checkpoint de investigación orientado a la evaluación de sistemas de transcripción de reuniones. La model card indica explícitamente que el checkpoint fue entrenado antes de que existiera la receta de ESPnet3, y que la configuración mostrada corresponde a la receta, no al entrenamiento real del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) con serialized output training |
| Parametros totales | no disponible (Whisper small: aproximadamente 244 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por inferencia |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tokenizer `whisper_multilingual`) |
| Licencia | no disponible |
| Formato de pesos | no disponible (empaquetado ESPnet3 `model_pack`, repositorio de 1.0 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper small (encoder-decoder transformer) con `dropout_rate: 0.0` y `do_pad_trim: true` en el encoder. El decoder reutiliza los embeddings de tokens originales de Whisper (`load_origin_token_embedding: true`). La innovación principal es el uso de serialized output training (SOT): en lugar de predecir hablantes por separado, el modelo genera una secuencia única donde cada segmento va delimitado por marcas de tiempo de Whisper (`<|0.00|>`, `<|1.20|>`, etc.) y los cambios de hablante se indican con el símbolo `????`. El preprocesador `SotS2TPreprocessor` aplica marcas de tiempo con probabilidad 1.0 (`time_apply_prob: 1.0`) y desactiva el contexto de texto previo (`text_prev_apply_prob: 0.0`).

El entrenamiento se realizó sobre el corpus AMI en configuración SDM (single distant microphone) con el split train/valid/test estándar. Se usó AdamW con learning rate 5e-6, weight decay 0.01, gradient clipping 1.0 y scheduler CosineAnnealingWarmupRestarts (warmup de 2000 pasos, primer ciclo de 50000 pasos). El entrenamiento se ejecutó con precisión bf16-mixed, batch size 16, acumulación de gradientes de 2 y un máximo de 50000 pasos o 100 épocas, seleccionando el mejor modelo por `valid/loss`. No se menciona en la model card el uso de RLHF, DPO ni datos adicionales más allá de AMI.

## Capacidades

- Reconocimiento automático del habla multi-hablante en reuniones (corpus AMI).
- Generación de transcripciones con marcas de tiempo a nivel de segmento (resolución de 0.02 s según configuración).
- Detección implícita de cambios de hablante mediante el símbolo `????` en la secuencia de salida.
- Producción de una única transcripción consolidada para todos los hablantes.
- Manejo de segmentos de audio de hasta 30 segundos.
- Tokenizer multilingüe de Whisper (`whisper_multilingual`), aunque no se documentan los idiomas efectivamente soportados.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción de reuniones corporativas: el modelo genera una transcripción única con marcas de cambio de hablante, adecuada para actas automáticas de reuniones grabadas con un micrófono lejano (configuración SDM de AMI).
- Generación de actas con segmentación temporal: las marcas de tiempo de Whisper permiten alinear cada intervención con el audio original, facilitando la revisión y la búsqueda dentro de la grabación.
- Análisis de dinámica de reuniones: la secuencia con `????` permite derivar quién habla y cuándo, útil para métricas de participación y estudios de interacción grupal.
- Investigación en ASR multi-hablante: sirve como línea base reproducible para comparar técnicas de serialized output training frente a pipelines de ASR más diarización.
- Subtitulado de reuniones y webinars: segmentando el audio en bloques de 30 segundos, el modelo produce subtítulos con marcas temporales listos para postprocesado.
- Prototipado de sistemas de minutas automáticas: integrado en un pipeline que segmenta, transcribe y resume, el modelo aporta la capa de transcripción con atribución de hablante.
- Evaluación de técnicas de empaquetado ESPnet3: el checkpoint sirve para validar el sistema `esp2_s2t` y el flujo `InferenceModel.from_pretrained` en entornos de investigación.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de AMI:

| Dataset | ug_DER | ug_WER | ug_cpWER | ug_spk_count_acc |
|---|---|---|---|---|
| test | 8.54 | 27.06 | 27.61 | 84.09 |

`ug_DER` es la tasa de error de diarización sin agrupación (ungrouped), `ug_WER` la tasa de error de palabras, `ug_cpWER` la tasa de error de palabras concatenada por permutación y `ug_spk_count_acc` la precisión en el recuento de hablantes. No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño de Whisper small (aproximadamente 244 M de parámetros), la inferencia en fp16 requeriría del orden de 1-2 GB, aunque este dato no está confirmado.
- GPU recomendadas: no especificadas. Cualquier GPU con suficiente VRAM para Whisper small debería ser suficiente; no se documentan requisitos concretos.
- Cabe en GPU de consumo: probablemente sí (Whisper small es un modelo compacto), pero no se confirma en la documentación.
- Opciones de despliegue: el modelo requiere el sistema `esp2_s2t` de ESPnet3 y se carga mediante `espnet3.publication.InferenceModel`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| espnet/ami_esp2_s2t_whisper_small_sot | no disponible (Whisper small) | 30 s de audio | ASR multi-hablante con SOT sobre AMI | no disponible | Hugging Face (espnet) |
| Whisper small (OpenAI) | aproximadamente 244 M | 30 s de audio | ASR mono-hablante | MIT (según OpenAI) | Hugging Face (openai) |
| espnet/multi-talker-whisper-small-ami | no disponible | 30 s de audio | ASR multi-hablante (checkpoint origen) | no disponible | Hugging Face (espnet) |

La comparación con otros sistemas multi-hablante específicos de AMI no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo procesa hasta 30 segundos de audio por inferencia; es obligatorio segmentar grabaciones más largas antes de transcribir.
- Requiere audio mono a 16 kHz; otras frecuencias o configuraciones multicanal no están soportadas según la model card.
- Depende del sistema `esp2_s2t` de ESPnet3 (PR #6767), lo que limita su uso a ese ecosistema y versión.
- La model card advierte que el checkpoint fue entrenado antes de que existiera la receta de ESPnet3 y que la configuración mostrada no se usó para entrenar este checkpoint, lo que dificulta la reproducibilidad exacta.
- Entrenado únicamente sobre AMI (reuniones en inglés, dominio académico); el rendimiento fuera de ese dominio no está documentado.
- La licencia no está disponible, por lo que el uso comercial no puede confirmarse.
- No se documentan sesgos conocidos ni tasas de alucinación; como todo sistema ASR, puede producir transcripciones incorrectas en audio ruidoso o con solapamiento de hablantes.
- La precisión en el recuento de hablantes es del 84.09 %, lo que implica errores en la atribución de hablante en aproximadamente una de cada seis evaluaciones.
- No se documentan mecanismos de cuantización ni formatos alternativos de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espnet/ami_esp2_s2t_whisper_small_sot
- PR de ESPnet que añade el sistema `esp2_s2t`: https://github.com/espnet/espnet/pull/6767
- Repositorio de ESPnet: https://github.com/espnet/espnet
- Checkpoint de origen mencionado: https://huggingface.co/espnet/multi-talker-whisper-small-ami
