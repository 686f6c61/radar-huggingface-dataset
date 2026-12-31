# Alyhante1/MiniCPM-o-5_5-turkish-tts

## Resumen

MiniCPM-o-5_5-turkish-tts es un ajuste fino (fine-tune) del decodificador de voz `MiniCPMTTS` del modelo multimodal openbmb/MiniCPM-o-5_5, publicado por el usuario Alyhante1 en Hugging Face. El problema que resuelve es concreto: el backbone LLM de 35B de MiniCPM-o 5.5 comprende y genera turco de forma nativa, pero su decodificador de tokens de voz original de 400M se entrenó en inglés y chino y pronuncia el turco con fonética inglesa. Este release reentrena únicamente ese módulo de 400M (389,44M de parámetros entrenables) sobre 85,6 horas de voz femenina turca e inglesa de estudio.

La relevancia practica es que permite sustituir un unico archivo GGUF de 798,41 MB dentro del stack `llama.cpp-omni` sin tocar el LLM de 35B, los encoders de vision y audio, el proyector semantico ni el vocoder `Token2wav`. El checkpoint mantiene compatibilidad estricta con el modelo base y las condiciones de integracion originales, lo que lo convierte en una actualizacion de bajo riesgo para despliegues TTS en turco.

La arquitectura del modulo TTS es un Llama de 20 capas con dimension oculta 768 y 12 cabezas de atencion, sobre un vocabulario S3 de 6562 tokens de audio. El repo ocupa 1,7 GB e incluye pesos en GGUF F16 y safetensors BF16, junto con dos audios de referencia de voz y un informe de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulo TTS MiniCPMTTS tipo Llama: 20 capas, d=768, 12 cabezas; sobre LLM backbone de 35B (MiniCPM-o 5.5) |
| Parametros totales | 418.336.512 (modulo TTS); 389,44M entrenables |
| Parametros activos | no disponible (no es MoE en el modulo TTS) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (GGUF), BF16 (safetensors) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`MiniCPM-o-5_5-tts-TR-F16.gguf`, 197 tensores) y safetensors (`MiniCPM-o-5_5-tts-TR.safetensors`, 198 tensores) |

## Arquitectura y entrenamiento

El release fine-tunea exclusivamente el modulo `MiniCPMTTS` de 400M de parametros del modelo base `openbmb/MiniCPM-o-5_5`. Se congelaron `projector_semantic`, `projector_spk` y `model.embed_tokens` para garantizar compatibilidad total con el LLM de 35B etiqueta-original y con `MiniCPM-o-5_5-projector-F16.gguf`. El layout de condiciones de `MiniCPMTTS` se conservo exacto (`[merged_text | text_eos | audio_bos | s3_tokens | audio_eos]`).

El entrenamiento empleo 85,6 horas de voz femenina turca e inglesa en estudio, procedente de los dataset Anilosan15/Turkish_TTS_Data, akuzdeuov/turkish_female, root-sys-n/turkce-tts-coklu-ses, mythicinfinity/libritts_r y google/fleurs. El vocabulario de audio S3 tiene 6562 tokens. El vocoder es `Token2wav` con flow-matching, y la model card recomienda `n_timesteps=16` frente a los 10 por defecto para mejor articulacion consonante.

## Capacidades

- Sintesis de voz (text-to-speech) expresiva en turco con voz femenina.
- Retencion de capacidad en ingles (verificado con muestras en ingles).
- Manejo de diacriticos turcos (č, ğ, ı, ö, ş, ü) con CER de 0,0% segun Whisper-medium.
- Clonacion/sustitucion de voz por referencia (dos referencias incluidas: `ref_turkish_female.wav` calida y `ref_turkish_female_bright.wav` brillante).
- Estilo emocional, narrativo y conversacional.
- Compatibilidad drop-in con `llama.cpp-omni` mediante sustitucion del archivo GGUF.
- Integracion PyTorch mediante `load_state_dict` sobre el submodulo `model.tts`.

## Casos de uso

- Asistentes de voz en turco: el modelo permite sintetizar respuestas naturales con prosodia turca correcta, resolviendo el problema de fonetica inglesa del decodificador original.
- Audiolibros y narracion: con `n_timesteps=16` y voices de referencia estables, se pueden generar narraciones largas con control de estilo narrativo (muestra "Storytelling" con CER 0,0%).
- Atencion al cliente automatizada en turco: integrado en un pipeline llama.cpp-omni junto al LLM de 35B, permite conversaciones multi-turno con salida de voz sin reentrenar el backbone.
- Locucion publicitaria: la referencia `ref_turkish_female_bright.wav` produce un timbre mas animado, adecuado para contenido promocional.
- Sistemas de accesibilidad: lectura en voz alta de textos turcos con diacriticos (verificado con CER 0,0% en muestra especifica).
- Generacion de audio educativo en ingles y turco: permite mantener un solo modulo TTS para contenido bilingue.
- Prototipado TTS en GPUs AMD RDNA3: los tags del repo incluyen `rocm` y `rdna3`, indicando soporte orientado al stack ROCm/RDNA3.

## Benchmarks y rendimiento

La model card publica evaluacion ciega con `openai/whisper-medium` sobre frases no vistas (CER) y un informe de pitch F0.

| Muestra | CER (Whisper-medium) |
|---|---:|
| Warm chat (tr) | 0,0% |
| Emotional (tr) | 0,0% |
| Storytelling (tr) | 0,0% |
| Diacriticos turcos (tr) | 0,0% |
| Voz brillante alt (tr) | 0,0% |
| Retencion ingles (en) | 0,0% |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El modulo TTS F16 ocupa 798,41 MB en GGUF; el safetensors BF16, 836,70 MB. El repo completo es de 1,7 GB.
- Para inferencia con llama.cpp-omni se requieren ademas los demas componentes del stack MiniCPM-o 5.5 (LLM 35B, mmproj de audio/vision, proyector y vocoder), cuyo consumo de VRAM no esta detallado en la informacion disponible.
- El modulo TTS por si solo cabe en GPUs de consumo integradas; el uso completo depende del LLM de 35B.
- Tags de despliegue: `llama.cpp-omni`, `gguf`, `rocm`, `rdna3`.
- Se recomienda usar `n_timesteps=16` y ajustes de muestreo (temperature 0,75-0,78, top_p 0,80-0,82, top_k 20-25, repetition_penalty 1,05) para prosodia natural.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros TTS | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM-o-5_5-turkish-tts (este) | 418,3M | tr, en | apache-2.0 | HF (1,7 GB) |
| MiniCPMTTS original (MiniCPM-o 5.5) | ~400M | en, zh | apache-2.0 (segun modelo base) | Incluido en openbmb/MiniCPM-o-5_5 |
| Alternativas TTS turcas | no disponible | tr | no disponible | no disponible |

El comparativo directo es con el decodificador TTS original: este release conserva la misma arquitectura, tamano y licencia, pero anade soporte nativo de turco con 85,6 horas de entrenamiento adicional. No se dispone de datos para comparar con otros modelos TTS turcos.

## Limitaciones y advertencias

- El fine-tune esta orientado a voz femenina turca; el repertorio vocal masculino o de otros timbres no esta cubierto explicitamente.
- El modelo mantiene la dependencia del LLM backbone de 35B para la generacion de texto a partir de audio o texto; el modulo TTS por si solo no genera texto.
- La evaluacion se basa en CER de Whisper-medium sobre muestras cortas; no hay evaluacion de MOS subjetivo ni de frases muy largas.
- Riesgo de alucinacion de audio o artefactos en textos fuera de dominio o con numeros/abreviaturas no vistas.
- La licencia Apache 2.0 del modelo base se hereda; conviene verificar las condiciones concretas del repositorio `openbmb/MiniCPM-o-5_5` para uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un release reciente y poco validado comunitariamente.
- Los ajustes de muestreo recomendados son especificos; valores por defecto pueden degradar la articulacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Alyhante1/MiniCPM-o-5_5-turkish-tts
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Dataset Anilosan15/Turkish_TTS_Data: https://huggingface.co/datasets/Anilosan15/Turkish_TTS_Data
- Dataset akuzdeuov/turkish_female: https://huggingface.co/datasets/akuzdeuov/turkish_female
- Dataset root-sys-n/turkce-tts-coklu-ses: https://huggingface.co/datasets/root-sys-n/turkce-tts-coklu-ses
- Dataset mythicinfinity/libritts_r: https://huggingface.co/datasets/mythicinfinity/libritts_r
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
- Repositorio llama.cpp-omni (OpenBMB): https://github.com/OpenBMB/llama.cpp-omni (referencia citada en la model card; enlace no verificado en la busqueda)
