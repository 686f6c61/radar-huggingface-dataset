# cyttic/exp42-crnn-p3augft-aug-f0k3p-seed43

## Resumen

exp42-crnn-p3augft-aug-f0k3p-seed43 es un modelo de reconocimiento optico de escritura manuscrita (HTR, *handwritten text recognition*) especializado en texto hebreo historico del corpus Pinkas. Lo desarrolla el grupo cyttic y se publica bajo licencia MIT. Se trata de un modelo CRNN (red convolucional recurrente) con funcion de perdida CTC, no de un modelo de lenguaje generativo: su tarea es transcribir lineas de imagen a secuencia de caracteres.

El modelo es un ajuste fino (*fine-tune*) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k`, entrenado con la semilla 43 sobre 108 lineas reales del Pinkas repartidas en 3 paginas de adaptacion, con aumento de datos activado en tiempo de entrenamiento. Forma parte de una familia de experimentos (exp42) orientada a adaptar un lector CTC base a un dominio documental concreto mediante pocos datos reales.

Con 5.329.926 parametros, es un modelo muy pequeno que puede ejecutarse en CPU o en GPUs de consumo. Su relevancia es acotada: es un artefacto de investigacion reproducible (incluye `results.json`, predicciones de dev y log de entrenamiento) mas que un modelo de proposito general. El resultado declarado en el conjunto de desarrollo es CER 0.1531 y WER 0.4893.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (reconocimiento de lineas de texto manuscrito) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision-secuencia, no transformer de contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (dominio: texto hebreo manuscrito del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica para HTR: un extractor de caracteristicas convolucional seguido de capas recurrentes y una cabeza de salida CTC que alinea directamente la secuencia de imagenes de linea con la secuencia de caracteres, sin necesidad de segmentacion previa a nivel de caracter. El modelo es un fine-tune del checkpoint base `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k`, que a su vez parece haberse construido con datos sinteticos generados por LLM (sufijo `llmgen-50k`).

El ajuste fino se realizo con la semilla 43 sobre 108 lineas reales de 3 paginas de adaptacion del Pinkas, con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`) y una rotacion A1 con *fold* 0. Las paginas de validacion retenidas son pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. Los datos proceden del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). No se documenta en la informacion disponible el numero total de tokens ni la composicion completa del dataset de preentrenamiento.

## Capacidades

- Transcripcion de lineas de texto manuscrito hebreo historico a secuencia de caracteres.
- Decodificacion CTC *greedy* (la evaluacion publicada usa decodificacion greedy).
- Adaptacion a un dominio documental concreto mediante fine-tuning con pocos datos (108 lineas).
- Aumento de datos en tiempo de entrenamiento (rotacion y transformaciones de contraste).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo multilingue ni generativo; su salida es una transcripcion, no texto libre.
- No dispone de modo thinking, vision general ni audio.

## Casos de uso

- Digitalizacion de archivos historicos hebreos: transcribir lineas de manuscritos del corpus Pinkas para construir indices de busqueda sobre colecciones digitalizadas, aprovechando que el modelo esta ajustado especificamente a este dominio.
- Investigacion en HTR: servir como linea base reproducible (semilla 43, resultados y predicciones publicadas) para comparar tecnicas de aumento de datos o estrategias de adaptacion con pocos datos.
- Pipelines de transcripcion asistida: generar transcripciones automaticas que un revisor humano corrija despues; el CER de 0.1531 en dev indica que la salida requiere post-edicion.
- Extraccion de texto para analisis cuantitativo de documentos: alimentar estudios de historia economica o social con texto transcrito del Pinkas.
- Evaluacion de estrategias de *fine-tuning*: el modelo permite medir el efecto de entrenar con 108 lineas reales frente al checkpoint base, util para disenar recetas de adaptacion en otros corpus.
- Prototipado en entornos con recursos limitados: con 5,3 millones de parametros puede ejecutarse en CPU o en una GPU de consumo para pruebas de concepto de lectura de lineas.
- Reproduccion de experimentos: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita replicar o auditar el resultado.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0.1531 |
| WER (dev) | 0.4893 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no son aplicables a un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 5,3 millones de parametros; cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 4090 o A100 estan sobredimensionadas para este tamano. Una GPU de consumo basica o incluso CPU es suficiente.
- Cabe en GPU de consumo: si, en cualquier modelo (GTX 1060, RTX 3060, etc.) e incluso en CPU.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere cargar la arquitectura correspondiente del repositorio del autor; no hay variantes GGUF, ONNX ni integracion documentada con vLLM, llama.cpp, Ollama o TGI (estas herramientas estan orientadas a transformers generativos).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos HTR comparables ni sus metricas, y no se dispone de datos de benchmarks cruzados para establecer una comparacion fiable.

## Limitaciones y advertencias

- El modelo esta ajustado a un dominio muy estrecho (lineas del corpus Pinkas); su rendimiento fuera de ese corpus o de ese estilo de escritura no esta documentado.
- El WER de 0.4893 en dev es alto: casi la mitad de las palabras contienen errores, por lo que la salida no es apta para uso directo sin revision humana.
- Los resultados se han medido con decodificacion greedy y contraste estirado; otras condiciones de imagen pueden degradar el rendimiento.
- Riesgo de alucinacion en sentido estricto no aplica (no es generativo), pero el decodificador CTC puede producir caracteres espurios o saltarse segmentos en lineas mal segmentadas.
- Sesgos conocidos: no documentados en la informacion disponible; el corpus de entrenamiento es historico y de un unico tipo documental.
- Restricciones de licencia: el modelo es MIT, pero los datos de entrenamiento (Pinkas Dataset) son CC-BY-4.0, lo que exige atribucion si se redistribuyen derivados basados en esos datos.
- El repositorio figura con 0 descargas y 0 likes, y el tamano declarado es 0.0 GB; conviene verificar la integridad de los ficheros antes de usarlo en produccion.
- No hay pipeline declarado en Hugging Face, por lo que la carga automatica con `transformers` no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-f0k3p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no disponible el enlace directo en la informacion proporcionada
