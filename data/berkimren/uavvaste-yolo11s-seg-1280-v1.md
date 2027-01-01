# berkimren/uavvaste-yolo11s-seg-1280-v1

## Resumen

uavvaste-yolo11s-seg-1280-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO11S-SEG, desarrollado por el usuario berkimren, que detecta y segmenta basura y residuos en imágenes aéreas capturadas por drones a baja altitud. El modelo está entrenado sobre el conjunto de datos berkimren/uavvaste-coco en formato COCO y realiza detección de instancias con una única clase, "rubbish".

Se trata de un modelo de visión por computador orientado a la segmentación de instancias, entrenado a partir de pesos preentrenados en COCO durante hasta 200 épocas en una única GPU y a una resolución de entrada de 1280 píxeles. Su relevancia reside en la combinación de detección y segmentación precisa en un solo paso para tareas de monitorización medioambiental y limpieza con drones, con un rendimiento declarado de 82,2% de box mAP@50 y 81,4% de mask mAP@50.

Al ser un modelo distribuido bajo licencia AGPL-3.0 por el uso de la librería Ultralytics, su uso comercial directo está restringido y requiere una licencia empresarial de Ultralytics.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (segmentación de instancias, red convolucional de detección) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin componentes lingüísticos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | No disponible (se referencia best.pt en el ejemplo de uso) |

## Arquitectura y entrenamiento

El modelo es una variante SEG del YOLO11 de Ultralytics (YOLO11S-SEG), una arquitectura de detección y segmentación de instancias de una sola etapa que combina extracción de características convolucionales y cabezas de predicción de cajas y máscaras. Se entrenó a partir de pesos preentrenados en COCO, con una resolución de entrada de 1280 píxeles, durante hasta 200 épocas en una sola GPU.

El entrenamiento se realizó sobre el conjunto de datos berkimren/uavvaste-coco, en formato COCO y con una sola clase ("rubbish"), procedente del trabajo de Kraft et al. (2021) sobre detección de basura y residuos en imágenes aéreas de baja altitud capturadas por drones. La model card no detalla el número de imágenes, la composición del dataset ni la existencia de etapas de ajuste como RLHF o DPO, por lo que esos datos no están disponibles. El modelo se entrenó en la plataforma EVREN.

## Capacidades

- Segmentación de instancias de basura y residuos en imágenes aéreas de dron a 1280 píxeles.
- Detección de cajas delimitadoras junto con máscaras de segmentación por instancia (métricas de box y mask declaradas).
- Reconocimiento de una única clase: "rubbish".
- Procesamiento de imágenes de baja altitud capturadas por vehículos aéreos no tripulados.
- No se indica soporte de tool calling, agentes, razonamiento multi-paso, visión multimodal general, audio ni modo de razonamiento adicional.
- No se documentan capacidades multilingües (el modelo es exclusivamente visual).

## Casos de uso

- Monitorización medioambiental con drones: el modelo segmenta basura y residuos en imágenes aéreas a 1280 píxeles, permitiendo cuantificar y localizar vertidos en playas, ríos o zonas naturales durante vuelos de inspección.
- Limpieza automatizada de espacios públicos: integración en una tubería de captura de imágenes aéreas para detectar de forma automática la posición y extensión de residuos antes de desplegar recursos de recogida.
- Auditoría de cumplimiento ambiental: análisis por lotes de imágenes de drones para detectar acumulación de residuos en zonas protegidas o polígonos industriales, aprovechando la salida de máscaras de instancia para cuantificar áreas afectadas.
- Gestión de residuos en entornos urbanos: detección de basura en calles, parques o contenedores mediante drones de bajo coste, usando la salida de cajas y máscaras para clasificar focos de vertido.
- Procesamiento en dispositivos de borde: al ser un modelo YOLO11S-SEG compacto, puede desplegarse en hardware de inferencia embarcado en el propio dron (si bien los requisitos exactos no están documentados), reduciendo la dependencia de transmisión de vídeo en tiempo real.
- Integración en sistemas de visión para investigación: punto de partida para ajuste fino en nuevos conjuntos de datos de residuos aéreos, gracias a los pesos preentrenados en COCO y a la disponibilidad de la librería Ultralytics.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card:

| Métrica | Box | Mask |
|---|---|---|
| mAP@50 | 82,2% | 81,4% |
| mAP@50-95 | 52,1% | 45,1% |
| Precision | 92,2% | 91,3% |
| Recall | 71,8% | 71,8% |

Rendimiento por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| rubbish | 82,2% | 91,8% | 71,8% |

En el model-index se reportan únicamente box mAP@50 = 0,82167 y box mAP@50-95 = 0,52126 sobre el conjunto de validación de berkimren/uavvaste-coco. No se han publicado resultados de comparación con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Por la resolución de 1280 píxeles y el tamaño "S" de YOLO11-SEG, se espera un consumo moderado, pero no se proporciona cifra oficial.
- GPU recomendadas: no especificadas. El entrenamiento se realizó en una única GPU sin detallar el modelo.
- Compatibilidad con GPU de consumo: no confirmada; los pesos se distribuyen en formato PyTorch (best.pt), lo que permite ejecución en GPUs convencionales según la librería Ultralytics.
- Opciones de despliegue: el ejemplo de uso emplea `ultralytics.YOLO` con `hf_hub_download` para cargar `best.pt`. No se documentan exportaciones a otros formatos (ONNX, TensorRT, GGUF) ni despliegue con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uavvaste-yolo11s-seg-1280-v1 | YOLO11S-SEG | Segmentación de instancias (basura aérea) | No disponible | AGPL-3.0 | Hugging Face |
| YOLO11s-seg (Ultralytics, preentrenado COCO) | YOLO11S-SEG | Segmentación de instancias general (80 clases COCO) | No disponible | AGPL-3.0 | Ultralytics |
| Modelos YOLOv8s-seg | YOLOv8S-SEG | Segmentación de instancias general | No disponible | AGPL-3.0 | Ultralytics |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia empresarial de Ultralytics.
- El conjunto de datos de entrenamiento es CC BY 4.0, por lo que se debe citar a los autores del dataset (Kraft et al., 2021) al utilizar el modelo.
- El modelo está entrenado para una única clase ("rubbish"), lo que limita su aplicación fuera de la detección de basura y residuos.
- El recall declarado (71,8%) es notablemente inferior a la precisión (92,2%), lo que implica posibles falsos negativos en la detección de residuos.
- No se especifican sesgos, dominios de entrenamiento detallados ni condiciones de captura (altitud, iluminación, tipo de dron), lo que dificulta evaluar su generalización fuera del conjunto `uavvaste-coco`.
- Riesgo de alucinación no aplica en el sentido textual, pero sí existe riesgo de falsos positivos y máscaras imprecisas en entornos visualmente distintos al de entrenamiento.
- No se documentan métricas verificadas (las métricas del model-index figuran con `verified: false`), por lo que los resultados deben considerarse declarados por el autor y no verificados de forma independiente.
- Tamaño del repositorio de 0.0 GB en la información disponible, lo que sugiere que los pesos pueden estar referenciados externamente o no estar cargados en el repositorio; conviene verificar antes de su descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/uavvaste-yolo11s-seg-1280-v1
- Dataset: https://huggingface.co/datasets/berkimren/uavvaste-coco
- DOI del dataset (paper): https://doi.org/10.3390/rs13050965
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/uavvaste-dron-goruntulerinde-atik-tespiti-yolo11s-seg
- Repositorio Ultralytics YOLO (librería): https://github.com/ultralytics/ultralytics
