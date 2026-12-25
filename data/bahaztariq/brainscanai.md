# bahaztariq/BrainscanAi

## Resumen

BrainscanAi es un paquete de dos modelos de vision por computador publicados por el usuario bahaztariq dentro del proyecto NeuroVision, orientados al analisis de tumores cerebrales en resonancias magneticas (MRI) axiales. El primero es un clasificador de imagenes basado en InceptionV3 que distingue cuatro clases (glioma, meningioma, sin tumor y pituitaria) sobre imagenes RGB de 299x299 pixeles. El segundo es un detector de objetos basado en YOLOv8n que localiza la region tumoral mediante cajas delimitadoras con una unica clase "tumor".

El modelo es relevante como referencia educativa y de investigacion para pipelines de analisis de imagen medica con Keras/TensorFlow y Ultralytics, no como herramienta clinica. El repositorio ocupa 0,2 GB y se distribuye en dos ficheros: `classification/best_model.keras` y `detection/best_yolov8.pt`. No se dispone de informacion sobre el corpus de entrenamiento, la procedencia de las imagenes ni el numero de ejemplos utilizados.

La model card declara explicitamente que los modelos son solo para investigacion y educacion, no han sido validados clinicamente y no deben usarse para diagnostico. Los resultados reportados por el autor provienen de su propia particion de test (788 imagenes para deteccion) y carecen de validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | InceptionV3 (clasificacion) y YOLOv8n (deteccion de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de imagen) |
| Licencia | no disponible |
| Formato de pesos | Keras (`.keras`) y PyTorch/Ultralytics (`.pt`) |

Entrada de imagen: 299x299 RGB para el clasificador, con normalizacion a [-1, 1] (`x / 127.5 - 1.0`). Clases del clasificador: Glioma, Meningioma, No Tumor, Pituitary. Clases del detector: tumor.

## Arquitectura y entrenamiento

El clasificador emplea InceptionV3, una red convolucional profunda con modulos Inception que combinan convoluciones 1x1, 3x3 y 5x5 con max pooling en paralelo. Se aplica sobre imagenes de 299x299 RGB y produce una distribucion de probabilidad sobre cuatro clases de tumor cerebral. No se detalla si las capas del backbone estan congeladas, si se aplico fine-tuning completo ni que hiperparametros se usaron.

El detector emplea YOLOv8n, la variante nano de la familia YOLOv8 de Ultralytics, un detector de una etapa que devuelve cajas delimitadoras, confianza y clase para cada objeto detectado. No se ha publicado informacion sobre el dataset de entrenamiento, el numero de imagenes, la resolucion de entrada, las aumentaciones aplicadas ni el regimen de entrenamiento (epocas, tasa de aprendizaje, funcion de perdida). Tampoco consta uso de tecnicas como RLHF, dado que no se trata de un modelo de lenguaje.

## Capacidades

- Clasificacion de imagenes de MRI axial en cuatro categorias: glioma, meningioma, sin tumor y pituitaria.
- Deteccion de regions tumorales mediante cajas delimitadoras con una unica clase "tumor".
- Inferencia con Keras/TensorFlow para el clasificador y con Ultralytics para el detector.
- Ejecucion en CPU o GPU indistintamente, segun la disponibilidad de TensorFlow y PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de razonamiento, vision generativa, audio ni salida de texto libre.

## Casos de uso

- Docencia de vision por computador en ambito medico: el par de modelos permite ilustrar clasificacion y deteccion sobre un mismo dominio (MRI cerebral) con codigo minimo de ejemplo.
- Prototipado rapido de pipelines de analisis de imagen: permite montar una demo de clasificacion y localizacion de tumores en unas pocas lineas con `hf_hub_download`, util para validar ideas antes de invertir en datos propios.
- Investigacion en deteccion de tumores cerebrales: sirve como linea base (baseline) para comparar contra arquitecturas mas modernas o modelos entrenados con datos propios, usando las metricas reportadas como referencia.
- Generacion de conjuntos etiquetados de forma asistida: el detector puede proponer cajas candidatas sobre MRI para acelerar el etiquetado manual en un entorno de investigacion, siempre con revision humana.
- Desarrollo de interfaz de demostracion: clasificador y detector se integran facilmente en una aplicacion web de ejemplo (Gradio o Streamlit) para presentar resultados docente o de portfolio.
- Estudio comparativo de arquitecturas CNN frente a detectores: permite contrastar el comportamiento de InceptionV3 (clasificacion global) y YOLOv8n (localizacion) sobre la misma modalidad de imagen.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre su propia particion de test (788 imagenes para deteccion, sin validacion externa):

| Modelo | Metrica | Valor |
|---|---|---|
| InceptionV3 | Accuracy | 96,35% |
| YOLOv8n | mAP@0.5 | 96,79% |
| YOLOv8n | mAP@0.5:0.95 | 76,97% |
| YOLOv8n | Precision | 93,74% |
| YOLOv8n | Recall | 91,83% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no son aplicables a un modelo de vision. No hay comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- Clasificador InceptionV3: inferencia viable en CPU; en GPU, unos pocos cientos de MB de memoria adicionales sobre el framework, aunque no se especifica con exactitud.
- Detector YOLOv8n: pensado para dispositivos modestos; ejecuta en CPU, GPU de gama media y nodos perifericos. Consumo de VRAM estimado por debajo de 1 GB en FP32 (no confirmado por el autor).
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de VRAM, incluidas GTX 1650, RTX 3050, RTX 4060 o superiores. En CPU la inferencia es funcional pero mas lenta, especialmente en lotes grandes.
- Opciones de despliegue: TensorFlow/Keras para el clasificador; Ultralytics (PyTorch) para el detector. Se puede exportar YOLOv8n a ONNX, TensorRT o CoreML mediante las utilidades de Ultralytics. No hay soporte directo en vLLM, llama.cpp ni Ollama, porque no son modelos de lenguaje.
- Latencia y throughput: no disponibles; dependen del hardware y no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Licencia | Disponibilidad | Comentario |
|---|---|---|---|---|---|
| BrainscanAi (este) | Clasificacion y deteccion de tumores cerebrales en MRI | InceptionV3 + YOLOv8n | no disponible | Hugging Face (repo de 0,2 GB) | Solo investigacion y educacion, sin validacion externa |
| Alternativa A: clasificador CNN tipo ResNet-50 sobre MRI cerebral | Clasificacion | ResNet-50 | depende del repo | Habitualmente en GitHub/Hugging Face | No disponible como referencia concreta en esta ficha |
| Alternativa B: detector tipo Faster R-CNN sobre imagen medica | Deteccion | Faster R-CNN | depende del repo | Habitualmente en GitHub | Mas costoso computacionalmente, mayor precision potencial |
| Alternativa C: modelos medicos certificados (CE/FDA) | Diagnostico asistido | propietarias | propietaria | Comercial | Requieren validacion regulatoria y no son open source |

No se dispone de modelos comparables concretos identificados en la informacion proporcionada mas alla de las categorias generales anteriores.

## Limitaciones y advertencias

- No es un dispositivo medico: no ha sido validado clinicamente y no debe emplearse para diagnosticar, tratar ni tomar decisiones clinicas.
- Validacion limitada: las cifras reportadas provienen de la particion de test del propio autor y no existe validacion externa ni con datos de otras instituciones.
- Sesgo de dominio: el clasificador espera imagenes RGB de 299x299 normalizadas a [-1, 1] y MRI axiales; puede degradarse con otras modalidades, cortes no axiales, distinta intensidad o preprocesados diferentes.
- Licencia no disponible: no consta terminos de uso comercial; sin licencia explicita, no debe asumirse permiso para uso productivo.
- Posibilidad de falsos positivos y falsos negativos: los metadatos indican recall de 91,83% para deteccion, lo que implica alrededor de un 8% de tumores no detectados en el conjunto de test del autor.
- Riesgo de sobreajuste y de fuga de datos: no se documenta la separacion de pacientes entre train y test, un problema tipico en datasets de imagen medica.
- Sin informacion sobre el dataset de entrenamiento: procedencia, etica, consentimientos y composicion son desconocidos.
- Sin soporte multilingue ni de texto: no aplica a tareas de lenguaje.
- Repositorio muy reciente y con cero descargas y cero likes en el momento de la consulta; sin mantenimiento demostrado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bahaztariq/BrainscanAi
- Proyecto NeuroVision: https://github.com/bahaztariq/NeuroVision
- Ultralytics (YOLOv8): https://github.com/ultralytics/ultralytics
- TensorFlow/Keras: https://www.tensorflow.org/keras
