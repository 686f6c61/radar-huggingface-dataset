# dronc/onnx-semseg-models

## Resumen

`dronc/onnx-semseg-models` es una coleccion de cuatro modelos de segmentacion semantica de nubes de puntos en formato ONNX, exportados desde el pipeline de entrenamiento de Open3D-ML. No es un modelo de lenguaje ni un modelo fundacional: son redes 3D especializadas en clasificar puntos LiDAR en categorias de escena urbana (suelo, edificios, vegetacion, vehiculos, peatones, etc.). La coleccion incluye dos arquitecturas, FKAConv y SphereFormer, entrenadas sobre los datasets Paris-Lille-3D (9 clases) y Semantic3D (8 clases).

El repositorio ocupa 1,4 GB y cada subcarpeta contiene el grafo `model.onnx`, un manifiesto `model.onnx.meta.json` con la especificacion completa de tensores y preprocesado, un README especifico, la configuracion de entrenamiento y la licencia Apache 2.0. Los modelos se ejecutan con ONNX Runtime (CPU, CUDA o DirectML) y son compatibles directamente con el plugin qSemSeg de CloudCompare.

Su relevancia es practica: ofrecen una via de despliegue portable (ONNX) para segmentacion 3D sin depender del framework de entrenamiento original, aunque el propio autor los califica de experimentales y sin optimizacion exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FKAConv y SphereFormer (redes 3D para nubes de puntos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana por parche de 25.536 a 65.536 puntos |
| Tipos de cuantizacion | no disponible (pesos en ONNX, sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica (modelo de vision 3D; metadatos en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`) con manifiesto `model.onnx.meta.json` |

Detalle de los cuatro modelos incluidos:

| Carpeta | Arquitectura | Dataset | Clases | Puntos/parche | Tamano de voxel |
|---|---|---|---|---|---|
| `fkaconv-parislille3d/` | FKAConv | Paris-Lille-3D | 9 | 25.536 | 0,08 |
| `fkaconv-semantic3d/` | FKAConv | Semantic3D | 8 | 25.536 | 0,08 |
| `sphereformer-parislille3d/` | SphereFormer | Paris-Lille-3D | 9 | 65.536 | 0,05 |
| `sphereformer-parislille3d-32k/` | SphereFormer | Paris-Lille-3D | 9 | 32.768 | 0,05 |

## Arquitectura y entrenamiento

FKAConv es una convolution adaptada a nubes de puntos que opera sobre vecindarios construidos mediante estructuras jerarquicas y tablas de vecinos; en esta exportacion los modelos FKAConv aceptan eje de batch y numero de puntos dinamicos. SphereFormer emplea atencion sobre esferas radiales para capturar contexto de largo alcance en escenas LiDAR; sus grafos usan un parche fijo de 65.536 puntos (o 32.768 en la variante reducida) y numerosos tensores estructurales precalculados.

El entrenamiento se realizo con el pipeline de Open3D-ML sobre Paris-Lille-3D y Semantic3D. La clase 0 (no clasificado) se ignora tanto en entrenamiento como en evaluacion. El autor indica que no hubo ajuste exhaustivo de hiperparametros, que el presupuesto de entrenamiento fue limitado y que puede existir desequilibrio de clases. No se dispone de datos sobre numero de tokens, composicion del dataset ni uso de RLHF/DPO (no aplica a este tipo de modelo).

## Capacidades

- Segmentacion semantica de nubes de puntos LiDAR en 3D, punto a punto.
- Clasificacion en 9 clases de escena urbana (Paris-Lille-3D): ground, building, pole-road_sign-traffic_light, bollard-small_pole, trash_can, barrier, pedestrian, car, natural-vegetation.
- Clasificacion en 8 clases (Semantic3D): man-made terrain, natural terrain, high vegetation, low vegetation, buildings, hard scape, scanning artefacts, cars.
- Inferencia portable via ONNX Runtime con proveedores CPU, CUDA y DirectML.
- Integracion directa con el plugin qSemSeg de CloudCompare mediante el manifiesto lateral.
- No soporta tool calling, agentes, generacion de texto, vision 2D ni capacidades multilingues.

## Casos de uso

- Etiquetado de nubes LiDAR urbanas en CloudCompare: cargar `model.onnx` en el plugin qSemSeg y obtener una clasificacion por punto de suelo, edificios, vegetacion y vehiculos para inventario de activos.
- Segmentacion de escenas de conduccion autonoma en prototipos: usar los modelos Paris-Lille-3D para separar peatones, coches y barreras en datos de sensores LiDAR antes de entrenar detectores 3D.
- Clasificacion de terreno y vegetacion en estudios forestales o de infraestructura: el modelo Semantic3D distingue terreno natural, vegetacion alta y baja, y artefactos de escaneo.
- Preprocesado en pipelines de gemelo digital: generar capas semanticas de edificios y suelo a partir de escaneos moviles para alimentar visores GIS.
- Despliegue en entornos sin GPU: los grafos ONNX se ejecutan en CPU con ONNX Runtime, adecuado para estaciones de trabajo o servidores modestos.
- Integracion en aplicaciones de escritorio Windows via DirectML: el autor recomienda DirectML o CPU para SphereFormer, lo que facilita el despliegue en equipos con GPU consumer.
- Evaluacion comparativa de arquitecturas 3D: usar los cuatro modelos como linea base para medir FKAConv frente a SphereFormer en los mismos datasets.

## Benchmarks y rendimiento

Resultados reportados por el autor (un unico split de test, no es un benchmark formal):

| Modelo | Precision global | mIoU (sin clase ignorada) |
|---|---|---|
| FKAConv - Paris-Lille-3D | no disponible | ~0,647 |
| FKAConv - Semantic3D | ~0,775 | ~0,461 |
| SphereFormer - Paris-Lille-3D | no disponible | ~0,782 |

Los desgloses de IoU por clase estan en el README de cada modelo. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 1,4 GB en total, por lo que cada grafo individual es del orden de cientos de MB.
- GPU recomendadas: no hay recomendacion del autor; ONNX Runtime soporta CUDA y DirectML.
- Advertencia relevante: en la maquina de exportacion, el proveedor CUDA fue unas 70 veces mas lento que CPU para SphereFormer y produjo NaN/Inf; se recomienda DirectML o CPU para esa arquitectura.
- FKAConv admite batch y numero de puntos dinamicos, lo que facilita ajustar el consumo de memoria.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML) y el plugin qSemSeg de CloudCompare. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles; el autor pide hacer benchmark en el hardware objetivo.

## Comparativa con modelos similares

| Modelo | Tipo | Dataset | Clases | mIoU reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FKAConv (este repo) | Red 3D | Paris-Lille-3D / Semantic3D | 9 / 8 | ~0,647 / ~0,461 | Apache 2.0 | ONNX en HF |
| SphereFormer (este repo) | Red 3D con atencion esferica | Paris-Lille-3D | 9 | ~0,782 | Apache 2.0 | ONNX en HF |
| Open3D-ML (modelos originales) | Redes 3D en PyTorch/TensorFlow | Paris-Lille-3D / Semantic3D | 9 / 8 | no disponible | MIT | GitHub |
| PointNet++ / MinkowskiNet (referencias del sector) | Redes 3D | Semantic3D / S3DIS | variable | no disponible en esta informacion | variable | repos publicos |

Los modelos de este repositorio son exportaciones ONNX de arquitecturas ya existentes en Open3D-ML; la comparativa directa con pesos PyTorch originales no dispone de cifras en la informacion proporcionada.

## Limitaciones y advertencias

- Modelos experimentales: sin ajuste exhaustivo de hiperparametros, presupuesto de entrenamiento limitado y posible desequilibrio de clases; el autor pide validarlos con datos propios.
- El preprocesado (voxelizacion, ventana deslizante, construccion de jerarquias y tablas de vecinos) no forma parte del grafo ONNX y debe replicarse segun `model.onnx.meta.json`.
- SphereFormer con CUDA puede producir NaN/Inf y ser mucho mas lento; usar DirectML o CPU.
- La clase 0 (no clasificado) se ignora en entrenamiento y evaluacion; las predicciones no cubren esa categoria.
- Los rendimientos reportados provienen de un unico split de test, no de un benchmark formal.
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos, pero no hay garantias de idoneidad para produccion.
- No hay informacion sobre sesgos, dominios geograficos de entrenamiento ni generalizacion fuera de escenas urbanas similares a los datasets.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/dronc/onnx-semseg-models
- Open3D-ML: https://github.com/isl-org/Open3D-ML
- CloudCompare (plugin qSemSeg): no disponible en la informacion proporcionada
- ONNX Runtime: no disponible en la informacion proporcionada
- Citaciones de terceros: `THIRD_PARTY_NOTICES.md` dentro del repositorio
