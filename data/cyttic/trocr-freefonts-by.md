# cyttic/trocr-freefonts-BY

## Resumen

trocr-freefonts-BY es un modelo de reconocimiento optico de caracteres (OCR) basado en la arquitectura TrOCR (Transformer encoder-decoder para imagen a texto) y publicado por el usuario cyttic en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo cyttic/exp2-frozen-benyehuda-cont, orientado a la transcripcion de texto impreso en imagenes, presumiblemente con enfasis en tipografias libres (free fonts) y en contenido en hebreo, dado el nombre del modelo base ("benyehuda" hace referencia al Proyecto Ben-Yehuda de textos en hebreo).

El modelo resuelve la tarea de image-text-to-text: recibe una imagen que contiene texto y devuelve la secuencia de caracteres transcrita. Con 299.495.168 parametros (aproximadamente 300 millones), se situa en la gama de OCR especializados que pueden ejecutarse en hardware modesto, lo que lo hace atractivo para pipelines de digitalizacion de documentos, extraccion de texto en lote y procesamiento en entornos con recursos limitados.

Es relevante ahora porque los modelos TrOCR ofrecen una alternativa de codigo abierto y licencia permisiva (MIT) a los servicios OCR propietarios, y este ajuste concreto reporta metricas de error muy bajas en su conjunto de evaluacion (CER de 0,0272 y WER de 0,0795), aunque dichas metricas proceden exclusivamente del autor y no han sido verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR: encoder de vision tipo ViT + decoder transformer autoregresivo) |
| Parametros totales | 299.495.168 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de la longitud maxima de secuencia del decoder, no declarada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion via herramientas externas como bitsandbytes o GPTQ, no documentada por el autor) |
| Idiomas soportados | No disponible (el nombre del modelo base sugiere hebreo, pero no se declara explicitamente) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR, un esquema encoder-decoder en el que un encoder de vision procesa la imagen de entrada y un decoder transformer genera la secuencia de texto de forma autoregresiva. Esta construccion combina las ventajas de los transformers preentrenados en vision con un decoder de lenguaje, lo que permite transcribir lineas de texto sin necesidad de modulos externos de segmentacion o deteccion de caracteres.

El ajuste fino se realizo sobre el modelo base cyttic/exp2-frozen-benyehuda-cont durante 3 epocas, con un total de 46.491 pasos, un learning rate de 2e-05, batch size efectivo de 16 (batch de 8 con 2 pasos de acumulacion de gradientes), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 4.649 pasos de warmup y semilla 42. El autor no documenta la composicion del dataset de entrenamiento ni el numero de tokens o imagenes utilizadas, indicando unicamente "unknown dataset" en la model card. Las versiones de framework empleadas fueron Transformers 5.15.0, PyTorch 2.11.0+cu128, Datasets 5.0.1 y Tokenizers 0.22.2.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes que contienen texto impreso.
- Transcripcion de image-text-to-text en una sola pasada encoder-decoder.
- Entrenado o ajustado con enfasis en tipografias libres (free fonts), lo que sugiere cierta robustez ante variaciones tipograficas.
- Posible soporte de texto en hebreo, inferido del nombre del modelo base (Proyecto Ben-Yehuda), aunque no confirmado en la model card.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo thinking, vision general (mas alla de OCR) ni audio.
- Capacidades multilingues: no disponibles/documentadas.

## Casos de uso

- Digitalizacion masiva de documentos escaneados: el modelo puede procesar lotes de imagenes de paginas o lineas de texto y devolver la transcripcion, con un CER reportado de 0,0272 que resulta adecuado para archivado y busqueda posterior.
- Extraccion de texto en pipelines de ingestion de datos: integrado en un flujo que recorte lineas de texto de PDFs o imagenes y las pase al modelo para obtener texto plano indexable en motores de busqueda o bases de datos vectoriales.
- Procesamiento de documentos historicos o academicos en hebreo: si se confirma el soporte de hebreo, seria util para digitalizar corpus como los del Proyecto Ben-Yehuda, con la ventaja de una licencia MIT que permite uso comercial.
- Automatizacion de facturas y recibos: el modelo puede transcribir lineas de texto de documentos estructurados, aunque requeriria un paso posterior de parsing y validacion, dado que no realiza extraccion de campos.
- OCR en entornos con recursos limitados: con 300 millones de parametros, puede desplegarse en una GPU de consumo (por ejemplo, RTX 3060 o superior) o incluso en CPU para volumenes moderados, lo que lo hace apto para aplicaciones en el borde o en servidores sin aceleradores dedicados.
- Generacion de datasets de texto a partir de imagenes: util para crear corpus etiquetados a partir de material grafico, con la ventaja de que la licencia MIT permite redistribuir los resultados sin restricciones adicionales.
- Preprocesamiento para sistemas de traduccion o analisis de documentos: la transcripcion OCR puede alimentar modelos posteriores de traduccion automatica o de extraccion de informacion, aprovechando la baja tasa de error reportada.

## Benchmarks y rendimiento

El model-index del autor no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), ya que se trata de un modelo OCR y no de un modelo de lenguaje general. Los unicos datos disponibles son las metricas del conjunto de evaluacion reportadas en la model card, que se presentan a continuacion junto con la evolucion del entrenamiento.

| Metrica | Valor final (epoca 3) |
|---|---|
| Loss de evaluacion | 0,5578 |
| CER (Character Error Rate) | 0,0272 |
| WER (Word Error Rate) | 0,0795 |

Evolucion del entrenamiento (seleccion de hitos):

| Paso | Epoca | Validation loss | CER | WER |
|---|---|---|---|---|
| 2.000 | 0,1291 | 1,6681 | 0,1766 | 0,3750 |
| 10.000 | 0,6453 | 1,0046 | 0,0697 | 0,1895 |
| 20.000 | 1,2906 | 0,7490 | 0,0460 | 0,1289 |
| 30.000 | 1,9359 | 0,6222 | 0,0294 | 0,0871 |
| 40.000 | 2,5812 | 0,5760 | 0,0284 | 0,0828 |
| 46.491 | 3,0 | 0,5578 | 0,0272 | 0,0795 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de las metricas anteriores, y estas no han sido contrastadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en precision completa (FP32) para los 299,5 millones de parametros, mas el espacio de activaciones y el encoder de vision; en la practica, entre 2 y 4 GB en funcion del tamano de imagen y del batch.
- En FP16 o BF16, el peso del modelo ocupa alrededor de 600 MB, por lo que cabe holgadamente en cualquier GPU de consumo con 6 GB o mas.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100, H100; el modelo es lo suficientemente pequeno como para que una GPU de consumo sea suficiente para inferencia en produccion.
- Tambien puede ejecutarse en CPU para volumenes moderados, con latencia mayor por imagen.
- Opciones de despliegue: transformers (biblioteca nativa), vLLM (si soporta la arquitectura vision-encoder-decoder), TGI, y exportacion a ONNX para optimizacion. No se documenta soporte de llama.cpp ni Ollama, dado que no es un modelo de lenguaje puro.
- Latencia y throughput estimados: no disponibles; dependeran del hardware, del tamano de imagen y de la longitud de la secuencia generada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER/WER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trocr-freefonts-BY | 299,5 M | No disponible | CER 0,0272 / WER 0,0795 (evaluacion propia) | MIT | Hugging Face |
| microsoft/trocr-base-printed | ~334 M | No disponible | No disponible en esta ficha | MIT | Hugging Face |
| microsoft/trocr-large-printed | ~558 M | No disponible | No disponible en esta ficha | MIT | Hugging Face |
| microsoft/trocr-base-handwritten | ~334 M | No disponible | No disponible en esta ficha | MIT | Hugging Face |

La comparativa se limita a la familia TrOCR de Microsoft, que es la referencia directa de esta arquitectura. No se dispone de datos de rendimiento verificables de esos modelos en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible; la principal diferencia observable es el ajuste especifico de trocr-freefonts-BY a tipografias libres y, presumiblemente, a hebreo.

## Limitaciones y advertencias

- Las metricas de CER y WER proceden exclusivamente del autor y no han sido verificadas de forma independiente; el conjunto de evaluacion no esta documentado.
- El autor no especifica el dataset de entrenamiento ("unknown dataset"), lo que impide evaluar la cobertura tipografica, de idiomas y de dominios.
- Riesgo de alucinacion: como todo modelo generativo autoregresivo, puede producir caracteres o palabras que no aparecen en la imagen, especialmente en imagenes de baja calidad, ruidosas o con tipografias no vistas durante el entrenamiento.
- Limitaciones de contexto: no se declara la longitud maxima de secuencia del decoder, por lo que la transcripcion de lineas muy largas o parrafos completos puede truncarse.
- Limitaciones de idioma: no se declaran los idiomas soportados; el nombre del modelo base sugiere hebreo, pero no hay confirmacion, y el rendimiento en otros idiomas es desconocido.
- No es un modelo de vision general ni de comprension de documentos: no responde preguntas sobre la imagen ni extrae campos estructurados, solo transcribe texto.
- Restricciones de licencia: la licencia MIT permite uso comercial sin restricciones adicionales, pero el modelo base cyttic/exp2-frozen-benyehuda-cont debe verificarse por si tuviera condiciones distintas.
- Para produccion, se recomienda validar el modelo con un conjunto propio representativo del dominio objetivo, dado que las metricas reportadas pueden no generalizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-freefonts-BY
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
