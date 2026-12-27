# LibreYOLO/LibreYOLO26m-pose

## Resumen

LibreYOLO26m-pose es el modelo de tamano medio de la familia LibreYOLO26 especializado en estimacion de pose (deteccion de keypoints), desarrollado por LibreYOLO. Su tarea es localizar personas en una imagen y predecir los 17 keypoints del esqueleto COCO de cada una, con una resolucion de entrada de 640 x 640 pixeles. Deriva de LibreYOLO26m, al que se aplica un ajuste fino adicional sobre COCO train2017 para la tarea de pose.

El modelo se integra en la libreria `libreyolo` (disponible desde la version 1.10.0) y se distribuye bajo licencia Apache 2.0. Con 16,69 millones de parametros, 43,4 GFLOPs y 4,98 ms de latencia en una T4, ocupa el punto medio de la escala de cinco tamanos (n, s, m, l, xl) y alcanza 69,0 de keypoint mAP 50:95 en COCO val2017.

Su relevancia para desarrollo es practica: pesos abiertos y permisivos para una tarea clasica de vision en tiempo real, con integracion directa via una API Python minima y comparativas publicadas frente al resto de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de deteccion y regresion de keypoints (familia YOLO26) con backbone HGNetv2 |
| Parametros totales | 16,69 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija de 640 x 640 pixeles |
| Tipos de cuantizacion | no disponible (solo se documentan pesos `LibreYOLO26m-pose.pt`, 68,4 MB) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch) |

## Arquitectura y entrenamiento

LibreYOLO26m-pose emplea la arquitectura LibreYOLO26, con backbone HGNetv2 y una cabeza que combina deteccion de persona con regresion de los 17 keypoints COCO. El modelo predice simultaneamente la caja de cada persona y la posicion de sus articulaciones, trabajando sobre entradas de 640 x 640 pixeles. Los costes declarados son 16,69 M de parametros y 43,4 GFLOPs.

El entrenamiento se documenta en cuatro fases encadenadas: (1) el backbone HGNetv2 parte del checkpoint de D-FINE entrenado en Objects365 (`dfine_m_obj365.pth`), que a su vez arranca de pesos ImageNet de PaddleClas; (2) se entrena el detector completo sobre Objects365 v2, produciendo `LibreYOLO26m-obj365`; (3) se ajusta sobre COCO train2017, produciendo el detector base `LibreYOLO26m`; y (4) ese detector se ajusta de nuevo sobre COCO train2017 para la tarea de estimacion de pose, dando lugar a este modelo. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens o imagenes de cada fase, ni si se emplearon tecnicas de RLHF, DPO u otras, que no aplican a una tarea de vision.

## Capacidades

- Deteccion de personas y prediccion de los 17 keypoints COCO por instancia.
- Estimacion de pose en imagenes estaticas con resolucion de entrada de 640 x 640.
- Inferencia en tiempo real: 4,98 ms por imagen en GPU T4 según las cifras publicadas.
- Salida de cajas de deteccion junto con las coordenadas de keypoints.
- Uso mediante API Python: `LibreYOLO("LibreYOLO26m-pose.pt")` y llamada con `model("image.jpg", save=True)`.
- Sin soporte de tool calling, agentes, generacion de texto ni capacidades linguisticas: es un modelo exclusivamente de vision.
- No se documenta vision multimodal, audio, thinking mode ni razonamiento multi-paso.

## Casos de uso

- Analisis de ejercicio y rehabilitacion fisica: contar repeticiones y corregir posturas mediante los keypoints de hombros, codos, caderas y rodillas, con 4,98 ms por imagen en T4 que permite procesar video a alta frecuencia de fotogramas.
- Seguridad industrial y deteccion de ergonomia: detectar posturas de riesgo o caidas por la posicion relativa de los keypoints en camaras de planta, aprovechando que el modelo devuelve caja de persona y esqueleto en una sola pasada.
- Animacion y captura de movimiento en produccion ligera: extraer el esqueleto 2D de actores para retargeting en motores de animacion, con 17 puntos COCO por personaje.
- Video-vigilancia y analisis de afluencia: conteo de personas y analisis de comportamiento grupal en tiempo real, combinando la deteccion de personas con la pose para distinguir actividades.
- Sistemas de interaccion hombre-maquina: gestos corporales y seguimiento de cuerpo completo en aplicaciones de realidad aumentada o instalaciones interactivas.
- Investigacion en vision por computador: linea base reproducible con licencia Apache 2.0 y pesos abiertos, util para comparativas de estimacion de pose en tiempo real o para ajuste fino en datasets propios.
- Control de calidad de procesos con presencia humana: verificar posturas correctas de operarios en lineas de montaje mediante el esqueleto detectado.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, `verified: false`) sobre COCO val2017 para la tarea de keypoint detection: **Keypoint mAP 50:95 = 69,0**.

Comparativa publicada dentro de la familia LibreYOLO26-pose:

| Modelo | Keypoint mAP 50:95 | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-pose | 56,9 | 4,39 | 9,7 | 2,05 |
| LibreYOLO26s-pose | 66,3 | 11,72 | 30,0 | 4,03 |
| LibreYOLO26m-pose | 69,0 | 16,69 | 43,4 | 4,98 |
| LibreYOLO26l-pose | 71,1 | 36,28 | 99,2 | 8,82 |
| LibreYOLO26xl-pose | 72,4 | 59,99 | 175,3 | 14,09 |

No se han publicado en la informacion disponible resultados frente a modelos de otras familias (por ejemplo, otras implementaciones de estimacion de pose en tiempo real).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion publicada. Con 16,69 M de parametros y pesos de 68,4 MB, la huella en memoria de los pesos es pequena; el pico dependera de la resolucion de entrada (640 x 640), el tamano de lote y el framework de ejecucion.
- GPU recomendadas: la unica medicion publicada de latencia es sobre NVIDIA T4 (4,98 ms), lo que la situa como referencia oficial. No se publican cifras para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: previsiblemente si por el reducido tamano de los pesos, pero no hay confirmacion ni latencias publicadas para GPUs de consumo.
- Opciones de despliegue: la via documentada es la libreria `libreyolo` (v1.10.0 o superior) con pesos `LibreYOLO26m-pose.pt`; no se documentan exportaciones a ONNX, TensorRT, GGUF ni despliegue en vLLM, llama.cpp o Ollama, que no son aplicables a este tipo de modelo.
- Latencia y throughput: 4,98 ms por imagen en T4 segun la tabla del autor; el throughput correspondiente no se publica de forma explicita.

## Comparativa con modelos similares

| Modelo | Tipo | Keypoint mAP 50:95 (COCO val2017) | Parametros (M) | FLOPs (G) | T4 (ms) | Licencia |
|---|---|---:|---:|---:|---:|---|
| LibreYOLO26m-pose | Pose (m) | 69,0 | 16,69 | 43,4 | 4,98 | Apache 2.0 |
| LibreYOLO26s-pose | Pose (s) | 66,3 | 11,72 | 30,0 | 4,03 | Apache 2.0 |
| LibreYOLO26l-pose | Pose (l) | 71,1 | 36,28 | 99,2 | 8,82 | Apache 2.0 |
| LibreYOLO26m (detector) | Deteccion | no aplica (box mAP 52,4) | no disponible | no disponible | no disponible | Apache 2.0 |

Frente a modelos de pose de otras familias no hay datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- Solo resuelve estimacion de pose de persona con el esquema de 17 keypoints COCO; no esta documentada la deteccion de keypoints de animales u objetos.
- Resolucion de entrada fija de 640 x 640: la calidad en figuras muy pequenas o muy lejos de camara no esta documentada.
- El resultado de benchmark (69,0 mAP) esta marcado como no verificado en el model-index; conviene reproducirlo en el entorno propio antes de tomar decisiones.
- No se documentan sesgos especificos, pero el entrenamiento sobre COCO y Objects365 v2 hereda la distribucion y posibles sesgos de esos datasets.
- No hay informacion sobre robustez frente a oclusiones, iluminacion adversa, posturas extremas o imagenes fuera de dominio.
- Riesgo de falsos positivos o falsos negativos en escenas muy densas: no se publican curvas de precision/recall ni datos por tamano de objeto.
- Licencia Apache 2.0: permite uso comercial, pero la documentacion pide mantener las atribuciones en el fichero NOTICE.
- El modelo se ha publicado muy recientemente (creado el 2026-12-24, con 1 descarga y 0 likes en el momento de la consulta), por lo que no hay evidencia de uso en produccion ni comunidad que lo valide.
- Requiere la libreria `libreyolo` 1.10.0 o superior; no se documentan formatos de exportacion alternativos.

## Enlaces

- Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26m-pose
- Repositorio GitHub: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper: https://github.com/LibreYOLO/libreyolo26
- Documentacion: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de modelos: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26m
- Checkpoint de backbone D-FINE (Objects365): https://huggingface.co/Peterande/D-FINE/blob/main/dfine_m_obj365.pth
- Dataset: https://huggingface.co/datasets/detection-datasets/coco
