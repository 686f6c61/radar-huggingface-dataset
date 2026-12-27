# dronefreak/gc10det-yolov8s

## Resumen

dronefreak/gc10det-yolov8s es un modelo de detección de objetos YOLOv8s (variante small de Ultralytics) afinado sobre el conjunto de datos GC10-DET para detección de defectos superficiales en acero laminado. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, un banco de pruebas que entrena y evalúa una familia de detectores con una receta común para poder compararlos entre sí. Resuelve un problema concreto de inspección industrial: localizar y clasificar diez tipos de defecto (crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line) en imágenes de línea de escaneo en escala de grises.

El modelo parte de los pesos preentrenados de Ultralytics YOLOv8 y se ajusta con 1.840 imágenes de entrenamiento (2.300 en total) durante 180 épocas, con parada temprana en la época 80. Cuenta con 11.159.502 parámetros y 28,6 GFLOPs a 640 px, con una latencia de red de 0,80 ms en TensorRT bf16 sobre una RTX 4070 SUPER. Los resultados declarados en el split de test son 72,54 de mAP@50, 37,79 de mAP@50-95, 78,54 % de precisión y 65,23 % de recall.

Su relevancia actual es doble: por un lado, ofrece un punto de partida listo para usar en control de calidad sobre superficies metálicas; por otro, forma parte de una comparativa abierta frente a YOLOv8n/m, YOLO11n/s, YOLO26n/s/m y RF-DETR Nano/Small/Medium bajo el mismo protocolo de evaluación. La licencia AGPL-3.0 es el principal condicionante para su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de detección de objetos de una etapa, familia YOLOv8 (Ultralytics), con cabeza anchor-free y asignación de etiquetas por Task-Aligned Assigner |
| Parametros totales | 11.159.502 (11,2 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de visión; ventana nativa de entrada de 640 px en la configuración de evaluación) |
| Tipos de cuantizacion | No se documentan en la model card; los pesos se distribuyen en PyTorch (best.pt) y el autor reporta latencia sobre motor TensorRT bf16 |
| Idiomas soportados | No aplica (modelo de visión, no de lenguaje); el pipeline solo devuelve etiquetas de clase y cajas |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt, archivo best.pt del repositorio); etiqueta de Hub safetensors, aunque el quick start descarga best.pt |
| Tarea (pipeline) | object-detection |
| Libreria | ultralytics |
| Modelo base | Ultralytics/YOLOv8 (finetune) |
| Dataset de ajuste | dronefreak/GC10-DET (10 clases, 2.300 imagenes) |
| Coste computacional | 28,6 GFLOPs @ 640 px |
| Descargas / likes en el Hub | 181 descargas, 0 likes |

## Arquitectura y entrenamiento

La red es un YOLOv8s estándar de Ultralytics: extractor de características convolucional con bloques C2f y módulo SPPF, cuello PAN-FPN y cabeza de detección desacoplada anchor-free con asignación dinámica de etiquetas. No incorpora innovaciones adicionales sobre la arquitectura base; el valor añadido está en el ajuste fino sobre el dominio industrial. Se entrenó con AdamW, lr 0,001, batch automático, imágenes de 640 px, semilla 0 y un máximo de 180 épocas con paciencia 25, deteniéndose en la época 80. No se menciona RLHF, DPO ni ningún tipo de ajuste por preferencias, algo ajeno a un detector.

El conjunto GC10-DET no define partición oficial de train/valid/test, por lo que este adaptador genera un split determinista 80/10/10 sobre la lista de imágenes ordenada y luego mezclada con semilla fija. Esto implica 1.840 imágenes de entrenamiento, con 1,55 instancias por imagen de media (mediana 1, máximo 11) y cajas de tamaño mediano (mediana del 3,48 % del área de la imagen). Existe un desequilibrio severo de clases: silk_spot concentra el 24,8 % de las cajas y crease solo tiene 74 instancias (2,1 %). Las imágenes son fotografías de línea de escaneo industrial en escala de grises, no escenas naturales.

## Capacidades

- Detección de objetos en imágenes: devuelve cajas delimitadoras, clase y puntuación de confianza para las diez clases de defecto de GC10-DET.
- Clasificación de diez tipos de defecto superficial sobre acero laminado: crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line.
- Entrada de imagen de imágenes industriales en escala de grises (ámbito de dominio del dataset); no hay evidencia de generalización a escenas naturales o aéreas.
- Ejecución vía Ultralytics: `model.predict()` con umbral de confianza configurable, renderizado de resultados y exportación a otros formatos soportados por la librería (el autor solo reporta TensorRT bf16).
- No dispone de tool calling, razonamiento multietapa, generación de texto ni capacidades multimodales de lenguaje; es exclusivamente un detector visual.

## Casos de uso

- Inspección de línea de producción en acero laminado: el modelo permite localizar defectos como rolled_pit (99,5 de mAP@50) o punching_hole (89,64 de mAP@50) en imágenes de escaneo continuo, con la latencia de 0,80 ms de red que lo hace apto para procesar flujos a alta frecuencia.
- Control de calidad automatizado en planta: al ser un detector de una etapa con 11,2 M de parámetros, puede desplegarse en equipos de borde con GPU de gama media o incluso CPU para verificación secundaria de piezas ya procesadas.
- Fotograma a fotograma en cámaras de línea: la entrada nativa de 640 px y el coste de 28,6 GFLOPs encajan con cámaras industriales estándar; el umbral de confianza se ajusta según la tolerancia de falsos positivos de la fábrica.
- Sistema de alertas con priorización por clase: ordenando las detecciones por puntuación y clase, el operario puede priorizar defectos críticos (welding_line, cracked-like) frente a los benignos (water_spot, oil_spot).
- Análisis retrospectivo de lotes almacenados: procesar un archivo histórico de imágenes en escala de grises para cuantificar la tasa de defectos por clase y detectar derivas de proceso.
- Base para ajuste fino adicional con nuevos tipos de defecto: el checkpoint sirve como punto de partida para adaptar a otras superficies metálicas o a defectos no presentes en GC10-DET, reutilizando la receta de DetectionBench.
- Benchmark y comparación de familias de detectores: al estar publicado con métricas y código reproducibles, permite contrastar YOLOv8s con RF-DETR o YOLO26 en un dominio industrial concreto, algo útil para seleccionar el modelo a desplegar.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (no verificados de forma independiente), medidos en PyTorch con Ultralytics `val` (conf 0,001, IoU 0,7). Precisión y recall a la confianza de mejor F1.

| Metrica | Valor |
|---|---:|
| mAP@50 | 72,54 |
| mAP@50-95 | 37,79 |
| Precision | 78,54 |
| Recall | 65,23 |
| Parametros | 11,2 M |
| FLOPs | 28,6 B @ 640 px |
| Latencia (TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS) | 0,80 ms (1256 FPS) |

Comparativa dentro del zoo GC10-DET (misma receta y split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 | 1,64 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 | 2,22 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 | 0,85 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 | 0,53 |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 | 1,73 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 | 0,44 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 | 0,79 |
| YOLOv8s (este modelo) | 72,54 | 37,79 | 78,54 | 65,23 | 0,80 |
| YOLOv8m | 71,88 | 38,8 | 69,77 | 70,84 | 1,94 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 | 0,48 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 | 1,2 |

Desglose por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 42,08 | 20,01 |
| crescent_gap | 97,39 | 55,56 |
| inclusion | 26,1 | 7,08 |
| oil_spot | 54,88 | 23,11 |
| punching_hole | 89,64 | 51,2 |
| rolled_pit | 99,5 | 69,65 |
| silk_spot | 46,19 | 18,8 |
| waist_folding | 90,77 | 51,81 |
| water_spot | 90,79 | 55,12 |
| welding_line | 88,07 | 25,51 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 11,2 M de parámetros (unos 44 MB en fp32), por lo que ocupa por debajo de 500 MB en fp16/bf16 incluyendo activaciones a 640 px; con TensorRT bf16 el motor entra holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU con soporte de TensorRT, como RTX 3060 o superior; los resultados de latencia reportados se midieron en una RTX 4070 SUPER (0,80 ms de red, sin NMS). Para despliegues en servidor son adecuadas también T4, L4 o A10.
- Cabe en GPUs de consumo: sí, en RTX 3060, 4060 Ti, 4070 SUPER y superiores; también en equipos de borde con GPU integrada (Jetson Orin, por ejemplo) exportando a TensorRT.
- Opciones de despliegue: Ultralytics (PyTorch), TensorRT (el autor reporta bf16), ONNX Runtime y OpenVINO mediante exportación de `ultralytics`; no se documenta soporte nativo de vLLM, TGI ni llama.cpp, que son herramientas de modelos de lenguaje.
- Latencia y throughput: 0,80 ms por imagen en red a batch 1 en RTX 4070 SUPER con TensorRT bf16; no se incluye NMS en esa cifra, por lo que el tiempo efectivo por imagen será algo mayor. No se publica throughput de lote.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (GC10-DET) | Latencia red (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| **gc10det-yolov8s** | 11,2 M | 72,54 | 0,80 | AGPL-3.0 | Hugging Face, autor dronefreak |
| YOLO26s | No disponible | 75,77 | 0,85 | No disponible en la informacion | Zoo DetectionBench |
| RF-DETR Small | No disponible | 76,07 | 1,64 | No disponible en la informacion | Zoo DetectionBench |
| YOLO11s | No disponible | 72,54 | 0,79 | No disponible en la informacion | Zoo DetectionBench |

Ninguno de los competidores tiene publicado en esta información el número de parámetros, el tamaño del contexto (no aplica) ni los términos exactos de licencia. En el zoo comparado, gc10det-yolov8s logra mayor mAP@50-95 que YOLO11s (37,79 frente a 35,07) y mayor precisión (78,54 frente a 72,39), pero se queda por detrás en mAP@50 de RF-DETR Small y YOLO26s, que además no están ajustados con la misma receta de inicialización de YOLOv8.

## Limitaciones y advertencias

- Sesgos y desequilibrio de clases: silk_spot concentra el 24,8 % de las cajas y crease solo el 2,1 %; las clases integradas a menudo incluyen inclusion y crease, con resultados débiles (26,1 y 42,08 de mAP@50), lo que produce multitud de falsos positivos y negativos en esos tipos.
- Riesgo elevado de alucinación validado en datos escasos: las puntuaciones por clase con muy pocas instancias deben interpretarse con cautela; las métricas se han medido en un split propio y no en la partición oficial (inexistente) del paper de GC10-DET, por lo que no son comparables con otros trabajos.
- Riesgo de sobreajuste al dominio: el modelo se entrenó con imágenes en escala de grises de acero laminado de línea de escaneo; no hay evidencia de que generalice a fotografías naturales, cámaras aéreas o superficies con otras condiciones de iluminación.
- Limitaciones de contexto e idioma: no aplica lengua, pero sí la resolución: la evaluación se realiza a 640 px; con objetos pequeños respecto al fotograma la detección puede degradarse.
- Restricción de licencia para producción: AGPL-3.0 obliga a abrir el código de las aplicaciones que distribuyan el modelo o servicios que lo expongan por red; cualquier uso comercial cerrado requiere acuerdo con Ultralytics o el autor.
- Caveat de latencia: la métrica de 0,80 ms no incluye NMS, por lo que no debe tomarse como latencia extremo a extremo del pipeline de producción.
- Caveat de cuantización: solo se reporta TensorRT bf16; el comportamiento con cuantización INT8 u otras combinaciones no está documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolov8s
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Documentación de Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Paper original de GC10-DET (Lv et al., 2020): https://doi.org/10.3390/s20061562
