# labhamlet/speech-jepa-base-asr-10min

## Resumen

Speech-JEPA Base es un modelo de reconocimiento automático del habla (ASR) desarrollado por el usuario labhamlet, construido sobre la arquitectura Speech-JEPA, un enfoque de aprendizaje auto-supervisado inspirado en las Joint Embedding Predictive Architectures (JEPA). El modelo parte de un encoder preentrenado sin etiquetas sobre 960 horas de LibriSpeech a 16 kHz durante 375.000 actualizaciones, y esta versión concreta se ha afinado para CTC a nivel de carácter con tan solo 10 minutos de audio etiquetado (48 enunciados del split Libri-light `1h/0`).

La relevancia principal del modelo radica en su eficiencia en régimen de pocos datos: demuestra que un encoder auto-supervisado puede adaptarse a ASR con una cantidad mínima de supervisión, lo que resulta útil para idiomas o dominios con pocos recursos. Con 89,7 millones de parámetros y un tamaño de repositorio de 0,4 GB, es un modelo compacto orientado a experimentación e investigación más que a producción a gran escala.

El modelo forma parte de una familia de checkpoints afinados con distintos volúmenes de datos (10 min, 1 h, 10 h, 100 h y 960 h), lo que permite comparar directamente el efecto del tamaño del conjunto etiquetado sobre el rendimiento final. La licencia BSD-3-Clause facilita su reutilización y modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Speech-JEPA (encoder auto-supervisado tipo JEPA) con cabeza CTC a nivel de carácter |
| Parametros totales | 89.674.525 (89,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio a 16 kHz; una trama cada 20 ms) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | en (inglés) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors, con código de modelado propio (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Speech-JEPA, un esquema de aprendizaje auto-supervisado por predicción en el espacio de representaciones (JEPA) aplicado a audio de voz. El encoder se preentrenó sin etiquetas sobre LibriSpeech (960 h, 375.000 actualizaciones) a 16 kHz. Sobre ese encoder se añade una cabeza CTC a nivel de carácter y se afina de forma supervisada.

El afinamiento de esta versión utilizó el split Libri-light 10 min (48 enunciados) durante 13.000 actualizaciones, con el transformer congelado durante las primeras 10.000 y el encoder de características siempre congelado. Se empleó el optimizador Adam con betas (0,9, 0,98), learning rate pico de 0,0001 y un schedule tri-stage (10 % warm-up, 40 % constante, 50 % decay), en una sola GPU con precisión mixta bf16 y lotes de hasta 480 s de audio. Se aplicó enmascaramiento temporal (`mask_time_prob=0.065`, spans de 10 tramas) y de canales (`mask_feature_prob=0.004`, spans de 64 canales), dropout de 0,1 antes de la cabeza CTC y LayerDrop de 0,05. La selección del checkpoint se hizo por menor WER greedy en dev-other.

Un detalle técnico relevante es el vocabulario de salida: 26 letras mayúsculas, el apóstrofo, `|` como frontera de palabra y `<pad>` (índice 0) como blank de CTC. El procesador es un `Wav2Vec2Processor` con normalización por enunciado y tokenizador CTC de caracteres.

## Capacidades

- Reconocimiento automático del habla en inglés a nivel de carácter mediante CTC.
- Transcripción de audio muestreado a 16 kHz, con una trama de salida cada 20 ms.
- Procesamiento por lotes con `padding=True`; las tramas de padding se decodifican como blank, por lo que la transcripción es idéntica a la individual.
- Aprendizaje eficiente con pocos datos: adaptación a ASR con solo 10 minutos de audio etiquetado.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües (solo inglés).
- No incluye modo thinking, visión ni audio generativo; es exclusivamente un modelo de transcripción.

## Casos de uso

- Investigación en aprendizaje auto-supervisado para voz: sirve como punto de comparación de la familia de checkpoints (10 min, 1 h, 10 h, 100 h, 960 h) para medir el impacto del volumen de datos etiquetados en el WER.
- Prototipado rápido de ASR en inglés: al requerir solo 10 minutos de etiquetas para el afinamiento, permite validar pipelines de transcripción en dominios nuevos con un coste de anotación mínimo.
- Experimentos de adaptación a dominio con pocos datos: se puede afinar sobre un corpus pequeño específico (por ejemplo, un acento o una jerga concreta) y evaluar la ganancia frente al modelo base.
- Docencia y reproducción de resultados: el repositorio incluye `finetuning_config.json` y recetas en GitHub, lo que facilita replicar el entrenamiento en una sola GPU.
- Evaluación de arquitecturas JEPA frente a wav2vec 2.0 o HuBERT en tareas de ASR de baja supervisión.
- Transcripción offline de audio limpio en inglés en entornos de laboratorio o demos, dado el reducido tamaño del modelo (0,4 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que la selección del checkpoint se basó en el menor WER greedy en dev-other, pero no se proporcionan cifras concretas de WER ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 89,7 M de parámetros; en bf16 aproximadamente 180 MB de pesos más activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para audio corto.
- Cabe en GPU de consumo: sí, en GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: `transformers` con `AutoModelForCTC` y `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| labhamlet/speech-jepa-base-asr-10min | 89,7 M | no disponible | en | BSD-3-Clause | Hugging Face |
| labhamlet/speech-jepa-base-asr-960h | no disponible | no disponible | en | BSD-3-Clause | Hugging Face |
| wav2vec 2.0 Base | ~95 M | no disponible | en (multilingüe en variantes) | MIT / Apache-2.0 (según checkpoint) | Hugging Face |
| HuBERT Base | ~95 M | no disponible | en | MIT | Hugging Face |

La comparación numérica de rendimiento (WER) no está disponible en la información proporcionada. La diferencia principal frente a wav2vec 2.0 y HuBERT Base es el objetivo de preentrenamiento (JEPA frente a predicción contrastiva o de clusters) y el régimen de supervisión mínima (10 minutos frente a cientos de horas en los checkpoints estándar).

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado en otros idiomas.
- El conjunto de afinamiento es muy reducido (48 enunciados), por lo que el WER esperado será notablemente superior al de modelos afinados con cientos de horas.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos no representados en LibriSpeech o habla espontánea.
- Requiere audio a 16 kHz; otras frecuencias de muestreo pueden degradar el rendimiento.
- El vocabulario de salida es limitado (mayúsculas, apóstrofo y frontera de palabra), sin puntuación ni dígitos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene revisar `modeling_speech_jepa.py` antes de usarlo en producción.
- La licencia BSD-3-Clause permite uso comercial, pero no se ofrecen garantías ni soporte.
- No apto para producción de alta precisión sin un afinamiento adicional con datos etiquetados representativos del dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/labhamlet/speech-jepa-base-asr-10min
- Modelo base preentrenado: https://huggingface.co/labhamlet/speech-jepa-base
- Checkpoint 1 h: https://huggingface.co/labhamlet/speech-jepa-base-asr-1h
- Checkpoint 10 h: https://huggingface.co/labhamlet/speech-jepa-base-asr-10h
- Checkpoint 100 h: https://huggingface.co/labhamlet/speech-jepa-base-asr-100h
- Checkpoint 960 h: https://huggingface.co/labhamlet/speech-jepa-base-asr-960h
- Código y recetas: https://github.com/labhamlet/SpeechJEPA
- Dataset de preentrenamiento y afinamiento: https://huggingface.co/datasets/openslr/librispeech_asr
