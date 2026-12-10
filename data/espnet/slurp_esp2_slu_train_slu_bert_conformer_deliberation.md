# espnet/slurp_esp2_slu_train_slu_bert_conformer_deliberation

## Resumen

El modelo `espnet/slurp_esp2_slu_train_slu_bert_conformer_deliberation` es un sistema de comprension del habla (spoken language understanding, SLU) desarrollado con el toolkit ESPnet3 dentro de la receta `egs3/slurp/esp2_slu`. Resuelve una tarea doble en una sola pasada: transcribir un enunciado de audio y clasificar su intencion (intent), de modo que la etiqueta de intencion se emite como primer token de la secuencia decodificada y el resto de tokens forman la transcripcion. Esta pensado para corpus de tipo SLURP, orientados a asistentes de voz y comandos hablados en ingles.

Tecnicamente combina un codificador Conformer de 12 bloques con un segundo codificador de deliberacion (tambien Conformer, 12 bloques) que procesa la transcripcion de primera pasada, un decodificador Transformer de 6 bloques y un postdecodificador basado en BERT (`bert-base-cased`) que refina la representacion textual. El conjunto suma 294.584.528 parametros en `float32` (1,18 GB de pesos), con un vocabulario BPE de 1000 tokens. Es un modelo de investigacion empaquetado como bundle de inferencia, no un modelo generativo de proposito general.

Su relevancia es acotada: se trata de un artefacto reproducible de la receta ESP2-SLU para SLURP, util para quien quiera evaluar o reentrenar pipelines de SLU con deliberacion, pero con documentacion minima, sin metricas publicadas y sin licencia declarada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer encoder + Conformer deliberation encoder + Transformer decoder + postdecoder BERT (`bert-base-cased`) |
| Parametros totales | 294.584.528 (todos entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (utterance-level, sin ventana declarada) |
| Tipos de cuantizacion | no disponible (pesos en `torch.float32` al 100 %) |
| Idiomas soportados | no disponible (corpus SLURP, orientado a ingles) |
| Licencia | no disponible |
| Formato de pesos | bundle ESPnet3 (`InferenceModel.from_pretrained`), `torch.float32`; no se distribuye en safetensors ni GGUF |
| Tamano del repositorio | 1,2 GB |
| Vocabulario | BPE de 1000 tokens + lista de tokens de transcripcion |
| Entrada de audio | 16 kHz, `n_fft=512`, `win_length=400`, `hop_length=160` |
| Numero de bloques | 12 (encoder) + 12 (deliberation encoder) + 6 (decoder) |
| Cabezas de atencion | 8 en encoder, deliberation encoder y decoder |
| Dimension de modelo | 512 (`output_size`), `linear_units` 2048 |

## Arquitectura y entrenamiento

El sistema es un `ESPnetSLUModel` con tres etapas encadenadas. La primera es un codificador Conformer de 12 bloques con atencion relativa, estilo macaron, modulo CNN de kernel 31 y normalizacion previa, que consume features Mel a 16 kHz. La segunda es un codificador de deliberacion tambien Conformer de 12 bloques, pero con capa de entrada lineal, que codifica la transcripcion de primera pasada; esto implementa el esquema de deliberacion tipico de ESPnet, en el que una hipotesis textual intermedia realimenta el sistema. La tercera es un decodificador Transformer autorregresivo de 6 bloques con atencion a la fuente, seguido de un postdecodificador `hugging_face_transformers` que carga `bert-base-cased` con salida de 512 dimensiones.

El entrenamiento usa una funcion de perdida hibrida con `ctc_weight: 0.3`, `lsm_weight: 0.1` y perdida no normalizada por longitud, optimizador Adam con `lr` 2e-4 y `weight_decay` 1e-6, y un scheduler WarmupLR con 25000 pasos de calentamiento. Se aplica SpecAugment (time warp, 2 mascaras de frecuencia de hasta 30 bins y 2 mascaras de tiempo de hasta 40 frames) y normalizacion `utterance_mvn`. Los parametros del encoder y del modelo BERT del postdecodificador estan congelados (`freeze_param`), de modo que el entrenamiento se concentra en el decodificador, la deliberacion y las proyecciones. Los datos provienen de los splits `train`, `train_synthetic` y `devel` del corpus SLURP, con transcripciones asociadas; no se documenta el numero de tokens ni la composicion exacta del dataset.

## Capacidades

- Reconocimiento automatico del habla (ASR) a nivel de enunciado, con salida de transcripcion tokenizada en BPE.
- Clasificacion de intencion (intent classification) integrada en la misma secuencia decodificada: la intencion es el primer token de la hipotesis.
- Decodificacion en dos pasadas con deliberacion: acepta una transcripcion de primera pasada como entrada adicional y la recodifica antes de generar la hipotesis final.
- Salida dual estructurada: `hyp_intent` y `hyp_transcript` separados por `SLUInferenceRunner`.
- No soporta tool calling, function calling ni comportamiento de agente.
- No soporta vision, audio generativo ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles; el corpus SLURP es de comandos en ingles.
- No es un modelo conversacional: no mantiene dialogos multi-turno ni genera texto libre.

## Casos de uso

- Clasificacion de comandos de voz en asistentes domoticos: el modelo recibe un enunciado corto y devuelve simultaneamente la intencion y la transcripcion, lo que permite mapear directamente a una accion del sistema sin una etapa NLP separada.
- Transcripcion con etiquetado de intencion en un solo paso: util en pipelines donde interesa reducir latencia evitando dos modelos independientes (ASR + clasificador de texto).
- Investigacion en deliberacion ASR: sirve como punto de partida reproducible para estudiar el efecto de una segunda pasada sobre la transcripcion de primera hipotesis, comparando configuraciones de una y dos pasadas.
- Evaluacion de recetas ESPnet3: el bundle permite ejecutar la inferencia de la receta `egs3/slurp/esp2_slu` sin reentrenar, util para validar instalaciones y reproducir experimentos.
- Punto de partida para fine-tuning en dominios de comandos propios: al tener el encoder congelado y el decodificador entrenable, puede adaptarse a un conjunto reducido de intenciones especificas con datos etiquetados.
- Analisis de errores ASR/SLU en produccion: la separacion explicita entre intencion y transcripcion facilita medir por separado el error de clasificacion y el word error rate, siempre que se puntue la hipotesis con el runner adecuado.
- Prototipado de interfaces de voz embebidas: con 294 M de parametros en `float32` y un encoder Conformer estandar, es viable en servidores con GPU de gama media para demostraciones de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las metricas no se empaquetaron en el bundle y que debe ejecutarse la etapa `measure` antes de `pack_model` para incluir resultados de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: en `float32`, los 294,6 M de parametros ocupan aproximadamente 1,18 GB; con activaciones, buffers y el codificador BERT congelado, es razonable reservar entre 2 y 4 GB de VRAM para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; una RTX 3060, RTX 4060 o RTX 4090 son suficientes. Para despliegue por lotes o concurrencia, A100 o H100 aportan margen pero no son necesarias.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas.
- Opciones de despliegue: el modelo esta empaquetado para ESPnet3 mediante `espnet3.publication.InferenceModel`; no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta arquitectura de reconocimiento de habla.
- Latencia y throughput: no disponibles. Al ser un modelo utterance-level con encoder Conformer de 12 bloques y decodificador de 6, la latencia depende de la duracion del audio de entrada y no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| espnet/slurp_esp2_slu_train_slu_bert_conformer_deliberation | 294,6 M | no disponible | SLU (ASR + intent) | no disponible | Hugging Face, bundle ESPnet3 |
| Otros bundles de la receta `egs3/slurp/esp2_slu` | no disponible | no disponible | SLU (ASR + intent) | no disponible | Hugging Face (misma organizacion) |
| Modelos ASR Conformer de ESPnet (p. ej. librispeech) | variable, tipicamente 100-300 M | utterance-level | ASR | habitualmente Apache 2.0 en ESPnet | Hugging Face / ESPnet model zoo |
| Whisper (small/medium) | 244 M / 769 M | 30 s por ventana | ASR multilingue | MIT | Hugging Face, ampliamente soportado |

La comparacion con Whisper es solo orientativa: Whisper no realiza clasificacion de intencion y su licencia y ecosistema de despliegue son distintos. No se dispone de datos de rendimiento de este bundle para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No hay metricas publicadas: no es posible afirmar su calidad en WER ni en exactitud de intencion sin ejecutar la evaluacion por cuenta propia.
- Licencia no declarada: no se especifica licencia en la model card, por lo que el uso comercial no esta garantizado y requiere contactar con el autor o revisar el repositorio de origen.
- Idiomas no declarados: el corpus SLURP es de comandos en ingles; el rendimiento en castellano u otros idiomas no esta soportado ni documentado.
- Modelo de investigacion: creado desde una rama de trabajo (`egs3-slurp-slu`, commit `1d895649dc7` marcado como dirty), sin garantias de mantenimiento ni versionado estable.
- Riesgo de alucinacion en la transcripcion: como todo modelo ASR, puede generar texto plausible no presente en el audio, especialmente con ruido o acentos fuera de dominio.
- Puntuacion incorrecta frecuente: si se evalua la hipotesis cruda contra la transcripcion de referencia, la etiqueta de intencion se contabiliza como error de palabra; debe usarse `SLUInferenceRunner` para separar `hyp_intent` y `hyp_transcript`.
- Condicion de evaluacion: un modelo entrenado con hipotesis de primera pasada no debe puntuarse contra transcripciones de referencia, ya que se mediria en una condicion no vista durante el entrenamiento.
- Contexto limitado a enunciados: no esta disenado para audio largo, dialogos multi-turno ni streaming continuo.
- Encoder y BERT congelados: limita la adaptacion a dominios acusticos o lexicos muy distintos sin reentrenamiento completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espnet/slurp_esp2_slu_train_slu_bert_conformer_deliberation
- Repositorio de origen indicado en la model card: https://github.com/KimHaeri/espnet
- Toolkit ESPnet: https://github.com/espnet/espnet
- Corpus SLURP: no disponible en la informacion proporcionada
- Paper o blog asociado: no disponible en la informacion proporcionada
