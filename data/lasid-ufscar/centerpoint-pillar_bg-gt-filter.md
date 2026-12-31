# LaSID-UFSCar/CenterPoint-Pillar_BG-GT-Filter

## Resumen

CenterPoint-Pillar_BG-GT-Filter es un modelo de deteccion de objetos 3D sobre nubes de puntos LiDAR, desarrollado por el laboratorio LaSID de la Universidad Federal de Sao Carlos (UFSCar). Se enmarca en la familia de detectores CenterPoint con representacion en pillars (voxelizacion en columnas sobre el plano BEV) y anade un mecanismo de filtrado de fondo basado en ground truth, orientado a reducir falsos positivos en escenarios con ruido y objetos pequenos.

El modelo se distribuye como checkpoint para el framework de deteccion 3D de CenterPoint/BEVFusion y se evalua sobre el conjunto de datos nuScenes, el benchmark estandar para conduccion autonoma con LiDAR de 32 lineas. El repositorio ocupa 0,2 GB, lo que corresponde a un unico checkpoint de pesos en lugar de una coleccion completa de variantes.

Es relevante ahora porque los detectores 3D basados en LiDAR siguen siendo el cuello de botella de percepcion en vehiculos autonomos, y propuestas como el filtrado BG-GT abordan el problema del desbalance entre puntos de fondo y puntos de objeto, que degrada la precision en clases poco frecuentes. El modelo se publica bajo licencia MIT, lo que facilita su uso academico y comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CenterPoint con representacion en pillars sobre BEV (backbone de tipo PointPillars/CenterPoint) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; entrada variable de nube de puntos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de vision 3D) |
| Licencia | MIT |
| Formato de pesos | no disponible (checkpoint de framework, repo de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma CenterPoint aplicado a una representacion en pillars: la nube de puntos LiDAR se proyecta sobre una rejilla BEV (bird's-eye view) mediante codificacion de pillars, y un backbone de tipo convolutional extrae mapas de caracteristicas que alimentan cabezas de deteccion basadas en centroides de objeto. La innovacion declarada en el nombre del checkpoint, BG-GT-Filter, consiste en un filtro de fondo guiado por ground truth que reduce la contribucion de puntos o celdas de fondo durante el procesado, atenuando el desbalance extremo entre fondo y objeto caracteristico de nuScenes.

Los datos de entrenamiento corresponden al dataset nuScenes, evaluado con las metricas oficiales mAP y NDS. No se dispone en la informacion proporcionada de detalles sobre numero de iteraciones, augmentacion, funciones de perdida concretas, ni si se emplearon tecnicas de destilacion o refinamiento adicional. El checkpoint esta asociado a una publicacion arXiv (2612.45651) y a un repositorio GitHub del laboratorio LaSID-UFSCar, que es donde se documenta el procedimiento de entrenamiento e inferencia.

## Capacidades

- Deteccion de objetos 3D en nubes de puntos LiDAR mediante representacion en pillars sobre BEV.
- Localizacion de centroides, dimensiones y orientacion de objetos en 3D (formato propio de CenterPoint).
- Evaluacion sobre nuScenes con metricas estandar mAP y NDS.
- Filtrado de fondo guiado por ground truth (mecanismo BG-GT) para reducir falsos positivos.
- Procesado de entradas de nube de puntos de longitud variable, sin ventana de contexto fija.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues: es un modelo puramente de percepcion 3D.
- No dispone de modo de razonamiento, vision 2D ni audio.

## Casos de uso

- Percepcion LiDAR en vehiculos autonomos: el modelo detecta vehiculos, peatones y obstaculos en un radio de decenas de metros a partir de la nube de puntos, con la representacion BEV en pillars que es computacionalmente eficiente para despliegue embebido.
- Evaluacion comparativa en investigacion academica: al venir con checkpoint y metricas nuScenes declaradas (mAP 0,576; NDS 0,645), sirve como linea base reproducible para experimentos sobre filtrado de fondo en deteccion 3D.
- Sistemas ADAS de highway/logistica: deteccion de vehiculos y camiones en entorno de autopista con datos LiDAR de 32 lineas, aprovechando el filtrado BG-GT para ignorar vegetacion y estructuras como fondo.
- Robotica movil en interiores y exteriores: deteccion de obstaculos 3D a partir de LiDAR embarcado en robots de reparto o AGV, usando la representacion en pillars para adaptarse a recursos limitados.
- Etiquetado asistido y pre-anotacion: ejecutar el modelo sobre capturas LiDAR para generar propuestas de bounding boxes 3D que luego revisa un anotador humano en pipelines de construccion de datasets.
- Modulo de percepcion en simulacion: integrar el checkpoint en entornos de simulacion de conduccion para validar la cadena de fusion LiDAR antes de pasar a hardware real.
- Analisis de trafico y conteo de objetos 3D: procesamiento offline de grabaciones LiDAR para caracterizar flujos de vehiculos y peatones sobre mapas BEV.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| CenterPoint-Pillar_BG-GT-Filter (BEVFusion-LiDAR) | nuScenes | mAP | 0,576 |
| CenterPoint-Pillar_BG-GT-Filter (BEVFusion-LiDAR) | nuScenes | NDS | 0,645 |

No se han publicado en la informacion disponible resultados adicionales (por clase, por rango de distancia, ni comparaciones frente a otros detectores).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo de 0,2 GB sugiere un checkpoint del orden de decenas de millones de parametros, compatible con GPUs de 8-12 GB en precision FP16, aunque es una estimacion orientativa y no un dato declarado.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el perfil del modelo es razonable esperar funcionamiento en GPUs de gama media (p. ej., RTX 3060/4070 o superiores) y en A100/H100 para entrenamiento.
- Cabe en GPU de consumo: probablemente si, segun el tamano estimado del checkpoint, aunque no hay confirmacion en la documentacion disponible.
- Opciones de despliegue: al tratarse de un modelo de deteccion 3D basado en CenterPoint, el despliegue se realiza tipicamente via PyTorch o TensorRT y el framework original de CenterPoint/BEVFusion; no se documenta soporte para llama.cpp, Ollama ni vLLM, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Familia | Modo de entrada | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CenterPoint-Pillar_BG-GT-Filter | CenterPoint + filtro BG-GT | LiDAR | nube de puntos variable | MIT | Hugging Face y GitHub |
| CenterPoint (baseline) | CenterPoint | LiDAR | nube de puntos variable | MIT (segun repositorio original) | GitHub publico |
| BEVFusion-LiDAR | Fusion BEV | LiDAR (y camara en variante fusion) | nube de puntos variable | MIT (segun repositorio original) | GitHub publico |
| PointPillars | PointPillars | LiDAR | nube de puntos variable | MIT (segun implementaciones publicas) | Multiples repositorios |

Datos numericos comparativos de estos modelos sobre nuScenes: no disponibles en la informacion proporcionada. Nota: el model-index de la model card etiqueta este checkpoint bajo el nombre "BEVFusion-LiDAR", lo que sugiere que el checkpoint se integra en el pipeline BEVFusion, pero no hay mas detalle en la documentacion disponible.

## Limitaciones y advertencias

- Es un modelo de deteccion 3D, no un modelo de lenguaje: no tiene capacidades conversacionales, de generacion de texto ni multilingues.
- Los resultados de benchmarks (mAP 0,576; NDS 0,645) estan marcados como no verificados (verified: false); conviene reproducirlos antes de tomarlos como referencia en produccion.
- No se documentan datos sobre sesgos por region geografica, condiciones meteorologicas ni densidad de trafico del dataset nuScenes (procedente de Singapur y Boston), lo que limita su generalizacion a otros entornos.
- No hay informacion sobre comportamiento con sensores LiDAR distintos de los 32 lineas de nuScenes, ni sobre robustez frente a lluvia, nieve o deslumbramiento.
- El filtrado BG-GT requiere acceso a ground truth en la fase de entrenamiento; su beneficio en inferencia pura sin GT no esta cuantificado en la informacion disponible.
- La licencia MIT permite uso comercial, pero no se detalla si el uso de nuScenes para entrenamiento impone restricciones adicionales derivadas de la licencia del dataset.
- Repositorio con 0 descargas y 0 likes: no hay evidencia publica de validacion por parte de la comunidad.
- No se especifica el formato de pesos ni el pipeline de Hugging Face (pipeline: no disponible), por lo que el uso requiere seguir el repo GitHub del autor.

## Enlaces

- Hugging Face: https://huggingface.co/LaSID-UFSCar/CenterPoint-Pillar_BG-GT-Filter
- Paper (arXiv): https://huggingface.co/papers/2612.45651
- Repositorio GitHub: https://github.com/UFSCar-LaSID/bg_gt_filter
- Referencia arXiv: arxiv:2612.45651
