# kesamot11/wav2vec2-base-10h

## Resumen

wav2vec2-base-10h es un modelo de reconocimiento automático del habla (ASR) desarrollado por el usuario kesamot11. Se trata de un ajuste fino (fine-tuning) del modelo base `facebook/wav2vec2-base` de Meta, entrenado con CTC sobre caracteres utilizando únicamente 10 horas del conjunto etiquetado de Libri-light. El objetivo es demostrar que es posible obtener un sistema ASR funcional con un coste de entrenamiento muy reducido: 4000 pasos que, según el autor, se completaron en 38 minutos sobre una GPU Colab T4.

El modelo resuelve la tarea de transcripción de voz a texto en inglés y resulta relevante como referencia práctica de ajuste eficiente de modelos preentrenados con presupuestos mínimos de datos y cómputo. Con 94,4 millones de parámetros, arquitectura wav2vec2 (transformer convolucional más encoder), se distribuye bajo licencia Apache 2.0 en formato safetensors y es compatible con la librería transformers y con los endpoints de Hugging Face.

La ficha se basa exclusivamente en la información publicada en el repositorio de Hugging Face y en la model card del autor; cualquier dato no disponible se indica como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (CNN feature extractor + transformer encoder), cabeza CTC sobre caracteres |
| Parametros totales | 94.394.013 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada definida por la extraccion de features, no documentada en la model card) |
| Tipos de cuantizacion | no disponible (el repo solo incluye safetensors en precision original) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | facebook/wav2vec2-base |
| Dataset de ajuste | Libri-light, conjunto etiquetado de 10 h (LibriSpeech ASR) |
| Tamano del repo | 0.8 GB |
| Pasos de entrenamiento | 4000 (38 min en Colab T4, segun el autor) |
| Decodificadores incluidos | greedy y beam search 16 con LM de 4-gramas (KenLM) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2 de Facebook: un extractor de características convolucional que procesa la onda de audio a 16 kHz, seguido de un encoder transformer que produce representaciones contextuales, y una cabeza lineal de clasificación CTC sobre un vocabulario de caracteres. No es un modelo MoE ni híbrido; es un transformer encoder estándar con 94,4 millones de parámetros, coherente con el tamaño de `wav2vec2-base`.

El ajuste fino se realizó con CTC sobre caracteres usando las 10 horas etiquetadas de Libri-light (subconjunto de LibriSpeech), durante 4000 pasos. El autor no detalla en la model card la composición exacta del dataset, la tasa de aprendizaje ni si hubo regularización adicional; solo indica el número de pasos y el tiempo de entrenamiento. El vocabulario se distribuye como `vocab.json`, una lista de identificadores a símbolos donde el id 0 corresponde al blank de CTC y `|` actúa como separador de palabras; no es un tokenizer de Hugging Face, por lo que la decodificación debe hacerse con el código del repositorio GitHub del autor.

Como innovación destacable, el repo incluye modelos de lenguaje KenLM de 3-gramas y 4-gramas entrenados sobre 1/10 del corpus LM de LibriSpeech (perplejidad en dev-clean de 225 y 211 respectivamente), que se usan en la decodificación beam search para mejorar el WER. No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Reconocimiento automático del habla en inglés a partir de audio de 16 kHz.
- Transcripción a nivel de carácter con salida CTC y separación de palabras mediante el símbolo `|`.
- Decodificación greedy y decodificación beam search (beam 16) con integración de LM de n-gramas KenLM.
- Ajuste específico sobre vocabulario y estilo de LibriSpeech, orientado a habla leída en inglés.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües (solo inglés).
- No incluye modo thinking, visión ni audio más allá de la transcripción.
- No se documenta soporte de puntuación, diarización ni marcas de tiempo.

## Casos de uso

- Transcripción de audiolibros y corpus de habla leída: el ajuste sobre Libri-light y LibriSpeech hace que el modelo sea adecuado para audio de lectura clara en inglés, con WER de 8,04 % en test-clean usando beam search con LM.
- Prototipado rápido de ASR en investigación: sirve como línea base reproducible para experimentos de ajuste con pocos datos, dado que el autor documenta 4000 pasos y 38 minutos en una T4.
- Evaluación de pipelines de decodificación: al incluir vocabulario, LM de 3-gramas y 4-gramas y código de decodificación, permite comparar decodificación greedy frente a beam search en un entorno controlado.
- Generación de subtítulos para material educativo en inglés: con habla clara y vocabulario estándar, el modelo puede transcribir clases o pódcast educativos, aunque requiere revisión humana por el WER de dos dígitos.
- Benchmark de eficiencia de entrenamiento: útil para comparar estrategias de ajuste con 10 horas de datos frente a modelos entrenados con cientos o miles de horas.
- Docencia y formación en ASR: el tamaño reducido (0,8 GB de repo) y la licencia Apache 2.0 permiten desplegarlo en entornos de aprendizaje y en cuadernos de Colab sin restricciones comerciales.
- Integración en pipelines de transcripción por lotes en inglés: al ser compatible con transformers y endpoints, puede ejecutarse en servicios de inferencia para audio de dominio similar al corpus de entrenamiento.

## Benchmarks y rendimiento

El autor publica resultados de WER sobre LibriSpeech test-clean:

| Modelo | Decodificador | WER test-clean (%) |
|---|---|---|
| kesamot11/wav2vec2-base-10h | greedy | 11,62 |
| kesamot11/wav2vec2-base-10h | beam 16 + LM 4-gramas (alpha 0,75, beta 3) | 8,04 |

No se han publicado resultados en la información disponible para otros conjuntos (test-other, dev-clean, dev-other) ni para otras métricas. Tampoco se ofrecen comparaciones directas con modelos de referencia en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 94,4 millones de parámetros; en fp32 ocupa aproximadamente 0,38 GB de pesos, y en fp16 alrededor de 0,19 GB. La VRAM total dependerá del tamaño del lote de audio y de la longitud de las secuencias.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en fp32; el autor entrenó en una T4 de Colab, por lo que una T4, una RTX 3060 o superiores son adecuadas.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 3060, RTX 4060 y superiores, siempre que se ajuste el tamaño de lote.
- Opciones de despliegue: transformers con `Wav2Vec2ForCTC` y `Wav2Vec2FeatureExtractor`; también es compatible con los endpoints de Hugging Face. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI (estas herramientas están orientadas a modelos de texto y no a wav2vec2).
- Latencia y throughput: no disponibles en la información proporcionada. El tiempo de entrenamiento (38 minutos en T4 para 4000 pasos) no es extrapolable directamente a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | WER test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kesamot11/wav2vec2-base-10h | 94,4 M | audio 16 kHz | 11,62 (greedy) / 8,04 (beam+LM) | Apache 2.0 | Hugging Face |
| facebook/wav2vec2-base-960h | 94,4 M | audio 16 kHz | no disponible en esta ficha (referencia habitual en la literatura, no citada aquí) | Apache 2.0 | Hugging Face |
| facebook/wav2vec2-large-960h | ~317 M | audio 16 kHz | no disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de resultados de WER de los modelos comparables, por lo que no se incluyen cifras que no estén publicadas en la model card. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado solo con 10 horas de audio etiquetado, lo que limita la cobertura de acentos, ruido y dominios distintos al habla leída de LibriSpeech.
- WER de 11,62 % en greedy y 8,04 % con beam search y LM en test-clean; no hay datos publicados para test-other, donde el rendimiento suele degradarse notablemente.
- Solo soporta inglés; no se ha entrenado ni evaluado en otros idiomas.
- El vocabulario es una lista id-símbolo (`vocab.json`), no un tokenizer de Hugging Face; la decodificación requiere el código del repositorio GitHub del autor, lo que añade una dependencia externa.
- No se documentan sesgos específicos, pero al entrenar sobre LibriSpeech (habla leída en inglés) puede tener peor rendimiento con habla espontánea, dialectos no representados o audio con ruido.
- Riesgo de alucinación en el sentido de transcripciones incorrectas o palabras inventadas, especialmente en segmentos con ruido o solapamiento de hablantes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de entrenamiento (LibriSpeech/Libri-light) tienen sus propias condiciones que conviene revisar.
- No se documenta soporte de puntuación, mayúsculas, marcas de tiempo ni diarización.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kesamot11/wav2vec2-base-10h
- Repositorio de decodificadores y código: https://github.com/kesamot11/speech-recognition
- Modelo base: https://huggingface.co/facebook/wav2vec2-base
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/librispeech_asr
