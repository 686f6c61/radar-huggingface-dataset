# espnet/owsm_v4_clean_esp2_s2t_owsm_v4_medium_1B

## Resumen

OWSM v4 medium (1B) es un modelo de reconocimiento y traducción de voz desarrollado por el equipo de ESPnet. Se trata de un sistema de voz a texto (speech-to-text) entrenado con la receta OWSM v4 sobre el corpus completo OWSM v4, empaquetado con el sistema `esp2_s2t` de ESPnet3. El checkpoint publicado en este repositorio no es un modelo entrenado con la receta `owsm_v4_clean`, sino el checkpoint oficial de OWSM v4, y será sustituido por un modelo entrenado con dicha receta cuando esté disponible.

El modelo resuelve tareas de reconocimiento automático del habla (ASR) y traducción de voz (speech translation), con soporte para fijar el idioma y la tarea mediante prompts. Acepta audio de 16 kHz mono y puede procesar secuencias de más de 30 segundos. La arquitectura combina un encoder E-Branchformer de 18 bloques con un decoder transformer de 18 bloques, con un total aproximado de 1000 millones de parámetros.

Es relevante para desarrolladores que necesitan un sistema ASR/traducción de voz de código abierto integrado en el ecosistema ESPnet, con resultados sólidos en LibriSpeech (WER de 2.16 en test_clean y 4.38 en test_other). El repositorio contiene únicamente configuraciones: los pesos, la configuración y el modelo SentencePiece se descargan desde `espnet/owsm_v4_medium_1B` al cargar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder E-Branchformer (18 bloques) + decoder transformer (18 bloques) |
| Parametros totales | ~1B (1B medium) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de más de 30 segundos (speech_length configurado en 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingüe (se fija con el parámetro `language`, p. ej. `eng`); lista completa no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors / checkpoint ESPnet descargado desde `espnet/owsm_v4_medium_1B` |

## Arquitectura y entrenamiento

El modelo emplea un encoder E-Branchformer con `output_size` de 1024, 16 cabezas de atención, 18 bloques, CGMLP con 4096 unidades lineales y kernel convolucional de 31, entrada `conv2d8` y atención con FlashAttention. El decoder es un transformer de 18 bloques con 16 cabezas y 4096 unidades lineales, también con FlashAttention. El frontend extrae 128 mel-filters con `n_fft` de 512, `win_length` de 400 y `hop_length` de 160, con normalización global MVN y aumento de datos SpecAugment (2 máscaras de frecuencia y 10 máscaras de tiempo).

El entrenamiento se realizó con la receta `egs2/owsm_v4` sobre el corpus completo OWSM v4, con un objetivo combinado CTC/atención (`ctc_weight` de 0.3), tokenizador BPE unigram de 50000 tokens y optimizador AdamW con scheduler PiecewiseLinearWarmupLR. La configuración incluida en el repositorio corresponde a la receta `owsm_v4_clean` y no fue la utilizada para entrenar este checkpoint. No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre el uso de RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) con salida de texto y marcas de tiempo.
- Traducción de voz (speech translation) mediante el parámetro `task` con formato `st_<lang>`.
- Soporte multilingüe mediante el parámetro `language` para fijar el idioma de entrada.
- Procesamiento de audio de 16 kHz mono de más de 30 segundos de duración.
- Generación de transcripciones con símbolos no lingüísticos y tokens de tiempo configurables.
- No se ha documentado soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones y conferencias: el modelo procesa audio de más de 30 segundos y genera transcripciones con marcas de tiempo, adecuado para actas automáticas y subtitulado.
- Subtitulado automático de vídeo: la salida con tokens de tiempo permite alinear los subtítulos con el audio en pipelines de postproducción.
- Traducción de voz en tiempo cuasi-real: fijando `task` como `st_<lang>` se obtiene traducción directa del audio a otro idioma, útil en atención multilingüe.
- Atención al cliente con voz: integrado en un sistema de IVR, transcribe las consultas del usuario para su clasificación y enrutamiento.
- Generación de datos para entrenamiento: transcripciones de alta calidad sobre LibriSpeech y corpus similares para crear datasets etiquetados.
- Investigación en ASR y traducción de voz: base reproducible dentro del ecosistema ESPnet3 para experimentos de comparación y ablación.
- Accesibilidad: transcripción de audio a texto para personas con discapacidad auditiva en entornos con audio en inglés u otros idiomas soportados.

## Benchmarks y rendimiento

| Dataset | CER | TER | WER |
|---|---|---|---|
| test_clean | 0.81 | 2.72 | 2.16 |
| test_other | 1.82 | 5.57 | 4.38 |

Resultados publicados en la model card sobre el corpus de evaluación correspondiente (LibriSpeech test_clean y test_other). No se dispone de comparativas con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; un modelo de ~1B parámetros en fp32 requiere aproximadamente 4 GB solo para pesos, más memoria para activaciones y buffers de audio.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs con 8-16 GB de VRAM en fp16.
- Compatibilidad con GPU de consumo: probable en RTX 3090/4090 y superiores en fp16, aunque no confirmado por el autor.
- Opciones de despliegue: inferencia mediante `espnet3.publication.InferenceModel` (requiere ESPnet3 y el PR #6846); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de comparación con otros modelos en la información proporcionada. Como referencia cualitativa, el modelo pertenece a la familia OWSM v4 de ESPnet, de la que existen variantes de distintos tamaños (small, medium, large), pero no se han incluido sus especificaciones ni resultados en esta ficha.

## Limitaciones y advertencias

- El checkpoint publicado no fue entrenado con la receta `owsm_v4_clean`; la configuración incluida no corresponde al entrenamiento real del modelo.
- El repositorio contiene solo configuraciones; los pesos se descargan desde otro repositorio (`espnet/owsm_v4_medium_1B`), lo que añade una dependencia externa.
- Requiere ESPnet3 y el sistema `esp2_s2t` (PR #6846), lo que limita su uso a ese ecosistema.
- El audio debe ser de 16 kHz y mono; no se documenta soporte para otras frecuencias o canales.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar el repositorio de pesos original.
- Idiomas soportados no documentados de forma exhaustiva; el ejemplo de la model card usa `eng`.
- Riesgo de alucinación y errores en audio con ruido, acentos o dominios alejados del corpus de entrenamiento (LibriSpeech y OWSM v4).
- No se documentan sesgos específicos, pero al ser un modelo entrenado sobre corpus mayoritariamente de habla inglesa, el rendimiento en otros idiomas puede ser desigual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/espnet/owsm_v4_clean_esp2_s2t_owsm_v4_medium_1B
- Checkpoint de pesos original: https://huggingface.co/espnet/owsm_v4_medium_1B
- PR de ESPnet con el sistema esp2_s2t: https://github.com/espnet/espnet/pull/6846
