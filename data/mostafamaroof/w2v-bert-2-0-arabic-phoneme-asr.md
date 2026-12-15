# MostafaMaroof/w2v-bert-2.0-arabic-phoneme-asr

## Resumen

El modelo `MostafaMaroof/w2v-bert-2.0-arabic-phoneme-asr` es un sistema de reconocimiento automático del habla (ASR) especializado en la transcripción fonémica de árabe, desarrollado por el usuario MostafaMaroof. A diferencia de un ASR convencional que devuelve texto en árabe, este modelo produce una secuencia de fonemas (estilo Halabi) que representa los sonidos escuchados en la grabación. Está construido sobre el encoder `facebook/w2v-bert-2.0` (580 millones de parámetros, preentrenado con 4,5 millones de horas de audio) al que se le ha añadido una cabeza CTC nueva.

El modelo está orientado a árabe estándar moderno y recitación coránica, y resulta relevante para tareas de verificación de pronunciación, evaluación de lectura o anotación fonética automática. Es el sucesor de `MostafaMaroof/wav2vec2-arabic-phoneme-asr` (v3), con el que comparte conjunto de fonemas, datos de entrenamiento y evaluación, pero con un encoder de mayor capacidad. En el conjunto principal de evaluación (`iqra_dev`, 2.588 clips) reduce el error fonémico (PER) del 9,33 % al 5,23 % respecto a la versión anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-BERT (encoder de audio con atención por bloques) + cabeza CTC |
| Parametros totales | 580.575.120 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio limitada por el encoder; en entrenamiento se descartaron clips de más de 20 segundos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Árabe (`ar`): árabe estándar moderno y recitación coránica |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,3 GB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `facebook/w2v-bert-2.0`, un encoder de 580 millones de parámetros preentrenado con 4,5 millones de horas de audio, y le añade una nueva cabeza de clasificación CTC para emitir secuencias de fonemas. El preprocesado y la tokenización se gestionan con `Wav2Vec2BertProcessor`, y la inferencia se realiza con `Wav2Vec2BertForCTC`. La salida es una secuencia de fonemas en estilo Halabi, no texto árabe.

El ajuste fino se realizó sobre 69.792 clips (79,5 horas) procedentes de `tunis-ai/arabic_speech_corpus` (split de entrenamiento) e `IqraEval/Iqra_train`. Se eliminaron 3.353 clips de Iqra_train cuyo transcript no coincidía con el audio y se descartaron los clips de más de 20 segundos. El entrenamiento duró 14.866 pasos, con aproximadamente 2 minutos de audio por paso, tasa de aprendizaje 5e-5 con warmup y decaimiento lineal hasta cero, y un tiempo total de 10,8 horas. Como aumentación de datos se aplicaron perturbación de velocidad, ruido ligero y máscaras temporales de SpecAugment.

## Capacidades

- Reconocimiento de fonemas en árabe a partir de audio de 16 kHz mono.
- Transcripción fonémica orientada a verificación de pronunciación, no a transcripción ortográfica.
- Soporte de árabe estándar moderno y recitación coránica.
- Inferencia por lotes con clips de distinta duración mediante `return_attention_mask=True` y recorte a la longitud de salida del extractor de características.
- Salida CTC que requiere lectura token a token para separar fonemas correctamente (`batch_decode` los une sin espacios).
- No dispone de tool calling, modo de razonamiento, visión, audio generativo ni capacidades de agente.

## Casos de uso

- Verificación de pronunciación en aprendizaje de árabe: el modelo convierte la lectura del estudiante en una secuencia de fonemas que puede compararse con la secuencia de referencia para señalar errores concretos (por ejemplo, vocales cortas mal vocalizadas).
- Evaluación automática de recitación coránica: dado que está entrenado con `Iqra_train` y produce fonemas en estilo Halabi, permite comprobar la corrección fonética de la recitación sin depender de transcripción ortográfica.
- Anotación fonética de corpus de habla: procesar grabaciones de árabe estándar para generar alineaciones fonémicas que sirvan como etiquetas en entrenamientos posteriores o en estudios lingüísticos.
- Sistemas de feedback en tiempo casi real para escuelas o academias: con clips cortos (hasta 20 segundos) y un encoder de 580M, puede integrarse en un servicio que devuelva la secuencia de fonemas detectados al alumno.
- Investigación en ASR de bajo recurso: el modelo sirve como línea base fonémica para comparar encoder más ligeros (wav2vec2) frente a w2v-bert en árabe.
- Control de calidad de locuciones: detectar inserciones, omisiones o sustituciones de fonemas en grabaciones de estudio (el conjunto `asc_test`, con audio de calidad de estudio, obtiene un PER del 2,65 %).

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son de PER (porcentaje de fonemas erróneos, menor es mejor), comparando con el modelo anterior `wav2vec2-arabic-phoneme-asr` (v3) evaluado con el mismo código y los mismos clips:

| Conjunto de test | Clips | v3 (wav2vec2) | Este modelo |
|---|---|---|---|
| `iqra_dev` | 2.588 | 9,33 % | 5,23 % |
| `asc_test` | 95 | 3,41 % | 2,65 % |

Notas de la model card: `iqra_dev` es el test principal y sus transcripciones se generaron automáticamente, por lo que parte del error contabilizado corresponde a errores del propio transcript. `asc_test` corresponde al split de test de Arabic Speech Corpus, con audio de calidad de estudio y clips de hasta 20 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 2,3 GB solo de pesos, más activaciones; en la práctica, entre 3 y 4 GB para clips cortos.
- En fp16/bf16 los pesos ocupan aproximadamente 1,2 GB, con un consumo total estimado de 2 a 3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16; A100, H100 o RTX 4090 son adecuadas para procesar lotes grandes.
- Cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070 o superiores; en GPUs de 4 GB puede funcionar con clips cortos y fp16.
- Opciones de despliegue: `transformers` (`Wav2Vec2BertForCTC`), y en general cualquier runtime que cargue safetensors; no se documentan recetas específicas para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto / audio | Licencia | PER en `iqra_dev` |
|---|---|---|---|---|---|
| `MostafaMaroof/w2v-bert-2.0-arabic-phoneme-asr` (este) | 580,6 M | ASR fonémico árabe | clips de hasta 20 s en entrenamiento | Apache 2.0 | 5,23 % |
| `MostafaMaroof/wav2vec2-arabic-phoneme-asr` (v3) | no disponible | ASR fonémico árabe | no disponible | no disponible | 9,33 % |
| `facebook/w2v-bert-2.0` | 580 M | encoder de audio multilingüe preentrenado | no disponible | no disponible en la información | no aplica (no es ASR fonémico) |

No se dispone de comparativas con otros modelos de ASR fonémico árabe en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre árabe estándar moderno y recitación coránica; los dialectos y el habla coloquial no están soportados.
- La mayoría de los errores restantes corresponden a vocales cortas (fatha, kasra, damma), lo que limita su fiabilidad en tareas que dependan de la vocalización exacta.
- La salida es una secuencia de fonemas en estilo Halabi, no texto árabe; no debe usarse como transcriptor ortográfico.
- `processor.batch_decode` une los fonemas sin espacios; es obligatorio leer la salida token a token para obtener la secuencia correcta.
- En inferencia por lotes con clips de distinta duración hay que pasar `return_attention_mask=True` y recortar cada salida a `model._get_feat_extract_output_lengths(attention_mask.sum(-1))`.
- Parte de las transcripciones de `iqra_dev` se generaron automáticamente, por lo que el PER reportado mezcla errores del modelo con errores del transcript.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia antes de desplegar en producción.
- Al ser un modelo de autor individual con 0 descargas y 0 likes en el Hub, no hay evidencia de uso en producción ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MostafaMaroof/w2v-bert-2.0-arabic-phoneme-asr
- Modelo anterior (v3): https://huggingface.co/MostafaMaroof/wav2vec2-arabic-phoneme-asr
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Dataset `tunis-ai/arabic_speech_corpus`: https://huggingface.co/datasets/tunis-ai/arabic_speech_corpus
- Dataset `IqraEval/Iqra_train`: https://huggingface.co/datasets/IqraEval/Iqra_train
