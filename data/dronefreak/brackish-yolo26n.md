# dronefreak/brackish-yolo26n

## Resumen

`dronefreak/brackish-yolo26n` es un detector de objetos YOLO26 en su variante nano, ajustado (fine-tuned) sobre el conjunto de datos Brackish Underwater para detectar fauna marina en agua salobre. Lo publica el usuario dronefreak en Hugging Face y parte del modelo base Ultralytics/YOLO26, con 2.525.132 parámetros de pesos según los metadatos del Hub y 6,1 BFLOPs a 640 px.

El ajuste se ha realizado con el framework DetectionBench sobre imágenes procedentes de una única cámara fija situada a 9 metros de profundidad en el puente del Limfjord (Dinamarca). El modelo cubre seis clases: `crab`, `fish`, `jellyfish`, `shrimp`, `small_fish` y `starfish`, y declara 98,95 % de mAP@50 y 83,66 % de mAP@50-95 en el split de test.

Es relevante ahora porque combina un detector de menos de 3 M de parámetros con una latencia declarada de 0,53 ms en TensorRT bf16 (1884 FPS de red, sin NMS), lo que lo hace apto para inferencia en tiempo real en hardware de consumo y en plataformas embarcadas o vehículos submarinos, si bien su generalización fuera del escenario de captura está sin probar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), variante nano, detección de objetos end-to-end (sin NMS) |
| Parámetros totales | 2.525.132 (metadatos del Hub); ~2,6 M según la model card |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible explícitamente; la model card reporta latencia con TensorRT bf16 y la librería permite exportación a formatos Ultralytics |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt` en el repositorio) |
| Librería / pipeline | `ultralytics` / `object-detection` |
| Cómputo | 6,1 BFLOPs a 640 px |
| Resolución de entrada | 640 px (entrenamiento y evaluación); imágenes del dataset a 1920x1080 |
| Clases | crab, fish, jellyfish, shrimp, small_fish, starfish |
| Modelo base | Ultralytics/YOLO26 |
| Dataset de ajuste | dronefreak/Brackish (Brackish Underwater) |
| Descargas / likes | 116 descargas, 2 likes (a 24-12-2026) |

## Arquitectura y entrenamiento

El modelo es un YOLO26 nano de Ultralytics, un detector de objetos de una etapa con predicción end-to-end y sin necesidad de supresión de no-máximos (NMS) en la variante reportada. Conserva la arquitectura del modelo base Ultralytics/YOLO26 (paper arXiv:2606.03748, Jocher et al., 2026) y solo se ha reentrenado la cabeza y los pesos para las seis clases del dataset Brackish. El modelo tiene 2,6 M de parámetros y 6,1 BFLOPs a 640 px.

El ajuste se hizo con el recetario de DetectionBench: 500 épocas, paciencia 100, batch 32, resolución 640 px con escalado automático, learning rate 0,001 y semilla 0. La evaluación se realizó con `val` de Ultralytics a conf 0,001 e IoU 0,7, y los valores de precisión y recall corresponden al umbral de mejor F1. No se menciona en la información disponible el uso de RLHF, DPO ni datos adicionales de entrenamiento más allá del dataset Brackish exportado a formato YOLO mediante Roboflow.

## Capacidades

- Detección de objetos en imágenes submarinas y de agua salobre en seis clases de fauna marina: cangrejo, pez, medusa, camarón, pez pequeño y estrella de mar.
- Inferencia end-to-end sin NMS en el formato TensorRT bf16, con menor coste de postprocesado que las variantes YOLOv8 y YOLO11 comparadas.
- Ejecución en tiempo real: 1884 FPS de red en una RTX 4070 SUPER según el autor.
- Integración directa con la librería `ultralytics` y descarga desde el Hub con `huggingface_hub`.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües: es un modelo exclusivamente de visión.
- No se declaran capacidades de segmentación, pose, clasificación ni visión multimodal.

## Casos de uso

- Monitorización continua de fauna en acuicultura: el modelo puede procesar el flujo de una cámara fija y contar individuos de cada clase a 640 px con latencia de red de 0,53 ms, suficiente para análisis en tiempo real de recintos.
- Seguimiento ecológico en estuarios y aguas salobres: con 98,95 % de mAP@50 declarado sobre el dataset de validación, sirve como detector base para censos automáticos de peces, cangrejos o estrellas de mar en grabaciones existentes.
- Sistemas embebidos en vehículos submarinos o boyas: al tener 2,6 M de parámetros, cabe en GPUs de consumo y en plataformas de borde, lo que permite desplegar detección a bordo sin enviar vídeo completo a la nube.
- Análisis de archivo de vídeo de cámaras fijas: la ventana efectiva es la resolución de entrada (640 px en inferencia), de modo que se puede procesar vídeo de 1920x1080 reescalado o por teselas para obtener recuentos por fotograma.
- Validación de pipelines de detección en experimentación: con un recetario reproducible (500 épocas, batch 32, lr 0,001, semilla 0) y métricas declaradas, sirve como referencia en DetectionBench para comparar variantes de YOLO en el mismo dataset.
- Filtrado previo en plataformas de cámaras submarinas: descarta aproximadamente el 15 % de fotogramas sin objetos, que en el dataset son fotogramas de fondo por diseño, reduciendo el coste de almacenamiento y de revisión manual.
- Docencia y prototipado en visión por computador: el modelo es pequeño y se carga en una línea con `ultralytics`, lo que facilita demostraciones de fine-tuning y evaluación en un dataset con desequilibrio de clases conocido.

## Benchmarks y rendimiento

Datos declarados por el autor (mAP@50, mAP@50-95, precisión y recall en el split de test del dataset Brackish Underwater, 640 px, `val` de Ultralytics con conf 0,001 e IoU 0,7; precisión y recall en el umbral de mejor F1; no verificados por el Hub):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLOv8s | 99,3 | 85,65 | 99,36 | 98,53 | 0,79 |
| YOLOv8m | 99,19 | 86,04 | 98,69 | 98,71 | 1,93 |
| YOLO26s | 99,1 | 85,77 | 99,45 | 97,83 | 0,86 |
| **YOLO26n (este modelo)** | **98,95** | **83,66** | **98,17** | **97,23** | **0,53** |
| YOLO11x | 98,89 | 86,3 | 98,84 | 98,25 | 4,32 |
| YOLO11n | 98,87 | 83,27 | 98,76 | 96,69 | 0,47 |
| YOLO26m | 98,74 | 85,93 | 98,74 | 97,32 | 1,73 |
| YOLOv8n | 98,41 | 83,01 | 99,51 | 96,95 | 0,44 |

*Latencia: TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; a 640 px. La NMS de YOLOv8 y YOLO11 no está incluida. La precisión se midió en PyTorch, no en el motor bf16.*

Resultados por clase declarados por el autor:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crab | 99,49 | 91,15 |
| fish | 99,32 | 87,29 |
| jellyfish | 97,68 | 74,44 |
| shrimp | 99,4 | 76,94 |
| small_fish | 98,3 | 73,03 |
| starfish | 99,49 | 99,12 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 2,6 M de parámetros y 6,1 BFLOPs a 640 px, el peso en precisión completa ocupa del orden de decenas de MB, por lo que cabe en prácticamente cualquier GPU de consumo.
- GPU recomendadas: el autor reporta medidas en una RTX 4070 SUPER (latencia de red de 0,53 ms en TensorRT bf16); no se indican requisitos mínimos ni medidas en A100, H100, RTX 4090 u otras.
- GPU de consumo: sí, por tamaño y cómputo cabe en tarjetas de consumo; no hay cifras publicadas para modelos concretos distintos de la RTX 4070 SUPER.
- Opciones de despliegue: inferencia con la librería `ultralytics` en PyTorch (precisión medida en PyTorch) y exportación a TensorRT bf16 (donde se midió la latencia). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,53 ms de red por imagen, 1884 FPS, TensorRT bf16, batch 1, RTX 4070 SUPER, 640 px, sin NMS; precisión y recall medidos en PyTorch, no en el motor bf16.

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) | Parámetros | Licencia |
|---|---:|---:|---:|---:|---:|---|---|
| YOLO26n (este modelo) | 98,95 | 83,66 | 98,17 | 97,23 | 0,53 | 2,6 M | AGPL-3.0 |
| YOLO11n | 98,87 | 83,27 | 98,76 | 96,69 | 0,47 | no disponible | no disponible |
| YOLOv8n | 98,41 | 83,01 | 99,51 | 96,95 | 0,44 | no disponible | no disponible |
| YOLO26s | 99,1 | 85,77 | 99,45 | 97,83 | 0,86 | no disponible | no disponible |
| YOLO26m | 98,74 | 85,93 | 98,74 | 97,32 | 1,73 | no disponible | no disponible |

Todas las cifras proceden del mismo zoo de modelos del autor, evaluados con el mismo recetario de DetectionBench y latencias medidas en la misma RTX 4070 SUPER en TensorRT bf16. La NMS no se incluye en YOLOv8 tampoco, de modo que la comparación de latencia es directa. En el mismo ajuste, la variante YOLO11x obtiene el mayor mAP@50-95 (86,3 %) a cambio de 4,32 ms de latencia; este YOLO26n prioriza latencia (0,53 ms) sobre mAP@50-95. No se dispone de datos de parámetros para las alternativas en la información consultada; los datos de licencia del resto de modelos tampoco se indican en la fuente.

## Limitaciones y advertencias

- Desequilibrio de clases severo: `crab` (34,6 %) y `small_fish` (30,4 %) representan cerca de dos tercios de las cajas anotadas del entrenamiento, mientras que `shrimp` (1,46 %) y `jellyfish` (1,82 %) son raras; las métricas por clase de las minorías se calculan sobre pocos ejemplos.
- Cerca del 15 % de las imágenes no tienen ningún objeto anotado por diseño (fotogramas con visibilidad variable), no por un problema de calidad de los datos.
- Captura de una única localización y una única cámara: todo el material procede de una cámara fija a 9 metros de profundidad en el puente del Limfjord (Dinamarca); la generalización a otras cámaras, ubicaciones o tipos de agua (salobre frente a marina o dulce) no está probada.
- Procedencia en dos saltos: el dataset se convirtió a formato YOLO mediante una exportación de Roboflow de terceros, no directamente desde la publicación original de vídeo anotado; las imágenes fueron redimensionadas a 1920x1080 en esa exportación.
- Licencia AGPL-3.0: impone obligaciones de copyleft para usos en red que pueden condicionar el uso comercial cerrado; el dataset Brackish es CC BY-SA 4.0 (atribución y share-alike).
- Las métricas declaradas son cifras del autor no verificadas por el Hub (`verified: false`).
- Las precisiones y recalls se han medido con el umbral de mejor F1 en PyTorch, no de forma equivalente a un umbral de producción fijo ni en el motor tensorRT bf16.
- Riesgo de falsos positivos y negativos en clases raras y en condiciones de visibilidad distintas de las del entrenamiento; no hay validación externa publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/brackish-yolo26n
- Dataset Brackish de dronefreak: https://huggingface.co/datasets/dronefreak/Brackish
- Repository de DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Paper de YOLO26 (arXiv:2606.03748): https://arxiv.org/abs/2606.03748
- Paper original del dataset Brackish (Pedersen et al., CVPR Workshops 2019): https://openaccess.thecvf.com/content_CVPRW_2019/html/MAT_Pedersen_Detection_of_Marine_Animals_in_a_New_Underwater_Dataset_with_CVPRW_2019_paper.html
