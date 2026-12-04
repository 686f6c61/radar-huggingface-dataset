# cyttic/exp42-crnn-p3augft-aug-k1p-seed43

## Resumen

exp42-crnn-p3augft-aug-k1p-seed43 es un modelo CRNN (red convolucional recurrente) con cabecera CTC para reconocimiento de texto manuscrito en linea de imagenes, desarrollado por el autor cyttic dentro de la serie experimental "exp42" sobre el dataset Pinkas. No es un modelo de lenguaje: es un lector OCR especializado en escritura manuscrita historica, entrenado mediante fine-tuning a partir del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k` con semilla 43.

El modelo resuelve un problema acotado: la transcripcion automatica de lineas manuscritas del corpus Pinkas (registros comunitarios judios historicos). Con 5.329.926 parametros, es un modelo muy pequeno, disenado para ejecutarse en hardware modesto y para servir como punto de comparacion dentro de una campana de experimentos con aumentacion de datos en tiempo de entrenamiento.

Su relevancia es metodologica mas que de producto: documenta un run concreto (aumentacion activada, 12 lineas reales de una pagina de adaptacion, fine-tuning desde un modelo preentrenado con datos sinteticos generados por LLM) y publica resultados de validacion (CER 0.4250, WER 0.9460 sobre 3 paginas y 108 lineas). Es util para investigadores que trabajen en reconocimiento de escritura historica y quieran reproducir o comparar estrategias de aumentacion y adaptacion de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabecera CTC (convolucional + recurrente) |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (escritura manuscrita del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica para reconocimiento de texto en imagen: un extractor convolucional que procesa la imagen de la linea manuscrita, seguido de capas recurrentes que modelan la secuencia de caracteres y una capa de salida con funcion de perdida CTC, que permite alinear secuencias sin segmentacion previa a nivel de caracter. El modelo es un fine-tune del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k`, que a su vez se habria preentrenado con glifos Pinkas y datos sinteticos generados por LLM (50k, segun el nombre del checkpoint de origen).

El run concreto (`crnn_p3augft_aug_k1_s43`) parte de 12 lineas reales de una unica pagina de adaptacion del corpus Pinkas, con aumentacion de datos activada en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. La semilla es 43. Los datos provienen del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita la trazabilidad del experimento.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de linea (OCR de escritura historica), con salida de secuencia de caracteres mediante decodificacion CTC.
- Transcripcion de lineas del corpus Pinkas (registros manuscritos comunitarios historicos).
- Adaptacion de dominio mediante fine-tuning con pocas lineas reales (12 lineas de una pagina en este run).
- Entrenamiento con aumentacion de datos para mejorar la robustez frente a variaciones de trazo y contraste.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de capacidades multilingues documentadas.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Transcripcion asistida de registros historicos: el modelo puede generar transcripciones preliminares de lineas manuscritas del corpus Pinkas para que un paleografo las revise y corrija, reduciendo el tiempo de tecleado manual.
- Investigacion en reconocimiento de escritura historica: sirve como baseline reproducible (semilla, log y predicciones publicadas) para comparar estrategias de aumentacion y fine-tuning con pocos datos.
- Evaluacion de adaptacion de dominio: al partir de un modelo preentrenado con datos sinteticos y ajustarse con 12 lineas reales, permite medir cuanto aporta la adaptacion con muy pocos ejemplos etiquetados.
- Generacion de datos de entrenamiento: las predicciones del modelo sobre nuevas paginas pueden servir como pseudoetiquetas para ampliar el conjunto de entrenamiento de modelos mayores.
- Indexacion y busqueda en archivos digitalizados: las transcripciones generadas permiten construir indices de texto sobre colecciones de manuscritos y facilitar busquedas por contenido.
- Despliegue en entornos con recursos limitados: con 5,3 millones de parametros, el modelo puede ejecutarse en CPU o en GPU de gama baja para procesar lotes de imagenes de lineas en pipelines de digitalizacion.
- Docencia y experimentacion: por su tamano reducido y su licencia MIT, es adecuado para practicas de OCR con CTC y para experimentos de aumentacion de datos sin requerir infraestructura pesada.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los de validacion del propio run, sobre 3 paginas y 108 lineas, con contraste estirado y decodificacion greedy:

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.4250 |
| WER (Word Error Rate) | 0.9460 |
| Conjunto de evaluacion | 3 paginas, 108 lineas (dev) |
| Decodificacion | greedy |
| Preprocesado | contraste estirado |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parametros, el modelo en precision completa ocupa del orden de decenas de megabytes, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas.
- Opciones de despliegue: al ser un checkpoint safetensors de una CRNN con CTC, requiere cargar la arquitectura correspondiente del codigo del autor (no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje). El despliegue tipico seria un script de inferencia en PyTorch sobre lotes de imagenes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de reconocimiento de escritura manuscrita ni con otros runs de la serie exp42, mas alla de la referencia al checkpoint de origen del fine-tuning.

| Modelo | Parametros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-k1p-seed43 | 5.329.926 | no aplica | 0.4250 | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k (origen) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El CER de 0.4250 y el WER de 0.9460 sobre el conjunto de validacion indican un rendimiento bajo: aproximadamente el 42 % de los caracteres y el 95 % de las palabras se transcriben con errores. No es apto para transcripcion automatica sin revision humana.
- El entrenamiento se realizo con solo 12 lineas reales de una pagina de adaptacion, lo que limita severamente la generalizacion a otras paginas, manos, estilos o condiciones de captura.
- El modelo esta especializado en el corpus Pinkas; no se ha documentado su comportamiento en otros dominios de escritura manuscrita.
- Riesgo de alucinacion y de sustituciones sistematicas de caracteres derivado de la decodificacion CTC y del bajo ajuste; las predicciones deben tratarse como hipotesis.
- No hay informacion sobre sesgos especificos del corpus ni sobre su representatividad mas alla de la coleccion Pinkas.
- La licencia del modelo es MIT, pero los datos de entrenamiento (Pinkas Dataset, Zenodo 2019) estan bajo CC-BY-4.0; conviene verificar las condiciones de atribucion si se redistribuyen derivados.
- El repositorio tiene 0 descargas y 0 likes, y el pipeline no esta declarado en Hugging Face; la integracion con frameworks estandar requerira trabajo adicional.
- No se documentan tipos de cuantizacion ni formato GGUF; el unico formato publicado es safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k1p-seed43
- Checkpoint de origen del fine-tuning: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/records/3235759 (referencia citada en la model card)
- Script de aumentacion `exp42_pinkas/pinkas_augment.py`: no disponible como enlace publico en la informacion proporcionada
- Paper o blog del autor: no disponible
- Demo: no disponible
