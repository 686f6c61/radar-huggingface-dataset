# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s43

## Resumen

El modelo `cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s43` es un sistema de reconocimiento de escritura manuscrita (HTR, *handwritten text recognition*) basado en una red neuronal convolucional recurrente (CRNN) con decodificacion CTC. Lo desarrolla el usuario `cyttic` y se publica bajo licencia MIT. No es un modelo de lenguaje: es un lector de lineas de texto manuscrito que convierte una imagen de una linea de escritura en su transcripcion de caracteres.

La arquitectura sigue el estilo PyLaia: cinco bloques convolucionales para la extraccion de rasgos visuales seguidos de una BiLSTM de tres capas que modela la secuencia temporal antes de la capa de salida CTC. El modelo tiene 5.329.926 parametros totales, un tamano muy contenido que lo situa en la categoria de modelos ligeros desplegables en CPU o en GPU de consumo.

El checkpoint forma parte de un experimento de curva de aprendizaje (*learning curve*) sobre el split HHD Option-B del autor (`cyttic/hhd-optionb-split`). Se entrena con 2000 lineas de 177 escritores y parte del modelo preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. Su interes es metodologico: mide el rendimiento de un lector CRNN cuando se reduce drasticamente el volumen de datos de entrenamiento, con CER de 0.0710 y WER de 0.3085 en test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas) con CTC, estilo PyLaia |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision sobre lineas de imagen; no hay ventana de tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (depende del alfabeto del corpus HHD de entrenamiento) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Entrada | imagen de linea manuscrita (preprocesado con contraste estirado, *contrast-stretched*) |
| Salida | secuencia de caracteres decodificada con CTC greedy |
| Semilla | 43 |
| Epoca optima | 71 |

## Arquitectura y entrenamiento

La red es una CRNN clasica de reconocimiento de texto manuscrito: cinco bloques convolucionales que reducen la imagen de linea a un mapa de rasgos, una BiLSTM de tres capas que recorre la secuencia horizontal y una capa lineal final con decodificacion CTC. Este diseno, heredado de PyLaia, es el estandar en HTR historico y permite alinear secuencias de longitud variable sin segmentacion previa de caracteres.

El entrenamiento se realizo sobre el split HHD Option-B (`cyttic/hhd-optionb-split`) con la configuracion `lc_wgsaug_n2000_s43`: 2000 lineas de entrenamiento procedentes de 177 escritores, seleccionadas mediante subconjuntos anidados de escritores con `SUBSET_SEED 42`. Se parte del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se aplica aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). La validacion usa un 20 % fijo de escritores de *dev*; la mejor epoca fue la 71 y no hubo fase 2 de ajuste. El test consta de 955 lineas evaluadas con decodificacion greedy sobre entrada con contraste estirado.

## Capacidades

- Reconocimiento de lineas de escritura manuscrita (transcripcion imagen a texto) mediante CTC.
- Modelado de secuencias de longitud variable sin segmentacion previa de caracteres.
- Robustez parcial a variaciones de escritor gracias al aumento de datos y al preentrenamiento sobre un corpus mayor.
- Entrenamiento con subconjuntos reducidos de escritores (curva de aprendizaje), util para estudiar el regimen de pocos datos.
- No soporta *tool calling*, agentes, vision general, audio ni modo de razonamiento: es un modelo especializado de HTR.
- Capacidades multilingues: no disponible; limitado al alfabeto y dominio del corpus HHD.

## Casos de uso

- Digitalizacion de archivos historicos: transcripcion automatica de lineas manuscritas en proyectos de humanidades digitales, con la salvedad de que el CER de 0.0710 exige revision humana posterior.
- Estudio de curvas de aprendizaje en HTR: el checkpoint sirve como punto de referencia para medir cuanto baja el CER al aumentar el numero de lineas de entrenamiento (aqui, 2000 lineas de 177 escritores).
- Baseline ligero para experimentos academicos: sus 5,3 M de parametros permiten entrenar y evaluar rapidamente en una sola GPU, comparando preprocesados, aumentos de datos o subconjuntos de escritores.
- Prototipado de pipelines de transcripcion en CPU: el tamano reducido permite inferencia en maquina sin GPU para validar el flujo completo (imagen, preprocesado, decodificacion CTC, postproceso).
- Generacion de transcripciones de referencia para anotacion asistida: el modelo propone una hipotesis inicial que un annotador corrige, reduciendo el coste de transcripcion manual.
- Investigacion sobre aumento de datos: al habilitar y deshabilitar `pinkas_augment.py` se puede aislar su efecto en el WER con un presupuesto de datos fijo.
- Evaluacion de robustez por escritor: con subconjuntos anidados de escritores se puede analizar la degradacion del modelo ante escritores no vistos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (955 lineas, decodificacion greedy, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER (test) | 0.0710 |
| WER (test) | 0.3085 |
| Lineas de entrenamiento | 2000 |
| Escritores de entrenamiento | 177 |
| Mejor epoca | 71 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 5,3 M de parametros los pesos ocupan aproximadamente 21 MB en fp32 y unos 11 MB en fp16.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 4090 o A100 estan sobredimensionadas para inferencia, aunque agilizan el entrenamiento y la evaluacion por lotes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer e incluso en CPU para inferencia por lineas.
- Opciones de despliegue: no hay variantes GGUF ni integraciones publicadas; el despliegue requiere cargar los pesos safetensors con PyTorch y el codigo de la arquitectura del autor (estilo PyLaia). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s43 | 5,3 M | HTR de lineas (CRNN+CTC) | 0.0710 | MIT | Hugging Face |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k (preentrenado base) | no disponible | HTR de lineas (CRNN+CTC) | no disponible | no disponible | Hugging Face |
| Modelos PyLaia genericos | variable | HTR de lineas | no disponible | variable | Repositorios PyLaia |

La comparacion con alternativas de la misma categoria no puede completarse con datos numericos porque la informacion proporcionada no incluye resultados de otros checkpoints.

## Limitaciones y advertencias

- Modelo especializado en HTR: no genera texto libre ni responde a instrucciones; no debe evaluarse como modelo de lenguaje.
- El CER de 0.0710 y el WER de 0.3085 implican errores frecuentes a nivel de palabra; en produccion es necesario un paso de revision o correccion humana.
- Entrenado con solo 2000 lineas de 177 escritores: la generalizacion a escritores, dominios o alfabetos fuera del corpus HHD es limitada.
- El preprocesado de entrada (contraste estirado) forma parte del pipeline evaluado; usar otra normalizacion puede degradar el rendimiento.
- Sesgos conocidos: no documentados en la informacion disponible; cabe esperar sesgo hacia los estilos de escritura del corpus HHD.
- Riesgo de alucinacion: en HTR se manifiesta como sustituciones o inserciones de caracteres plausibles, no como texto inventado de forma deliberada.
- Licencia MIT: permite uso comercial, pero no se documentan garantias ni condiciones adicionales mas alla de la licencia.
- No se publican variantes cuantizadas ni integraciones de despliegue; la puesta en produccion exige reimplementar la carga del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s43
- Split de datos: https://huggingface.co/cyttic/hhd-optionb-split
- Checkpoint preentrenado base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
