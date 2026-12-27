# cyttic/exp42-crnn-p3augft-aug-fixed100-f1k3p-seed44

## Resumen
El modelo `exp42-crnn-p3augft-aug-fixed100-f1k3p-seed44`, publicado por el usuario `cyttic`, es un modelo del experimento piloto Pinkas (exp42) consistente en un lector CRNN con cabecera CTC para reconocimiento de texto manuscrito del dataset Pinkas. Se trata de un finetune del checkpoint previo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k`, ejecutado con semilla 44 sobre 83 líneas reales del dataset Pinkas repartidas en 3 páginas de adaptación. Con aproximadamente 5,33 millones de parámetros, es un modelo de visión y transcripción ligero, orientado a OCR de manuscrito histórico.

El modelo destaca por su proceso controlado de entrenamiento: aumentación de datos activada mediante `exp42_pinkas/pinkas_augment.py` (rotación A1, fold 1), seis páginas retenidas como conjunto de prueba y un esquema cronológico fijo de 100 épocas en el que las páginas de desarrollo no intervinieron en las decisiones intermedias. Su relevancia radica en el contexto concreto de investigación al que pertenece: la transcripción de líneas manuscritas del corpus Pinkas, un dataset de literatura manuscrita sefardí, y en que publica artefactos de evaluación trazables (`results.json`, `dev_predictions.tsv` y log de entrenamiento) junto al peso en formato `safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el contexto lo fija la longitud de la imagen de linea de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura CRNN (convolutional recurrent neural network) con cabecera CTC para transcripcion de lineas de texto en imagen. La parte convolucional extrae caracteristicas espaciales de la imagen de cada linea y la parte recurrente modela la secuencia resultante, de modo que la salida es una secuencia de etiquetas a nivel de caracter o glifo que se decodifica con CTC sin necesidad de alineamientos previos.

Es un finetune del checkpoint `exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k` con semilla 44, entrenado sobre 83 lineas reales del dataset Pinkas distribuidas en 3 paginas de adaptacion. Durante el entrenamiento se aplico aumentacion (`exp42_pinkas/pinkas_augment.py`), en concreto rotacion A1 fold 1, y se mantuvieron fuera del entrenamiento seis paginas retenidas (pinkas:Page 130_2, pinkas:Page 115_1, pinkas:Page 121_2, pinkas:Page 130_1, pinkas:Page 107_1 y pinkas:Page 122_1). El entrenamiento uso un plan fijo de 100 epocas hasta el modelo final, sin seleccion basada en las paginas de desarrollo. No se informa del numero de tokens procesados ni de composicion detallada del dataset de pretrain, y tampoco consta si se aplico RLHF/DPO, algo poco habitual en modelos de OCR.

## Capacidades
- Transcripcion de lineas de texto manuscrito en imagen (OCR de linea) mediante decodificacion CTC.
- Reconocimiento de glifos manuscritos del estilo trabajado en el corpus Pinkas (participa de la linea de trabajo "pinkasglyph").
- Procesamiento de imagenes contrastadas: las metricas de desarrollo se obtuvieron sobre paginas con contraste estirado.
- Sin soporte documentado de tool calling, function calling ni comportamiento de agente.
- Sin capacidades documentadas de modo de razonamiento (etiquetas think) ni de vision general mas alla de la transcripcion.
- Capacidades multilingues: no disponibles; no se especifica el catalogo de idiomas ni de alfabetos reconocidos.
- Salida enfocada a cadenas de reconocimiento por linea; decodificacion greedy en la evaluacion reportada.

## Casos de uso
- Digitalizacion de manuscritos historicos: el modelo transcribe lineas manuscritas del corpus Pinkas y puede aplicarse en procesos de digitalizacion de archivos historicos donde se disponga de segmentacion previa en lineas.
- Investigacion en humanidades digitales: permite generar transcripciones automatizadas de fragmentos del dataset Pinkas para analisis posteriores, con artefactos de prediccion (`dev_predictions.tsv`) que facilitan la revision humana.
- Linea base (baseline) en estudios de OCR manuscrito: al ser un CRNN de 5,3 M de parametros con uso de aumentacion y metricas CER/WER publicadas, es un punto de comparacion util frente a modelos mas grandes.
- Prototipado de pipelines de OCR: su tamano reducido permite integrarlo como primer componente en prototipos de lectura de manuscritos antes de pasar a modelos mayores.
- Evaluacion de tecnicas de adaptacion de dominio: el esquema de 3 paginas de adaptacion y 6 paginas retenidas sirve para estudiar cuantas lineas reales son necesarias para adaptar un CRNN a un estilo de escritura.
- Reproducibilidad de experimentos: semilla 44, aumentacion documentada y plan fijo de epocas permiten replicar exactamente la configuracion en otras semillas o conjuntos.

## Benchmarks y rendimiento
Los unicos resultados reportados en la informacion disponible son metricas de desarrollo sobre 3 paginas (108 lineas), con contraste estirado y decodificacion greedy:

| Conjunto | Paginas / lineas | CER | WER |
|---|---|---|---|
| Desarrollo (dev) | 3 paginas / 108 lineas | 0,1714 | 0,5402 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparativas frente a modelos similares en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible, pero con 5,33 M de parametros en `safetensors` (en precision tipica FP32 serian ~21 MB de pesos, ~11 MB en FP16), cabe con holgura en cualquier GPU consumer y tambien en CPU; el consumo real dependeria de la resolucion de las imagenes de linea.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX series consumer; no se requiere A100 ni H100.
- Cabida en GPU consumer: si, en practicamente todas; el cuello de botella sera la carga y preprocesado de imagenes, no la memoria.
- Opciones de despliegue: no se documentan; por el formato `safetensors` se integraria en frameworks Python de aprendizaje profundo (PyTorch u otros) y, en su caso, exportando a ONNX; no consta soporte de vLLM, llama.cpp ni Ollama, que no aplican a un CRNN de esta arquitectura.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano del repositorio: 0,0 GB segun los metadatos del Hub.

## Comparativa con modelos similares
No disponible. No hay datos de rendimiento ni bandas de comparacion publicadas para modelos CRNN-CTC de este experimento en la informacion disponible. Como referencia estructural, el propio checkpoint base del que deriva (`cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k`) es el antecesor directo, pero no se le asocian metricas en la ficha.

## Limitaciones y advertencias
- Entrenado sobre un conjunto muy pequeno (83 lineas reales de 3 paginas), por lo que la generalizacion a manuscritos o dominios distintos del corpus Pinkas es muy limitada.
- Las metricas de desarrollo (CER 0,1714; WER 0,5402) indican un reconocimiento de caracteres aceptable pero de palabras bastante mejorable; el WER superior al 50 % es un aviso claro de que las transcripciones necesitan revision humana en produccion.
- Las metricas se obtuvieron sobre imagenes con contraste estirado y decodificacion greedy, de modo que el rendimiento con imagenes sin ese preprocesado o con otros decodificadores puede diferir.
- Riesgo de alucinacion propio de los modelos CTC en zonas de texto deteriorado o mal segmentado: pueden emitir glifos plausibles pero incorrectos.
- No se documentan los idiomas ni el alfabeto soportados; no se recomienda asumir el castellano como idioma salida.
- No hay resultados de benchmarks estandar, lo que dificulta comparar con la literatura de OCR.
- No se documentan requisitos de hardware ni tiempos de inferencia; cualquier despliegue en produccion exigira medirlos.
- Licencia MIT: permisiva, sin restriccion de uso comercial, aunque el dataset de origen (Pinkas, Zenodo 2019) se distribuye bajo CC-BY-4.0, lo que obliga a mantener la atribucion en usos derivados.
- Modelo piloto de investigacion, publicado con 0 descargas y 0 likes; el mantenimiento y soporte no estan garantizados.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-fixed100-f1k3p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL explicita en la informacion disponible.
