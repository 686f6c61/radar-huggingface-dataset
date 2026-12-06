# DrChenChen/GroupYoloModel

## Resumen

GroupYoloModel es un proyecto grupal de vision artificial para robotica desarrollado por un equipo de cinco autores (SiYuan Chen, Guerau Queralt Casanova, Aniket Biswas, Dian Yu y Dinesh Ravikumar) y publicado en Hugging Face bajo el identificador DrChenChen/GroupYoloModel. No se trata de un modelo de lenguaje ni de un modelo fundacional, sino de una coleccion de pesos YOLO entrenados para dos tareas concretas de vision robotica: el conteo de manzanas sobre el dataset MinneApple y la lectura del codigo de colores de resistencias electronicas.

El repositorio incluye varios modelos especializados: YOLO11n-seg para segmentacion de manzanas, YOLO26n-seg para segmentacion del cuerpo de la resistencia, YOLO26n para deteccion de bandas de color, una CNN auxiliar en Keras para clasificacion de color y un modelo conjunto YOLO26s afinado con optimizacion bayesiana de hiperparametros (HPO) que aborda ambas tareas. La libreria declarada es Keras, aunque los pesos principales se entrenaron con Ultralytics (PyTorch) y se exportan en formato .pt.

Su relevancia es acotada y de nicho: sirve como referencia reproducible para pipelines de vision en robotica educativa o de laboratorio, con licencia MIT y un notebook de demostracion con todas las salidas guardadas. No dispone de datos de benchmarks estandar publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia YOLO (YOLO11n-seg, YOLO26n-seg, YOLO26n det, YOLO26s) + CNN en Keras para color |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos .pt y .keras sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | .pt (Ultralytics/PyTorch) y .keras (CNN de color) |

## Arquitectura y entrenamiento

El proyecto agrupa varios modelos de la familia YOLO con cabeceras de deteccion y segmentacion de instancias. El modulo de conteo de manzanas emplea YOLO11n-seg sobre el dataset MinneApple, con busqueda de umbral (threshold search) y un filtro hibrido para consolidar las detecciones. El modulo de resistencias usa YOLO26n-seg con etiquetas generadas por envolvente convexa (convex-hull) y un paso de rectificacion (straightening) de la imagen, mientras que la deteccion de bandas de color se realiza con YOLO26n deteccion combinada con una fusion de color en espacio Lab y una CNN dedicada. El modelo conjunto final es un YOLO26s afinado mediante optimizacion bayesiana de hiperparametros que integra ambas tareas.

No se especifican en la informacion disponible el numero de tokens ni la composicion detallada de los datasets de entrenamiento mas alla de MinneApple y las imagenes propias de resistencias. Tampoco se documentan tecnicas de RLHF, DPO ni innovaciones de decodificacion, dado que son modelos de vision supervisados de forma clasica. El repositorio incluye los registros de entrenamiento (results.csv de Ultralytics) y tablas comparativas, pero sus cifras no se recogen en la informacion proporcionada.

## Capacidades

- Deteccion y segmentacion de instancias de manzanas para conteo automatico.
- Segmentacion del cuerpo de resistencias electronicas.
- Deteccion de bandas de color en resistencias y lectura de su valor mediante fusion Lab/CNN.
- Modelo conjunto que aborda conteo de manzanas y lectura de resistencias en un unico pipeline (YOLO26s).
- Vision por computador para robotica (robot-vision), orientada a tareas de percepcion en entornos controlados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking), vision generativa, audio ni otras capacidades fundacionales.

## Casos de uso

- Conteo automatico de manzanas en agricultura de precision: el modelo YOLO11n-seg segmenta cada fruto en imagenes de campo (MinneApple) y el filtro hibrido consolida las detecciones para estimar el rendimiento de una parcela.
- Inspeccion de componentes electronicos en linea de montaje: el modelo YOLO26n-seg localiza el cuerpo de la resistencia y el detector de bandas lee su valor, permitiendo verificacion automatica de componentes.
- Robotica educativa y de laboratorio: el notebook con salidas guardadas y los pesos incluidos permiten reproducir el pipeline completo en Google Colab sin reentrenar.
- Clasificacion de color en entornos con iluminacion variable: la fusion en espacio Lab mas la CNN de color aportan robustez frente a cambios de iluminacion en la lectura de bandas.
- Prototipado rapido de pipelines de vision: los scripts de entrenamiento con Ultralytics y los registros results.csv sirven de base para adaptar el flujo a nuevas clases de objetos.
- Demostracion de segmentacion de instancias en docencia: el modelo conjunto YOLO26s ejemplifica la integracion de dos tareas de percepcion en un solo modelo afinado con HPO bayesiana.
- Verificacion de stock en almacen de componentes: la deteccion de bandas permite inventariar resistencias por valor de forma semiautomatica a partir de fotografias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano de los modelos (variantes n y s de YOLO, repositorio de 0,1 GB), la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente para las variantes n y s; para entrenamiento se recomienda una GPU con al menos 8-12 GB de VRAM.
- Cabe en GPU consumer: si, las variantes YOLO11n, YOLO26n y YOLO26s estan disenadas para hardware modesto.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX/TensorRT via Ultralytics, y Keras para la CNN de color; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GroupYoloModel | Deteccion/segmentacion (manzanas, resistencias) | no disponible | no aplica | MIT | Hugging Face |
| YOLO11 (Ultralytics) | Deteccion/segmentacion generica | variantes n/s/m/l/x | no aplica | AGPL-3.0 / comercial | Ultralytics |
| YOLOv8 (Ultralytics) | Deteccion/segmentacion generica | variantes n/s/m/l/x | no aplica | AGPL-3.0 / comercial | Ultralytics |
| Mask R-CNN (Detectron2) | Segmentacion de instancias | ~44M (ResNet-50 FPN) | no aplica | Apache 2.0 | GitHub |

La comparativa es orientativa: GroupYoloModel es un conjunto de pesos especializados derivados de la familia YOLO, no un modelo generico. No se dispone de cifras de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision de nicho: solo cubre conteo de manzanas y lectura de resistencias; no es un modelo de proposito general.
- Sesgos conocidos: no documentados; el rendimiento depende de la distribucion de MinneApple y de las fotografias propias de resistencias.
- Riesgo de error en lectura de bandas: la fusion de color puede fallar con iluminacion extrema, reflejos u oclusiones; no se reportan tasas de error.
- Limitaciones de idioma: no aplica, al no procesar texto.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de las dependencias (Ultralytics YOLO se distribuye bajo AGPL-3.0 o licencia comercial), lo que puede condicionar el despliegue en produccion.
- Caveat de produccion: el repositorio es un proyecto academico con 0 descargas y 1 like; no hay garantias de mantenimiento ni validacion externa.
- Los pesos .pt dependen de la version de Ultralytics; cambios de version pueden romper la carga.

## Enlaces

- Hugging Face: https://huggingface.co/DrChenChen/GroupYoloModel
- Ultralytics (framework de entrenamiento): https://github.com/ultralytics/ultralytics
- Dataset MinneApple: https://github.com/nicolaskon/ MinneApple (referencia del dataset citado en la model card)
- Notebook de demostracion: incluido en el repositorio (`Robot_Vision_Presentation.ipynb`)
