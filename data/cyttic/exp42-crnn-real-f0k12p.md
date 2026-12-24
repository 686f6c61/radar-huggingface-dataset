# cyttic/exp42-crnn-real-f0k12p

## Resumen
`cyttic/exp42-crnn-real-f0k12p` es un modelo de reconocimiento de texto manuscrito (HTR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenado para leer lineas manuscritas del corpus historico Pinkas. Lo publica el usuario `cyttic` como parte de la serie de experimentos `exp42` (run `crnn_f0k12p_real_s42`), un fine-tuning desde cero con semilla 42 sobre 428 lineas reales de Pinkas correspondientes a 12 paginas adaptadas.

El modelo no es un LLM generativo ni un modelo multimodal de proposito general: es un lector OCR/HTR especializado en transcripcion de lineas. Su relevancia actual es limitada (0 descargas y 0 likes en el Hub, creado el 5 de diciembre de 2026 y actualizado el 17 de diciembre de 2026) y su utilidad se circunscribe a tareas de transcripcion de manuscritos historicos en el dominio Pinkas. Los pesos ocupan 5.329.926 parametros en formato safetensors.

No hay informacion publicada sobre arquitectura detallada, idiomas ni pipeline en el Hub; los datos disponibles provienen de la model card y de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolutional recurrent neural network) con salida CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas, no de secuencias largas) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | CC-BY-NC-SA-4.0 (no comercial, compartir igual) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La model card describe un `crnn CTC reader`: una red neuronal convolucional recurrente con capa de salida CTC para alineamiento secuencia a secuencia sin segmentacion previa. El entrenamiento se realizo desde cero (`finetune from scratch`) con semilla 42, sobre 428 lineas reales del corpus Pinkas correspondientes a 12 paginas del split de adaptacion. No se aplico aumento de datos en tiempo de entrenamiento (`Train-time augmentation: off`). El split se realizo mediante `A1 rotation fold 0`, con paginas retenidas: `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`.

No se detalla el numero de tokens de entrenamiento (no aplica en un modelo de vision), la composicion exacta del dataset, ni si se aplico alguna tecnica de regularizacion o refinamiento posterior. Los datos proceden del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, licencia CC-BY-4.0). El repositorio incluye, ademas de `model.safetensors`, los ficheros `results.json`, `dev_predictions.tsv` y el log de entrenamiento, utiles para reproducir el pipeline de evaluacion.

## Capacidades
- Reconocimiento de texto manuscrito en lineas del corpus Pinkas mediante decodificacion CTC.
- Transcripcion con decodificacion greedy (la evaluacion reportada usa greedy).
- Operacion sobre lineas con contraste normalizado (el split de dev se evaluo con `contrast-stretched`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general ni audio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.

## Casos de uso
- Digitalizacion de libros de actas historicos: el modelo transcribe lineas manuscritas del corpus Pinkas y permite convertir imagenes de paginas en texto indexable para archivos historicos, siempre que el material se asemeje al dominio de entrenamiento.
- Investigacion en HTR: sirve como referencia para experimentos de reconocimiento de escritura historica con arquitecturas CRNN-CTC y para comparar el impacto de splits y aumentos de datos.
- Reproduccion academica: los ficheros `results.json`, `dev_predictions.tsv` y el log permiten reproducir la evaluacion (CER 0.1688, WER 0.5270) y auditar el proceso de entrenamiento.
- Prototipado de pipelines OCR para patrimono documental: util como componente de lectura de lineas en un pipeline que segmenta paginas completas en lineas antes de pasar cada recorte al CRNN.
- Generacion de conjuntos de datos etiquetados asistida: las predicciones greedy pueden servir como pre-etiquetado inicial para revision humana en transcripciones de Pinkas.
- Evaluacion de tecnicas de preprocesado: al haberse entrenado sin aumento de datos y evaluarse con contraste realzado, es util para medir la sensibilidad del CRNN a cambios de contraste y calidad de escaneo.

## Benchmarks y rendimiento
Los unicos datos publicados en la model card son los del split de desarrollo (3 paginas, 108 lineas, contraste realzado, decodificacion greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1688 | Dev (3 paginas, 108 lineas) |
| WER | 0.5270 | Dev (3 paginas, 108 lineas) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es un LLM generativo.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la documentacion; con 5,33 M de parametros, la huella de pesos en float32 ronda los 21 MB y en float16 los 11 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requieren A100, H100 ni similares.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1050, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: no se documentan. Al publicarse solo en safetensors, el despliegue requiere cargar los pesos en PyTorch u otro runtime compatible con CRNN y CTC; no hay GGUF ni conversion a llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible. No se han identificado en la informacion proporcionada modelos comparables publicados en el Hub ni referencias de comparacion del autor.

## Limitaciones y advertencias
- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial; cualquier obra derivada debe publicarse con la misma licencia y reconocimiento.
- Entrenado con solo 428 lineas reales de 12 paginas: el riesgo de sobreajuste al dominio Pinkas y de caida de rendimiento fuera de ese corpus es alto.
- Sin aumento de datos en entrenamiento: la robustez frente a rotaciones, ruido, tinta variable o cambios de iluminacion no esta garantizada.
- CER del 16,88 % y WER del 52,70 % en dev: el WER indica que aproximadamente la mitad de las palabras presentan errores, lo que exige revision humana en cualquier uso productivo.
- Evaluado con decodificacion greedy y contraste realzado: los resultados pueden variar con otras estrategias de decodificacion o sin preprocesado.
- Riesgo de alucinacion en el sentido de transcripciones incorrectas o inserciones; en OCR especializado esto se traduce en sustituciones, borrados e inserciones que deben auditarse.
- Idiomas soportados no disponibles; no se documenta el alfabeto ni la lengua de las lineas.
- Modelo con 0 descargas y 0 likes: sin evidencia de validacion por parte de la comunidad.
- El repositorio indica un tamano de 0.0 GB en el Hub, lo que puede deberse a redondeo; los pesos existen como `model.safetensors`.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-f0k12p
- Dataset citado (Pinkas Dataset, Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no se proporciona URL directa en la informacion disponible; referencia: Zenodo, 2019, licencia CC-BY-4.0.
