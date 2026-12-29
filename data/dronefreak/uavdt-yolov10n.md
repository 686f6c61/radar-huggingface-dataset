# dronefreak/uavdt-yolov10n

## Resumen

`dronefreak/uavdt-yolov10n` es un detector de objetos YOLOv10n afinado sobre el conjunto de datos UAVDT (vehículos vistos desde drones) por el usuario dronefreak, mediante el pipeline DetectionBench. El modelo parte de Ultralytics/YOLOv10 y se ha especializado en detección de objetos pequeños en imágenes aéreas de tráfico, con tres clases anotadas: `car`, `truck` y `bus`.

Se trata de un modelo de visión por computador muy compacto: 2.728.338 parámetros (2.8 M) y 22,3 GFLOPs a 1024 px, lo que lo sitúa en el segmento `n` (nano) de la familia YOLOv10. Los resultados declarados por el autor son mAP@50 de 27,17 % y mAP@50-95 de 15,16 % en el split de test, valores bajos pero coherentes con el régimen de objetos extremadamente pequeños del dataset (la caja mediana ocupa solo el 0,14 % del área de la imagen).

Su relevancia es doble: por un lado, ofrece una línea base reproducible y ligera para detección en imágenes de UAV; por otro, el autor publica una comparativa homogénea de más de 20 detectores (YOLOv8, YOLOv9, YOLO10, YOLO11, YOLO26 y RF-DETR) evaluados con la misma receta, lo que permite situar el modelo dentro del estado del arte de detección aérea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10 (Ultralytics), detector one-stage libre de NMS |
| Parametros totales | 2.728.338 (2.8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen a 1024 px en evaluación) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión; sin capacidades de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (PyTorch/Ultralytics) y safetensors |

## Arquitectura y entrenamiento

El modelo es un YOLOv10 nano (`YOLOv10n`), detector de una sola etapa con arquitectura CNN y diseño de asignación consistente libre de NMS (*NMS-free*), una de las innovaciones principales de YOLOv10 respecto a versiones anteriores. La entrada de evaluación es de 1024 px, lo que da un coste de 22,3 GFLOPs por imagen. Al ser el modelo de parámetros 2,8 M, está pensado para despliegue en dispositivos con muy pocos recursos.

El ajuste fino se realizó sobre el dataset UAVDT con el pipeline DetectionBench: 30 épocas planificadas con parada anticipada en la época 12 (paciencia 8), `batch` automático, resolución de 1024 px, optimizador AdamW con `lr` 0,0005 y semilla 0. El conjunto etiquetado consta de unas 40,7 k imágenes derivadas de 50 secuencias de vídeo; las 50 secuencias solo de *tracking* de UAVDT se excluyen por carecer de anotaciones de detección. La validación se separa por secuencia (no por fotograma) para evitar fuga entre frames casi duplicados.

La evaluación se hizo con `val` de Ultralytics a confianza 0,001 e IoU 0,7, y las métricas de precisión y *recall* corresponden al punto de mejor F1. El autor no documenta técnicas adicionales como decodificación especulativa ni data augmentation específica más allá del protocolo estándar de Ultralytics.

## Capacidades

- Detección de objetos en imágenes aéreas (UAV/drone) en tres clases: `car`, `truck` y `bus`.
- Detección de objetos muy pequeños (caja mediana de 0,14 % del área de imagen).
- Inferencia rápida en GPU de consumo gracias a su tamaño nano y a la ausencia de NMS.
- Salida compatible con la API `ultralytics.YOLO.predict`, con cajas, etiquetas y confianza.
- Integración directa con `huggingface_hub` para descarga del archivo `best.pt`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües ni de visión multimodal (es un detector puro, no un VLM).
- No dispone de modo *thinking* ni de salida de audio.

## Casos de uso

- **Vigilancia de tráfico aéreo no tripulado**: el modelo detecta vehículos individuales en fotogramas de drone a 1024 px; su coste de 22,3 GFLOPs permite procesar vídeo en tiempo real en una GPU de gama media, aunque la baja precisión en `truck` y `bus` limita su uso como clasificador fino.
- **Línea base reproducible para investigación en detección aérea**: sirve como punto de partida y referencia cuantitativa (mAP@50 27,17 %) dentro de la zoo de DetectionBench, donde se compara con YOLOv8, YOLOv9, YOLO11, YOLO26 y RF-DETR bajo la misma receta de evaluación.
- **Etiquetado asistido y pre-anotación de datasets de UAV**: la inferencia con umbral bajo (`conf=0.25` o menor) puede sugerir cajas candidatas para revisión humana, acelerando la creación de nuevos conjuntos de tráfico aéreo.
- **Despliegue en plataformas de borde con recursos limitados**: al tener solo 2,8 M de parámetros y un formato `.pt` estándar de Ultralytics, es candidato a exportarse y ejecutarse en dispositivos a bordo de drones con GPU integrada o aceleradores de visión.
- **Detección de congestión y conteo de vehículos**: la clase dominante `car` (mAP@50 69,89) permite usos aproximados de conteo y análisis de densidad en carreteras vista desde el aire, aceptando la limitación de la baja precisión en el resto de clases.
- **Investigación en detección de objetos pequeños**: el régimen de caja mediana del 0,14 % lo convierte en un caso de prueba útil para validar nuevas pérdidas, asignadores o aumentos de datos dirigidos a objetos diminutos.
- **Estudio comparativo de arquitecturas de detección**: el repo y la model card publican una tabla homogénea de latencias (TensorRT bf16 en RTX 4070 SUPER) y mAP para más de 20 detectores, útil como referencia para elegir arquitectura según coste y precisión.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT (evaluación con `val` de Ultralytics, confianza 0,001, IoU 0,7; precisión y *recall* en el punto de mejor F1). Todos los valores figuran como no verificados (`verified: false`) en el model-index.

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 27,17 |
| mAP@50-95 (%) | 15,16 |
| Precision (%) | 33,3 |
| Recall (%) | 31,21 |

Resultados por clase (mismo split de test):

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| car | 69,89 | 37,69 |
| truck | 3,86 | 2,4 |
| bus | 7,76 | 5,38 |

Comparativa de la zoo UAVDT publicada por el autor (misma receta DetectionBench; latencia en TensorRT bf16, batch 1, RTX 4070 SUPER, red únicamente; YOLO a 1024 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | 4,16 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | – |
| YOLO11s | 29,1 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | – |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 | 0,89 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |
| **YOLOv10n** | **27,17** | **15,16** | **33,3** | **31,21** | **–** |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

Nota del autor: en la tabla se excluyen NMS de YOLOv8, YOLOv9, YOLO11 y YOLO26; el guion indica latencia no medida.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información proporcionada. Con 2,8 M de parámetros y 22,3 GFLOPs a 1024 px, el modelo es muy ligero, pero no se han publicado cifras de VRAM.
- **GPU recomendadas**: no se especifican recomendaciones oficiales; la única GPU utilizada en las mediciones del autor es una RTX 4070 SUPER (TensorRT bf16, batch 1, red únicamente, sin medir la latencia de este modelo en concreto).
- **GPU de consumo**: dado su tamaño nano, cabe con holgura en cualquier GPU de consumo moderna (RTX 30/40, RTX 4070 SUPER usada en las mediciones), aunque la cifra de VRAM exacta no está publicada.
- **Opciones de despliegue**: la model card solo documenta la carga con `ultralytics.YOLO` a partir de `best.pt` descargado con `huggingface_hub`. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI (no aplican a un detector de visión), y no se menciona exportación a ONNX, TensorRT ni CoreML.
- **Latencia y throughput**: la latencia de este modelo aparece como no medida (`–`) en la tabla comparativa. Las latencias de otros modelos de la zoo oscilan entre 0,83 ms (YOLOv8n) y 23,43 ms (YOLOv9e) en RTX 4070 SUPER con TensorRT bf16.

## Comparativa con modelos similares

Modelos de la misma zoo UAVDT con tamaño cercano (mismo dataset, misma receta de evaluación):

| Modelo | Params | mAP@50 | mAP@50-95 | Precisión | Recall | Licencia / disponibilidad |
|---|---|---:|---:|---:|---:|---|
| YOLOv10n (este) | 2,8 M | 27,17 | 15,16 | 33,3 | 31,21 | AGPL-3.0 / HF dronefreak |
| YOLOv8n | no disponible | 27,8 | 15,34 | 35,42 | 33,61 | AGPL-3.0 (Ultralytics) |
| YOLO11n | no disponible | 28,56 | 16,3 | 38,04 | 32,26 | AGPL-3.0 (Ultralytics) |
| YOLO26n | no disponible | 28,88 | 16,79 | 33,14 | 35,66 | no disponible |
| YOLOv9t | no disponible | 29,42 | 17,03 | 35,75 | 36,47 | no disponible |
| RF-DETR Nano | no disponible | 32,78 | 20,31 | 73,6 | 66,98 | no disponible |

Dentro del segmento nano de esta zoo, YOLOv10n ocupa la última posición en mAP@50 y mAP@50-95, solo por delante de YOLOv8s en mAP@50. Los modelos de mayor tamaño (YOLO26m, RF-DETR Medium, YOLO26x, YOLO26l) rinden por encima de 32 % mAP@50, con costes de latencia entre 2,43 y 10,00 ms en RTX 4070 SUPER. No se dispone de contexto, licencia ni cifras de parámetros de las alternativas de la zoo más allá de lo indicado.

## Limitaciones y advertencias

- **Desbalance extremo de clases**: `car` representa el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son minoritarias. La precisión en clases minoritarias se mide sobre pocos ejemplos y es muy baja (mAP@50 de 3,86 % en `truck` y 7,76 % en `bus`).
- **Objetos muy pequeños**: la caja mediana cubre solo el 0,14 % del área de la imagen (media 0,26 %), un régimen difícil en el que todos los modelos de la zoo obtienen mAP bajos. Los valores absolutos deben leerse como comparación relativa, no como un detector listo para producción.
- **Correlación de fotogramas**: las ~40,7 k imágenes provienen de 50 secuencias de vídeo, por lo que hay fotogramas casi duplicados y la diversidad efectiva es mucho menor de lo que sugiere el número de imágenes.
- **Densidad desigual entre splits**: instancias por imagen de 15,7 en entrenamiento, 28,0 en validación y 22,7 en test, debido a que cada split contiene secuencias distintas. Las métricas de validación no predicen directamente las de test.
- **Datos solo para investigación**: UAVDT se distribuye "for research purpose only" y sin permiso de redistribución; el dataset no está replicado en el Hub y debe obtenerse de la fuente oficial revisando sus términos antes de cualquier uso más allá de la investigación.
- **Licencia AGPL-3.0**: la licencia del modelo es AGPL-3.0, que impone obligaciones de liberación de código derivado en despliegues de red; conviene revisarla antes de uso comercial.
- **Riesgo de alucinación**: al ser un detector puro, el riesgo se manifiesta como falsos positivos y cajas imprecisas, no como texto inventado; precision y recall en test rondan el 33 % y el 31 % respectivamente, lo que implica muchas detecciones erróneas y omisiones.
- **Métricas no verificadas**: los resultados del model-index figuran con `verified: false`; proceden del propio autor y no han sido confirmados de forma independiente.
- **Sin datos de cuantización ni latencia**: no se documentan formatos cuantizados (INT8, FP16, GGUF) ni la latencia específica de este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov10n
- Dataset UAVDT (fuente del autor): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLOv10: https://huggingface.co/Ultralytics/YOLOv10
- Paper de YOLOv10 (referencia arXiv): https://arxiv.org/abs/2405.14458
- Blog de Ultralytics sobre YOLOv10: https://docs.ultralytics.com/models/yolov10/
