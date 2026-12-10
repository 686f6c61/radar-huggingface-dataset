# jssaluja/fb-mms-1b-punjabi-ccer-train-116393-epochs-15-test-1569

## Resumen

Este modelo es un ajuste fino de `facebook/mms-1b-all` para reconocimiento automatico del habla (ASR) en punyabi. Lo publica el usuario `jssaluja` en Hugging Face y parte del modelo multilingue masivo de Meta, que cubre mas de 1100 idiomas mediante adaptadores especificos por lengua. El ajuste se ha realizado sobre un corpus privado de audio en punyabi, por lo que el modelo resultante esta especializado en esa lengua y no conserva necesariamente el comportamiento multilingue del modelo base.

El modelo resuelve la transcripcion de audio a texto en punyabi con un rendimiento declarado de WER 0,3195 y CER 0,0798 sobre el conjunto de evaluacion del autor. Es relevante porque el punyabi (codigo ISO `pan`) es una lengua con recursos limitados en comparacion con el ingles o el castellano, y los ajustes finos sobre MMS permiten obtener transcripciones utiles sin entrenar desde cero. El modelo tiene 964,7 millones de parametros y se distribuye en formato safetensors dentro de un repositorio de 3,9 GB.

El contexto de uso es limitado: la model card esta generada automaticamente y no documenta la composicion del dataset, el origen del audio ni las condiciones de evaluacion. La licencia `cc-by-nc-4.0` restringe el uso comercial, lo que condiciona su adopcion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (familia MMS, con adaptadores por idioma en el modelo base) |
| Parametros totales | 964.734.403 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada tipica de wav2vec2 de 30 s en el modelo base) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; safetensors en fp32/fp16) |
| Idiomas soportados | punyabi (`pan`) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors (repositorio de 3,9 GB) |

## Arquitectura y entrenamiento

El modelo base `facebook/mms-1b-all` es un sistema MMS (Massively Multilingual Speech) construido sobre wav2vec2, un transformer convolucional auto-supervisado que procesa la forma de onda directamente y produce representaciones acusticas. MMS incorpora adaptadores de idioma que permiten cambiar de lengua sin recargar los pesos completos, lo que hace viable el ajuste fino por lengua con un coste reducido. El ajuste publicado aqui parte de ese modelo y se ha entrenado con el `Trainer` de Transformers sobre audio privado en punyabi.

El entrenamiento se ha realizado durante 15 epocas con `learning_rate` 0,001, `train_batch_size` 16, `eval_batch_size` 8, semilla 42, optimizador AdamW (`betas=(0.9, 0.999)`, `epsilon=1e-08`), scheduler lineal y precision mixta nativa (AMP). El autor no documenta el numero de tokens de audio, la duracion total del corpus, la composicion del dataset ni si hubo aumentacion de datos o normalizacion de texto. Las versiones de framework declaradas son Transformers 4.51.3, PyTorch 2.11.0+cu130, Datasets 5.0.0 y Tokenizers 0.21.4.

## Capacidades

- Reconocimiento automatico del habla en punyabi: transcripcion de audio a texto en escritura gurmuji.
- Salida con metricas de evaluacion de calidad de transcripcion (WER, WIL, MER, CER, NCER, CCER) reportadas por el autor.
- Inferencia mediante `pipeline("automatic-speech-recognition")` de Transformers, con compatibilidad con endpoints de Hugging Face.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta flujos de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al punyabi en este ajuste; el modelo base era multilingue, pero el ajuste fino sobreescribe ese comportamiento.
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio en tiempo real documentado.

## Casos de uso

- Transcripcion de reuniones y entrevistas en punyabi: el modelo convierte grabaciones de audio en texto para su posterior analisis o archivo, aprovechando el ajuste especifico sobre la lengua. Es adecuado para entornos de investigacion social o periodismo donde se trabaja con fuentes orales.
- Subtitulado de contenido audiovisual en punyabi: integrado en un pipeline de postproduccion, permite generar subtitulos automaticos que despues se revisan manualmente. El CER de 0,0798 indica una tasa de error a nivel de caracter relativamente baja, util para una primera pasada.
- Archivado y busqueda de material de archivo sonoro: transcripcion masiva de fondos de audio en punyabi para indexacion y busqueda por texto, con revision humana posterior.
- Investigacion linguistica y corpus: generacion de transcripciones para estudios de fonetica, morfologia o sociolinguistica del punyabi, siempre con validacion por anotadores.
- Prototipos de asistentes de voz en punyabi: uso como componente ASR en un sistema de dictado o de comandos de voz, en fase de prototipo y sin fines comerciales por la licencia.
- Evaluacion comparativa de ASR en lenguas de bajos recursos: sirve como referencia de ajuste fino sobre MMS para comparar con otros adaptadores o con modelos multilingues genericos.
- Accesibilidad: transcripcion automatica de contenido en punyabi para personas con discapacidad auditiva, con supervision humana para corregir errores.

## Benchmarks y rendimiento

El autor declara los siguientes resultados en el conjunto de evaluacion (epoca 15):

| Metrica | Valor |
|---|---|
| Loss | 0,2463 |
| WER | 0,3195 |
| WIL | 0,5100 |
| MER | 0,3139 |
| CER | 0,0798 |
| NCER | 0,0317 |
| CCER | 0,0862 |

Evolucion del WER y del CER a lo largo del entrenamiento:

| Epoca | WER | CER | Validation loss |
|---|---|---|---|
| 1 | 0,4436 | 0,1145 | 0,3569 |
| 5 | 0,3504 | 0,0886 | 0,2713 |
| 10 | 0,3295 | 0,0828 | 0,2590 |
| 12 | 0,3214 | 0,0805 | 0,2469 |
| 15 | 0,3195 | 0,0798 | 0,2463 |

No se han publicado comparaciones con otros modelos en la informacion disponible. El `model-index` de la model card no incluye resultados estructurados.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,9 GB solo para pesos, mas activaciones y buffers de audio; en la practica, entre 5 y 6 GB.
- VRAM estimada en fp16: aproximadamente 2 GB para pesos, con un total de 3 a 4 GB incluyendo overhead.
- GPU recomendadas: A100, H100 o L40S para procesamiento por lotes a gran escala; RTX 4090, RTX 3090 o RTX A6000 para inferencia de un solo flujo.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 2070 y superiores) en fp16.
- Opciones de despliegue: `transformers` con `pipeline("automatic-speech-recognition")`, TGI (si se convierte a un formato compatible), endpoints de Hugging Face, y `onnxruntime` tras exportacion. No se documenta soporte directo en llama.cpp u Ollama, que estan orientados a modelos de texto.
- Latencia y throughput: no disponibles. No se han publicado mediciones de RTF (real-time factor) ni de throughput por GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jssaluja/fb-mms-1b-punjabi-ccer-train-116393-epochs-15-test-1569 | 964,7 M | punyabi | 0,3195 | cc-by-nc-4.0 | Hugging Face |
| facebook/mms-1b-all | ~1 B | mas de 1100 | no disponible por idioma en esta ficha | CC-BY-NC 4.0 | Hugging Face |
| whisper-large-v3 | 1,55 B | ~99 | no disponible para punyabi en esta ficha | Apache 2.0 (pesos) | Hugging Face, OpenAI |
| wav2vec2-large-xlsr-53 | 317 M | 53 (multilingue) | no disponible para punyabi en esta ficha | Apache 2.0 | Hugging Face |

La comparacion directa con Whisper o XLSR-53 en punyabi no esta documentada en la informacion disponible; los valores de WER de esos modelos para esta lengua no se han verificado. La principal ventaja del modelo aqui descrito frente a alternativas genericas es el ajuste especifico sobre punyabi; su principal desventaja es la licencia no comercial y la falta de documentacion sobre el dataset.

## Limitaciones y advertencias

- Licencia `cc-by-nc-4.0`: prohibido el uso comercial sin autorizacion expresa del autor.
- Dataset de entrenamiento privado y no documentado: no se conoce la procedencia del audio, la duracion total, la distribucion de hablantes ni las condiciones de grabacion, lo que impide evaluar sesgos.
- Model card generada automaticamente: las secciones de descripcion, usos previstos y datos de entrenamiento estan sin completar ("More information needed").
- Riesgo de alucinacion y de transcripciones incorrectas: un WER de 0,3195 implica que aproximadamente una de cada tres palabras se transcribe mal en el conjunto de evaluacion; en dominios distintos al de entrenamiento el error puede ser mayor.
- Posibles sesgos de acento, genero, edad y registro: al no documentarse la composicion del corpus, no se puede descartar un sesgo hacia determinados hablantes o variantes dialectales del punyabi.
- Limitacion de idioma: el ajuste esta pensado solo para punyabi; no debe esperarse un comportamiento correcto en otras lenguas aunque el modelo base fuera multilingue.
- Sin soporte documentado de cuantizacion ni de despliegue en llama.cpp u Ollama: la integracion en produccion requiere validacion propia.
- Sin informacion sobre normalizacion de texto, puntuacion ni manejo de numeros en la salida.
- Sin datos de latencia, throughput ni consumo de memoria publicados por el autor.
- Fecha de creacion y actualizacion del repositorio (septiembre y octubre de 2026) posteriores a las versiones de framework declaradas, lo que sugiere posibles inconsistencias en la metadata.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/fb-mms-1b-punjabi-ccer-train-116393-epochs-15-test-1569
- Modelo base: https://huggingface.co/facebook/mms-1b-all
- Paper de MMS (Meta): https://arxiv.org/abs/2305.13516
- Repositorio de MMS en GitHub: https://github.com/facebookresearch/fairseq/tree/main/examples/mms
- Documentacion de wav2vec2 en Transformers: https://huggingface.co/docs/transformers/model_doc/wav2vec2
- Paper de wav2vec 2.0: https://arxiv.org/abs/2006.11477
