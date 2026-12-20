# Hooshaai/svd-linear-attention-distilbert_agnews_full_svd

## Resumen

`svd-linear-attention-distilbert_agnews_full_svd` es un modelo experimental de clasificacion de texto en ingles desarrollado por Hoosha AI (Mohammad Taha Majlesi) sobre la base de `distilbert/distilbert-base-uncased`. Pertenece a una linea de trabajo centrada en la compresion de transformers mediante descomposicion en valores singulares (SVD) y atencion lineal, evaluada sobre el dataset AG News de clasificacion de noticias en cuatro categorias.

El modelo se publica como parte del framework NeuralOps y de un banco de resultados comparativos (`Hooshaai/neuralops-results`). Su interes es metodologico mas que de rendimiento: sirve como punto de referencia para estudiar el efecto de tecnicas de compresion sobre un DistilBERT afinado, no como un clasificador listo para produccion.

Los resultados publicados son muy bajos: accuracy del 24,4 % y F1 de 0,0988, con una tasa de compresion de 1,0x (es decir, sin reduccion efectiva del numero de parametros). El autor etiqueta el estado como `PASS_LOW`, lo que indica que el pipeline se ejecuto correctamente pero el modelo no alcanza un umbral de calidad util.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT base) con modificaciones de atencion lineal y compresion SVD |
| Parametros totales | 67.546.372 (antes de la transformacion: 66.956.548) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base DistilBERT usa 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors / transformers (compatible con `AutoModelForSequenceClassification`) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66,9 millones de parametros, y le aplica un pipeline de compresion basado en SVD junto con una variante de atencion lineal. Segun las metricas de eficiencia publicadas, el proceso anadio 589.824 parametros entrenables de recuperacion (`trainable_recovery_params`), lo que llevo el total de 66.956.548 a 67.546.372 parametros. La tasa de compresion resultante es de 1,0x (0,0 % de reduccion), por lo que en esta configuracion concreta la transformacion no reduce el tamano del modelo.

El ajuste se realiza sobre el dataset `fancyzhx/ag_news`, una tarea de clasificacion de noticias en cuatro clases. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, el numero de epocas ni si se emplearon tecnicas de RLHF o DPO (no aplicables en un clasificador de este tipo). La evaluacion reportada tardo 16,63 segundos, lo que sugiere un conjunto de validacion pequeno o un ajuste muy breve.

## Capacidades

- Clasificacion de texto en ingles en cuatro categorias de noticias (AG News: mundo, deportes, negocios, ciencia/tecnologia).
- Inferencia mediante la API estandar de `transformers` con `AutoTokenizer` y `AutoModelForSequenceClassification`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No dispone de tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Referencia experimental para investigacion en compresion de transformers: permite comparar el efecto de SVD y atencion lineal sobre un DistilBERT afinado frente a la version sin comprimir, usando las metricas de `neuralops-results` como linea base.
- Validacion de pipelines de evaluacion: util para probar el framework NeuralOps y verificar que el flujo de transformacion, ajuste y evaluacion se ejecuta de extremo a extremo (el estado `PASS_LOW` indica ejecucion correcta con rendimiento bajo).
- Estudio de degradacion por compresion: al tener una tasa de compresion de 1,0x y un accuracy del 24,4 %, sirve como caso negativo para analizar cuando una transformacion SVD no aporta reduccion y ademas degrada la precision.
- Docencia y divulgacion: ejemplo practico de como se publica y documenta un experimento de compresion con metricas de eficiencia (parametros antes/despues, parametros de recuperacion).
- Pruebas de integracion con la libreria `transformers`: el snippet de uso permite verificar la carga del modelo y del tokenizador en entornos de desarrollo.
- Clasificacion de noticias en prototipos internos: solo como prueba de concepto, dado que el accuracy del 24,4 % esta muy por debajo de un clasificador aleatorio de cuatro clases (25 %), por lo que no es adecuado para uso real.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy | 24,4 % |
| F1 | 0,0988 |
| F1 macro | 0,0988 |
| Precision | 0,0621 |
| Recall | 0,2411 |
| Val loss | 5,4759 |
| Estado | PASS_LOW |
| Tiempo de evaluacion | 16,63 s |
| Parametros antes | 66.956.548 |
| Parametros despues | 67.546.372 |
| Parametros entrenables de recuperacion | 589.824 |
| Tasa de compresion | 1,0x (0,0 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los valores anteriores corresponden a la evaluacion sobre AG News incluida en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB para los pesos (67,5 M de parametros), mas overhead de activaciones; en fp16 alrededor de 135 MB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1650, RTX 3060, RTX 4090 y similares, asi como en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con al menos 1 GB de VRAM es suficiente.
- Opciones de despliegue: `transformers` (via `AutoModelForSequenceClassification`), endpoints de Hugging Face; no se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI, aunque al ser un modelo de clasificacion de ~67 M de parametros podria exportarse a ONNX o cuantizarse con herramientas estandar.
- Latencia y throughput: no disponibles; el unico dato temporal es el tiempo de evaluacion de 16,63 s, que no permite inferir latencia por muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en AG News | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/svd-linear-attention-distilbert_agnews_full_svd` | 67,5 M | no disponible | Accuracy 24,4 %, F1 0,0988 | MIT | Hugging Face |
| `distilbert/distilbert-base-uncased` (base sin afinar en AG News) | 66,9 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Clasificadores DistilBERT afinados en AG News de la comunidad | ~67 M | 512 tokens | no disponible en la informacion proporcionada | variable | Hugging Face |

No se dispone de datos comparativos publicados en la informacion proporcionada para modelos alternativos de la misma tarea. Cabe senalar que un clasificador aleatorio de cuatro clases obtendria aproximadamente un 25 % de accuracy, por lo que el rendimiento de este modelo es equivalente al azar.

## Limitaciones y advertencias

- Rendimiento muy bajo: accuracy del 24,4 % y F1 de 0,0988, practicamente al nivel de un clasificador aleatorio de cuatro clases. No es apto para uso en produccion.
- La tasa de compresion es de 1,0x, es decir, el modelo no reduce parametros respecto al DistilBERT base; el objetivo de compresion no se cumple en esta configuracion.
- El modelo anade 589.824 parametros de recuperacion, por lo que el total de parametros aumenta ligeramente (de 66,96 M a 67,55 M).
- Solo soporta ingles; no hay capacidades multilingues.
- Sesgos conocidos: no se documentan, pero al derivar de `distilbert-base-uncased` y entrenarse en AG News hereda los sesgos del corpus de noticias en ingles.
- Riesgo de alucinacion: no aplica directamente por ser un clasificador, pero si existe riesgo de clasificaciones erroneas sistematicas dado el bajo rendimiento.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; sin embargo, el bajo rendimiento desaconseja cualquier uso productivo.
- Caveat importante: el estado `PASS_LOW` indica que el experimento se ejecuto pero no supero el umbral de calidad; debe tratarse como un artefacto de investigacion, no como un modelo desplegable.
- No se documentan requisitos de contexto ni comportamiento con secuencias largas; se asume la ventana de 512 tokens del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert_agnews_full_svd
- Organizacion Hoosha AI: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados de benchmarks: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
