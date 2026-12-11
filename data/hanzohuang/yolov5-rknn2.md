# HanzoHuang/YOLOv5-RKNN2

## Resumen

YOLOv5-RKNN2 es una coleccion de artefactos compilados del modelo YOLOv5 de Ultralytics para su ejecucion sobre las NPU de los SoC Rockchip RK3576 y RK3588. El autor, HanzoHuang, no entrena un modelo nuevo: exporta los pesos oficiales de la release v7.0 de YOLOv5 a ONNX y los compila con RKNN Toolkit2 en distintas variantes de tarea (clasificacion, deteccion y segmentacion), tamano (n, s, m) y precision (FP16 e INT8). El repositorio pesa 1,2 GB e incluye, ademas de los binarios RKNN, ficheros de metadatos, manifiestos con hashes y los scripts de conversion.

El interes practico esta en el despliegue en el borde: los chips RK3576 y RK3588 incorporan una NPU de 6 TOPS que permite ejecutar deteccion y segmentacion en tiempo real con un consumo energetico bajo, algo relevante para vision artificial embebida (camaras IP, drones, robots, inspeccion industrial). Al tratarse de builds precompilados y verificables por hash, se elimina el trabajo de configurar el toolchain de Rockchip, que suele ser el principal obstaculo para llevar estos modelos a produccion.

La ficha se centra en los datos disponibles en la model card. No se publican metricas de precision ni de latencia, ni detalles sobre el dataset de entrenamiento mas alla de la calibracion INT8 con COCO128. La licencia es la de los artefactos originales (GPL-3.0 para la parte de clasificacion, con terminos especificos por artefacto documentados en LICENSES.md).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5 (CNN, backbone CSPDarknet con cuello PANet y cabeza de deteccion/clasificacion/segmentacion segun variante) |
| Parametros totales | no disponible (depende de la variante n, s o m) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto de texto) |
| Tipos de cuantizacion | FP16 e INT8 (calibracion INT8 con lista COCO128) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | other / upstream-terms-by-artifact (GPL-3.0 en la distribucion de clasificacion; terminos por artefacto en LICENSES.md) |
| Formato de pesos | RKNN (binarios compilados con RKNN Toolkit2); ONNX intermedio en el proceso de conversion |

## Arquitectura y entrenamiento

El modelo subyacente es YOLOv5 v7.0 de Ultralytics, una red neuronal convolucional de una sola etapa. El backbone emplea bloques CSP (Cross Stage Partial) sobre Darknet, el cuello combina estructura PANet para fusion multi-escala y la cabeza produce las salidas de deteccion, clasificacion o segmentacion segun la variante exportada. Los artefactos del repositorio no reentrenan estos pesos: parten de la release oficial v7.0 y se limitan a la conversion y compilacion para NPU Rockchip.

El pipeline de conversion exporta el grafo a ONNX y lo compila con RKNN Toolkit2. El repositorio organiza los artefactos por version de toolkit (`v2.3.2` y `v2.5.0`), tarea, variante, chip y precision. La toolkit 2.3.2 cubre clasificacion, deteccion y segmentacion; la 2.5.0 solo deteccion y segmentacion. Las variantes de deteccion incluyen n, s, m y una variante s-ReLU. La cuantizacion INT8 utiliza la lista de calibracion COCO128 incluida en `source/calibration.json`. Cada directorio incorpora metadatos y el manifiesto registra los hashes de salida, lo que permite verificar la integridad de los binarios. Los builds de la toolkit 2.3.2 fueron probados en su placa objetivo segun la model card.

## Capacidades

- Deteccion de objetos en imagen: variantes n, s y m en FP16 e INT8 para RK3576 y RK3588.
- Clasificacion de imagenes: variantes n, s y m en FP16 e INT8 para ambos chips (toolkit 2.3.2).
- Segmentacion de instancias: builds disponibles en ambas versiones de toolkit.
- Variante s-ReLU de deteccion, pensada para grafos con activaciones ReLU en lugar de SiLU.
- Ejecucion sobre NPU Rockchip con aceleracion por hardware (RKNN2).
- Verificacion de integridad mediante manifiesto de hashes.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje: es exclusivamente un modelo de vision.

## Casos de uso

- Vigilancia y videovigilancia en el borde: ejecutar la variante de deteccion INT8 en un RK3588 dentro de una camara IP permite detectar personas o vehiculos en tiempo real sin enviar video a la nube, reduciendo ancho de banda y coste.
- Inspeccion industrial en linea de produccion: la variante de segmentacion sobre RK3576 posibilita separar defectos del fondo en cada pieza a alta cadencia, con el modelo embebido en el propio brazo robotico o en un PLC con NPU.
- Drones y robotica movil: el bajo consumo de la NPU Rockchip hace viable la deteccion de obstaculos a bordo, donde una GPU dedicada no cabria por peso y disipacion.
- Control de aforo y analitica de retail: la clasificacion y deteccion de variantes ligeras (n, s) permiten contar personas en una tienda sobre un dispositivo de bajo coste conectado a la red local.
- Agricultura de precision: deteccion de plagas o frutos en imagenes de campo capturadas por camaras montadas en maquinaria, con inferencia local sin conectividad.
- Prototipado rapido con Rockchip: al incluir builds precompilados y scripts de conversion, sirve para validar una placa RK3576/RK3588 antes de invertir en un pipeline de exportacion propio.
- Segmentacion en aplicaciones medicas o de laboratorio de bajo presupuesto: la variante de segmentacion INT8 permite separar regiones de interes en imagenes sobre hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye mAP, precision de clasificacion, IoU de segmentacion ni latencias medidas, mas alla de la mencion de que los builds de la toolkit 2.3.2 fueron probados en su placa objetivo.

## Requisitos de hardware

- Hardware objetivo: NPU de los SoC Rockchip RK3576 y RK3588 (6 TOPS en el RK3588). Los binarios RKNN estan compilados para estas NPU y no se ejecutan en GPU convencionales sin reconversion.
- VRAM: no aplica; el modelo se ejecuta sobre memoria unificada del SoC. El repositorio completo ocupa 1,2 GB, pero cada artefacto individual es una fraccion de ese tamano segun variante y precision.
- GPU recomendadas: no aplica para los binarios RKNN. Para reexportar o recompilar se necesita un entorno x86 con RKNN Toolkit2.
- Cabe en consumer GPU: no aplica; el destino es hardware embebido Rockchip, no GPU de escritorio.
- Opciones de despliegue: runtime RKNN de Rockchip (rknn-toolkit2-lite / librknnrt) sobre Linux en la placa objetivo; el ONNX intermedio puede ejecutarse con ONNX Runtime o TensorRT si se reexporta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv5-RKNN2 (este) | no disponible (n/s/m) | no aplica | RKNN | other / upstream-terms-by-artifact | Hugging Face |
| YOLOv8 (Ultralytics) | no disponible (n/s/m/l/x) | no aplica | PyTorch, ONNX, exportables | AGPL-3.0 / Enterprise | GitHub, Hugging Face |
| YOLOv5 original (Ultralytics v7.0) | no disponible (n/s/m/l/x) | no aplica | PyTorch, ONNX | GPL-3.0 | GitHub |
| YOLO-NAS (Deci) | no disponible | no aplica | PyTorch, ONNX | Apache-2.0 (segun version) | GitHub, Hugging Face |

La comparativa se limita a la categoria de detectores de una etapa. La diferencia clave de este repositorio no es la arquitectura, sino el formato: builds RKNN precompilados y verificables para NPU Rockchip, algo que los modelos originales no ofrecen. No se dispone de datos de precision comparativos entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No se publican metricas de precision ni de latencia; no es posible evaluar el rendimiento real sin medirlo en la placa objetivo.
- Los binarios estan ligados a la NPU y a la version de toolkit de Rockchip; un cambio de chip o de runtime puede requerir recompilacion.
- La licencia es heterogenea: la distribucion de clasificacion incluye GPL-3.0, lo que impone obligaciones de copyleft en productos derivados. Revisar LICENSES.md antes de uso comercial.
- La calibracion INT8 usa COCO128, un conjunto pequeno y generico; en dominios muy distintos (medico, industrial, satelite) la cuantizacion puede degradar la precision.
- Riesgo de sesgo y alucinacion inherente a YOLOv5 entrenado en COCO: clases limitadas (80 categorias) y sesgo hacia escenas y objetos comunes en ese dataset.
- No soporta texto, audio ni razonamiento; cualquier caso de uso linguistico queda fuera de su alcance.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre los artefactos.
- Verificar los hashes del manifiesto antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HanzoHuang/YOLOv5-RKNN2
- Manifiesto con hashes: https://huggingface.co/HanzoHuang/YOLOv5-RKNN2/blob/main/manifest.json
- Avisos de licencia y procedencia: https://huggingface.co/HanzoHuang/YOLOv5-RKNN2/blob/main/LICENSES.md
- Directorio de fuentes y hashes: https://huggingface.co/HanzoHuang/YOLOv5-RKNN2/tree/main/source
- Coleccion de exports RKNN de Ultralytics: https://huggingface.co/collections/HanzoHuang/ultralytics-rknn-exports-6af1d088ba04ccf2dcbf81c2
- Release YOLOv5 v7.0: https://github.com/ultralytics/yolov5/releases/tag/v7.0
- Codigo fuente YOLOv5 v7.0: https://github.com/ultralytics/yolov5/tree/v7.0
