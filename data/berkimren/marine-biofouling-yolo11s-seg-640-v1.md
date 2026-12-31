# berkimren/marine-biofouling-yolo11s-seg-640-v1

## Resumen

`marine-biofouling-yolo11s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO11S-SEG, entrenado a 640 px durante un máximo de 100 épocas sobre una única GPU. Lo publica el usuario de Hugging Face `berkimren` y su propósito es detectar y segmentar cuatro clases de organismos asociados al biofouling marino: percebes (barnacles), mejillones (mussels), medusas (jellyfish) y estrellas de mar (starfish).

El modelo parte de pesos preentrenados en COCO y se ajusta sobre el dataset `berkimren/marine-biofouling-yoloseg` (564 imágenes y 5.696 polígonos, con partición 347/113/104). Se distribuye como un único checkpoint `best.pt` consumible mediante la librería Ultralytics, lo que simplifica su integración en pipelines de visión por computador para inspección de cascos, estructuras sumergidas y monitorización ambiental.

Es relevante porque cubre un nicho poco servido —segmentación de biofouling en imágenes submarinas— con métricas declaradas por el autor (mAP@50 de caja del 84,6 % y mAP@50-95 del 62,4 %), aunque con un volumen de datos moderado y una licencia AGPL-3.0 que condiciona el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics), segmentación de instancias |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 640 px) |
| Tipos de cuantización | no disponible (checkpoint `best.pt` en precisión original; no se documentan variantes ONNX, TensorRT ni GGUF) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11S-SEG de Ultralytics, una red de detección y segmentación de instancias de una sola etapa con extractor de características y cabezas de predicción de cajas y máscaras. Se inicializó desde pesos preentrenados en COCO y se ajustó con resolución de entrada de 640 px, un máximo de 100 épocas y una sola GPU. No se documenta número de parámetros totales ni detalles de las capas concretas.

Los datos de entrenamiento provienen del dataset `berkimren/marine-biofouling-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.24546484), con 564 imágenes y 5.696 polígonos repartidos en cuatro clases. La carpeta de origen contenía siete copias aumentadas por imagen (2.429 archivos para 347 imágenes); el autor conservó una copia por imagen, que puede ser en sí misma una versión aumentada, y mantuvo la partición original 347/113/104 (entrenamiento/validación/prueba). No se informa de RLHF, DPO ni técnicas de refinamiento posteriores; el entrenamiento se realizó en la plataforma EVREN.

## Capacidades

- Segmentación de instancias y detección de cajas para cuatro clases: barnacles, mussels, jellyfish y starfish.
- Predicción de máscaras por instancia además de cajas delimitadoras, útil para medir área de cobertura.
- Funciona sobre imágenes individuales a 640 px mediante la API de Ultralytics (`model.predict`).
- No dispone de generación de texto, razonamiento, matemáticas, tool calling, capacidades de agente, multilingües, visión multimodal, audio ni modo de razonamiento.
- No soporta manipulación de diálogo ni instrucciones en lenguaje natural: es un modelo puramente de visión.

## Casos de uso

- Inspección de cascos de embarcaciones: segmentar percebes y mejillones sobre fotografías tomadas por ROV o buceador para cuantificar el área de incrustación y priorizar limpieza.
- Monitorización de estructuras offshore: calcular la cobertura de biofouling en pilotes, cadenas de anclaje o plataformas a partir de imágenes subacuáticas, usando las máscaras para estimar el porcentaje de superficie afectada.
- Vigilancia ambiental de medusas: detectar y segmentar medusas en series de imágenes costeras para apoyar alertas de proliferación.
- Inventario de estrellas de mar: cuantificar densidad y distribución en transectos fotográficos de fondos marinos, segmentando cada individuo para evitar dobles conteos.
- Análisis automatizado de datos científicos: procesar en lote las 564 imágenes del dataset y generar estadísticas de cobertura por clase, aprovechando la salida de máscaras.
- Integración en un pipeline de mantenimiento preventivo naval: ejecutar el modelo sobre capturas de vídeo o fotografía y activar alertas cuando la cobertura de clases concretas supere un umbral.
- Investigación en imagen submarina: servir de línea base reproducible para comparar mejoras de segmentación (p. ej. ajuste fino con más datos del autor) usando la partición original 347/113/104.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (dataset `berkimren/marine-biofouling-yoloseg`, 4 clases):

| Métrica | Caja (box) | Máscara (mask) |
|---|---|---|
| mAP@50 | 84,6 % (0,84582 en model-index) | 83,2 % |
| mAP@50-95 | 62,4 % (0,62377 en model-index) | 56,8 % |
| Precisión | 72,2 % | 76,2 % |
| Recuperación (recall) | 79,9 % | 77,0 % |

Desglose por clase (AP@50, precisión, recall):

| Clase | AP@50 | Precisión | Recall |
|---|---|---|---|
| starfish | 87,2 % | 74,7 % | 80,0 % |
| jellyfish | 85,2 % | 73,7 % | 78,3 % |
| barnacles | 83,6 % | 69,2 % | 81,8 % |
| mussels | 82,4 % | 71,3 % | 79,5 % |

Las métricas del model-index figuran con `verified: false`, es decir, declaradas por el autor y no verificadas de forma independiente. No se aportan resultados comparativos con YOLOv8-seg, YOLO11m-seg u otros modelos en la información disponible.

## Requisitos de hardware

- El checkpoint es un YOLO11S-SEG; no se documentan el número de parámetros ni la VRAM exacta requerida.
- Por el tamaño de la variante "S" y la resolución de 640 px, la inferencia en FP32 debería caber en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, aunque no se proporciona medición oficial de VRAM.
- GPU de datacenter (A100, H100, L4, T4) compatibles por la naturaleza del modelo, pero sin cifras de latencia o throughput publicadas.
- Opciones de despliegue: la documentada es la API de Ultralytics con `best.pt`; no se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni despliegue con servidores de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Resolución | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| marine-biofouling-yolo11s-seg-640-v1 | Segmentación de instancias (4 clases) | no disponible | 640 px | AGPL-3.0 | box mAP@50 84,6 %; box mAP@50-95 62,4 % |
| YOLO11S-SEG de Ultralytics (COCO) | Segmentación de instancias (80 clases) | no disponible | 640 px | AGPL-3.0 | no comparable en este dataset |
| YOLOv8S-SEG (Ultralytics) | Segmentación de instancias | no disponible | 640 px | AGPL-3.0 | no disponible para este dataset |
| Otros modelos específicos de biofouling marino | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables evaluados en el mismo dataset `berkimren/marine-biofouling-yoloseg`; la comparativa solo puede establecerse frente a las variantes genéricas de YOLO de Ultralytics, sin cifras de referencia en este dominio.

## Limitaciones y advertencias

- Licencia AGPL-3.0 impuesta por Ultralytics: el uso comercial requiere licencia enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y obligan a citar a Qadir (2026).
- Métricas declaradas por el autor y marcadas como no verificadas (`verified: false`); no hay evaluación independiente.
- Dataset pequeño: 564 imágenes y partición de validación de 113 imágenes; el rendimiento fuera de esa distribución puede degradarse.
- Una parte de las imágenes de entrenamiento puede proceder de copias aumentadas de la carpeta original, lo que introduce riesgo de fuga entre particiones y sobreestima potencial del mAP.
- Solo se cubren cuatro clases; cualquier otro organismo o sustrato no se detectará.
- No se documenta comportamiento ante condiciones típicas de imagen subacuática (turbidez, baja luz, dispersión de color, oclusión) ni sesgos específicos.
- Riesgo de falsos positivos y negativos en clases con apariencia visualmente parecida; las precisiones por clase más bajas son barnacles (69,2 %) y mussels (71,3 %).
- No se informa de cuantización ni de despliegue en dispositivos embebidos; el uso en producción exigiría validar exportaciones y latencias.
- Repositorio de tamaño 0.0 GB en el momento de consulta: conviene verificar la disponibilidad real de `best.pt` antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/marine-biofouling-yolo11s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/marine-biofouling-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.24546484
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/denizel-biyokirlilik-bolutleme-midye-balanus-yolo11s-seg
- Documentación de Ultralytics YOLO: no disponible en la información proporcionada
- Artículo o blog del autor: no disponible en la información proporcionada
