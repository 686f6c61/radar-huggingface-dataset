# espnet/slurp_esp2_slu_training_bert_conformer_deliberation

## Resumen

El modelo `espnet/slurp_esp2_slu_training_bert_conformer_deliberation` es un sistema de comprensión del habla (spoken language understanding, SLU) desarrollado dentro del ecosistema ESPnet, concretamente con la nueva generación ESPnet3. Lo publica la organización espnet en Hugging Face y se ha entrenado sobre el corpus SLURP, un conjunto de datos de dominio abierto orientado a asistentes de voz que combina audio con transcripción e intención anotada. El modelo resuelve una tarea doble: transcribir el audio y predecir la intención del usuario en una sola secuencia decodificada.

Arquitectónicamente es un sistema híbrido: un encoder Conformer de 12 bloques procesa las características acústicas, un segundo encoder Conformer (deliberation encoder) refina la representación incorporando la transcripción del primer paso, y un decoder Transformer de 6 bloques genera la salida. Además, un postdecoder basado en BERT (`bert-base-cased`) enriquece la representación textual antes de la decodificación final, lo que da nombre al sistema ("bert_conformer_deliberation").

Con 294,6 millones de parámetros y un peso de 1,18 GB en float32, es un modelo de tamaño medio pensado para despliegue en entornos de investigación y producción con recursos moderados. Su relevancia radica en que implementa un esquema de deliberación en dos pasadas (primera pasada acústica, segunda pasada con transcripción) y en que integra un modelo de lenguaje preentrenado (BERT) como postdecodificador, una técnica que mejora la coherencia de las hipótesis de transcripción y la precisión de la intención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer encoder + deliberation Conformer encoder + Transformer decoder + postdecoder BERT (hugging_face_transformers) |
| Parametros totales | 294.584.528 (100% entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float32; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (el corpus SLURP es principalmente inglés, pero no se declara en la model card) |
| Licencia | no disponible |
| Formato de pesos | no disponible (bundle ESPnet3 empaquetado; tamaño del repo 1,2 GB) |

## Arquitectura y entrenamiento

El sistema combina dos encoders Conformer y un decoder Transformer. El encoder principal tiene `output_size` de 512, 8 cabezas de atención, 2048 unidades lineales, 12 bloques, convolución de kernel 31, atención relativa y estilo macaron. El deliberation encoder replica esa configuración pero con `input_layer: linear`, ya que recibe la transcripción de la primera pasada. El decoder Transformer tiene 6 bloques y 8 cabezas. El postdecoder utiliza `bert-base-cased` con `output_size` de 512, y se congelan tanto el encoder como el modelo BERT (`freeze_param: [encoder, postdecoder.model]`).

El entrenamiento se realiza sobre el corpus SLURP con tokenización BPE de vocabulario 1000 y tokens de transcripción separados. Se usan las splits `train`, `train_synthetic` (datos sintéticos) y `devel`, con preprocesado `SLUPreprocessor` y normalización `utterance_mvn`. La pérdida combina CTC con peso 0,3 y atención, con `lsm_weight` de 0,1 y `length_normalized_loss: false`. El optimizador es Adam con learning rate 2e-4, weight decay 1e-6 y scheduler WarmupLR con 25.000 pasos de calentamiento. Se aplica SpecAugment (time warp, dos máscaras de frecuencia de hasta 30 y dos máscaras de tiempo de hasta 40). No se documenta el número exacto de tokens de entrenamiento ni si hubo RLHF o DPO.

La innovación principal es el esquema de deliberación en dos pasadas: la primera pasada genera una hipótesis acústica y la segunda, alimentada con la transcripción, refina la salida. El modelo predice la intención como primer token de la secuencia decodificada, seguida de la transcripción, de modo que una sola hipótesis contiene ambas predicciones.

## Capacidades

- Reconocimiento automático del habla (ASR) en el dominio de asistentes de voz, con transcripción de utterances.
- Clasificación de intención (intent classification) integrada en la misma secuencia de salida que la transcripción.
- Decodificación en dos pasadas con deliberación sobre la transcripción.
- Integración de un modelo de lenguaje preentrenado (BERT) como postdecodificador para refinar la representación textual.
- Manejo de datos sintéticos de entrenamiento (`train_synthetic`) además de datos reales.
- Soporte de inferencia mediante la API `InferenceModel` de ESPnet3, que devuelve `hyp_intent` y `hyp_transcript`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio multilingüe ni modo de razonamiento explícito.

## Casos de uso

- Asistentes de voz para dominio abierto: el modelo transcribe la utterance y predice la intención en una sola pasada, lo que permite enrutar comandos de usuario a acciones concretas en un asistente tipo SLURP.
- Investigación en SLU end-to-end: sirve como baseline reproducible para comparar esquemas de deliberación y postdecodificadores BERT frente a arquitecturas sin deliberación.
- Evaluación de sistemas de comprensión del habla: el runner `SLUInferenceRunner` separa `hyp_intent` y `hyp_transcript`, lo que facilita medir por separado la precisión de intención y la tasa de error de palabra.
- Prototipado de pipelines de voz a intención: al empaquetarse como bundle ESPnet3, se puede integrar en flujos de experimentación con `espnet3.publication.InferenceModel` sin reentrenar.
- Análisis de la contribución del modelo de lenguaje: al congelar BERT y el encoder, permite estudiar cuánto aporta el postdecodificador textual a la transcripción y a la intención.
- Despliegue en entornos con recursos moderados: con 294,6 M de parámetros y 1,18 GB en float32, es viable en una GPU de gama media para inferencia por lotes pequeños en investigación.
- Generación de datos sintéticos o aumentados para SLU: el uso de `train_synthetic` en el entrenamiento sugiere que el sistema puede aprovecharse en experimentos de aumento de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las métricas no se incluyeron en el bundle y que debe ejecutarse la etapa `measure` antes de `pack_model` para incorporar resultados de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB solo para pesos en float32; con activaciones y buffers de decodificación, se estima un uso de 2-4 GB en función del tamaño de lote y la longitud de audio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en float32; A100, H100 o RTX 4090 para experimentación con lotes mayores o entrenamiento.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 o superiores, siempre que se ajuste el tamaño de lote.
- Opciones de despliegue: la API nativa es `espnet3.publication.InferenceModel`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo estándar sino un sistema SLU empaquetado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, dentro del ecosistema ESPnet existen recetas SLU sobre SLURP con arquitecturas Conformer y Transformer, pero no se aportan sus parámetros, contexto ni licencia en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| espnet/slurp_esp2_slu_training_bert_conformer_deliberation | 294,6 M | no disponible | no disponible | Hugging Face (espnet) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide confirmar si el uso comercial está permitido; debe verificarse antes de cualquier despliegue en producción.
- No se documentan los idiomas soportados; el corpus SLURP es predominantemente inglés, por lo que el rendimiento en castellano no está garantizado.
- Las métricas de evaluación no se incluyeron en el bundle, así que no hay evidencia publicada del rendimiento real del modelo.
- El modelo predice la intención como primer token de la secuencia; puntuar la hipótesis cruda contra la transcripción de referencia contabiliza la etiqueta de intención como error de palabra, lo que puede distorsionar la evaluación si no se usa `SLUInferenceRunner`.
- En configuración de dos pasadas, el modelo espera una entrada `transcript`; evaluarlo con hipótesis de primera pasada cuando se entrenó con transcripciones de referencia (o viceversa) lo mide en una condición que no vio durante el entrenamiento.
- Riesgo de alucinación y de errores de transcripción en audio con ruido, acentos no vistos o dominio distinto al de SLURP.
- El encoder y el postdecoder BERT están congelados, lo que limita la adaptación a dominios nuevos sin reentrenamiento específico.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre SLURP, puede heredar los sesgos demográficos y de dominio de ese corpus.
- El repositorio tiene solo 18 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/espnet/slurp_esp2_slu_training_bert_conformer_deliberation
- Repositorio de origen del autor: https://github.com/KimHaeri/espnet
- ESPnet (organización): https://huggingface.co/espnet
