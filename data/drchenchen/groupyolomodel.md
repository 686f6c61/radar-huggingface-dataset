# DrChenChen/GroupYoloModel

## Resumen

GroupYoloModel es un repositorio de modelos de visión artificial desarrollado como proyecto de grupo por SiYuan Chen, Guerau Queralt Casanova, Aniket Biswas, Dian Yu y Dinesh Ravikumar. No se trata de un modelo fundacional único, sino de una colección de detectores y segmentadores basados en la familia YOLO (YOLO11n-seg, YOLO26n-seg, YOLO26n y YOLO26s) entrenados para dos tareas concretas de visión robótica: el conteo de manzanas y la lectura del valor de resistencias eléctricas a partir de sus bandas de color.

El repositorio agrupa pesos entrenados, notebooks de presentación, datos de evaluación, registros de entrenamiento y figuras. La pieza central es un modelo conjunto YOLO26s afinado con optimización bayesiana de hiperparámetros que aborda ambas tareas, complementado por modelos especializados para segmentación del cuerpo de la resistencia, detección de bandas de color y una CNN auxiliar de clasificación de color en espacio Lab.

Es relevante como ejemplo práctico de pipeline de visión para robótica de bajo coste: usa variantes nano y small de YOLO, lo que permite despliegue en hardware modesto, y documenta el proceso completo (etiquetado, entrenamiento, umbralizado y filtrado híbrido) en notebooks ejecutables. El repositorio tiene un tamaño de 0,1 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia YOLO (YOLO11n-seg, YOLO26n-seg, YOLO26n, YOLO26s) sobre Keras/Ultralytics |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pt` (Ultralytics PyTorch) y `.keras` (CNN de color) |

## Arquitectura y entrenamiento

El repositorio combina varios modelos de detección y segmentación de la familia YOLO. Para el conteo de manzanas se emplea YOLO11n-seg con búsqueda de umbral y un filtro híbrido sobre el dataset MinneApple. Para la segmentación del cuerpo de la resistencia se usa YOLO26n-seg con etiquetas de envolvente convexa (convex-hull) y un paso de rectificación (straightening). La detección de bandas de color se realiza con YOLO26n detección combinada con una fusión de color en espacio Lab y una CNN dedicada (`band_cnn.keras`). El modelo conjunto final es un YOLO26s afinado mediante optimización bayesiana de hiperparámetros (Bayesian HPO).

No se especifican en la información disponible el número de tokens de entrenamiento (no aplica), la composición detallada de los datasets más allá de MinneApple y las fotografías de resistencias, ni si se aplicaron técnicas de aumento de datos concretas. Los registros de entrenamiento (`results.csv` de Ultralytics) y las tablas comparativas están incluidos en el repositorio, pero sus valores numéricos no se recogen en la model card.

## Capacidades

- Detección de objetos (object detection) sobre imágenes.
- Segmentación de instancias (instance segmentation) para manzanas y cuerpos de resistencia.
- Conteo de manzanas en imágenes, con umbralizado y filtrado híbrido.
- Segmentación del cuerpo de resistencias y rectificación geométrica.
- Detección de bandas de color en resistencias.
- Lectura del valor de la resistencia mediante fusión de color en espacio Lab y una CNN.
- Pipeline conjunto manzana + resistencia con un único modelo YOLO26s.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Conteo automatizado de manzanas en agricultura de precisión: el modelo YOLO11n-seg segmenta cada fruta y el filtro híbrido reduce falsos positivos, útil para estimar cosechas a partir de fotografías de campo.
- Control de calidad en líneas de montaje de resistencias: el segmentador YOLO26n-seg aísla el cuerpo de la resistencia y el paso de rectificación normaliza la imagen para su inspección.
- Lectura automática del valor de resistencias para verificación de componentes: la detección de bandas YOLO26n más la fusión Lab/CNN permite inferir el código de colores sin intervención manual.
- Robótica de manipulación con visión integrada: al usar variantes nano y small, el pipeline puede ejecutarse en GPUs de consumo o en equipos embebidos junto al brazo robótico.
- Documentación y formación: los notebooks de presentación ejecutables sirven como material didáctico para enseñar un pipeline completo de visión (etiquetado, entrenamiento, evaluación y despliegue).
- Prototipado rápido de inspección visual: el modelo conjunto YOLO26s permite validar en una sola pasada tanto el conteo de frutas como la lectura de componentes en un mismo entorno de laboratorio.
- Investigación reproducible: al incluir pesos, datos de evaluación y registros de entrenamiento bajo licencia MIT, facilita la comparación de variantes YOLO en tareas de visión industrial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye tablas comparativas y `results.csv` de Ultralytics en `training_logs/`, pero sus cifras no se detallan en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de las variantes (nano y small) se espera un consumo bajo, pero no se confirma en la información.
- GPU recomendadas: no disponible. Las variantes YOLO nano y small suelen caber en GPUs de consumo, pero el autor no lo especifica.
- ¿Cabe en GPU de consumo? No confirmado en la información; probablemente sí para las variantes nano, sin dato oficial.
- Opciones de despliegue: los pesos están en formato `.pt` (Ultralytics) y `.keras`; el notebook está pensado para ejecutarse en Google Colab. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GroupYoloModel (este) | Detección/segmentación manzana y resistencia | no disponible | no aplica | MIT | Hugging Face |
| YOLO11n-seg (Ultralytics) | Segmentación de instancias genérica | no disponible | no aplica | AGPL-3.0 / comercial | Ultralytics |
| YOLO26n / YOLO26s (Ultralytics) | Detección genérica | no disponible | no aplica | AGPL-3.0 / comercial | Ultralytics |
| Mask R-CNN (Detectron2) | Segmentación de instancias genérica | no disponible | no aplica | Apache-2.0 | GitHub |

La comparación se limita a la familia base, ya que este repositorio es un conjunto de pesos afinados sobre YOLO y no un modelo con benchmarks públicos propios. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo de visión especializado: no es un modelo de lenguaje ni soporta texto, tool calling ni agentes.
- Rendimiento limitado a los dominios entrenados (manzanas y resistencias); no se garantiza su generalización a otras frutas o componentes.
- No se documentan sesgos ni evaluaciones de robustez frente a iluminación, oclusión o variaciones de dominio.
- Riesgo de falsos positivos y negativos en el conteo y en la lectura de bandas; el autor aplica umbralizado y filtrado híbrido precisamente para mitigarlo, pero no se cuantifica la tasa de error.
- Licencia MIT para los pesos del repositorio, pero las variantes YOLO subyacentes de Ultralytics pueden estar sujetas a AGPL-3.0 o a licencia comercial; conviene verificar antes de un uso comercial en producción.
- El repositorio depende de Google Colab y de rutas concretas (`RV_BASE`), lo que puede requerir ajustes para despliegue local.
- No hay información sobre cuantización ni sobre latencia en hardware específico, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/DrChenChen/GroupYoloModel
- Ultralytics (familia YOLO): https://github.com/ultralytics/ultralytics
- Dataset MinneApple (mencionado en la model card): no disponible enlace directo en la información
- Notebooks y pesos: incluidos en el propio repositorio de Hugging Face (`MachineVision_Presentation_Final_v3.ipynb`, `Robot_Vision_Presentation.ipynb`, carpeta `weights/`)
