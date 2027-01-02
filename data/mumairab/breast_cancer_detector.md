# MUmairAB/Breast_Cancer_Detector

## Resumen

Breast_Cancer_Detector es una red neuronal convolucional pequena (3,9 millones de parametros) desarrollada por MUmairAB que clasifica parches de tejido mamario de 50 x 50 pixeles en dos clases: tejido sano o tejido con carcinoma ductal invasivo (IDC). Se entrenó desde cero con TensorFlow en 2023 sobre el conjunto Breast Histopathology Images y se distribuye en formato ONNX para inferencia ligera sin dependencias de TensorFlow.

El modelo resuelve una tarea de clasificacion binaria sobre imagenes de histopatologia y su interes practico es limitado: el propio autor lo describe como un proyecto de aprendizaje y no como un dispositivo medico. Su relevancia actual es sobre todo didactica y como referencia de pipeline minimo (imagen de entrada, score de salida) para experimentar con clasificacion de imagenes medicas.

La metrica que condiciona su uso es el recall: detecta solo el 64,3% de los parches con cancer, con una especificidad del 96,3% y una precision del 87,2%. Estas cifras lo descartan para cualquier aplicacion clinica y lo confinan a prototipos, docencia o validacion de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN secuencial (4 capas de convolucion con 256 filtros cada una + 4 capas densas) |
| Parametros totales | 3,9 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de parches RGB de 50 x 50 pixeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de imagenes, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (model.onnx); SavedModel de TensorFlow en la carpeta principal; fichero Keras en la carpeta Trained Model |

## Arquitectura y entrenamiento

La arquitectura es una CNN clasica con cuatro capas convolucionales de 256 filtros cada una, seguidas de cuatro capas densas. El modelo consume lotes de parches RGB de 50 x 50 pixeles con valores 0-255, normaliza internamente, y devuelve un score entre 0 y 1 donde 0,5 o superior indica indicios de IDC. Una version anterior con filtros de 64, 128 y 256 alcanzó un 81% de accuracy en test.

El entrenamiento se realizo sobre el dataset Breast Histopathology Images (CC0), formado por 277.524 parches de 162 portas: 198.738 sin IDC y 78.786 con IDC. La particion fue de 177.615 parches para entrenamiento, 44.403 para validacion y 55.506 para test. Se ejecutaron 20 epocas con RMSprop, learning rate de 0,001 y lotes de 32, conservando la version con menor perdida de validacion. El augmentation consistio en volteo horizontal, rotacion y zoom. El autor indica que cada version se entrenó una sola vez, de modo que no hay estimacion de varianza por semilla. La conversion a ONNX se valido frente al modelo Keras: ambos dieron el mismo score en 453 imagenes, con diferencias por debajo de 0,000001.

## Capacidades

- Clasificacion binaria de parches de histopatologia mamaria a 40x: sano frente a IDC.
- Entrada de imagenes RGB de 50 x 50 pixeles en lotes; normalizacion interna de valores 0-255.
- Salida de un score continuo 0-1 interpretable con umbral 0,5.
- Inferencia sin TensorFlow mediante ONNX Runtime.
- No soporta generacion de texto, codigo, matematicas ni razonamiento en lenguaje natural.
- No dispone de tool calling, function calling ni capacidades de agente.
- No es multimodal ni procesa audio, secuencias ni series temporales.
- No aplica capacidades multilingues: la unica modalidad de entrada son imagenes.

## Casos de uso

- Docencia en patologia digital y aprendizaje profundo: el modelo sirve como caso practico completo y reproducible (datos, entrenamiento, conversion a ONNX y metrica) para cursos y talleres sobre clasificacion de imagenes medicas.
- Validacion de infraestructura de inferencia: con un fichero ONNX de baja huella (repositorio de 0,1 GB), es util para probar pipelines de despliegue, servidores de inferencia o capas de preprocesado antes de incorporar modelos mayores.
- Preprocesado y cribado de segundo nivel en investigacion: puede usarse como filtro preliminar sobre grandes volumenes de parches para priorizar regiones candidatas a revision manual, teniendo en cuenta que cerca de un 64% de recall deja fuera un porcentaje elevado de parches positivos.
- Reproduccion de experimentos de referencia: las cifras publicadas (Cruz-Roa et al. 2014; Janowczyk y Madabhushi 2016) permiten comparar una CNN pequena entrenada desde cero frente a metodos publicados en el mismo dominio.
- Generacion de visualizaciones y estudios de cobertura: combinado con las anotaciones del dataset original, permite reconstruir portas completas a partir de parches y estudiar solapamiento entre detecciones y zonas etiquetadas como IDC, como muestra el ejemplo de la model card.
- Prototipos y demos interactivas: existe una Space asociada (BreastCancerDetector-app) que ilustra una integracion sencilla de subida de imagen y score, util como plantilla para demos no clinicas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre un 20% aleatorio de los parches del dataset Breast Histopathology Images. El conjunto de test tiene 55.506 parches, de los cuales 15.758 son cancerosos.

| Metrica | Valor |
|---|---|
| Accuracy | 87,2% |
| Recall (parches con cancer detectados) | 64,3% |
| Precision (aciertos al predecir cancer) | 87,2% |
| Specificity (parches sanos reconocidos) | 96,3% |

Matriz de confusion declarada:

| | Modelo dice sano | Modelo dice cancer |
|---|---|---|
| Parche sano | 38.267 | 1.481 |
| Parche con cancer | 5.632 | 10.126 |

Contexto de interpretacion: el 72% de los parches son sanos, de modo que un clasificador trivial que responda siempre "sano" alcanzaria un 72% de accuracy. La cifra de 87,2% debe leerse junto al recall de 64,3%, que implica que se escapan 5.632 de los 15.758 parches cancerosos del test. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: minimo; con 3,9 millones de parametros y entrada de 50 x 50 x 3, la inferencia cabe holgadamente en menos de 1 GB de memoria, incluso en CPU.
- GPU recomendadas: no se requiere GPU. Cualquier GPU consumer (por ejemplo RTX 3060 o superior) acelera el procesamiento por lotes, pero no es necesaria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna y tambien en CPU. Para lotes grandes de parches, el cuello de botella sera el almacenamiento y el preprocesado de imagenes, no el modelo.
- Opciones de despliegue: ONNX Runtime (recomendada por el autor, sin dependencias de TensorFlow); TensorFlow SavedModel en la carpeta principal; fichero Keras en la carpeta Trained Model. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible; el autor no publica mediciones de latencia ni de imagenes por segundo.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia cualitativa, el propio autor menciona su version previa con filtros de 64, 128 y 256, que obtuvo un 81% de accuracy en test frente al 87,2% de la version actual, y cita dos trabajos previos de clasificacion de IDC en domain (Cruz-Roa et al. 2014; Janowczyk y Madabhushi 2016) sin ofrecer una tabla comparativa de metricas.

| Modelo | Parametros | Entrada | Licencia | Notas |
|---|---|---|---|---|
| Breast_Cancer_Detector (actual) | 3,9 M | Parche 50 x 50 RGB | MIT | 87,2% accuracy, 64,3% recall (autor) |
| Version previa (64/128/256 filtros) | no disponible | Parche 50 x 50 RGB | MIT | 81% accuracy en test (autor) |
| Alternativas de la literatura | no disponible | No disponible | no disponible | Sin metricas comparables en la informacion disponible |

## Limitaciones y advertencias

- No es un dispositivo medico y no debe usarse para diagnostico; el propio autor lo advierte explicitamente.
- Recall bajo: se pierden 5.632 de los 15.758 parches cancerosos del test (36% de los positivos). Cualquier uso de cribado generaria un alto volumen de falsos negativos.
- Fuga de datos por paciente: los parches se dividieron aleatoriamente, de modo que parches de un mismo paciente pueden aparecer en entrenamiento y en test. El rendimiento sobre pacientes nuevos sera probablemente inferior.
- Un solo dataset y una sola modalidad de adquisicion: todas las portas se escanearon a 40x. No se han probado otros escaneres, tinciones ni magnificaciones.
- Granularidad de parche: el modelo solo ve el tejido de un parche de 50 x 50 pixeles, sin contexto circundante, y no emite ningun resultado a nivel de paciente.
- Entrenamiento unico: cada version se entrenó una sola vez, por lo que no se conoce el efecto del azar ni la variabilidad entre ejecuciones.
- El notebook de GitHub se volvio a ejecutar en diciembre de 2026 y produce resultados ligeramente distintos a los del fichero publicado; las cifras de la tabla corresponden a los ficheros de esta pagina.
- Sesgos conocidos: no se documentan analisis de sesgo por subgrupo de pacientes, centro o caracteristicas demograficas.
- Licencia MIT: permite uso comercial y modificacion con atribucion; sin embargo, la licencia no subsana las limitaciones tecnicas ni la advertencia de no uso clinico.
- Repositorio pequeno (0,1 GB) y con 93 descargas: soporte y mantenimiento comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MUmairAB/Breast_Cancer_Detector
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/MUmairAB/BreastCancerDetector-app
- Codigo en GitHub: https://github.com/MUmairAB/Breast-Cancer-Detection-using-CNNs-in-TensorFlow
- Dataset Breast Histopathology Images (Kaggle): https://www.kaggle.com/datasets/paultimothymooney/breast-histopathology-images
- DOI del modelo: https://doi.org/10.57967/hf/0774
- Referencia Cruz-Roa et al. (2014): https://doi.org/10.1117/12.2043872
- Referencia Janowczyk y Madabhushi (2016): https://doi.org/10.4103/2153-3539.186902
