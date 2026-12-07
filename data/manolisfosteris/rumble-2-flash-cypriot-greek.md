# manolisfosteris/rumble-2-flash-cypriot-greek

## Resumen

Rumble-2-Flash Cypriot Greek es un modelo de reconocimiento automático del habla (ASR) especializado en griego chipriota, un dialecto sin ortografía estandarizada y con escasa representación en corpus de voz. Lo desarrolla manolisfosteris como un fine-tune con LoRA sobre Reson8/Rumble-2-Flash (509M parámetros), que a su vez deriva de Qwen/Qwen3-ASR-0.6B. El resultado es un checkpoint plano con los adaptadores ya fusionados, por lo que mantiene la misma arquitectura y el mismo procesador que el modelo base.

El problema que aborda es concreto: los modelos ASR multilingües open source tienen un rendimiento muy pobre sobre griego chipriota espontáneo (47,3% WER en dev y 55,7% en test en zero-shot). Tras el fine-tune, el WER baja a 17,9% en dev y 24,7% en test, con un CER del 8,7% en test. Para limitar el olvido catastrófico del griego estándar, el entrenamiento mezcla una pequeña cantidad de habla griega estándar (410 clips de Common Voice Scripted Speech).

Es relevante porque demuestra que con 32 minutos de entrenamiento en una única NVIDIA L4 y un dataset CC0 de apenas 5 hablantes se puede adaptar un ASR de 509M parámetros a un dialecto de bajos recursos, manteniendo una degradación controlada en el idioma estándar (FLEURS griego pasa de 14,1% a 29,6% WER). La licencia es Apache-2.0 y los pesos están en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer encoder-decoder para ASR), clase `Qwen3ASRForConditionalGeneration` |
| Parametros totales | 508.631.552 (≈509M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; admite clips de hasta 20 minutos decodificados en una sola pasada |
| Tipos de cuantizacion | no disponible (la model card solo recomienda bf16 en GPU compatible y float32 en el resto; desaconseja fp16) |
| Idiomas soportados | el (griego); entrenado especificamente para griego chipriota con mezcla de griego estandar |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ASR encoder-decoder de la familia Qwen3-ASR, con un encoder de audio y un decoder de texto, y un procesador multimodal (`AutoProcessor`) que prepara las peticiones de transcripcion. El checkpoint base Reson8/Rumble-2-Flash tiene 509M parametros y se construye sobre Qwen/Qwen3-ASR-0.6B. El fine-tune se aplico con LoRA de rango 32 y alpha 64, dropout 0,05, sobre las capas de atencion y feed-forward tanto del encoder de audio como del decoder. Los adaptadores se fusionaron en el checkpoint final, por lo que no hay dependencia de PEFT en inferencia. El cabezal CTC auxiliar del modelo base no forma parte de este checkpoint ni se entreno.

Los datos de entrenamiento proceden de Mozilla Common Voice Spontaneous Speech, griego chipriota (el-CY) v5.0, con licencia CC0 y splits oficiales disjuntos por hablante: 566 clips de entrenamiento (5 hablantes) cortados en 820 fragmentos de 30 segundos o menos mediante alineamiento forzado (unas 4,7 horas), 280 clips de dev y 371 clips de test. Se anadieron 410 clips (206 hablantes, 30 minutos) de Common Voice Scripted Speech Greek 27.0 como rehearsal, sin etiqueta de dialecto, para reducir el olvido del griego estandar. El entrenamiento uso learning rate 1e-4, 50 pasos de warmup, hasta 1.000 pasos, batch efectivo 16 (4 × 4), SpecAugment y semilla 42, con seleccion del mejor checkpoint por WER en dev chipriota. Se ejecuto en una unica NVIDIA L4 (Google Colab) en bf16, con 32 minutos de entrenamiento y 13,1 GB de memoria pico. La revision base fijada es `Reson8/Rumble-2-Flash@95bd5f9133a2398e5e48a98c089fe48e122bde97`.

## Capacidades

- Transcripcion de voz a texto en griego chipriota espontaneo, con salida verbatim (incluye hesitaciones y muletillas si se activa `filler=True`).
- Transcripcion de griego estandar con calidad inferior al modelo base (FLEURS 29,6% WER frente a 14,1%).
- Control de normalizacion en la peticion: `digits=False` (numeros como palabras), `filler=True` (conservar hesitaciones), `verbatim=True`.
- Etiquetado opcional de dialecto mediante `prompt="Cypriot Greek"`; segun el autor, no produce diferencias medibles.
- Procesamiento de clips largos: hasta 20 minutos decodificados en una sola pasada.
- Decodificacion greedy determinista (`do_sample=False`) con `max_new_tokens=4096`.
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio mas alla de la transcripcion.
- Capacidades multilingues limitadas: solo se evaluo griego; los demas idiomas del modelo base no se probaron tras el fine-tune.

## Casos de uso

- Transcripcion de entrevistas y grabaciones de campo en griego chipriota: el modelo esta entrenado sobre habla espontanea de Common Voice y admite clips de hasta 20 minutos en una pasada, lo que encaja con entrevistas etnograficas o sociolinguisticas.
- Archivado y documentacion de patrimonio oral chipriota: permite generar transcripciones verbatim con hesitaciones conservadas, utiles para estudios de dialectologia y linguistica de corpus.
- Subtitulado y accesibilidad de contenido audiovisual regional: con un CER del 8,7% en test y salida en minusculas normalizada, sirve como primera pasada para subtitulos que luego se revisan manualmente.
- Investigacion en ASR de dialectos de bajos recursos: el checkpoint y las configs publicadas permiten reproducir el fine-tune LoRA sobre 4,7 horas de audio como linea base para otros dialectos.
- Prototipado de asistentes de voz locales para griego chipriota: al ser un modelo de 509M parametros en safetensors, se puede servir con transformers en una GPU modesta y sin dependencias de APIs externas.
- Analisis de conversaciones de call center en chipriota: la decodificacion greedy y determinista facilita la reproducibilidad de las transcripciones en pipelines de analitica, aunque no se ha probado con audio telefonico.
- Generacion de datos etiquetados para otros modelos: las transcripciones verbatim pueden emplearse como pseudoetiquetas para ampliar corpus de griego chipriota, con revision humana dado el WER del 24,7%.

## Benchmarks y rendimiento

WER al nivel de normalizacion `basic` (NFC, minusculas, sigma final, sin puntuacion), sobre el corpus completo, decodificacion greedy, batch size 1 y clips de longitud completa. Fuente: model card del autor.

| Modelo | Cypriot dev | Cypriot test | FLEURS Greek (200 clips) |
|---|---|---|---|
| Rumble-2-Flash, zero-shot | 47,3% | 55,7% | 14,1% |
| Rumble-2-Flash + LoRA, solo chipriota | 17,3% | 26,9% | 39,7% |
| **Este modelo** | 17,9% | **24,7%** | 29,6% |

Detalles adicionales del test: 371 clips, 2,89 horas, 3 hablantes no vistos en entrenamiento ni dev. En test, este modelo mejora de forma significativa al LoRA solo chipriota (−2,1 puntos, bootstrap pareado con IC 95% [−3,6, −0,7]). El CER en test (acentos ignorados) es del 8,7%. Un unico hablante de test concentra 146 de los 371 clips y es notablemente mas dificil (aproximadamente 35% WER).

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento con LoRA consumio 13,1 GB de pico en una L4 en bf16; la inferencia con un modelo de 509M parametros en bf16 requiere del orden de 1-2 GB de pesos mas el coste de activaciones y cache, por lo que cabe holgadamente en GPUs consumer de 8 GB o mas.
- GPU recomendadas: NVIDIA L4 (validada por el autor en entrenamiento), A100, H100, RTX 4090, RTX 3090 y cualquier GPU con soporte bf16. En GPUs sin bf16, usar float32; el autor desaconseja fp16.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070, etc.), aunque no se han publicado mediciones de VRAM especificas de inferencia.
- Opciones de despliegue: transformers con `Qwen3ASRForConditionalGeneration` y `AutoProcessor`; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor solo reporta 32 minutos de entrenamiento en una L4 y decodificacion greedy con batch size 1 en sus evaluaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER chipriota (test) | WER griego estandar (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (Rumble-2-Flash Cypriot Greek) | 509M | clips hasta 20 min | 24,7% | 29,6% | Apache-2.0 | Hugging Face |
| Reson8/Rumble-2-Flash (base) | 509M | clips hasta 20 min | 55,7% | 14,1% | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-ASR-0.6B (ancestro) | 0,6B | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa con otros ASR multilingues open source (Whisper large-v3, MMS, etc.) no esta disponible en la informacion proporcionada; el autor solo reporta resultados frente a la variante LoRA solo chipriota y al modelo base. Para audio en griego estandar, el modelo base Rumble-2-Flash es claramente superior (14,1% frente a 29,6% WER).

## Limitaciones y advertencias

- Entrenado con solo 5 hablantes y evaluado con 5 mas (2 en dev, 3 en test); la generalizacion a nuevos hablantes y acentos es limitada.
- Un unico hablante de test concentra 146 de los 371 clips y presenta un WER de aproximadamente 35%, muy superior a la media.
- Solo se probo con habla espontanea de Common Voice; no se ha evaluado en otros dominios, audio con ruido ni audio telefonico.
- La salida sigue las convenciones de transcripcion de Common Voice: ortografia chipriota (`τζαι`, `εν`), muletillas conservadas y numeros como palabras. Como el griego chipriota no tiene ortografia estandar, otras convenciones contaran como errores en la evaluacion.
- Peor que el modelo base en griego estandar (FLEURS 29,6% frente a 14,1%); para audio en griego estandar debe usarse Rumble-2-Flash.
- Entrenado con una sola semilla; no se evaluaron otros idiomas del modelo base tras el fine-tune.
- El cabezal CTC auxiliar del modelo base no esta incluido ni se entreno, por lo que no puede usarse para decodificacion CTC.
- Riesgo de alucinacion y de errores sistematicos en habla espontanea con hesitaciones, dado el WER del 24,7% en test; en produccion se recomienda revision humana o un umbral de confianza.
- No se han publicado analisis de sesgos demograficos ni de robustez mas alla de los 5 hablantes de entrenamiento.
- Licencia Apache-2.0, heredada del modelo base, que permite uso comercial; los datos de entrenamiento son CC0. Aun asi, conviene verificar las condiciones de los pesos derivados de Qwen3-ASR-0.6B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manolisfosteris/rumble-2-flash-cypriot-greek
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- Modelo ancestro: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Codigo y configs: https://github.com/manolisfosteris/cypriot-greek
- Articulo del proyecto: https://medium.com/@fwsteris.manwlis/how-well-do-open-source-speech-models-understand-cypriot-greek-ffe96676a4ce
- Mozilla Common Voice: https://mozilladatacollective.com
- Trabajo previo (Stamou et al. 2026): https://aclanthology.org/2026.dialres-1.30/
