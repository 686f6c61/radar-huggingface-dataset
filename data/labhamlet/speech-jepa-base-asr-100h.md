# labhamlet/speech-jepa-base-asr-100h

## Resumen

Speech-JEPA Base ASR 100h es un modelo de reconocimiento automático del habla (ASR) en inglés, desarrollado por labhamlet, que aplica el paradigma JEPA (Joint Embedding Predictive Architecture) al audio. Se trata de un encoder preentrenado de forma autosupervisada sobre 960 horas de LibriSpeech y posteriormente afinado para CTC a nivel de carácter sobre las 100 horas etiquetadas de `train-clean-100` (28.539 enunciados). El resultado es un sistema ligero de 89,7 millones de parámetros que transcribe audio a 16 kHz con una salida cada 20 ms.

El modelo pertenece a una familia de checkpoints con distintos volúmenes de datos etiquetados (desde 10 minutos de Libri-light hasta 960 horas), lo que lo convierte en un banco de pruebas útil para estudiar la eficiencia del preentrenamiento autosupervisado tipo JEPA en ASR de bajos recursos. Su licencia BSD-3-Clause permite uso comercial sin restricciones de atribución más allá de las habituales.

La relevancia actual radica en que JEPA es una alternativa a los objetivos de enmascaramiento predictivo clásicos (como los de wav2vec 2.0 o HuBERT), y este checkpoint ofrece una implementación funcional en `transformers` con `trust_remote_code=True`, lo que facilita su evaluación frente a los modelos autosupervisados de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Speech-JEPA (encoder transformer con feature encoder convolucional, cabeza CTC) |
| Parámetros totales | 89.674.525 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio a 16 kHz; una trama de salida cada 20 ms) |
| Tipos de cuantización | no disponible (pesos en safetensors, probablemente bf16/fp32; no se documentan cuantizaciones GGUF/ONNX) |
| Idiomas soportados | inglés (`en`) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (`model.safetensors`), código Python personalizado (`modeling_speech_jepa.py`, `configuration_speech_jepa.py`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Speech-JEPA: un feature encoder convolucional que convierte la onda de audio a 16 kHz en representaciones latentes, seguido de un transformer que modela dichas representaciones. El preentrenamiento es autosupervisado, sin etiquetas, sobre 960 horas de LibriSpeech durante 375.000 actualizaciones; el objetivo JEPA predice representaciones latentes en el espacio de embeddings en lugar de reconstruir la señal de audio, lo que lo distingue de los objetivos de enmascaramiento reconstructivos. La cabeza de clasificación es una CTC a nivel de carácter con un vocabulario de 29 símbolos (26 letras mayúsculas, apóstrofo, `|` como frontera de palabra y `<pad>` como blank).

El afinamiento se realizó sobre `train-clean-100` con 80.000 actualizaciones: el transformer permaneció congelado durante las primeras 10.000 y el feature encoder estuvo congelado en todo momento. Se usó Adam con betas (0,9, 0,98), learning rate pico de 3e-05 y schedule tri-stage (10 % warm-up, 40 % constante, 50 % decay), lotes de hasta 480 s de audio en una GPU con precisión mixta bf16. Se aplicaron time masking (`mask_time_prob=0.05`, spans de 10 tramas, mínimo 2 por enunciado), channel masking (`mask_feature_prob=0.008`, spans de 64 canales, mínimo 2 por enunciado), dropout 0,1 antes de la cabeza CTC, LayerDrop 0,05 y atención/activación/hidden dropout de 0,1. La selección del checkpoint se hizo por menor WER greedy en `dev-other`.

## Capacidades

- Reconocimiento automático del habla en inglés con salida CTC a nivel de carácter (transcripción en mayúsculas sin puntuación).
- Procesamiento de audio mono a 16 kHz con normalización por enunciado.
- Inferencia por lotes con `padding=True`; el `attention_mask` garantiza que los enunciados acortados se transcriban igual que de forma individual y que las tramas de padding se decodifiquen como blank.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente acústico.
- No tiene capacidades multilingües (solo inglés) ni de visión, audio generativo o thinking mode.
- Salida con una trama cada 20 ms, lo que permite alineamientos temporales aproximados a partir de los logits CTC.

## Casos de uso

- Transcripción de reuniones y notas de voz en inglés: el modelo convierte audio de 16 kHz en texto en mayúsculas, adecuado para actas o subtítulos internos donde no se requiere puntuación.
- Subtitulado automático de vídeos en inglés: la salida CTC cada 20 ms permite derivar marcas temporales por carácter y construir subtítulos sincronizados sin un alineador externo.
- Investigación en preentrenamiento autosupervisado: sirve como referencia para comparar objetivos JEPA frente a wav2vec 2.0 o HuBERT en regímenes de 100 h etiquetadas.
- Evaluación de eficiencia con datos limitados: al existir checkpoints de 10 min, 1 h, 10 h, 100 h y 960 h, permite trazar curvas de rendimiento frente a volumen de etiquetas.
- Prototipado de asistentes de voz en entornos con recursos limitados: sus 89,7 M de parámetros y 0,4 GB de repo permiten desplegarlo en una sola GPU consumer o incluso en CPU para pruebas.
- Pipeline de transcripción por lotes en inglés para corpus académicos (por ejemplo, entrevistas o grabaciones de campo), usando `batch_decode` sobre los logits.
- Baseline para ajuste fino en dominios específicos (médico, legal) partiendo de un encoder preentrenado en habla limpia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para los 89,7 M de parámetros (aproximadamente 0,36 GB de pesos) más activaciones; en bf16, alrededor de 0,18 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 sin problema.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `AutoModelForCTC` y `trust_remote_code=True`; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI (el modelo requiere código personalizado y no tiene pesos GGUF).
- Latencia y throughput: no disponibles; el modelo emite una trama cada 20 ms de audio, pero no se publican cifras de RTF ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| labhamlet/speech-jepa-base-asr-100h | 89,7 M | audio 16 kHz, trama cada 20 ms | en | BSD-3-Clause | Hugging Face, código custom |
| facebook/wav2vec2-base-100h | ~95 M | audio 16 kHz | en | MIT (según model card) | Hugging Face, `transformers` nativo |
| facebook/hubert-base-ls960 | ~95 M | audio 16 kHz | en | MIT (según model card) | Hugging Face, `transformers` nativo |
| openai/whisper-small | ~244 M | audio 16 kHz, ventana de 30 s | multilingüe | MIT | Hugging Face, `transformers` nativo |

La comparación de rendimiento WER entre estos modelos no está disponible en la información proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- Solo inglés: no transcribe otros idiomas ni code-switching.
- Salida sin puntuación ni mayúsculas/minúsculas diferenciadas (todo mayúsculas), lo que limita su uso directo en productos finales sin postprocesado.
- Entrenado sobre LibriSpeech, que es habla leída en condiciones relativamente limpias; el rendimiento en audio con ruido, acentos no nativos o habla espontánea puede degradarse notablemente.
- Requiere audio a 16 kHz; otras frecuencias de muestreo producirán transcripciones incorrectas.
- Riesgo de alucinación: como todo modelo CTC, puede emitir caracteres espurios en silencios o ruido, aunque en menor medida que los modelos generativos.
- Sesgos: al entrenarse solo con LibriSpeech, hereda los sesgos demográficos y de dominio de ese corpus (predominantemente hablantes angloparlantes de audiolibros).
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar `modeling_speech_jepa.py` antes de usarlo en producción.
- Licencia BSD-3-Clause: permite uso comercial, pero exige conservar el aviso de copyright y la cláusula de exención de responsabilidad.
- No se documentan cuantizaciones ni recetas de despliegue en servidores de inferencia de alto rendimiento, lo que puede limitar el throughput en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/labhamlet/speech-jepa-base-asr-100h
- Checkpoint de preentrenamiento: https://huggingface.co/labhamlet/speech-jepa-base
- Checkpoint 10 min: https://huggingface.co/labhamlet/speech-jepa-base-asr-10min
- Checkpoint 1 h: https://huggingface.co/labhamlet/speech-jepa-base-asr-1h
- Checkpoint 10 h: https://huggingface.co/labhamlet/speech-jepa-base-asr-10h
- Checkpoint 960 h: https://huggingface.co/labhamlet/speech-jepa-base-asr-960h
- Código y recetas: https://github.com/labhamlet/SpeechJEPA
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
