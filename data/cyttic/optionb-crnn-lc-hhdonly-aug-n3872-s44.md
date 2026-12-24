# cyttic/optionb-crnn-lc-hhdonly-aug-n3872-s44

## Resumen

`optionb-crnn-lc-hhdonly-aug-n3872-s44` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Se trata de una red neuronal recurrente convolucional (CRNN) con salida CTC, orientada a la lectura de lineas de texto manuscrito, entrenada desde cero sobre el split HHD Option-B del propio autor (`cyttic/hhd-optionb-split`).

El modelo sigue el esquema clasico de PyLaia: cinco bloques convolucionales para extraer caracteristicas de la imagen de la linea, seguidos de una BiLSTM de tres capas y una cabeza CTC para la decodificacion de la secuencia de caracteres. Con alrededor de 5,33 millones de parametros de pesos, es un modelo muy ligero, pensado para entrenamiento e inferencia en un unico dispositivo y no para despliegue conversacional.

Su relevancia es experimental: forma parte de una curva de aprendizaje (*learning curve*) que mide el efecto del numero de lineas de entrenamiento en el rendimiento, en este caso 3872 lineas de 343 escritores distintos, con aumento de datos activado. El checkpoint reportado alcanza CER 0,0716 y WER 0,3097 sobre un conjunto de test de 955 lineas, lo que lo convierte en una referencia acotada y reproducible para tareas de transcripcion de manuscritos con presupuesto de datos reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con salida CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de transcripcion de lineas, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica con salida Connectionist Temporal Classification. Los cinco bloques convolucionales extraen un mapa de caracteristicas de la imagen de la linea manuscrita; la secuencia resultante se pasa a una BiLSTM de tres capas que modela el contexto bidireccional a lo largo de la linea, y finalmente la cabeza CTC permite alinear la secuencia de caracteres sin segmentacion previa a nivel de caracter.

El entrenamiento se realizo desde cero (*from scratch*) sobre el split HHD Option-B, con la ejecucion `lc_hhdonly_n3872_s44` y semilla 44. El conjunto de entrenamiento consta de 3872 lineas procedentes de 343 escritores, definido mediante subconjuntos anidados de escritores (`SUBSET_SEED 42`). La seleccion del punto de corte se hizo por mejor epoca (epoca 99) sobre un 20 % de escritores de desarrollo fijos, sin fase 2. El aumento de datos estaba activado (`exp42_pinkas/pinkas_augment.py`). La inferencia de test se realizo con decodificacion greedy y entrada con contraste estirado.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea: convierte una imagen de linea de manuscrito en una secuencia de caracteres.
- Decodificacion CTC con estrategia greedy, sin necesidad de segmentacion por caracter.
- Transcripcion de manuscritos con vocabulario y escrituras restringidas al dominio del split HHD.
- Tareas de evaluacion estandar en HTR: calculo de CER (Character Error Rate) y WER (Word Error Rate).
- No soporta generacion de texto libre, razonamiento, codigo, matematicas ni vision general.
- No dispone de tool calling, capacidades de agente ni modo de razonamiento.
- Capacidades multilingues no documentadas.

## Casos de uso

- Evaluacion de metodo de entrenamiento en HTR: sirve como punto de comparacion reproducible para medir el efecto de la cantidad de escritores y lineas de entrenamiento en la curva de aprendizaje.
- Transcripcion de lineas manuscritas en proyectos de digitalizacion de archivos historic, siempre que el dominio y la escritura se correspondan con el split HHD.
- Linea base ligera para experimentos de HTR: con 5,33 M de parametros se puede entrenar y evaluar rapidamente en un solo dispositivo.
- Estudio de aumento de datos: el modelo con `pinkas_augment.py` activado permite evaluar la contribucion del data augmentation al CER/WER.
- Prototipado de pipelines OCR para entornos con recursos limitados: la huella de memoria reducida facilita su despliegue en CPU o GPU de gama baja.
- Analisis de error modelo-especifico: los ficheros `test_predictions.tsv` permiten auditar el tipo de confusiones por caracter y palabra en el conjunto de test.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| CER (test, greedy, contraste estirado) | 0,0716 |
| WER (test, greedy, contraste estirado) | 0,3097 |
| Tamano del conjunto de test | 955 lineas |
| Epoca seleccionada | 99 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida por el tamano del modelo (5,33 M de parametros); el checkpoint de pesos safetensors puede cargarse en CPU o en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPUs integradas y en cualquier GPU de consumo (por ejemplo RTX 3060 o superior) para procesamiento por lotes.
- Cabe en GPU de consumo: si, practicamente en cualquiera, dado el numero paramentrico.
- Opciones de despliegue: carga directa con PyTorch/transformers o el propio framework de PyLaia; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Estado |
|---|---|---|---|---|
| cyttic/optionb-crnn-lc-hhdonly-aug-n3872-s44 | 5,33 M | CRNN + CTC (HTR) | CC BY-NC-SA 4.0 | Disponible |
| Otros modelos CRNN CTC de HTR | no disponible | CRNN + CTC | no disponible | No disponible |
| Modelos fundacionales de vision-lenguaje | no disponible | Transformer multimodal | no disponible | No disponible |

No se dispone de una comparativa cuantitativa con modelos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligatoria la comparticion bajo la misma licencia.
- Entrenado con solo 3872 lineas y 343 escritores: la generalizacion a otros escritores, vocabularios y estilos de escritura es limitada.
- El WER de 0,3097 indica que casi una de cada tres palabras no se transcribe exactamente en el test; no apto para transcripcion sin revision humana.
- No es un modelo de lenguaje: no admite prompts, instrucciones, tool calling ni razonamiento multietapa.
- Riesgo de sesgo derivado del corpus HHD y de los escritores concretos del split; no documentado.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o mantenimiento en produccion.
- Idiomas y caracteres soportados no documentados: no asumir cobertura de alfabetos ni idiomas fuera del dominio del corpus.
- Resultados reportados en una unica semilla (44) y una configuracion determinada, sin intervalos de confianza.

## Enlaces

- [Hugging Face - cyttic/optionb-crnn-lc-hhdonly-aug-n3872-s44](https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n3872-s44)
- [Split HHD Option-B - cyttic/hhd-optionb-split](https://huggingface.co/datasets/cyttic/hhd-optionb-split)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
