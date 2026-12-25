# dronefreak/kitti-yolov9s

## Resumen

`dronefreak/kitti-yolov9s` es un detector de objetos YOLOv9s ajustado (fine-tuned) sobre el dataset KITTI para deteccion en escenas de calle y conduccion autonoma. Lo publica el usuario dronefreak como parte de un zoo de modelos KITTI entrenados con una receta comun (DetectionBench) y evaluados bajo el mismo protocolo, lo que permite comparar familias YOLOv8, YOLOv9, YOLO11 y YOLO26 en igualdad de condiciones. El modelo base es Ultralytics/YOLOv9 y la salida se expone a traves de la libreria `ultralytics`, con peso en formato `best.pt` (PyTorch) y `safetensors` en el repositorio.

Con 7.321.288 parametros (unos 7,3 M) y 110,4 GFLOPs a 1280 px de resolucion de entrada, es un modelo de tamano "small" pensado para inferencia en tiempo real en GPU de consumo: 3,32 ms por imagen (301 FPS) con TensorRT bf16 en una RTX 4070 SUPER, sin incluir NMS. Detecta 8 clases de KITTI (Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck, Van).

Su relevancia actual es doble: por un lado, ofrece un punto de partida listo para usar en tareas de deteccion 2D sobre imagenes de trafico con proporcion extremadamente apaisada (1242x375); por otro, sirve como referencia reproducible de evaluacion (mAP@50 40,84 y mAP@50-95 25,92 en el split de validacion) frente a otros detectores del mismo zoo. La licencia AGPL-3.0 y la naturaleza no comercial del dataset KITTI (CC BY-NC-SA 3.0) condicionan fuertemente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9s (familia YOLOv9, Ultralytics) |
| Parametros totales | 7.321.288 (7,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de inferencia evaluada a 1280 px) |
| Tipos de cuantizacion | no disponible (la model card solo reporta TensorRT bf16 para la latencia) |
| Idiomas soportados | no disponible (modelo de deteccion visual, sin componente de texto) |
| Licencia | agpl-3.0 |
| Formato de pesos | `best.pt` (PyTorch/Ultralytics) y safetensors en el repo |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de la familia YOLOv9 en variante `s` (small), heredado de Ultralytics/YOLOv9 y expuesto mediante la libreria `ultralytics`. Los detalles internos de la arquitectura (bloques, mecanismos de atencion o de gradiente programable) no se describen en la informacion disponible; los metadatos del Hub confirman 7.321.288 parametros y 110,4 GFLOPs a 1280 px. La resolucion de inferencia evaluada es de 1280 px, notablemente superior a las resoluciones tipicas de 640 px en deteccion, lo que el autor justifica por la proporcion nativa inusual de KITTI (1242x375, aproximadamente 3,3:1).

El ajuste se realizo sobre el dataset dronefreak/KITTI con la receta de DetectionBench: 100 epocas (detenido en la epoca 80), paciencia 20, batch size 4, entrada a 1280 px, optimizador AdamW con learning rate 0.001 y semilla 0. El split utilizado es train (3.712 imagenes) / valid (3.769 imagenes), siguiendo la convencion estandar de la literatura KITTI (Chen et al. 2015, split 3DOP), ya que el conjunto de test oficial no tiene etiquetas publicas. La validacion se ejecuta con `val` de Ultralytics con confianza 0.001 e IoU 0.7; precision y recall se reportan en la confianza de mejor F1.

## Capacidades

- Deteccion de objetos 2D en escenas de calle, con cajas delimitadoras sobre 8 clases de KITTI: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Inferencia en tiempo real: 3,32 ms por imagen (301 FPS) con TensorRT bf16 a batch 1 en una RTX 4070 SUPER, sin NMS.
- Integracion directa con la API de `ultralytics` (`YOLO(...).predict(...)`), lo que habilita el uso de utilidades asociadas (visualizacion, exportacion, validacion).
- Funciona como cabecera de deteccion dentro de pipelines de conduccion asistida (ADAS) o de analisis de trafico.
- No dispone de capacidades de texto, tool calling, agentes, razonamiento o multilingues: es exclusivamente un modelo de vision.
- Soporte de exportacion a otros formatos (TensorRT, ONNX, etc.) mediante las utilidades de Ultralytics, aunque la model card solo reporta la latencia en TensorRT bf16.

## Casos de uso

- Deteccion de vehiculos y peatones en bordo para ADAS: el modelo procesa fotogramas de camara frontal a 1280 px con 3,32 ms de latencia de red, adecuado para un bucle de percepcion en tiempo real sobre GPU de consumo.
- Analisis post-procesado de grabaciones de trafico: puede ejecutarse en lote sobre secuencias para generar cajas y conteos de vehiculos, peatones y ciclistas, y exportarse a TensorRT para acelerar el procesado.
- Prototipado de pipelines de conduccion autonoma: sirve como detector de referencia reproducible (misma receta y evaluacion que el resto del zoo KITTI) para comparar familias de modelos antes de elegir la arquitectura definitiva.
- Investigacion academica en deteccion sobre KITTI: al usar el split estandar 3DOP (train 3.712 / valid 3.769) y metricas mAP@50 y mAP@50-95 bajo `val` de Ultralytics con IoU 0.7, sus resultados son comparables con la literatura.
- Sistemas de monitorizacion de aparcamiento o trafico urbano: la clase Car domina el dataset (70,8% de las cajas) y alcanza 90,05 mAP@50, por lo que es fiable para conteo y localizacion de turismos.
- Educacion y demostraciones: la API de `ultralytics` y el `hf_hub_download` de `best.pt` permiten cargar y visualizar predicciones en pocas lineas, util para talleres y pruebas de concepto de deteccion en imagenes aereas o de calle.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validacion de KITTI (dronefreak/KITTI), 1280 px, Ultralytics `val` (conf 0.001, IoU 0.7); precision y recall en la confianza de mejor F1. Datos no verificados por un tercero.

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 40,84 |
| mAP@50-95 (%) | 25,92 |
| Precision (%) | 54,27 |
| Recall (%) | 41,51 |
| Parametros | 7,3 M |
| FLOPs | 110,4 GFLOPs a 1280 px |
| Latencia | 3,32 ms (301 FPS) |

Latencia medida con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS); la precision se midio en PyTorch, no sobre el motor bf16.

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 90,05 | 69,57 |
| Pedestrian | 63,84 | 31,10 |
| Cyclist | 51,82 | 31,47 |
| Van | 38,22 | 25,86 |
| Truck | 30,30 | 20,64 |
| Tram | 26,29 | 16,81 |
| Person_sitting | 13,42 | 4,08 |
| Misc | 12,76 | 7,79 |

## Requisitos de hardware

- 7,3 M de parametros: el peso en precision completa ocupa del orden de decenas de MB, de modo que cabe holgadamente en cualquier GPU de consumo; los requisitos reales de memoria vendran del tamano de lote y de la resolucion de entrada (1280 px).
- Latencia reportada: 3,32 ms por imagen (301 FPS) con TensorRT bf16, batch 1, RTX 4070 SUPER, midiendo solo la red. No se publican latencias para otras GPU.
- El autor reporta latencias comparables del resto del zoo en la misma GPU y a 1280 px: YOLO11s 2,49 ms, YOLOv8s 2,54 ms, YOLO26s 2,65 ms, YOLOv9t 1,96 ms, YOLOv8m 6,51 ms, YOLO26x 16,35 ms.
- Opciones de despliegue: la libreria `ultralytics` (entrenamiento, validacion y prediccion), exportacion a TensorRT (formato usado para medir la latencia) y a otros formatos soportados por Ultralytics. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector visual.
- Carga desde el Hub: `hf_hub_download("dronefreak/kitti-yolov9s", "best.pt")` seguido de `YOLO(...)`.

## Comparativa con modelos similares

Comparativa con otros modelos del mismo zoo KITTI (misma receta DetectionBench, mismo split de validacion, 1280 px, latencia TensorRT bf16 en RTX 4070 SUPER, solo red):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 | 16,35 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 | 1,35 |
| YOLO11s | 42,00 | 25,10 | 47,27 | 43,71 | 2,49 |
| YOLOv8s | 41,99 | 25,20 | 49,02 | 43,66 | 2,54 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 | 6,33 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 | 2,65 |
| YOLOv9t | 41,60 | 25,73 | 48,30 | 44,20 | 1,96 |
| **YOLOv9s (este)** | **40,84** | **25,92** | **54,27** | **41,51** | **3,32** |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 | 6,51 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 | 1,18 |
| YOLO11x | 39,18 | 23,60 | 46,28 | 41,69 | 16,23 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 | 1,29 |

Lectura rapida: YOLOv9s queda en la zona media-baja en mAP@50 (40,84), solo por encima de YOLOv8m, YOLOv8n y las variantes YOLO11x/n; en cambio, su mAP@50-95 (25,92) es competitivo con YOLOv9t (25,73) y YOLO11s (25,10), y su precision (54,27) supera a la de YOLOv8s, YOLO11s y YOLOv9t, a costa de un recall mas bajo (41,51). Su latencia (3,32 ms) es intermedia entre las variantes mas rapidas (YOLOv8n 1,18 ms, YOLO26n 1,35 ms) y las mas lentas (YOLO26m 6,33 ms, YOLO26x 16,35 ms).

## Limitaciones y advertencias

- Licencia AGPL-3.0: obliga a liberar el codigo derivado si se distribuye el modelo o un servicio basado en el, lo que restringe el uso en productos propietarios.
- El dataset KITTI tiene licencia CC BY-NC-SA 3.0 (no comercial, share-alike), que segun el propio autor se aplica a cualquier modelo entrenado sobre el, no solo a las imagenes originales. Esto invalida el uso comercial del modelo aunque la licencia del repo sea AGPL-3.0.
- No existe split de test oficial con etiquetas publicas: todas las metricas se calculan sobre `valid`, que tambien se uso como senal de early stopping, por lo que la cifra de validacion puede estar ligeramente optimista.
- Desequilibrio severo de clases: `Car` supone el 70,8% de las cajas, mientras `Person_sitting` tiene solo 222 instancias (0,5%) en las 7.481 imagenes. Las metricas de `Person_sitting` (mAP@50 13,42) y `Misc` (12,76) se miden sobre muy pocos ejemplos y deben interpretarse con cautela.
- El dataset de entrenamiento es pequeno para la dificultad de la tarea (3.712 imagenes), lo que explica unas puntuaciones absolutas inferiores a las de datasets mayores.
- Proporcion nativa de imagen muy inusual (1242x375, ~3,3:1): el letterboxing cuadrado desperdicia lienzo en relleno y reduce la resolucion efectiva; el modelo se entreno y evaluo a 1280 px para compensar parcialmente.
- Precision y recall dependen de la convencion de mejor F1 de cada framework, por lo que las comparaciones entre familias deben hacerse sobre mAP.
- La latencia reportada excluye NMS y la precision se midio en PyTorch, no sobre el motor TensorRT bf16.
- El video de demostracion usa secuencias de tracking de KITTI sin etiquetas: las cajas mostradas son predicciones brutas del modelo, no verificadas contra ground truth.
- Riesgo de falsos positivos y detecciones erroneas en clases minoritarias (`Misc`, `Person_sitting`, `Tram`) y en escenas con condiciones de iluminacion o clima distintas a las de KITTI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolov9s
- Dataset KITTI en el Hub: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLOv9: https://huggingface.co/Ultralytics/YOLOv9
- Paper YOLOv9 (arxiv:2402.13616): https://arxiv.org/abs/2402.13616
- Video de demostracion: https://huggingface.co/dronefreak/kitti-yolov9s/resolve/main/assets/demo_banner.mp4
- Poster del video: https://huggingface.co/dronefreak/kitti-yolov9s/resolve/main/assets/demo_banner_poster.jpg
- Matriz de confusion: https://huggingface.co/dronefreak/kitti-yolov9s/resolve/main/confusion_matrix_normalized.png
- Referencia KITTI (Geiger et al., 2012): https://doi.org/10.1109/CVPR.2012.6248074
