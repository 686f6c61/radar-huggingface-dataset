# cyttic/optionb-crnn-lc-augpre43-hhdft-aug-human10bi-llmgen-50k-n100-s42

## Resumen

`optionb-crnn-lc-augpre43-hhdft-aug-human10bi-llmgen-50k-n100-s42` es un modelo experimental de reconocimiento de texto manuscrito (HTR, por sus siglas en ingles *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Se trata de una red CRNN (red neuronal convolucional recurrente) con decodificacion CTC, compuesta por 5 bloques convolucionales y una capa BiLSTM de 3 capas, siguiendo el esquema clasico de PyLaia. El modelo esta disenado para transcribir lineas de texto manuscrito y devuelve directamente secuencias de caracteres sin segmentacion previa.

El modelo forma parte de un experimento de curva de aprendizaje (*learning curve*) sobre el split `cyttic/hhd-optionb-split`. Se entreno con solo 100 lineas de entrenamiento procedentes de 11 escritores, partiendo de un modelo pretrainado (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43`) y aplicando tecnicas de aumento de datos durante el entrenamiento. El objetivo del experimento es medir el rendimiento de la arquitectura en regimen de baja disponibilidad de datos etiquetados.

Su relevancia es acotada: no es un modelo de proposito general ni compite con modelos de lenguaje, sino una pieza de investigacion reproducible (semilla 42, nombres de run e hiperparametros explicitos) util para quien estudie HTR con pocos datos o quiera replicar el protocolo de evaluacion sobre el split HHD Option-B. Con 5.329.926 parametros, es un modelo pequeno, entrenable en una unica GPU de consumo, aunque su calidad de transcripcion en test es limitada (CER 0,1211 y WER 0,5010).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de lineas de texto; la longitud depende de la imagen de entrada, no documentada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica: una torre convolucional de 5 bloques extrae caracteristicas visuales de la imagen de la linea manuscrita, y una BiLSTM de 3 capas modela la secuencia resultante. La salida se decodifica con CTC, lo que permite alinear caracteres sin etiquetado a nivel de caracter ni segmentacion manual. El esquema sigue la linea de las redes PyLaia empleadas habitualmente en tareas de transcripcion manuscrita sobre corpus historicos.

El entrenamiento parte del checkpoint pretrainado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43` y se ejecuta sobre la configuracion de curva de aprendizaje `lc_wgsaug43_n100_s42`, con 100 lineas de entrenamiento procedentes de 11 escritores seleccionados mediante subconjuntos anidados de escritores (SUBSET_SEED 42). Se aplica aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). El mejor epoch fue el 32, evaluado sobre un 20% fijo de escritores de desarrollo, y no se realizo una fase 2 de ajuste. La evaluacion en test se hizo en modo greedy sobre 955 lineas con entrada con estiramiento de contraste (*contrast stretching*). En la model card no se detallan el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, lo cual es esperable en un modelo discriminativo de este tipo.

## Capacidades

- Reconocimiento de texto manuscrito linea a linea (transcripcion de imagen a secuencia de caracteres).
- Decodificacion CTC greedy, sin necesidad de segmentacion previa ni de alineamiento caracter a caracter.
- Aumento de datos durante el entrenamiento (estiramiento geometrico y de contraste, segun el nombre de la configuracion y la model card).
- Ajuste fino a partir de un backbone pretrainado, lo que permite reentrenar con conjuntos muy reducidos (100 lineas en este run).
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas, vision general ni tool calling: su ambito es exclusivamente la transcripcion de lineas manuscritas.
- No se reportan capacidades multilingues ni soporte multimodal mas alla de la imagen de entrada.

## Casos de uso

- Transcripcion de manuscritos historicos digitalizados: el modelo procesa lineas recortadas y devuelve su transcripcion; es adecuado como punto de partida en proyectos con presupuesto bajo de etiquetado, dado que fue entrenado con 100 lineas sobre 11 escritores y puede afinarse con nuevas anotaciones.
- Evaluacion de tecnicas de aumento de datos: al venir de un pipeline que aplica `pinkas_augment.py` y de un checkpoint pretrainado, sirve como referencia reproducible (semilla 42, subset seed 42) para comparar estrategias de incremento de datos en HTR.
- Investigacion de curvas de aprendizaje en HTR: es una muestra concreta del rendimiento de un CRNN cuando la disponibilidad de datos etiquetados es el cuello de botella, util para estimar cuantas lineas de entrenamiento son necesarias para alcanzar un CER objetivo.
- Preetiquetado asistido en pipelines de anotacion: aunque con un WER de 0,5010 el resultado es ruidoso, el modelo puede servir para generar propuestas iniciales en interfaces de etiquetado y reducir el coste de anotacion manual, especialmente si se reentrena por dominio.
- Reconocimiento de formularios y notas manuscritas en entornos controlados: al estar entrenado sobre lineas de un corpus especifico, puede integrarse en aplicaciones de captura donde el estilo de escritura este acotado y se disponga de un lote pequeno de lineas para afinar.
- Benchmark comparativo de arquitecturas: como CRNN con 5,3 millones de parametros y metricas publicadas (CER 0,1211, WER 0,5010 sobre 955 lineas de test), sirve como linea base frente a alternativas tipo transformer de vision o modelos tipo TrOCR.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (955 lineas, decodificacion greedy, entrada con estiramiento de contraste):

| Metrica | Valor |
|---|---|
| CER (character error rate) | 0,1211 |
| WER (word error rate) | 0,5010 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo no es un modelo de lenguaje generalista.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,33 millones de parametros, el peso en precision completa ocupa aproximadamente 21 MB en float32 y unos 11 MB en float16. El consumo dominante mosquito es el de las activaciones, no los pesos; una estimacion razonable es inferior a 1 GB para lotes pequenos.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Se puede ejecutar en RTX 4090, RTX 3090, RTX 2080, T4 o incluso en CPU para usos de baja latencia.
- Cabe en GPU de consumo, incluidas integradas con suficiente memoria y en Apple Silicon.
- Opciones de despliegue: no se documentan en la model card; PyTorch es el entorno natural por el formato safetensors y el estilo PyLaia. No hay pesos GGUF publicados, por lo que llama.cpp u Ollama no estan soportados de forma nativa. vLLM y TGI no son aplicables a una CRNN discriminativa. El autor publica `model.safetensors`, `results.json`, `test_predictions.tsv` y logs de entrenamiento, lo que permite reconstruir la inferencia con el codigo de PyLaia y la configuracion descrita.
- Latencia y throughput estimados: no disponibles. Para un modelo de 5,3 millones de parametros en tareas de clasificacion de lineas, se espera del orden de milisegundos por linea en GPU de consumo, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto / entrada | Metricas publicadas | Licencia |
|---|---|---|---|---|---|
| optionb-crnn-lc-augpre43-hhdft-aug-human10bi-llmgen-50k-n100-s42 | 5.329.926 | CRNN CTC (5 conv + BiLSTM 3 capas) | Linea de imagen (longitud no documentada) | CER 0,1211; WER 0,5010 | MIT |
| `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43` (checkpoint pretrainado) | No disponible en la informacion proporcionada | CRNN CTC | No disponible | No disponible | No disponible |
| TrOCR / modelos transformer de HTR (referencia cualitativa) | No disponible en la informacion proporcionada | Vision-encoder + decodificador | Linea de imagen, hasta 512 tokens en variantes base | Requiere consulta externa | No disponible |

La comparativa directa no puede cerrarse con los datos proporcionados: el checkpoint de partida no publica numero de parametros ni metricas en la informacion disponible, y las alternativas tipo TrOCR exigirian consultar sus mallas y benchmarks. Se recomienda al evaluador comparar bajo el mismo split y el mismo protocolo de despues de decodificacion (greedy, 955 lineas, contrast stretching) que usa este run.

## Limitaciones y advertencias

- Reentrenado con solo 100 lineas de 11 escritores: el rendimiento fuera de esos estilos es incierto y el WER de 0,5010 indica una tasa de error por palabra muy alta, poco adecuada para transcripcion automatica sin revision humana.
- El conjunto de test es de dominio restringido (955 lineas del split HHD Option-B); los resultados no deben extrapolarse a otros corpus manuscritos.
- Sesgos de escritor: al usar subconjuntos anidados de 11 escritores y un 20% fijo de escritores de desarrollo, el modelo puede sobreajustar patrones de escritura concretos.
- Riesgo de alucinacion/insercion de caracteres en pasajes poco legibles; en HTR conviene aplicar revision humana y metricas de confianza.
- El modelo es una CRNN de clasificacion de secuencias: no entiende instrucciones, no admite prompts y no realiza razonamiento ni generacion libre.
- Idiomas soportados no disponibles: la model card no especifica alfabeto ni idiomas; hay que verificar el corpus subyacente antes de aplicarlo a un alfabeto distinto.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion, pero no hay garantias del autor sobre calidad o idoneidad para produccion.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre43-hhdft-aug-human10bi-llmgen-50k-n100-s42
- Split de datos HHD Option-B: https://huggingface.co/datasets/cyttic/hhd-optionb-split (referencia citada en la model card)
- Checkpoint pretrainado usado como inicializacion: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43
