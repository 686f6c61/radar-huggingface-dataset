# HanzoHuang/YOLO11-RKNN2-Ultralytics

## Resumen

YOLO11-RKNN2-Ultralytics es una coleccion de 100 exportaciones del modelo YOLO11 de Ultralytics convertidas al formato RKNN2 para su ejecucion sobre las NPU de los SoC Rockchip RK3576 y RK3588. El autor, HanzoHuang, parte de los checkpoints oficiales de Ultralytics y aplica el flujo de exportacion de Ultralytics junto con RKNN Toolkit2 2.3.2 para generar grafos optimizados en FP16 e INT8. Cubre las cinco tareas principales de YOLO11: clasificacion, deteccion, cajas orientadas (OBB), estimacion de pose y segmentacion de instancias.

El interes practico del repositorio es que elimina el trabajo de conversion para quien despliega vision por computador en hardware Rockchip de gama media y alta: placas como Orange Pi 5, Radxa Rock 5B o dispositivos industriales con RK3588 disponen de una NPU que, sin modelos ya convertidos, exige calibrar y exportar manualmente cada variante. Aqui se entregan los ficheros `model.rknn` junto con su `metadata.yaml` y un manifiesto con sumas de verificacion.

No se trata de un modelo entrenado desde cero ni de una arquitectura nueva, sino de artefactos de despliegue derivados de YOLO11. Por tanto, sus capacidades y limites son los del modelo original de Ultralytics, y su valor anadido esta en la cuantizacion INT8 calibrada y en la organizacion por version de toolkit, tarea, variante, chip y precision. El repositorio ocupa 5,1 GB e incluye tambien los checkpoints de origen, los scripts de conversion y los registros de entorno y calibracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (CNN de deteccion/vision de Ultralytics), exportada a RKNN2 |
| Parametros totales | no disponible (depende de la variante: n, s, m, l, x por tarea) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto de texto) |
| Tipos de cuantizacion | FP16 e INT8 (calibracion con COCO128) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | RKNN (`model.rknn`), mas checkpoints originales de Ultralytics en `source/` |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLO11, una red neuronal convolucional de una sola etapa para vision por computador, con cabezas especificas segun la tarea: deteccion de cajas axis-aligned, cajas orientadas, keypoints de pose, mascaras de instancia y clasificacion de imagen completa. El repositorio no entrena ningun modelo: parte de los checkpoints oficiales de Ultralytics (cuyas URL y hashes se listan en `source/weights.json`) y los convierte al formato RKNN2 mediante RKNN Toolkit2 2.3.2.

La innovacion tecnica esta en el pipeline de conversion y cuantizacion. Para INT8 en deteccion se emplea un dataset YAML de COCO128 como conjunto de calibracion, con `--calibration-limit 128` y el tamano de entrada indicado en el manifiesto; para el resto de tareas INT8 se usa una lista de imagenes de COCO128. El script `source/convert-model.py` reproduce el proceso, y el repositorio conserva registros de entorno y calibracion para garantizar la trazabilidad. Las exportaciones se organizan por version de toolkit, tarea, variante, chip (RK3576 o RK3588) y precision (FP16 o INT8).

## Capacidades

- Deteccion de objetos con cajas axis-aligned, en variantes n, s, m, l y x.
- Deteccion con cajas orientadas (OBB), adecuada para imagery aerea y objetos rotados.
- Estimacion de pose con keypoints.
- Segmentacion de instancias con mascaras por objeto.
- Clasificacion de imagenes.
- Ejecucion en NPU de Rockchip RK3576 y RK3588 mediante el runtime RKNN.
- Inferencia en FP16 e INT8, con calibracion INT8 proporcionada.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje: es exclusivamente un modelo de vision.

## Casos de uso

- Videovigilancia en el borde: desplegar la variante de deteccion INT8 en un RK3588 permite procesar flujos de camara en local sin enviar video a la nube, aprovechando la NPU y el bajo consumo del SoC.
- Inspeccion industrial: la variante de segmentacion de instancias posibilita delimitar defectos o piezas sobre cinta transportadora en dispositivos empotrados con RK3576.
- Analisis de imagery aerea o satelital: la tarea OBB detecta vehiculos, barcos o edificios con orientacion arbitraria, algo que las cajas axis-aligned no resuelven bien.
- Analitica de personas y deporte: la variante de pose permite contar repeticiones, analizar posturas o monitorizar ergonomia en tiempo real sobre hardware de bajo coste.
- Clasificacion de imagenes en kioscos o dispositivos IoT: la tarea de clasificacion FP16 sirve para filtrado previo o triaje de imagenes antes de un pipeline mayor.
- Robotica movil y drones: al ejecutarse en NPU integrada, el modelo encaja en plataformas con restricciones severas de energia y espacio, donde una GPU no es viable.
- Prototipado rapido: el manifiesto y los `metadata.yaml` permiten integrar los modelos en herramientas de gestion de artefactos sin recompilar ni recalibrar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision (mAP, top-1), latencia ni throughput para ninguna de las variantes o chips.

## Requisitos de hardware

- Hardware objetivo: NPU de Rockchip RK3576 y RK3588. No esta pensado para GPU NVIDIA ni CPU generica.
- VRAM: no aplica; el modelo consume memoria del sistema compartida con la NPU del SoC.
- GPU recomendadas: no aplica. Equivalentes en el ecosistema Rockchip serian placas como Orange Pi 5 / 5 Plus, Radxa Rock 5B o dispositivos industriales con RK3588.
- Cabe en consumer GPU: no aplica; el formato RKNN solo lo ejecuta el runtime de Rockchip.
- Despliegue: runtime RKNN de Rockchip (libreria `librknnrt`); la conversion se realiza con RKNN Toolkit2 2.3.2. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11-RKNN2-Ultralytics | RKNN2 (FP16/INT8) | NPU RK3576 / RK3588 | Deteccion, OBB, pose, segmentacion, clasificacion | AGPL-3.0 | Hugging Face |
| YOLO11 (Ultralytics original) | PyTorch, ONNX, TensorRT | GPU NVIDIA, CPU | Las mismas cinco tareas | AGPL-3.0 | PyPI / GitHub |
| YOLO11-RKNN2 (repo del mismo autor) | RKNN2 | Rockchip | Zoo de modelos y exportaciones personalizadas | AGPL-3.0 | Hugging Face |

La diferencia frente al YOLO11 original es el formato y el hardware: el original requiere conversion propia para NPU Rockchip, mientras que este repositorio ya entrega los artefactos calibrados y verificados. Frente al repositorio hermano YOLO11-RKNN2, este se centra en el flujo de exportacion de Ultralytics y en las 100 variantes listas para usar.

## Limitaciones y advertencias

- Solo ejecutable en NPU Rockchip RK3576 y RK3588; no sirve para GPU, CPU ni otros aceleradores sin reconversion.
- En deteccion INT8 las coordenadas de caja son normalizadas y requieren `coordinates: normalized` en el `metadata.yaml`; tratarlas como pixeles produce cero detecciones.
- La cuantizacion INT8 puede degradar la precision respecto a FP16 o al modelo original; no se publican metricas que cuantifiquen esa perdida.
- La calibracion se hizo con COCO128, un conjunto pequeno y generico; dominios muy distintos pueden sufrir mayor perdida de precision.
- Licencia AGPL-3.0: el uso comercial en servicios en red exige cumplir las obligaciones de copyleft de la AGPL, incluida la publicacion del codigo fuente de las modificaciones.
- Al derivar de YOLO11, hereda sus sesgos y limitaciones de generalizacion, incluida la variabilidad ante condiciones de iluminacion, oclusion o clases poco representadas en COCO.
- Riesgo de alucinacion en el sentido de falsos positivos y detecciones espurias, habitual en detectores de una etapa con umbrales bajos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad ni informes independientes de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HanzoHuang/YOLO11-RKNN2-Ultralytics
- Repositorio hermano (zoo de modelos y exportaciones personalizadas): https://huggingface.co/HanzoHuang/YOLO11-RKNN2
- RKNN Toolkit2: https://github.com/airockchip/rknn-toolkit2
- Ultralytics en PyPI: https://pypi.org/project/ultralytics/#history
- Manifiesto de modelos: https://huggingface.co/HanzoHuang/YOLO11-RKNN2-Ultralytics/blob/main/manifest.json
- Directorio de codigo fuente y conversion: https://huggingface.co/HanzoHuang/YOLO11-RKNN2-Ultralytics/tree/main/source
- Licencia: https://huggingface.co/HanzoHuang/YOLO11-RKNN2-Ultralytics/blob/main/LICENSE
