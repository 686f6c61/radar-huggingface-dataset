# cyttic/optionb-crnn-lc-hhdonly-aug-n3872-s43

## Resumen

`optionb-crnn-lc-hhdonly-aug-n3872-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado desde cero por el usuario `cyttic`. Se trata de una red CRNN con decodificacion CTC, compuesta por 5 bloques convolucionales y una BiLSTM de 3 capas al estilo de la herramienta PyLaia, orientada a la lectura de lineas de texto manuscrito sobre el particionado HHD Option-B (`cyttic/hhd-optionb-split`).

El modelo pertenece a una curva de aprendizaje experimental: se entreno con 3872 lineas de entrenamiento procedentes de 343 escritores (subconjuntos anidados de escritores, con `SUBSET_SEED 42`), y se selecciono la mejor epoca (80) sobre un 20 % fijo de escritores de validacion. No hay fase 2 de refinamiento.

Su interes practico es limitado pero claro para investigadores: sirve como punto de referencia reproducible en estudios de escalado de datos para HTR y como modelo de linea independiente con 5.329.926 parametros, con un CER del 0,0699 y un WER del 0,3041 en el conjunto de test (955 lineas, decodificacion greedy con realce de contraste en la entrada). La licencia es no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de linea con entrada de imagen y longitud de secuencia variable segun la linea) |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | No disponibles (el corpus HHD es de escritura manual historica; el modelo opera a nivel de simbolo/linea) |
| Licencia | CC-BY-NC-SA 4.0 |
| Formato de pesos | safetensors (`model.safetensors`), acompanado de `results.json`, `test_predictions.tsv` y registros de entrenamiento |

## Arquitectura y entrenamiento

La red es una CRNN clasica de PyLaia: cinco bloques convolucionales que extraen caracteristicas de la imagen de la linea de texto, seguidos de una BiLSTM de tres capas que modela la secuencia y una cabeza de salida con CTC para decodificar los caracteres sin segmentacion previa. El entrenamiento se realizo desde cero, por lo que no hay inicializacion desde pesos preentrenados.

El experimento corresponde a la ejecucion `lc_hhdonly_n3872_s43` (semilla 43) sobre el particionado HHD Option-B. El conjunto de entrenamiento tiene 3872 lineas de 343 escritores, construido mediante subconjuntos anidados de escritores con semilla 42, sin fase 2. La mejor epoca en el 20 % fijo de escritores de desarrollo fue la 80. El entrenamiento empleo *augmentation* (referenciado como `exp42_pinkas/pinkas_augment.py`). En evaluacion se aplico realce de contraste a la imagen de entrada y decodificacion greedy.

## Capacidades

- Reconocimiento de texto manuscrito y transcripcion de imagenes de linea (HTR) mediante salida CTC.
- Entrada de imagen de linea a nivel de documento; no es un modelo de lenguaje generativo.
- Decodificacion greedy de la secuencia de caracteres predicha.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento explicito, vision generativa ni audio.
- Capacidad multilingue no documentada; el comportamiento es sensible al alfabeto del corpus de entrenamiento.

## Casos de uso

- Investigacion de curvas de aprendizaje en HTR: el nombre y la metodologia (`n3872`, subconjuntos anidados de escritores) permiten usarlo como punto de medida reproducible para extrapolar el CER y el WER con volumenes crecientes de datos.
- Transcripcion de lineas manuscritas historicas: puede aplicarse linea a linea sobre recortes de documento para obtener transcripciones automaticas sin segmentar caracteres.
- Generacion de datos etiquetados preliminares: sus predicciones (`test_predictions.tsv`) sirven como borrador para revision humana en corpus manuscritos, reduciendo el coste de anotacion.
- Linea base en evaluaciones de HTR: con CER 0,0699 y WER 0,3041 sobre 955 lineas de test, es un referente cuantitativo para comparar modelos de mayor tamano o con preentrenamiento.
- Estudio del efecto del *augmentation* (realce de contraste en test, `pinkas_augment.py`): permite aislar la contribucion de las tecnicas de aumento en el rendimiento final.
- Prototipado de pipelines de lectura de lineas en entornos de investigacion, con 5,3 M de parametros y un repositorio de tamano practicamente nulo en el Hub.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,0699 | Test, 955 lineas, greedy, entrada con realce de contraste |
| WER | 0,3041 | Test, 955 lineas, greedy, entrada con realce de contraste |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican a este tipo de modelo) en la informacion disponible. No hay comparativas explicitas con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 5.329.926 parametros, la inferencia en FP32 rondaria unas decenas de MB de pesos, pero el consumo real depende de la longitud de secuencia y del lote.
- GPU recomendadas: no documentadas por el autor; por tamano, cualquier GPU consumer puede ejecutar la inferencia.
- Cabe en GPU consumer: si, previsiblemente en cualquiera (GTX/RTX de gama media o superior); tambien en CPU para lotes pequenos.
- Opciones de despliegue: no se documentan; al ser una CRNN CTC estilo PyLaia, el entorno natural es la propia herramienta PyLaia con safetensors como formato de pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tipo | CER/WER publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n3872-s43 | 5.329.926 | CRNN CTC de linea (BiLSTM 3 capas) | CER 0,0699 / WER 0,3041 (test HHD Option-B) | CC-BY-NC-SA 4.0 | Hugging Face, 0 descargas |
| Otros modelos CRNN de PyLaia sobre HTR | No disponible | CRNN CTC | No disponible | Variable | No disponible en la informacion proporcionada |
| Modelos transformer HTR (p. ej. TrOCR) | No disponible | Transformer encoder-decoder | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos comparables verificados en la informacion proporcionada para modelos de la misma categoria, por lo que no se presentan valores numericos de terceros.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA 4.0: prohibido el uso comercial; cualquier obra derivada debe compartirse con la misma licencia y con atribucion.
- Modelo entrenado desde cero con solo 3872 lineas y 343 escritores: la generalizacion a escritores, estilos o periodos fuera del particionado HHD es limitada.
- El WER (0,3041) es sensiblemente superior al CER (0,0699), lo que indica errores frecuentes en palabras (separacion, sustituciones y omisiones) pese a una tasa de error por caracter moderada.
- El rendimiento reportado corresponde a decodificacion greedy con entrada realzada en contraste; sin ese preprocesado los resultados pueden degradarse.
- No hay informacion sobre sesgos, idiomas ni alfabeto efectivamente soportado.
- No apto para tareas de generacion de texto, tool calling ni agentes: es exclusivamente un modelo de reconocimiento de lineas.
- El repositorio aparece con 0 descargas y 0 likes, y el tamano reportado es 0.0 GB; el modelo tiene un uso experimental y no cuenta con soporte comunitario verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n3872-s43
- Particionado de referencia: `cyttic/hhd-optionb-split` (referenciado en la model card; no se proporciona URL completa)
- Script de aumento citado: `exp42_pinkas/pinkas_augment.py` (referenciado en la model card; no se proporciona URL)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
