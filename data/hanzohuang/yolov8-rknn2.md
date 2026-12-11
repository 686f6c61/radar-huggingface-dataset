# HanzoHuang/YOLOv8-RKNN2

## Resumen

YOLOv8-RKNN2 es un repositorio de pesos compilados de YOLOv8 para las NPU de Rockchip RK3576 y RK3588, generados con RKNN Toolkit2 2.3.2. No se trata de un modelo de lenguaje ni de un modelo entrenado desde cero por el autor: son exportaciones de los checkpoints oficiales de Ultralytics YOLOv8 convertidas al formato propietario RKNN para ejecucion en hardware de borde de Rockchip. El repositorio incluye tareas de deteccion, clasificacion, bounding boxes orientadas (OBB), pose y segmentacion de instancias.

El interes practico esta en que empaqueta de forma reproducible el pipeline de conversion (checkpoints, scripts, grafos ONNX y binarios `.rknn`) junto con metadatos y un manifiesto con checksums, algo poco habitual en el ecosistema de despliegue en NPU. Esto permite a desarrolladores de vision artificial desplegar YOLOv8 en dispositivos Rockchip sin tener que reconstruir el proceso de conversion desde cero.

El repositorio ocupa 2,1 GB y no tiene descargas ni likes en el momento de la consulta. La licencia es AGPL-3.0, heredada de Ultralytics, lo que condiciona fuertemente su uso comercial. No se dispone de informacion sobre parametros, contexto ni idiomas porque no aplica a un modelo de deteccion de objetos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 (CNN, deteccion de objetos de una etapa); variantes de deteccion, clasificacion, OBB, pose y segmentacion |
| Parametros totales | no disponible (depende de la variante; solo se confirman n, s y m para deteccion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP16 e INT8 |
| Idiomas soportados | no aplica |
| Licencia | AGPL-3.0 |
| Formato de pesos | RKNN (`.rknn`), con grafos ONNX de origen en el directorio `source`; checkpoints originales de Ultralytics |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLOv8 de Ultralytics, una red convolucional de deteccion en una sola etapa con cabecera de prediccion desacoplada. El autor no entrena ningun modelo nuevo: exporta los checkpoints oficiales a ONNX y despues los compila con RKNN Toolkit2 2.3.2 para las NPU RK3576 y RK3588. En el caso de deteccion, los checkpoints se exportaron con la cabecera detectora RKOPT de Rockchip y se compilaron con el conversor de Model Zoo.

La organizacion del repositorio sigue el esquema `models/v<toolkit-version>/<task>/<variant>/<chip>/<precision>/`, de modo que cada combinacion de tarea, variante, chip y precision tiene su propio `model.rknn` y `metadata.yaml`. Se incluyen exportaciones guiadas por Rockchip y personalizadas, con scripts de conversion, commits del exportador, URLs de checkpoints y grafos ONNX en el directorio `source`. No se documentan datos de entrenamiento propios, tecnicas de RLHF ni innovaciones de decodificacion, ya que no aplican a este tipo de modelo.

## Capacidades

- Deteccion de objetos en imagenes y video (variantes n, s y m en FP16 e INT8 para RK3576 y RK3588).
- Clasificacion de imagenes.
- Deteccion con bounding boxes orientadas (OBB), util para objetos rotados en imagenes aereas o de satelite.
- Estimacion de pose (keypoints humanos).
- Segmentacion de instancias.
- Inferencia acelerada en NPU de Rockchip mediante el runtime RKNN.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Vigilancia y analitica de video en borde: desplegar la variante de deteccion INT8 en una placa RK3588 para detectar personas o vehiculos en directo sin enviar video a la nube, aprovechando la NPU integrada.
- Inspeccion industrial: usar la variante de segmentacion de instancias para delimitar defectos o piezas en cadenas de produccion con camaras conectadas a un SoC Rockchip.
- Agricultura de precision con imagenes aereas: emplear la variante OBB para detectar cultivos u objetos rotados en ortomosaicos capturados por drones.
- Analisis de pose en gimnasios o rehabilitacion: la variante de pose permite estimar keypoints en tiempo real en un dispositivo de bajo consumo.
- Clasificacion de imagenes en kioscos o sistemas de acceso: la variante de clasificacion en FP16 ofrece latencia baja en RK3576 para tareas de categorizacion simple.
- Prototipado de productos de vision embebida: el repositorio incluye manifiesto, metadatos y scripts de conversion, lo que facilita reproducir y validar el pipeline antes de integrarlo en un producto final.
- Robotica movil: la deteccion en NPU libera la CPU del robot para planificacion y control, con un consumo energetico contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de mAP, latencia ni throughput para ninguna de las variantes o chips.

## Requisitos de hardware

- Hardware objetivo: NPU de Rockchip RK3576 y RK3588; no esta pensado para GPU convencionales.
- VRAM: no aplica; el modelo se ejecuta en la NPU con memoria compartida del SoC. El consumo concreto depende de la variante y la resolucion de entrada, y no se documenta.
- GPU recomendadas: no aplica. Para ejecutar los ONNX de origen haria falta una GPU convencional, pero el repositorio esta orientado a NPU.
- Cabe en consumer GPU: no es el caso de uso; el destino son placas embebidas Rockchip.
- Opciones de despliegue: runtime RKNN de Rockchip (RKNN Toolkit2 / RKNPU2); los ONNX de `source` pueden ejecutarse con ONNX Runtime o TensorRT fuera del dispositivo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Tareas | Licencia |
|---|---|---|---|---|
| YOLOv8-RKNN2 (este) | RKNN, ONNX | RK3576, RK3588 | Deteccion, clasificacion, OBB, pose, segmentacion | AGPL-3.0 |
| YOLOv8-RKNN2-Ultralytics | RKNN | Rockchip | Exportaciones oficiales de Ultralytics | AGPL-3.0 |
| YOLOv8 original (Ultralytics) | PyTorch, ONNX, TensorRT | GPU, CPU | Deteccion y tareas derivadas | AGPL-3.0 |
| YOLOv5 en RKNN (repositorios de la comunidad) | RKNN | Rockchip | Principalmente deteccion | GPL-3.0 / AGPL-3.0 segun origen |

La comparativa se limita a lo que la model card menciona de forma explicita; no se dispone de datos de rendimiento para comparar mAP ni latencia entre estas opciones.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos o servicios en red exige liberar el codigo fuente bajo la misma licencia; es un condicionante serio para integraciones propietarias.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni razonamiento, y no tiene capacidades multilingues.
- Solo se confirman las variantes n, s y m para deteccion; otras variantes o tareas pueden estar incompletas o no cubrir todos los chips y precisiones.
- La cuantizacion INT8 puede degradar la precision respecto a FP16; no se aportan metricas para cuantificar esa perdida.
- Dependencia del toolkit RKNN 2.3.2 y del runtime RKNPU2: cambios de version pueden romper la compatibilidad de los binarios.
- Riesgo de falsos positivos y negativos inherente a YOLOv8 en escenas con oclusiones, objetos pequenos o condiciones de iluminacion adversas.
- Repositorio sin descargas ni validacion de la comunidad en el momento de la consulta; conviene verificar checksums del manifiesto antes de desplegar.
- El tamano del repo (2,1 GB) incluye multiples variantes y artefactos de conversion, no un unico modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HanzoHuang/YOLOv8-RKNN2
- Repositorio complementario con exportaciones de Ultralytics: https://huggingface.co/HanzoHuang/YOLOv8-RKNN2-Ultralytics
- Manifiesto de modelos: https://huggingface.co/HanzoHuang/YOLOv8-RKNN2/blob/main/manifest.json
- Directorio de fuentes y scripts de conversion: https://huggingface.co/HanzoHuang/YOLOv8-RKNN2/tree/main/source
- Detalles de checkpoints: https://huggingface.co/HanzoHuang/YOLOv8-RKNN2/blob/main/source/weights.json
- Licencia: https://huggingface.co/HanzoHuang/YOLOv8-RKNN2/blob/main/LICENSE
