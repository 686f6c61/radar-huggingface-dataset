# cyttic/optionb-crnn-lc-hhdonly-aug-n1000-o44-s44

## Resumen

Este repositorio contiene un modelo de reconocimiento de texto manuscrito (Handwritten Text Recognition, HTR) basado en una red convolucional recurrente (CRNN) con decodificacion CTC, del tipo utilizado por la libreria PyLaia. Lo publica el usuario `cyttic` y forma parte de una familia de experimentos sobre el conjunto de datos HHD (Hamburg Handwritten Dataset) bajo la particion "Option-B" que el propio autor define en otro repositorio (`cyttic/hhd-optionb-split`).

El modelo concreto corresponde al experimento `lc_hhdonly_n1000_o44_s44`, una curva de aprendizaje entrenada desde cero con solo 1000 lineas de entrenamiento pertenecientes a 94 escritores, lo que lo convierte en una referencia para estudiar como se degrada el reconocimiento de lineas manuscritas cuando se reduce drasticamente el volumen de datos. La mejor epoca (la 118) se selecciono sobre un 20 % fijo de escritores de desarrollo y no se aplico fase 2 de refinamiento. En el conjunto de prueba (955 lineas, decodificacion greedy con entrada de contraste estirado) obtiene un CER de 0,0982 y un WER de 0,4077.

Con 5,33 millones de parametros, el modelo es muy ligero y puede ejecutarse en hardware modesto. Su interes practico es doble: por un lado, sirve de linea base reproducible para investigacion en HTR de bajo recurso; por otro, demuestra un pipeline completo (entrenamiento, validacion por escritor, augmentacion de datos, evaluacion con CER/WER) que puede replicarse en colecciones documentales propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas) con cabeza CTC, estilo PyLaia |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision secuencial; la longitud de entrada la fija la altura e imagen de cada linea) |
| Tipos de cuantizacion | No disponible; los pesos se publican en safetensors, presumiblemente en FP32 o FP16 |
| Idiomas soportados | No disponibles (el dataset HHD es de escritura manuscrita historica alemana) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | No disponible |
| Autor | cyttic |
| Fecha de creacion | 2026-12-28 |
| Repositorio | `cyttic/optionb-crnn-lc-hhdonly-aug-n1000-o44-s44` |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de reconocimiento de lineas manuscritas de PyLaia: una pila de 5 bloques convolucionales que reducen la resolucion vertical de la imagen de linea y extraen caracteristicas secuenciales a lo largo del eje horizontal, seguidos de una BiLSTM de 3 capas que modela el contexto bidireccional de la secuencia, y una capa lineal final que proyecta al vocabulario de caracteres. El entrene se realiza con perdida CTC y decodificacion greedy en inferencia, sin diccionario ni modelo de lenguaje externo.

El entrenamiento es desde cero (sin pesos preentrenados) sobre el split "Option-B" del corpus HHD, limitado a 1000 lineas pertenecientes a 94 escritores. Los subconjuntos de escritores siguen un esquema anidado con semilla 44, de modo que las distintas ejecuciones de la curva de aprendizaje son comparables. La augmentacion de datos esta activa durante el entrenamiento, segun el script `exp42_pinkas/pinkas_augment.py` del propio autor. La seleccion de modelo se hace sobre un 20 % fijo de escritores reservados para desarrollo, y no hay fase 2 de ajuste. El checkpoint elegido corresponde a la epoca 118. Ademas del modelo, el repositorio incluye `results.json`, `test_predictions.tsv` y los registros de entrenamiento, lo que facilita auditar la curva de aprendizaje.

## Capacidades

- Reconocimiento de texto en lineas de escritura manuscrita (HTR) a partir de imagenes previamente segmentadas en lineas.
- Decodificacion CTC sin lexico ni modelo de lenguaje, con resultado a nivel de caracter.
- Salida por linea en texto plano, apta para post-procesado o alineado con transcripciones de referencia.
- Calculo de metricas CER y WER frente a transcripciones (documentado en el repositorio, con predicciones de test publicadas).
- Entrenamiento y evaluacion reproducibles: se publican las semillas, la composicion de escritores y los logs.
- No soporta tool calling, agentes, vision de proposito general, audio ni modo "thinking" (las etiquetas think no aplican).
- Multilenguaje no disponible: esta orientado al alfabeto y las convenciones del corpus HHD.

## Casos de uso

- Linea base de investigacion en HTR de bajo recurso: con solo 1000 lineas de entrenamiento y 5,33 M de parametros, sirve como referencia para medir cuanto gana un modelo al aumentar el número de escritores o aplicar flags de augmentacion.
- Reproduccion de curvas de aprendizaje: al publicarse logs, `results.json` y predicciones de test, otro equipo puede comparar sus resultados con las mismas semillas y particiones.
- Digitalizacion de archivos historicos de pequeno volumen: para colecciones de pocos cientos o miles de lineas manuscritas de un mismo tipo documental, el modelo ofrece un punto de partida entrenable en una GPU de consumo.
- Prototipado de pipelines de transcripcion asistida: la salida por linea y las predicciones de test permiten validar el formato de entrada/salida antes de escalar a un modelo mayor.
- Deteccion de errores de segmentacion: comparando el CER por linea con las transcripciones de referencia, se pueden identificar lineas mal recortadas o mal estiradas por contraste.
- Formacion y didactica: el stack PyLaia (CNN + BiLSTM + CTC) es un ejemplo canonico de HTR explicable y ensenable, adecuado para cursos de vision por computador y reconocimiento de secuencias.
- Evaluacion de robustez a augmentacion: el experimento `lc_hhdonly_n1000_o44_s44` permite cuantificar la contribucion de `pinkas_augment.py` frente a la misma configuracion sin augmentacion.

## Benchmarks y rendimiento

Datos publicados por el autor sobre el conjunto de test (955 lineas, decodificacion greedy, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER | 0,0982 |
| WER | 0,4077 |
| Conjunto de test | 955 lineas |
| Mejor epoca | 118 |
| Particiones | 1000 lineas de訓練 (94 escritores), 20 % fijo de escritores como dev |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con modelos similares en condiciones equivalentes.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 5,33 M de parametros; en FP32 ocupa unos 21 MB de pesos y en FP16 unos 11 MB. Con activaciones, un lote de imagen de linea consume previsiblemente menos de 1 GB de VRAM, aunque no se publican mediciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A10, L4 o superiores ofrecen margen amplio. Las pruebas de evaluacion pueden ejecutarse incluso en CPU para lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna; incluso en portatiles con GPU integrada si se limita el tamano de lote.
- Opciones de despliegue: inferencia con PyTorch + PyLaia (el stack nativo del autor); exportacion a ONNX o TorchScript para servidores sin PyLaia es posible, pero no se documenta en el repositorio. vLLM, llama.cpp, Ollama y TGI no aplican por ser un modelo de vision en lugar de un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo y la arquitectura CRNN clasica, el cuello de botella esperable es el preprocesado de imagen, no la inferencia.

## Comparativa con modelos similares

No hay datos publicados en el repositorio que permitan una comparacion numerica directa con otros checkpoints de la misma serie (`lc_*`) ni con modelos como Kraken o TrOCR. A modo de referencia estructural:

| Modelo | Parametros | Arquitectura | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-lc-hhdonly-aug-n1000-o44-s44 | 5,33 M | CRNN + BiLSTM + CTC | No disponible (imagen de linea) | MIT | Hugging Face |
| Otros checkpoints `lc_*` del autor | No disponible en esta ficha | CRNN + BiLSTM + CTC | No disponible | MIT presumible | Hugging Face, no verificados en esta busqueda |
| Kraken HTR | No disponible | CRNN + CTC (PyTorch) | Imagen de linea | Apache 2.0 | Repositorio publico, no verificado en esta busqueda |
| TrOCR (Microsoft) | ~62-334 M | Vision Transformer + Transformer | 384/512 tokens de imagen | MIT | Hugging Face, no verificado en esta busqueda |

La comparativa se limita a datos conocidos de la informacion disponible; no se han publicado resultados de benchmarks comparativos.

## Limitaciones y advertencias

- El rendimiento es sensible al numero de lineas de entrenamiento: con 1000 lineas el WER ronda el 41 %, lo que limita su uso en produccion sin post-procesado o un modelo mayor.
- El modelo no usa llamada a un diccionario ni a un modelo de lenguaje, por lo que los errores de carácter no se corrigen por contexto linguistico.
- El entrenamiento cubre 94 escritores concretos del split HHD; la generalizacion a otros escritores, idiomas o alfabetos no esta demostrada.
- El corpus HHD contiene alemán histórico con convenciones ortograficas distintas de las actuales; el modelo puede introducir errores sistematicos si se aplica a documentos modernos.
- El preprocesado requiere segmentacion previa en lineas y estirado de contraste; los resultados reportados asumen ese preprocesado exacto y pueden degradarse con otro.
- Riesgo de alucinacion de caracteres en lineas con ruido, manchas o escritura muy encadenada: el CTC greedy tiende a insertar o borrar caracteres en lugar de emitir una salida vacia fiable.
- La licencia MIT permite uso comercial, pero el corpus subyacente (HHD) tiene su propia licencia y condiciones que el usuario debe verificar.
- El repo se publica con 0 descargas y no se han ejecutado verificaciones independientes de los pesos; en produccion conviene comprobar el hash y reproducir las metricas con las predicciones de test publicadas.
- No se documenta el tipo de cuantizacion ni el soporte para frameworks distintos de PyLaia, por lo que la portabilidad a ONNX o TensorRT requiere trabajo propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n1000-o44-s44
- Split de datos asociado: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
- No se han publicado resultados de benchmarks comparativos en la informacion disponible.
