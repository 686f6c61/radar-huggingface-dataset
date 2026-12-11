# HanzoHuang/YOLOv8-RKNN2-Ultralytics

## Resumen

YOLOv8-RKNN2-Ultralytics es una coleccion de 100 exportaciones del modelo YOLOv8 de Ultralytics ya convertidas al formato RKNN2 para su ejecucion sobre las NPU de los SoC Rockchip RK3576 y RK3588. El autor, HanzoHuang, parte de los checkpoints oficiales de Ultralytics y aplica el flujo de exportacion de Ultralytics junto con RKNN Toolkit2 2.3.2 para generar grafos en FP16 e INT8 listos para desplegar. Cubre cinco tareas: clasificacion, deteccion, cajas orientadas, pose y segmentacion de instancias.

El valor del repositorio no esta en un modelo nuevo, sino en el trabajo de conversion y calibracion ya hecho: evita al desarrollador tener que montar el entorno de RKNN Toolkit2, elegir variantes y calibrar los grafos INT8. Los artefactos se organizan de forma determinista por version de toolkit, tarea, variante, chip y precision, y se acompanan de un manifiesto con sumas de verificacion y de ficheros de metadatos por modelo.

Es relevante ahora porque el despliegue de vision por computador en el borde sobre hardware Rockchip es comun en videovigilancia, robotica e industrial, y disponer de exportaciones reproducibles y verificables reduce el riesgo de integracion. El repositorio ocupa 6,6 GB e incluye tambien los checkpoints originales, los scripts de conversion y los registros de calibracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 (Ultralytics) convertida a RKNN2 |
| Parametros totales | no disponible (depende de la variante: n, s, m, l, x) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP16 e INT8 |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | RKNN (`model.rknn`), con checkpoints originales en el directorio `source` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la red YOLOv8 de Ultralytics, una CNN de deteccion de una sola etapa con cabeceras especificas por tarea (clasificacion, deteccion, cajas orientadas, pose y segmentacion de instancias). El autor no entrena modelos nuevos: parte de los checkpoints oficiales de Ultralytics, cuyas URL y hashes se documentan en `source/weights.json`, y realiza la conversion al formato RKNN2 mediante RKNN Toolkit2 2.3.2.

La innovacion tecnica del repositorio esta en el pipeline de conversion y en su reproducibilidad. Se incluyen los scripts de conversion (`source/convert-model.py`), los registros de entorno y calibracion, y un manifiesto `manifest.json` con la lista de modelos y sus checksums. Para la cuantizacion INT8 de deteccion se usa un dataset COCO128 en formato YAML; para el resto de tareas INT8 se emplea una lista de imagenes COCO128, con `--calibration-limit 128` y el tamano de entrada indicado en el manifiesto. La conversion modifica el formato y cuantiza los grafos INT8, pero no altera los pesos de partida.

## Capacidades

- Deteccion de objetos en imagenes y video sobre NPU Rockchip RK3576 y RK3588.
- Clasificacion de imagenes.
- Deteccion con cajas orientadas (OBB), util para objetos rotados en imagenes aereas o de satelite.
- Estimacion de pose (keypoints humanos).
- Segmentacion de instancias.
- Ejecucion en FP16 e INT8 segun la variante elegida.
- Integracion con el flujo de exportacion de Ultralytics y con RKNN Toolkit2.
- No soporta tool calling, agentes ni razonamiento multi-turno: es un modelo puramente perceptivo.

## Casos de uso

- Videovigilancia en el borde: desplegar la variante de deteccion INT8 en un RK3588 permite procesar flujos de camara en local sin enviar video a la nube, reduciendo latencia y coste de ancho de banda.
- Robotica movil: la deteccion y la segmentacion de instancias en FP16 sobre RK3576 encajan en robots con restricciones termicas y de consumo, donde una GPU dedicada no es viable.
- Inspeccion industrial: la variante de cajas orientadas permite localizar componentes rotados en cadenas de montaje y verificar su posicion y orientacion.
- Analisis de imagenes aereas: la tarea OBB es adecuada para detectar vehiculos, barcos o edificios en ortomosaicos donde los objetos no estan alineados con los ejes.
- Analisis deportivo y biomecanica: la variante de pose estima keypoints para analizar posturas y movimiento en tiempo real sobre hardware de bajo consumo.
- Segmentacion en agricultura de precision: la variante de segmentacion de instancias permite delimitar plantas, frutos o malas hierbas en imagenes de campo capturadas por drones o robots agricolas.
- Prototipado rapido: al incluir checkpoints, scripts y registros de calibracion, el repositorio sirve como base reproducible para adaptar el pipeline de conversion a otras variantes o tamanos de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU integrada en los SoC Rockchip RK3576 y RK3588; no esta pensado para GPU convencional.
- VRAM: no aplica; el modelo consume memoria del sistema compartida con la NPU del SoC.
- GPU recomendadas: no aplica. Para el flujo de conversion se requiere un entorno de desarrollo con RKNN Toolkit2 2.3.2, habitualmente sobre x86 con Linux.
- Cabe en hardware de borde: si, es su proposito; se ejecuta en placas con RK3576 o RK3588.
- Opciones de despliegue: runtime RKNN sobre Rockchip; la conversion se realiza con RKNN Toolkit2. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen de la variante (n, s, m, l, x), la precision y el SoC.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8-RKNN2-Ultralytics | segun variante (n a x) | no aplica | RKNN | AGPL-3.0 | Hugging Face |
| YOLOv8-RKNN2 (HanzoHuang) | segun variante | no aplica | RKNN | AGPL-3.0 | Hugging Face |
| Checkpoints oficiales Ultralytics YOLOv8 | segun variante | no aplica | PyTorch | AGPL-3.0 | PyPI / Ultralytics |
| Exportaciones ONNX/TensorRT de YOLOv8 | segun variante | no aplica | ONNX / TensorRT | AGPL-3.0 | segun proveedor |

La diferencia principal frente a los checkpoints originales y a las exportaciones ONNX o TensorRT es el destino: este repositorio esta optimizado exclusivamente para NPU Rockchip, mientras que las alternativas cubren GPU o CPU genericas.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso en servicios en red puede obligar a liberar el codigo fuente del servicio; revisar implicaciones antes de un despliegue comercial.
- Solo funciona en NPU Rockchip RK3576 y RK3588; no es portable a otras plataformas sin reconversion.
- La cuantizacion INT8 puede degradar la precision respecto a FP16, especialmente en objetos pequenos o clases poco representadas en el conjunto de calibracion (COCO128).
- En deteccion INT8 las coordenadas de salida son normalizadas y requieren `coordinates: normalized` en los metadatos; tratarlas como pixeles produce ausencia de cajas.
- Es imprescindible descargar `model.rknn` y `metadata.yaml` del mismo directorio y usar la misma version de toolkit.
- Hereda los sesgos y limitaciones de los checkpoints originales de Ultralytics y de su dataset de entrenamiento.
- Riesgo de alucinacion en el sentido de falsos positivos o detecciones espurias en escenas fuera de distribucion.
- No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/HanzoHuang/YOLOv8-RKNN2-Ultralytics
- Repositorio relacionado (Rockchip Model Zoo y exportaciones personalizadas): https://huggingface.co/HanzoHuang/YOLOv8-RKNN2
- RKNN Toolkit2: https://github.com/airockchip/rknn-toolkit2
- Ultralytics en PyPI: https://pypi.org/project/ultralytics/#history
