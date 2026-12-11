# espnet/slurp_esp2_slu_training_bert_conformer_deliberation_asr

## Resumen

El modelo `espnet/slurp_esp2_slu_training_bert_conformer_deliberation_asr` es un sistema de comprensión del habla (spoken language understanding, SLU) desarrollado dentro del ecosistema ESPnet, concretamente con la nueva generación ESPnet3. Lo publica la organización `espnet` a partir de la receta `egs3/slurp/esp2_slu` y del corpus SLURP, un conjunto de datos de referencia para tareas de intención y extracción de ranuras a partir de audio. El modelo resuelve una tarea doble en una sola pasada: transcribir el audio y predecir la intención del enunciado, de modo que la etiqueta de intención se emite como primer token de la secuencia decodificada y el resto de tokens forman la transcripción.

Técnicamente es un sistema híbrido de tipo deliberation: un encoder Conformer de 12 bloques procesa el audio, un decoder Transformer de 6 bloques genera la hipótesis de primera pasada y un segundo encoder Conformer de deliberación, junto con un postdecoder basado en `bert-base-cased`, refina la salida a partir de la transcripción. El conjunto suma unos 294,6 millones de parámetros en precisión float32 (1,18 GB de pesos). No es un modelo de lenguaje generativo de propósito general, sino un modelo acústico-textual especializado en una tarea concreta de SLU.

Su relevancia es fundamentalmente práctica para quien trabaja con pipelines de voz: permite integrar reconocimiento de voz y detección de intención en un único componente, con la posibilidad de una configuración de dos pasadas que aprovecha transcripciones externas para mejorar la deliberación. Es un modelo de investigación y de referencia dentro de ESPnet3, útil para reproducir experimentos sobre SLURP y para comparar arquitecturas de deliberación en SLU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Conformer + Transformer con encoder de deliberación y postdecoder BERT (deliberation ASR/SLU) |
| Parametros totales | 294.584.528 (todos entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la longitud del audio de entrada; sin límite declarado) |
| Tipos de cuantizacion | no disponible (pesos empaquetados en float32; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (el corpus SLURP es principalmente inglés, pero la model card no lo declara) |
| Licencia | no disponible |
| Formato de pesos | empaquetado propio de ESPnet3 (`pack_ah2`), pesos PyTorch; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El sistema sigue un esquema de deliberación en dos etapas. La primera etapa es un encoder Conformer de 12 bloques con atención relativa, 8 cabezas, 512 dimensiones de salida y 2048 unidades lineales, con módulo convolucional de kernel 31, estilo macaron y activación swish; la entrada es un frontend de espectrograma con `n_fft=512`, `win_length=400` y `hop_length=160` sobre audio a 16 kHz. Sobre esa representación actúa un decoder Transformer de 6 bloques que genera una hipótesis de primera pasada. La segunda etapa es un encoder de deliberación Conformer de 12 bloques (entrada lineal) que recibe la transcripción y refina la predicción, seguido de un postdecoder `hugging_face_transformers` inicializado desde `bert-base-cased` con salida de 512 dimensiones.

El entrenamiento usa tokenización BPE con vocabulario de 1000 tokens, limpieza de texto desactivada, normalización por utterance (MVN) y aumentación SpecAugment (time warp, dos máscaras de frecuencia de hasta 30 y dos máscaras de tiempo de hasta 40). Se congelan el encoder y el modelo del postdecoder (`freeze_param: encoder, postdecoder.model`), lo que sugiere que el entrenamiento se centra en el decoder y el encoder de deliberación. La pérdida combina CTC con peso 0,3 y atención, con label smoothing de 0,1. El optimizador es Adam con learning rate 2e-4 y weight decay 1e-6. Los datos de entrenamiento incluyen los splits `train` y `train_synthetic` del corpus SLURP, con transcripciones provenientes de un modelo Conformer previo (`./exp/training_conformer/inference_transcripts`), y validación sobre `devel`. No se especifica el número total de tokens ni la composición exacta del dataset más allá de esta configuración.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés sobre audio a 16 kHz, con salida de transcripción.
- Clasificación de intención (intent detection) integrada en la misma secuencia de salida: la intención se emite como primer token.
- Modo de deliberación de dos pasadas: acepta una transcripción externa como entrada adicional y la codifica en el post-decoder para refinar la hipótesis.
- Extracción conjunta de intención y transcripción en una sola llamada de inferencia (`hyp_intent` y `hyp_transcript`).
- Soporte de decodificación CTC y atención (CTC weight 0,3).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Asistentes de voz para dominios cerrados: el modelo puede clasificar la intención de un comando hablado y devolver la transcripción en una sola inferencia, lo que simplifica el enrutado hacia skills o APIs internas en asistentes de domótica o atención telefónica.
- Automatización de atención al cliente telefónica: al combinar transcripción e intención, permite enrutar llamadas a colas específicas (reclamaciones, consultas, cancelaciones) sin necesidad de un pipeline separado de ASR y clasificador de texto.
- Investigación en SLU: sirve como línea base reproducible para comparar arquitecturas de deliberación sobre el corpus SLURP, dado que la receta y la configuración completa están documentadas.
- Evaluación de sistemas de reconocimiento de voz en producción: la configuración de dos pasadas permite medir cómo mejora la transcripción cuando se dispone de una hipótesis externa, útil para decidir si merece la pena añadir una etapa de rescoring.
- Generación de datasets etiquetados: el modelo puede usarse para pre-anotar audio con intención y transcripción y acelerar la creación de corpus supervisados en nuevos dominios.
- Prototipado de interfaces de voz en investigación académica: al ser un paquete autocontenido de ESPnet3, se puede desplegar en un único servidor para experimentos de interacción voz-texto sin orquestar varios modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las métricas no se incluyeron en el paquete y que debe ejecutarse la etapa `measure` antes de `pack_model` para obtener resultados de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 294,6 millones de parámetros en float32 (1,18 GB de pesos), la inferencia requiere aproximadamente 2-3 GB de VRAM incluyendo activaciones y buffers; en float16 o bfloat16 bajaría a unos 1-1,5 GB, aunque no se documentan conversiones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como una RTX 3050, RTX 4060 o superior; para procesamiento por lotes o baja latencia, una RTX 4090, A100 o H100 ofrecen margen sobrado.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más.
- Opciones de despliegue: el paquete está pensado para `espnet3.publication.InferenceModel`; no se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje autoregresivo estándar sino un sistema acústico con decoder propio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| espnet/slurp_esp2_slu_training_bert_conformer_deliberation_asr | 294,6 M | no disponible | SLU (ASR + intención) sobre SLURP | no disponible | Hugging Face (ESPnet3) |
| Modelos ASR Conformer de ESPnet (p. ej. recetas `librispeech` o `aishell`) | variable (decenas a cientos de M) | no disponible | ASR puro | habitualmente Apache-2.0 en ESPnet | Hugging Face / ESPnet |
| Whisper (OpenAI) | 39 M a 1,55 B | 30 s de audio | ASR multilingüe | MIT | Hugging Face / OpenAI |
| Modelos SLU basados en BERT sobre transcripciones | ~110 M (BERT-base) | 512 tokens de texto | Clasificación de intención sobre texto | Apache-2.0 (BERT) | Hugging Face |

La comparación directa con Whisper no es del todo equivalente porque este modelo añade clasificación de intención y deliberación, pero sirve para situar el orden de magnitud. Frente a un pipeline ASR + clasificador de texto, este modelo unifica ambas etapas en un único componente, a costa de estar especializado en el corpus SLURP y de no ofrecer la flexibilidad multilingüe de Whisper.

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible; antes de cualquier uso comercial es imprescindible verificar los términos en el repositorio o contactar con los autores.
- El modelo está entrenado sobre el corpus SLURP, por lo que su dominio, vocabulario e intenciones están acotados a ese conjunto; el rendimiento fuera de ese dominio no está documentado.
- No se declaran los idiomas soportados; SLURP es principalmente inglés, así que no debe asumirse soporte de castellano ni de otros idiomas.
- Las métricas de evaluación no se incluyeron en el paquete, de modo que no hay evidencia publicada de precisión en intención ni de WER en la información disponible.
- El modelo congela el encoder y el postdecoder BERT durante el entrenamiento, lo que limita la adaptación de esas partes a nuevos dominios sin reentrenamiento específico.
- Riesgo de alucinación en la transcripción y en la etiqueta de intención, especialmente con audio ruidoso o fuera de distribución; al ser un sistema discriminativo, el riesgo se manifiesta como errores de sustitución o etiquetas incorrectas.
- La decodificación devuelve intención y transcripción en una sola hipótesis; puntuar la hipótesis cruda contra una transcripción de referencia contabiliza la etiqueta de intención como error de palabra, tal como advierte la model card.
- El uso de una configuración de dos pasadas requiere pasar la transcripción con el mismo formato y condiciones con que se entrenó; evaluar con transcripciones de referencia cuando el modelo se entrenó con hipótesis de primera pasada produce resultados engañosos.
- El repositorio tiene un tamaño de 1,2 GB y usa un formato de empaquetado propio de ESPnet3, lo que puede complicar su integración en stacks que esperan safetensors o GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espnet/slurp_esp2_slu_training_bert_conformer_deliberation_asr
- Repositorio ESPnet: https://github.com/espnet/espnet
- Repositorio de origen del autor: https://github.com/KimHaeri/espnet
- Corpus SLURP (referencia del conjunto de datos): no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
