# cyttic/optionb-crnn-lc-hhdonly-aug-n100-s43

## Resumen

optionb-crnn-lc-hhdonly-aug-n100-s43 es un modelo de reconocimiento optico de escritura manuscrita (HTR, *handwritten text recognition*) entrenado por cyttic. Se trata de una red neuronal convolucional recurrente (CRNN) con decodificacion CTC, construida al estilo de PyLaia, que combina cinco bloques convolucionales para la extraccion de caracteristicas visuales con una BiLSTM de tres capas para el modelado de secuencias. El modelo lee lineas de texto manuscrito y devuelve la transcripcion caracter a caracter.

El modelo forma parte de un experimento de curva de aprendizaje (*learning curve*) sobre el split HHD Option-B del autor (`cyttic/hhd-optionb-split`). Concretamente, se ha entrenado desde cero con solo 100 lineas de entrenamiento procedentes de 11 escritores, empleando subconjuntos anidados de escritores y aumentacion de datos en tiempo de entrenamiento. El checkpoint publicado corresponde a la mejor epoca sobre el conjunto de validacion fijo (20 % de escritores).

Es relevante ahora no por su rendimiento —que es nulo en la practica— sino como evidencia empirica de un punto de la curva de aprendizaje: con solo 100 lineas y 11 escritores, el modelo no aprende a transcribir. Su interes es metodologico, para estudiar como escala el HTR con el volumen de datos, no como herramienta de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN de tipo PyLaia: cinco bloques convolucionales que procesan la imagen de la linea manuscrita y extraen un mapa de caracteristicas, seguidos de una BiLSTM de tres capas que modela la secuencia temporal resultante, y una capa de salida entrenada con perdida CTC para alinear la secuencia de caracteres sin segmentacion previa. El modelo se entrena desde cero, sin inicializacion a partir de otro checkpoint.

El entrenamiento se realizo sobre el split HHD Option-B (`cyttic/hhd-optionb-split`), en la ejecucion `lc_hhdonly_n100_s43` con semilla 43. El conjunto de entrenamiento consta de 100 lineas de 11 escritores, seleccionados mediante subconjuntos anidados de escritores con `SUBSET_SEED` 42. Se aplico aumentacion de datos en tiempo de entrenamiento (modulo `exp42_pinkas/pinkas_augment.py`). La mejor epoca fue la 1 sobre el 20 % fijo de escritores de validacion, sin fase 2 de entrenamiento. El conjunto de test tiene 955 lineas, evaluadas con decodificacion greedy y entrada con estiramiento de contraste (*contrast-stretched*).

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen (HTR) mediante decodificacion CTC.
- Extraccion de caracteristicas visuales con convoluciones y modelado secuencial con BiLSTM.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No se documentan capacidades multilingues; el idioma de los datos de entrenamiento no se especifica.
- No dispone de modo de razonamiento (*thinking mode*), vision general, audio ni otras capacidades especiales.

## Casos de uso

- Estudio de curvas de aprendizaje en HTR: el modelo sirve como punto de referencia para medir el efecto del volumen de datos (100 lineas, 11 escritores) sobre el CER y el WER en un split controlado.
- Reproduccion de experimentos: al fijar semilla 43 y `SUBSET_SEED` 42, permite reproducir exactamente el resultado de esta configuracion y compararlo con ejecuciones con mas datos.
- Validacion de pipelines de evaluacion: util para comprobar que el flujo de inferencia (decodificacion greedy, estiramiento de contraste) y las metricas CER/WER funcionan correctamente antes de escalar a modelos mayores.
- Analisis de aumentacion de datos: permite aislar el efecto del modulo `pinkas_augment.py` comparando esta ejecucion con variantes sin aumentacion.
- Docencia e investigacion sobre arquitecturas CRNN-CTC: ejemplo minimo y completo (5,3 M de parametros) de una CRNN estilo PyLaia con todos los artefactos de entrenamiento publicados.
- No es adecuado para transcripcion real de manuscritos en produccion, dado su CER y WER de 1.0000 en test.

## Benchmarks y rendimiento

| Metrica | Conjunto | Resultado |
|---|---|---|
| CER | Test HHD Option-B (955 lineas, greedy) | 1.0000 |
| WER | Test HHD Option-B (955 lineas, greedy) | 1.0000 |

Un CER y un WER de 1.0000 indican que el modelo no acierta ningun caracter ni ninguna palabra en el conjunto de test: su salida no coincide con la referencia. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en precision completa, dado el tamano de 5,3 M de parametros (unos 21 MB en fp32).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien es viable en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090, etc.) y en hardware integrado.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de vision para HTR, requeriria un servidor de inferencia propio (por ejemplo, PyTorch o PyLaia).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n100-s43 | 5,3 M | no aplica | CER 1.0000 / WER 1.0000 | MIT | Hugging Face |
| Modelos CRNN-CTC de PyLaia (genericos) | no disponible | no aplica | no disponible | no disponible | no disponible |
| Alternativas HTR de la misma categoria | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa de rendimiento no puede completarse.

## Limitaciones y advertencias

- Rendimiento nulo en test: CER y WER de 1.0000 sobre 955 lineas, lo que indica que el modelo no transcribe correctamente ninguna linea.
- Entrenado con solo 100 lineas de 11 escritores, un volumen insuficiente para generalizar a escritores no vistos.
- La mejor epoca fue la 1, lo que sugiere que el modelo no llego a converger de forma util.
- No se documentan los sesgos del conjunto de datos ni la composicion demografica de los escritores.
- Riesgo alto de alucinacion en el sentido de producir transcripciones incorrectas sin senal de confianza fiable.
- No se especifican los idiomas soportados; el idioma de los datos de entrenamiento es desconocido.
- Licencia MIT: permite uso comercial, pero el rendimiento del modelo lo hace inutilizable en produccion.
- No se documentan limitaciones de longitud de linea ni el preprocesado exacto de las imagenes de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n100-s43
- Split de datos: https://huggingface.co/cyttic/hhd-optionb-split
