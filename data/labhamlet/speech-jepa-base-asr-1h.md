# labhamlet/speech-jepa-base-asr-1h

## Resumen

Speech-JEPA Base ASR 1h es un modelo de reconocimiento automático de voz (ASR) desarrollado por el usuario labhamlet, resultado del ajuste fino del encoder Speech-JEPA Base para transcripción a nivel de carácter mediante CTC. El modelo parte de un encoder preentrenado de forma autosupervisada (sin etiquetas) sobre 960 horas de LibriSpeech durante 375.000 actualizaciones, y se afina con tan solo 1 hora de audio etiquetado del split Libri-light 1h (286 enunciados). Esto lo convierte en un caso de estudio de aprendizaje con pocos datos etiquetados sobre una representación preentrenada.

Con 89,7 millones de parámetros, el modelo se sitúa en la gama "base" y está pensado para experimentación e investigación más que para producción de alta precisión. Su relevancia actual radica en el enfoque JEPA (Joint Embedding Predictive Architecture) aplicado al audio, una alternativa a los objetivos enmascarados clásicos de wav2vec 2.0 o HuBERT, y en demostrar qué calidad de ASR se alcanza con solo 60 minutos de transcripciones.

El modelo es monolingüe (inglés), opera a 16 kHz y produce una salida CTC con vocabulario de 29 símbolos (26 letras mayúsculas, apóstrofo, delimitador de palabra y blank). Su licencia BSD-3-Clause permite uso comercial y modificación con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (Speech-JEPA) con cabeza CTC (`SpeechJEPAForCTC`) |
| Parámetros totales | 89.674.525 (89,7 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio a 16 kHz; una trama cada 20 ms) |
| Tipos de cuantización | No disponible (pesos en safetensors; compatible con cuantización estándar de PyTorch) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de encoder transformer con atención, heredada del preentrenamiento Speech-JEPA Base. El preentrenamiento se realizó sin etiquetas sobre 960 horas de LibriSpeech a 16 kHz durante 375.000 actualizaciones, con un objetivo de tipo JEPA (predicción en espacio de representaciones latentes). Sobre este encoder se añade una cabeza CTC para clasificación de caracteres.

El ajuste fino se hizo con 1 hora de audio etiquetado (Libri-light 1h, 286 enunciados) durante 13.000 actualizaciones. El transformer permaneció congelado las primeras 10.000 actualizaciones y el encoder de características estuvo siempre congelado. Se usó Adam con betas (0,9, 0,98), learning rate máximo de 3e-4 y esquema tri-stage (10 % warm-up, 40 % constante, 50 % decaimiento), con bf16 en una sola GPU y lotes de hasta 480 s de audio. Se aplicaron máscaras de tiempo (`mask_time_prob=0.065`, tramos de 10 frames, mínimo 2 por enunciado) y de canal (`mask_feature_prob=0.004`, tramos de 64 canales), dropout de 0,1 y LayerDrop de 0,05. La selección del checkpoint se basó en el menor WER greedy en dev-other.

## Capacidades

- Reconocimiento automático de voz en inglés con salida a nivel de carácter mediante CTC.
- Transcripción de audio muestreado a 16 kHz con normalización por enunciado.
- Procesamiento por lotes con `padding=True`; el `attention_mask` garantiza que un enunciado se transcriba igual en lote que de forma aislada, y las tramas de relleno se decodifican como blank.
- Vocabulario de salida de 29 símbolos: 26 letras mayúsculas, apóstrofo, delimitador de palabra (`|`) y blank CTC (`<pad>`, índice 0).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (sin visión, sin audio de entrada más allá de la transcripción, sin texto generativo libre).
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Investigación en aprendizaje autosupervisado de audio: sirve como referencia para comparar objetivos JEPA frente a wav2vec 2.0 o HuBERT en regímenes de pocos datos etiquetados, dado que se publican checkpoints con 10 min, 1 h, 10 h, 100 h y 960 h de datos.
- Prototipado rápido de ASR en inglés: con 89,7 M de parámetros y 0,4 GB de repo, se puede desplegar en una GPU modesta para validar pipelines de transcripción antes de invertir en modelos mayores.
- Transcripción de audio de baja latencia en entornos con recursos limitados: la salida de una trama cada 20 ms y el tamaño reducido permiten inferencia en CPU o GPU de gama baja para aplicaciones de dictado o subtitulado no crítico.
- Evaluación de robustez con datos escasos: útil para estudiar cómo degrada el WER al reducir horas de etiquetado, gracias a la familia de checkpoints publicada con distintos volúmenes de datos.
- Generación de transcripciones aproximadas para etiquetado asistido: puede preanotar audio en inglés que luego se revise manualmente, aceptando un WER mayor que el de modelos entrenados con cientos de horas.
- Docencia y experimentación con CTC: el vocabulario de caracteres y la configuración de ajuste fino documentada (`finetuning_config.json`) facilitan reproducir el entrenamiento y estudiar el efecto de las máscaras de tiempo y canal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la selección del checkpoint se hizo por el menor WER greedy en dev-other, pero no se proporcionan los valores numéricos de WER ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 89,7 M de parámetros; en la práctica, unos 0,4-0,6 GB incluyendo activaciones para audio corto, y algo más para lotes largos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 o H100 sin problema, aunque el modelo no aprovecha el potencial de las GPU de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para audio de duración moderada.
- Opciones de despliegue: `transformers` con `AutoModelForCTC` y `trust_remote_code=True` (requerido por el código personalizado); compatible potencialmente con ONNX Runtime o TorchScript tras exportación, aunque no se documenta.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Speech-JEPA Base ASR 1h (este) | 89,7 M | Audio 16 kHz, trama cada 20 ms | Inglés | BSD-3-Clause | Hugging Face |
| wav2vec 2.0 Base | ~95 M | Audio 16 kHz | Inglés (y multilingüe en variantes) | MIT / Apache-2.0 según checkpoint | Hugging Face, torchaudio |
| HuBERT Base | ~95 M | Audio 16 kHz | Inglés | MIT | Hugging Face |
| Whisper Small | ~244 M | Audio 16 kHz, ventana de 30 s | Multilingüe | MIT | Hugging Face, OpenAI |

La comparación con wav2vec 2.0 Base y HuBERT Base es la más directa por tamaño y tarea; sin embargo, no se dispone de cifras de WER de este modelo para comparar rendimiento numérico. Whisper Small es mayor y multilingüe, por lo que no es estrictamente comparable en régimen de pocos datos.

## Limitaciones y advertencias

- Entrenado únicamente con 1 hora de audio etiquetado: el WER esperado es notablemente superior al de modelos afinados con cientos o miles de horas.
- Monolingüe (inglés); no transcribe otros idiomas.
- Requiere audio a 16 kHz; otra frecuencia de muestreo producirá transcripciones incorrectas.
- La salida es en mayúsculas y sin puntuación más allá del delimitador de palabra; no genera texto con formato natural.
- Riesgo de alucinación y errores en palabras poco frecuentes, nombres propios y audio con ruido o acento marcado, dado el limitado conjunto de ajuste.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene revisar `modeling_speech_jepa.py` antes de usarlo en producción.
- La licencia BSD-3-Clause permite uso comercial, pero exige conservar el aviso de copyright y la cláusula de exención de responsabilidad.
- No se han publicado métricas de sesgo ni evaluaciones de equidad; el modelo puede heredar sesgos de LibriSpeech (audio de lectura en inglés relativamente limpio).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/labhamlet/speech-jepa-base-asr-1h
- Modelo base preentrenado: https://huggingface.co/labhamlet/speech-jepa-base
- Checkpoint 10 min: https://huggingface.co/labhamlet/speech-jepa-base-asr-10min
- Checkpoint 10 h: https://huggingface.co/labhamlet/speech-jepa-base-asr-10h
- Checkpoint 100 h: https://huggingface.co/labhamlet/speech-jepa-base-asr-100h
- Checkpoint 960 h: https://huggingface.co/labhamlet/speech-jepa-base-asr-960h
- Código y recetas: https://github.com/labhamlet/SpeechJEPA
- Dataset de preentrenamiento y ajuste: https://huggingface.co/datasets/openslr/librispeech_asr
