# cyttic/exp42-crnn-p0augft-aug-pinkasadapt

## Resumen

exp42-crnn-p0augft-aug-pinkasadapt es un modelo CRNN (red neuronal convolucional recurrente) con cabecera CTC para reconocimiento optico de escritura manuscrita (HTR, Handwritten Text Recognition), desarrollado por cyttic dentro de su serie de experimentos exp42. El modelo se ha afinado (finetune) a partir del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se especializa en la lectura de lineas manuscritas del corpus Pinkas, un conjunto de documentos historicos judios del siglo XVIII-XIX cedido por el dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019).

Con 5.329.926 parametros, es un modelo pequeno y ligero, disenado para transcripcion linea a linea, no para generacion de texto general. El entrenamiento de este run concreto (`crnn_pinkasadapt_p0augft_aug_s42`) utiliza 564 lineas reales del Pinkas repartidas en 18 paginas de adaptacion, con aumento de datos activado (script `exp42_pinkas/pinkas_augment.py`) y semilla 42.

Su relevancia es acotada pero concreta: demuestra un flujo de adaptacion de dominio sobre un modelo base preentrenado con datos sinteticos y reales, midiendo el resultado sobre 3 paginas de desarrollo (108 lineas) con CER 0.1024 y WER 0.3536 en decodificacion greedy sobre imagenes con contraste estirado. Es un artefacto de investigacion reproducible, no un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabecera CTC (convolucional + recurrente) |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | no disponible (escritura manuscrita historica; presumiblemente hebreo del corpus Pinkas, sin confirmacion en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de HTR: una pila convolucional que extrae rasgos de la imagen de la linea manuscrita, seguida de capas recurrentes que modelan la secuencia temporal de columnas y una capa de salida CTC que permite alinear sin segmentacion explicita a nivel de caracter. La model card no detalla el numero de capas, canales ni unidades recurrentes, por lo que esos datos figuran como no disponibles.

El entrenamiento parte del checkpoint `exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, un modelo base preentrenado con una mezcla de datos sinteticos generados por LLM y datos reales (la nomenclatura sugiere 50k muestras, 10 lineas por pagina, geometria HHD). Sobre esa base se realiza un finetune de adaptacion con 564 lineas reales del Pinkas (18 paginas) y aumento de datos activado. No se documenta en la informacion disponible el uso de RLHF, DPO ni decodificacion especulativa; el decodificador empleado en evaluacion es greedy.

## Capacidades

- Reconocimiento de texto manuscrito linea a linea sobre imagenes de documentos historicos.
- Transcripcion alineada a nivel de caracter mediante CTC (sin necesidad de segmentacion previa).
- Adaptacion de dominio a un corpus especifico (Pinkas) mediante finetune con pocas lineas (564).
- Robustez parcial a variaciones de contraste, gracias al preprocesado de estiramiento de contraste usado en evaluacion.
- Generacion de texto libre: no soportada (no es un modelo de lenguaje).
- Tool calling / function calling: no soportado.
- Razonamiento multi-paso o agentes: no soportado.
- Capacidades multilingues generales: no disponibles.
- Vision general (descripcion, VQA): no soportada; la vision se limita a la transcripcion de lineas.

## Casos de uso

- Digitalizacion de archivos historicos judios: el modelo transcribe lineas manuscritas del corpus Pinkas con un CER del 10,24 % en el conjunto de desarrollo, util como primera pasada para indexacion y busqueda sobre documentos no transcritos.
- Procesamiento por lotes de paginas escaneadas: al ser un modelo de 5,3 M de parametros, puede ejecutarse en CPU o GPU modestas para procesar grandes volumenes de lineas en pipelines de digitalizacion masiva.
- Correccion asistida por humanos: dado su CER, encaja como generador de borradores que un paleografo revisa y corrige, reduciendo el coste frente a la transcripcion manual desde cero.
- Investigacion en HTR historico: sirve como punto de partida reproducible (semilla y scripts documentados) para experimentar con adaptacion de dominio sobre corpus pequenos.
- Extraccion de entidades sobre documentos historicos: combinado con un postprocesado de NLP, permite localizar nombres, fechas y lugares en las transcripciones generadas.
- Benchmark de referencia interna: util para medir la mejora de futuros checkpoints de la serie exp42 frente a este run concreto (CER 0.1024 / WER 0.3536 como linea base).
- Prototipado de lectores CTC: por su tamano reducido, es adecuado para validar arquitecturas CRNN-CTC en entornos con recursos limitados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del conjunto de desarrollo del propio modelo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.1024 |
| WER (Word Error Rate) | 0.3536 |
| Conjunto de evaluacion | 3 paginas / 108 lineas del Pinkas |
| Decodificacion | Greedy |
| Preprocesado | Estiramiento de contraste |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son benchmarks aplicables a un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 (5,3 M de parametros, aproximadamente 21 MB de pesos); en la practica el cuello de botella es la memoria de activaciones de las imagenes, no los pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 sobran para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: al ser un checkpoint safetensors de una arquitectura CRNN personalizada, requiere el codigo del repositorio exp42 del autor; no es compatible directamente con vLLM, TGI ni llama.cpp (no es un transformer de lenguaje). Ollama tampoco aplica.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera procesamiento de decenas a cientos de lineas por segundo en GPU, pero es una estimacion no verificada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos HTR comparables (por ejemplo, modelos Kraken, Transkribus o variantes CRNN de la literatura) con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El modelo esta especializado en el corpus Pinkas; su rendimiento fuera de ese dominio (otras manos, otras lenguas, otros tipos de documento) no esta documentado y probablemente degrade de forma significativa.
- CER del 10,24 % y WER del 35,36 % en desarrollo implican que aproximadamente uno de cada diez caracteres es erroneo: no es apto para transcripcion automatica sin revision humana.
- El conjunto de evaluacion es muy pequeno (108 lineas), por lo que las metricas tienen alta varianza y no deben extrapolarse a produccion.
- Riesgo de alucinacion: en CTC no hay generacion libre, pero el modelo puede producir caracteres espurios o saltarse segmentos en lineas con ruido, tinta corrida o degradacion.
- No hay informacion sobre sesgos; al tratarse de un corpus historico concreto, puede reflejar las peculiaridades ortograficas y paleograficas de esas manos y epoca.
- La licencia MIT permite uso comercial, pero el corpus Pinkas subyacente esta bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), lo que conviene verificar si se redistribuyen datos derivados.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de su calidad.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento; cualquier caso de uso debe plantearse como transcripcion de imagenes de lineas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-pinkasadapt
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no disponible (referenciado en la model card sin URL directa)
