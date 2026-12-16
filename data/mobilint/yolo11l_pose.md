# mobilint/YOLO11l_pose

## Resumen

YOLO11l_pose es la variante de estimación de pose (detección de puntos clave) del modelo YOLO11 en su tamaño "l" (large), publicada por Mobilint como artefacto compilado en formato MXQ para su plataforma de aceleración ARIES-RB. El modelo base es Ultralytics/YOLO11 y esta versión es una cuantización del mismo, orientada a despliegue en hardware de Mobilint.

El artefacto se distribuye como un fichero MXQv7 de aproximadamente 30,9 MB (30.919.886 bytes) con SHA-256 `55e2c417b1b342cd90cee378aa13816311341b57f14b0726931edc74f881e89c`, y soporta cuatro modos de ejecución del core: single, multi, global4 y global8. La evaluación de release check 1.5.1 sobre COCO val2017 (5000 muestras) reporta un mAP50-95 de 0,64487, con una retención del 98,54 % respecto al modelo de referencia.

Es relevante porque demuestra el flujo de cuantización y compilación de un detector de pose de Ultralytics hacia un formato propietario de acelerador, con métricas de retención publicadas y trazabilidad de toolchain. No obstante, el repositorio de Hugging Face no incluye pesos en safetensors ni GGUF, sino únicamente el binario MXQ, lo que limita su uso fuera del ecosistema Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (familia Ultralytics), variante pose/keypoint detection, tamano "l" |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | Cuantizacion incluida en el formato MXQv7 (esquema exacto no disponible) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); no se distribuyen safetensors ni GGUF |
| Tamano del artefacto | 30.919.886 bytes (~30,9 MB) |
| Modos de core soportados | single, multi, global4, global8 |
| Pipeline | keypoint-detection |
| Libreria | mobilint |

## Arquitectura y entrenamiento

El modelo deriva de YOLO11 de Ultralytics, una arquitectura de deteccion de objetos de una sola etapa basada en CNN con mejoras en el backbone y el neck respecto a generaciones anteriores. La variante "pose" anade una cabeza de regresion de puntos clave para estimacion de pose humana (keypoints), siguiendo el esquema de deteccion de personas mas prediccion de keypoints por instancia.

No se dispone de informacion sobre el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens o imagenes, ni sobre procesos de ajuste fino o RLHF (no aplicables en un modelo de vision). La informacion disponible indica unicamente que se trata de una cuantizacion del modelo base Ultralytics/YOLO11 compilada con el toolchain de Mobilint (hash `2ce0bc8a4676`) y evaluada con el protocolo `coco/coco-keypoint-map@1` sobre `coco/val2017/all`.

## Capacidades

- Deteccion de personas y estimacion de pose mediante puntos clave (keypoint detection) sobre imagenes.
- Salida con mAP50-95 de 0,64487 en COCO val2017 (5000 muestras) segun el release check 1.5.1.
- Ejecucion en cuatro modos de core (single, multi, global4, global8), lo que permite ajustar el paralelismo o la agregacion de resultados segun el despliegue.
- Inferencia compilada para el acelerador ARIES-RB de Mobilint mediante el formato MXQv7.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues, al ser un modelo puramente de vision.
- No se documentan modos de "thinking", vision multimodal, audio ni otras capacidades especiales.

## Casos de uso

- Analisis de movimiento deportivo: el modelo detecta keypoints sobre fotogramas de video para calcular angulos articulares y trayectorias; su mAP50-95 de 0,645 en COCO lo hace adecuado para seguimiento de pose en escenarios controlados.
- Vigilancia de seguridad industrial: deteccion de posturas de riesgo (caidas, posiciones ergonomicas inadecuadas) en camaras fijas, aprovechando los modos multi y global4/global8 para procesar varios flujos en el acelerador ARIES-RB.
- Control de calidad ergonomico en lineas de montaje: estimacion de la postura de operarios para alertar de movimientos repetitivos o posturas forzadas, con inferencia local en el dispositivo.
- Rehabilitacion y fisioterapia asistida: seguimiento de ejercicios de pacientes mediante keypoints para contar repeticiones y validar rangos de movimiento, desplegando el modelo en hardware de borde.
- Animacion y captura de movimiento de bajo coste: extraccion de esqueletos 2D a partir de video monoculo para prototipado de animacion o avatares, usando el modo single para maxima simplicidad.
- Investigacion en vision por computador: punto de partida cuantizado para comparar la retencion de precision (98,54 %) frente al modelo Ultralytics original en tareas de keypoint detection.

## Benchmarks y rendimiento

| Metrica | Valor | Dataset | Muestras | Protocolo |
|---|---|---|---|---|
| mAP50-95 | 0,64487 | COCO val2017 | 5000 | coco/coco-keypoint-map@1 |
| Retencion mAP50-95 | 98,536 % | COCO val2017 | 5000 | respecto al modelo de referencia |

Datos del release check 1.5.1, run `20261205T091500Z-a7987b0c`, toolchain `2ce0bc8a4676`. No se han publicado en la informacion disponible resultados de otros benchmarks (por ejemplo, AP por tipo de keypoint, latencia o throughput).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto MXQv7 (30,9 MB) esta pensado para ejecutarse en el acelerador ARIES-RB de Mobilint, no en GPU generica.
- GPU recomendadas: no aplica para el formato MXQ; para ejecutar el modelo base Ultralytics/YOLO11 en GPU se requeriria el peso original, no incluido en este repositorio.
- Cabe en GPU consumer: no disponible para el artefacto MXQ; el modelo base YOLO11l es ligero y cabria en GPUs consumer, pero no se distribuye en este repositorio.
- Opciones de despliegue: runtime de Mobilint para ARIES-RB (libreria `mobilint`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLO11l_pose (MXQ) | no disponible | no aplica | mAP50-95 0,64487 en COCO val2017 | AGPL-3.0 | Solo formato MXQ para ARIES-RB |
| Ultralytics/YOLO11 (pose, base) | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 | Pesos originales en Ultralytics |
| Otras variantes YOLO pose (n/s/m/x) | no disponible | no aplica | no disponible | AGPL-3.0 | Pesos originales en Ultralytics |

No se dispone de datos comparativos de otros modelos de keypoint detection (por ejemplo, HRNet o ViTPose) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos distribuidos o servicios en red puede obligar a liberar el codigo fuente; revisar implicaciones antes de produccion.
- El artefacto solo se distribuye en formato MXQv7 para el acelerador ARIES-RB; no es utilizable directamente con PyTorch, ONNX Runtime, TensorRT ni otras herramientas estandar.
- No se documentan sesgos del modelo; al derivar de COCO, es previsible un sesgo hacia poses humanas presentes en ese dataset y un rendimiento inferior en escenarios no representados (oclusiones severas, poses atipicas, dominios no naturales).
- Riesgo de falsos positivos y errores de keypoint en imagenes con baja resolucion, iluminacion deficiente o multitudes.
- No hay informacion sobre el esquema exacto de cuantizacion ni sobre la perdida de precision por tipo de keypoint; solo se reporta la retencion global de mAP50-95.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de repo de 0,0 GB, lo que sugiere que el binario puede no estar alojado directamente en Hugging Face o que el repositorio es muy reciente.
- Fecha de creacion y actualizacion en 2026; verificar la vigencia del toolchain y del release check antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO11l_pose
- Repositorio de artefactos Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/pose_estimation/YOLO11l_pose
- Codigo fuente Ultralytics: https://github.com/ultralytics/ultralytics
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
