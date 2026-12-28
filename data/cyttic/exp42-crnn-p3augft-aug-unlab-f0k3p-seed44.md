# cyttic/exp42-crnn-p3augft-aug-unlab-f0k3p-seed44

## Resumen

`exp42-crnn-p3augft-aug-unlab-f0k3p-seed44` es un modelo de reconocimiento optico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con salida CTC, publicado por `cyttic` en Hugging Face. Forma parte del proyecto experimental "Pinkas pilot" (exp42) y corresponde a la ejecucion `letters_f0_ft_s44`, un ajuste fino (finetune) de la variante `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k-seed44` con semilla 44.

El modelo esta especializado en la lectura de lineas de manuscritos historicos del corpus Pinkas (dataset de Rabaev, Kurar Barakat y El-Sana, Zenodo 2019), un conjunto de registros comunitarios judios escritos en alfabeto hebreo. Resuelve el problema de transcribir lineas completas de escritura manuscrita antigua, entrenando con 108 lineas reales de 3 paginas de adaptacion y aumentacion de datos activada durante el entrenamiento.

Es relevante ahora para desarrolladores e investigadores que trabajan en digitalizacion de archivos historicos y reconocimiento de escritura hebrea manuscrita, ya que el repo incluye los pesos (`model.safetensors`), predicciones de desarrollo (`dev_predictions.tsv`), resultados (`results.json`) y el log de entrenamiento. Los resultados reportados en el conjunto de desarrollo (3 paginas, 108 lineas, contraste realzado, decodificacion greedy) son CER 0,1360 y WER 0,4567.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR a nivel de linea, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos en alfabeto hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN CTC reader: una red convolucional que extrae caracteristicas visuales de la linea de texto y una componente recurrente que modela la secuencia, con funcion de perdida CTC para alinear la transcripcion sin necesidad de segmentacion a nivel de caracter. El modelo parte de un checkpoint previamente entrenado (`exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k-seed44`) y se ajusta en una fase de finetune sobre 108 lineas reales de 3 paginas de adaptacion del corpus Pinkas, con semilla 44.

El entrenamiento emplea aumentacion de datos activada (modulo `exp42_pinkas/pinkas_augment.py`), con un pliegue de rotacion A1 en el pliegue 0. Se excluyen de entrenamiento las paginas de retencion `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. La evaluacion se realiza sobre 3 paginas de desarrollo (108 lineas) con realce de contraste y decodificacion greedy. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion detallada del dataset, ni si hubo RLHF/DPO (no aplicables a un modelo OCR).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea mediante decodificacion CTC.
- Lectura de manuscritos historicos en alfabeto hebreo procedentes del corpus Pinkas.
- Transcripcion de lineas con contraste realzado (configuracion evaluada en desarrollo).
- Procesamiento de escritura historica con variabilidad de estilo capturada mediante aumentacion de datos (rotacion, entre otros).
- Ajuste fino sobre dominios concretos a partir del checkpoint preentrenado del proyecto exp42.
- No soporta tool calling, agentes, multi-step reasoning ni capacidades de vision general fuera del OCR de lineas.
- Soporte multilingue: no disponible (especializado en el dominio Pinkas).

## Casos de uso

- Digitalizacion de archivos comunitarios judios: el modelo transcribe lineas de registros historicos del corpus Pinkas, permitiendo convertir imagenes de paginas en texto indexable para busqueda y preservacion.
- Investigacion genealogica: al leer los registros de nacimientos, matrimonios y defunciones de los Pinkas, el modelo facilita la extraccion de nombres y fechas para bases de datos de historia familiar.
- Proyectos de humanidades digitales: sirve como componente de transcripcion con CER 0,1360 en desarrollo, util como punto de partida para pipelines que requieran revision humana posterior.
- Ajuste fino sobre nuevas paginas: al ser un checkpoint de finetune con semilla fija (44), permite reproducir experimentos o adaptarlo a otras paginas del mismo corpus.
- Evaluacion academica de reconocimiento de escritura hebrea: el repo incluye `results.json` y `dev_predictions.tsv`, lo que facilita comparar metricas (CER/WER) frente a otros sistemas.
- Integracion en visores de archivo: un visor puede ejecutar el modelo sobre recortes de linea para ofrecer transcripcion asistida al historiador mientras navega el documento.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1360 | Dev (3 paginas, 108 lineas, contraste realzado, greedy) |
| WER | 0,4567 | Dev (3 paginas, 108 lineas, contraste realzado, greedy) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y estos no serian aplicables a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 5,33 millones de parametros el modelo es muy pequeno y cabe con holgura en cualquier GPU consumer, incluso en CPU.
- GPU recomendadas: no disponibles; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es sobrada para un modelo de este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna y en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: no se especifican en la informacion; al estar en formato safetensors, es desplegable con frameworks de inferencia PyTorch. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI (habitualmente no aplicables a modelos OCR CRNN).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `exp42-crnn-p3augft-aug-unlab-f0k3p-seed44` | 5,33 M | no aplica (OCR de linea) | CER 0,1360 / WER 0,4567 en dev | MIT | Hugging Face |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k-seed44` | no disponible | no aplica | no disponible | no disponible | Hugging Face (checkpoint base) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en el corpus Pinkas y en alfabeto hebreo manuscrito; no es un OCR general ni multilingue.
- El WER de 0,4567 en desarrollo indica que aproximadamente la mitad de las palabras presentan errores, por lo que requiere revision humana en produccion.
- Las metricas se obtuvieron con realce de contraste y decodificacion greedy sobre 3 paginas concretas; el rendimiento puede degradarse en paginas con condiciones de imagen distintas.
- Riesgo de sesgo hacia el estilo de escritura y las paginas de entrenamiento (108 lineas de 3 paginas de adaptacion), con generalizacion limitada a otros escribas o epocas.
- Riesgo de alucinacion de caracteres en zonas degradadas: al ser CTC, puede emitir transcripciones plausibles pero incorrectas.
- Licencia MIT: permite uso comercial sin restricciones relevantes, pero el dataset Pinkas subyacente es CC-BY-4.0, por lo que conviene atribuir segun corresponda.
- El modelo no tiene pipeline declarado en el Hub ni idiomas etiquetados; las integraciones automaticas de Hugging Face pueden no reconocerlo.
- No se han publicado datos de cuantizacion ni de despliegue en formatos ligeros.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-unlab-f0k3p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k-seed44 (referenciado en la model card)
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); enlace directo no disponible en la informacion proporcionada.
