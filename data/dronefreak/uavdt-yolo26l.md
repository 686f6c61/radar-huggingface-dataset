# dronefreak/uavdt-yolo26l

## Resumen

`dronefreak/uavdt-yolo26l` es un detector de objetos YOLO26l (variante *large* de la familia YOLO26 de Ultralytics) afinado por el usuario `dronefreak` sobre el conjunto de datos UAVDT, un benchmark de detección de vehículos en imágenes aéreas capturadas por drones. El modelo resuelve la tarea de localizar y clasificar tres clases de vehículos (coche, camión y autobús) en un régimen de objetos muy pequeños, con cajas que cubren de mediana solo el 0,14 % del área de la imagen.

Con 26,3 millones de parámetros y un coste de 240,1 GFLOPs a 1024 px, el modelo es un detector de una sola etapa pensado para inferencia en tiempo real sobre vídeo aéreo. Se publica en formato safetensors y también como pesos `best.pt` para la librería Ultralytics, con licencia AGPL-3.0. Su relevancia radica en que proporciona una receta reproducible (DetectionBench) y una comparativa homogénea frente a otras 28 configuraciones de YOLO y RF-DETR evaluadas con el mismo protocolo sobre UAVDT.

Los resultados absolutos son modestos (mAP@50 de 32,64 % en el split de test), algo esperable dado el desequilibrio extremo de clases y el tamaño diminuto de los objetos. El propio autor advierte de que las cifras deben leerse como comparación relativa entre arquitecturas y no como un detector listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO26l (detector de objetos de una etapa, familia Ultralytics YOLO26) |
| Parámetros totales | 26.251.498 (26,3 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible (pesos en safetensors y `best.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`) |
| Coste computacional | 240,1 GFLOPs a 1024 px |
| Librería | Ultralytics |
| Pipeline | object-detection |
| Tamaño del repositorio | 0,1 GB |
| Modelo base | Ultralytics/YOLO26 |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una sola etapa de la familia YOLO26 de Ultralytics, en su variante *large*. La arquitectura sigue el esquema backbone-neck-head característico de YOLO, con extracción de características multiescala para detectar objetos de tamaños muy dispares. No se dispone de más detalle arquitectónico en la información proporcionada.

El ajuste fino se realizó con la receta de DetectionBench sobre el dataset UAVDT: 30 épocas con parada temprana en la época 10 (paciencia 8), batch de 16, resolución de entrada de 1024 px, optimizador AdamW con tasa de aprendizaje 0,0005 y semilla 0. El conjunto de datos contiene aproximadamente 40,7k imágenes etiquetadas derivadas de 50 secuencias de vídeo; las 50 secuencias exclusivas de seguimiento (*tracking*) sin etiquetas de detección quedaron excluidas. El split de validación se separó por secuencia (no por fotograma) para evitar fuga de información, aunque la diversidad efectiva es mucho menor de lo que sugiere el número de imágenes porque los fotogramas consecutivos son casi duplicados.

## Capacidades

- Detección de objetos en imágenes aéreas (UAV) de tres clases: `car`, `truck` y `bus`.
- Detección de objetos muy pequeños (cajas con área mediana del 0,14 % de la imagen).
- Inferencia sobre vídeo aéreo y secuencias de tráfico capturadas por dron.
- Integración directa con la API de Ultralytics (`YOLO.predict`) y carga desde Hugging Face Hub mediante `hf_hub_download`.
- Salida estándar de detección: cajas delimitadoras, etiquetas de clase y puntuaciones de confianza.
- No dispone de capacidades de lenguaje, tool calling, agentes, visión generativa ni multimodalidad; es exclusivamente un detector visual.

## Casos de uso

- **Monitorización de tráfico con drones**: el modelo puede procesar fotogramas de vídeo aéreo para contar y localizar vehículos en carreteras y autopistas, aprovechando su resolución de entrada de 1024 px para objetos pequeños.
- **Análisis de aforo y densidad vehicular**: con 240,1 GFLOPs a 1024 px y 26,3 M de parámetros, es viable en GPUs de gama media para estimar densidad de tráfico por fotograma en secuencias de vigilancia.
- **Investigación en detección de objetos pequeños**: sirve como línea base reproducible (receta DetectionBench) para comparar nuevas arquitecturas o técnicas de aumento de datos en el régimen de objetos diminutos.
- **Prototipado de sistemas de vigilancia aérea**: la carga sencilla vía `hf_hub_download` y la API de Ultralytics permiten integrar el detector en pipelines de análisis de vídeo con poco código.
- **Evaluación comparativa de familias YOLO/RF-DETR**: el zoo de modelos del autor ofrece métricas homogéneas sobre el mismo split, útil para seleccionar arquitectura según compromiso precisión/coste.
- **Detección de vehículos pesados en entornos controlados**: aunque `truck` y `bus` tienen métricas bajas, el modelo puede emplearse en escenarios con alta presencia de estas clases y revisión humana posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT a 1024 px (Ultralytics `val`, conf 0,001, IoU 0,7; precisión y recall al mejor F1):

| Métrica | Valor |
|---|---:|
| mAP@50 (%) | 32,64 |
| mAP@50-95 (%) | 18,75 |
| Precision (%) | 40,17 |
| Recall (%) | 36,45 |

Resultados por clase:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| car | 77,73 | 42,55 |
| truck | 10,66 | 6,85 |
| bus | 9,53 | 6,86 |

Comparativa del zoo UAVDT del autor (mismo protocolo, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| **YOLO26l** | **32,64** | **18,75** | **40,17** | **36,45** |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 |
| YOLO11m | 30,47 | 17,71 | 37,7 | 37,01 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 |
| YOLOv10l | 29,16 | 16,54 | 36,9 | 35,6 |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 |
| YOLO11s | 29,1 | 17,16 | 34,32 | 37,31 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 |
| YOLOv9e | 28,1 | 16,6 | 35,51 | 32,54 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 |

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita en la información proporcionada. Con 26,3 M de parámetros y 240,1 GFLOPs a 1024 px, el modelo es un detector de tamaño medio que cabe holgadamente en GPUs de consumo actuales.
- **GPU recomendadas**: no se especifican en la documentación. Por tamaño y coste computacional, es desplegable en GPUs consumer de gama media-alta (por ejemplo, serie RTX 30/40) y en GPUs de datacenter (A100, H100) para inferencia por lotes.
- **Cabe en GPU de consumo**: sí, previsiblemente en cualquier GPU con varios GB de VRAM; no se documenta el mínimo exacto.
- **Opciones de despliegue**: Ultralytics (`YOLO.predict`), con carga de pesos vía `hf_hub_download`. No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Comparación con las alternativas del mismo zoo UAVDT (mismo protocolo y split de test):

| Modelo | Params | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| **YOLO26l (este)** | 26,3 M | 32,64 | 18,75 | AGPL-3.0 | Hugging Face |
| YOLO26m | no disponible | 33,43 | 19,56 | AGPL-3.0 (Ultralytics) | zoo UAVDT |
| YOLO26s | no disponible | 32,98 | 19,61 | AGPL-3.0 (Ultralytics) | zoo UAVDT |
| RF-DETR Medium | no disponible | 33,28 | 20,54 | no disponible | zoo UAVDT |
| RF-DETR Small | no disponible | 32,62 | 20,21 | no disponible | zoo UAVDT |
| YOLOv9s | no disponible | 31,82 | 18,71 | no disponible | zoo UAVDT |
| YOLOv8m | no disponible | 31,42 | 18,8 | no disponible | zoo UAVDT |

En mAP@50, YOLO26m y YOLO26s superan ligeramente a YOLO26l. En mAP@50-95, las variantes RF-DETR obtienen mejores resultados (20,54 y 20,21 frente a 18,75) y también precision/recall notablemente superiores (73-74 % frente a 40 %), aunque el modelo de RF-DETR no es comparable en coste computacional. YOLO26l se sitúa en la parte alta del grupo YOLO, por encima de YOLOv9s, YOLOv8m y YOLO11x.

## Limitaciones y advertencias

- **Desequilibrio severo de clases**: `car` representa el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son raras. Las métricas por clase en las clases minoritarias son muy bajas (mAP@50 de 10,66 % y 9,53 %) y se miden sobre pocos ejemplos.
- **Objetos extremadamente pequeños**: la caja mediana cubre solo el 0,14 % del área de la imagen (media 0,26 %), lo que produce mAP absolutos bajos en todas las arquitecturas. El autor advierte que las cifras deben interpretarse como comparación relativa y no como calidad de producción.
- **Fotogramas altamente correlacionados**: las ~40,7k imágenes provienen de 50 secuencias de vídeo, con fotogramas consecutivos casi duplicados; la diversidad efectiva es mucho menor que el número de imágenes.
- **Densidad desigual entre splits**: instancias por imagen de 15,7 (train), 28,0 (valid) y 22,7 (test), por lo que las métricas de validación no predicen directamente las de test.
- **Licencia AGPL-3.0**: impone obligaciones de copyleft para uso comercial y redistribución; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- **Datos solo para investigación**: UAVDT se distribuye "for research purpose only" sin permiso de redistribución; el dataset no se replica en el repositorio y debe obtenerse de la fuente oficial respetando sus términos.
- **Riesgo de alucinación**: como detector de objetos, el equivalente es la detección de falsos positivos, especialmente en clases minoritarias y objetos de tamaño mínimo.
- **Uso en producción**: no recomendado sin validación adicional sobre datos propios y ajuste de umbrales de confianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo26l
- Dataset UAVDT: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper UAVDT (ECCV 2018): https://arxiv.org/abs/2606.03748 (referencia arxiv en tags)
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
