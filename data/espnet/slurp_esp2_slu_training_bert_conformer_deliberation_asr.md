# espnet/slurp_esp2_slu_training_bert_conformer_deliberation_asr

## Resumen

El modelo `espnet/slurp_esp2_slu_training_bert_conformer_deliberation_asr` es un sistema de comprensión del habla (spoken language understanding, SLU) empaquetado dentro del ecosistema ESPnet3, en concreto a partir de la receta `egs3/slurp/esp2_slu`. Lo desarrolla el usuario `KimHaeri` sobre el framework ESPnet y se distribuye bajo el identificador del proyecto comunitario `espnet`. Resuelve una tarea doble: transcribir un enunciado de audio y, en la misma hipótesis de decodificación, predecir la etiqueta de intención asociada al enunciado. El corpus de referencia es SLURP, un conjunto de datos de comandos de voz orientado a asistentes.

Técnicamente es un sistema híbrido de dos pasadas: un encoder Conformer de 12 bloques que procesa las características acústicas, un decoder Transformer de 6 bloques y un módulo de deliberación (segundo encoder Conformer de 12 bloques) que refina la representación a partir de la transcripción de primera pasada. Además incorpora un postdecoder basado en `bert-base-cased` de Hugging Face. El conjunto suma 294.584.528 parámetros en fp32, con un tamaño de pesos de 1,18 GB.

Es relevante ahora porque ejemplifica el patrón de inferencia en dos pasadas con etiquetas de intención integradas en la secuencia de salida, un diseño que ESPnet3 está estandarizando mediante su clase `ESPnetSLUModel` y su runner de inferencia. El modelo está pensado para evaluación e investigación en SLU, no como un asistente conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer encoder (12 bloques) + Transformer decoder (6 bloques) + Conformer deliberation encoder (12 bloques) + postdecoder BERT (`bert-base-cased`) |
| Parametros totales | 294.584.528 (100 % entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp32, `torch.float32` al 100 %) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | bundle ESPnet empaquetado (`pack_ah2`), 1,2 GB de repositorio; no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

El sistema sigue el paradigma de deliberación de ESPnet: una primera pasada acústica con encoder Conformer (`output_size` 512, 8 cabezas de atención, `linear_units` 2048, 12 bloques, convolución de kernel 31, activación swish, `rel_pos` y `rel_selfattn`) produce una hipótesis; esa hipótesis se pasa como entrada al `deliberationencoder`, otro Conformer de idénticas dimensiones (12 bloques, 512 de dimensión, 8 cabezas) con capa de entrada lineal, que la refina. El decoder es un Transformer de 6 bloques con 8 cabezas y 2048 unidades lineales. Sobre la salida actúa un `postdecoder` de tipo `hugging_face_transformers` inicializado desde `bert-base-cased` con `output_size` 512.

El entrenamiento usa Adam con `lr` 2e-4 y `weight_decay` 1e-6, normalización `utterance_mvn`, `ctc_weight` 0.3, `lsm_weight` 0.1 y `length_normalized_loss: false`. Se aplica SpecAugment (time warp bicúbico, 2 máscaras de frecuencia de hasta 30 bins, 2 máscaras temporales de hasta 40 frames) y un frontend con `n_fft` 512, `win_length` 400 y `hop_length` 160 sobre audio a 16 kHz. El tokenizador es BPE con vocabulario de 1000 unidades, y los símbolos definidos por el usuario corresponden a las etiquetas de intención. Los parámetros del encoder y del modelo BERT del postdecoder están congelados (`freeze_param`: `encoder`, `postdecoder.model`), de modo que el entrenamiento se concentra en decoder, deliberación y capas de proyección.

El entrenamiento se hace sobre las particiones `train` y `train_synthetic` del corpus SLURP, con transcripciones provenientes de `./exp/training_conformer/inference_transcripts`, es decir, hipótesis de un sistema Conformer previo (no transcripciones de referencia). La validación usa `devel`. No se documenta el número de tokens ni la composición detallada del dataset más allá de esta configuración.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés sobre audio de 16 kHz, con transcripción en la misma secuencia que la intención.
- Clasificación de intención (SLU): la etiqueta de intención se emite como primer token de la secuencia decodificada y el `SLUInferenceRunner` la separa en `hyp_intent`, dejando el resto como `hyp_transcript`.
- Inferencia en dos pasadas: admite una entrada `transcript` adicional que el postdecoder codifica, refinando la predicción.
- Salida conjunta de intención y transcripción en una sola hipótesis, lo que evita duplicar el coste de decodificación.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.
- Capacidad multilingüe: no disponible; el corpus SLURP es en inglés y no se declaran otros idiomas.

## Casos de uso

- Clasificación de intenciones en asistentes de voz: el modelo recibe un enunciado corto y devuelve directamente la etiqueta de intención junto con la transcripción, lo que permite enrutar comandos (por ejemplo, «pon música» o «pon una alarma») sin un pipeline separado de ASR y NLU.
- Investigación en SLU de extremo a extremo: sirve como referencia reproducible para comparar arquitecturas de deliberación, ya que el bundle incluye la configuración completa de entrenamiento y permite reentrenar o evaluar variantes.
- Evaluación de sistemas ASR con métrica conjunta: al separar `hyp_intent` de `hyp_transcript`, permite medir WER sobre la transcripción sin contaminarlo con el token de intención, útil en trabajos académicos que reportan ambas métricas.
- Prototipado de interfaces voz-a-acción en domótica: con un vocabulario de intenciones acotado y audio de 16 kHz, se puede integrar en un servicio que traduzca comandos hablados en llamadas a una API doméstica.
- Segunda pasada de rescoring: el modo de dos pasadas con `transcript` permite usar transcripciones de un ASR externo para mejorar la predicción de intención en un sistema en cascada.
- Docencia y formación en tecnologías del habla: el repositorio de 1,2 GB y la receta `egs3/slurp/esp2_slu` permiten reproducir el pipeline completo (creación de dataset, tokenizador, entrenamiento e inferencia) en un solo nodo con una GPU.
- Análisis de conversaciones de atención al cliente: la transcripción y la intención conjuntas permiten etiquetar llamadas grabadas para analítica de motivos de contacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las métricas no se empaquetaron en el bundle y que debe ejecutarse la etapa `measure` antes de `pack_model` para incluirlas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos suman 1,18 GB en fp32; con activaciones y buffers de decodificación, se estima un consumo en torno a 2-4 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: al tratarse de un modelo de 294 M de parámetros, cabe en cualquier GPU consumer con al menos 4-6 GB de VRAM (GTX 1660, RTX 3050, RTX 4060, RTX 4090). Para entrenamiento se recomienda una GPU de 16 GB o superior (V100, A100, RTX 4090) por el coste de las dos pasadas Conformer.
- Cabe en GPU consumer: sí, previsiblemente en modelos con 6 GB o más; el límite práctico lo marca el frontend acústico y el decoder autorregresivo, no el tamaño de pesos.
- Opciones de despliegue: el bundle está pensado para `espnet3.publication.InferenceModel` y `SLUInferenceRunner`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo acústico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `espnet/slurp_esp2_slu_training_bert_conformer_deliberation_asr` | 294,6 M | no disponible | SLU (ASR + intención) sobre SLURP | no disponible | Hugging Face (15 descargas) |
| Sistemas ESPnet SLU con Conformer de una pasada | no disponible | no disponible | SLU sobre SLURP | habitualmente Apache-2.0 en ESPnet | repositorio ESPnet |
| `bert-base-cased` (componente del postdecoder) | 108 M | 512 tokens | comprensión de texto | Apache-2.0 | Hugging Face |
| Whisper (tamaño base/small) | 74-244 M | 30 s de audio | ASR multilingüe | MIT | Hugging Face / OpenAI |

La comparación directa con otros sistemas SLU de ESPnet requiere consultar las recetas correspondientes, ya que no se han publicado métricas de este bundle. Frente a Whisper, la diferencia clave es que este modelo añade clasificación de intención integrada y está especializado en el dominio de comandos de SLURP, mientras que Whisper es un ASR generalista sin salida de intención.

## Limitaciones y advertencias

- No se han publicado métricas de evaluación; no es posible afirmar su calidad relativa frente a otros sistemas sin ejecutar la etapa `measure`.
- El modelo se entrenó con hipótesis de un Conformer previo como transcripciones de entrada, no con transcripciones de referencia; evaluarlo con referencias lo sitúa en una condición para la que no fue entrenado, tal como advierte la propia model card.
- La puntuación directa de la hipótesis cruda (`hyp`) contra una transcripción de referencia contabiliza la etiqueta de intención como error de palabra; es obligatorio usar `SLUInferenceRunner` para separar `hyp_intent` y `hyp_transcript`.
- Dominio restringido al corpus SLURP (comandos de voz en inglés); el rendimiento fuera de ese dominio no está caracterizado.
- Idiomas soportados no declarados; se asume inglés por el corpus, pero no hay confirmación explícita.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar el repositorio de origen ni el proyecto ESPnet.
- El autor del bundle figura como `KimHaeri` con un fork de ESPnet (`https://github.com/KimHaeri/espnet`, rama `egs3-slurp-slu`, commit `1d895649dc7` marcado como *dirty*), lo que implica que la reproducibilidad exacta depende de ese estado del repositorio.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo discriminativo de ASR/SLU, el riesgo principal es la sustitución de palabras y la confusión de intenciones, no la generación libre.
- El repositorio tiene 15 descargas y 0 likes, lo que sugiere poca validación externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/espnet/slurp_esp2_slu_training_bert_conformer_deliberation_asr
- Repositorio de origen del autor: https://github.com/KimHaeri/espnet
- Framework ESPnet: https://github.com/espnet/espnet
- Corpus SLURP: no disponible en la información proporcionada
- Paper o blog asociado: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
