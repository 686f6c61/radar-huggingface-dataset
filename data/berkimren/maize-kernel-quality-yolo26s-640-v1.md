# berkimren/maize-kernel-quality-yolo26s-640-v1

## Resumen

`maize-kernel-quality-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, entrenado por el usuario berkimren para la deteccion y el recuento de granos de maiz sanos y defectuosos en siete clases distintas (Shriveled, Healthy, Fungus, Broken, Damage, Weeveled e Immature). El modelo parte de pesos preentrenados en COCO y se ha ajustado fino a 640 px durante un maximo de 100 epocas sobre una unica GPU.

El problema que aborda es el control de calidad en la industria agroalimentaria: clasificar automaticamente cada grano de maiz segun su estado, permitiendo recuento y evaluacion de defectos en cadenas de inspeccion. Es relevante porque demuestra el uso de un detector ligero de la familia YOLO26 aplicado a un dominio agricola especifico con un dataset propio publicado en abierto (CC BY 4.0).

El modelo se distribuye en formato nativo de Ultralytics (`best.pt`) y su licencia AGPL-3.0 viene impuesta por las herramientas de Ultralytics empleadas en su entrenamiento. El repositorio ocupa 0,0 GB en Hugging Face y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos nativos `.pt`; no se documentan variantes GGUF, ONNX ni TensorRT) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (Ultralytics) |
| Resolucion de entrada | 640 px |
| Numero de clases | 7 |
| Libreria | ultralytics |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una etapa de la familia YOLO26 en su variante "S" (small), implementado con la libreria Ultralytics. El modelo se inicializa a partir de pesos preentrenados en COCO y se ajusta fino a una resolucion de entrada de 640 px durante un maximo de 100 epocas sobre una unica GPU en la plataforma EVREN. No se documenta en la informacion disponible el numero exacto de parametros, la composicion interna de la red ni detalles de aumento de datos.

El dataset de entrenamiento es `berkimren/maize-kernel-quality-yolo` (CC BY 4.0, DOI 10.5281/zenodo.23851669), que contiene 513 imagenes y 18.712 cajas anotadas. Las imagenes ya venian preprocesadas por la fuente (lado largo 1280 px, balance de blancos Gray World y relleno). Se conserva la particion original por sesion de captura (344 / 115 / 54 imagenes para entrenamiento, validacion y test). En lugar de las etiquetas binarias Healthy/Defect originales, se emplean las siete subcategorias de grano almacenadas por la fuente, manteniendo las coordenadas de las cajas. No se indica en la model card si se aplico RLHF, DPO u otras tecnicas de alineacion (no aplicables a un detector puro).

## Capacidades

- Deteccion de objetos en imagenes de granos de maiz a 640 px de resolucion.
- Clasificacion en siete clases: Shriveled, Healthy, Fungus, Broken, Damage, Weeveled e Immature.
- Recuento de granos por imagen a partir de las cajas detectadas.
- Evaluacion de calidad: distincion entre grano sano y grano defectuoso o danado.
- Inferencia mediante la API de Ultralytics (`model.predict`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision puro).
- No dispone de modo "thinking", vision adicional ni audio.

## Casos de uso

- Control de calidad en linea de procesado de maiz: el modelo puede integrarse en una camara industrial para detectar y contar granos defectuosos en cada lote, usando la salida de cajas para calcular la tasa de defectos por imagen.
- Clasificacion en planta agroalimentaria: separar granos sanos de granos con hongos, rotos o danados antes del envasado, aprovechando las clases Fungus, Broken y Damage con precisiones superiores al 90 %.
- Recuento automatico de granos: contar el numero de granos por muestra para estimar rendimiento o densidad, gracias a la salida de deteccion de cajas.
- Inspeccion de semillas para siembra: identificar granos inmaduros (Immature) o arrugados (Shriveled) que reducen la tasa de germinacion, usando un umbral de confianza ajustable.
- Monitorizacion de plagas en grano almacenado: detectar granos con gorgojo (Weeveled) para activar protocolos de limpieza o fumigacion, aunque con las reservas de precision de esa clase.
- Analisis de datos agronomicos: procesar lotes de imagenes para generar estadisticas de calidad por sesion de captura y comparar entre proveedores o campanas.
- Prototipado en investigacion agricola: servir como linea base (baseline) para experimentos de deteccion de defectos en maiz, dado que se publica con pesos y dataset abiertos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| mAP@50 | 0,67541 (67,5 %) |
| mAP@50-95 | 0,50285 (50,3 %) |
| Precision | 72,7 % |
| Recall | 55,2 % |

Desglose por clase (AP@50 / Precision / Recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Shriveled | 87,4 % | 78,1 % | 85,8 % |
| Healthy | 85,0 % | 78,1 % | 67,7 % |
| Fungus | 81,7 % | 97,6 % | 44,2 % |
| Broken | 73,7 % | 93,7 % | 69,3 % |
| Damage | 68,7 % | 92,3 % | 50,5 % |
| Weeveled | 48,8 % | 43,0 % | 42,5 % |
| Immature | 27,5 % | 27,0 % | 26,1 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparacion con YOLOv11n o YOLOv11s) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano "S" de YOLO26 y la resolucion de 640 px, es previsible que quepa en GPUs consumer de gama media, pero no se aporta una cifra oficial.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una unica GPU en la plataforma EVREN sin detallar el modelo.
- Compatibilidad con GPU consumer: no confirmada en la documentacion; por la familia YOLO26S es razonable esperar ejecucion en RTX 3060 o superiores, pero no hay dato oficial.
- Opciones de despliegue: la model card solo muestra inferencia con `ultralytics` y `huggingface_hub`; no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integracion con vLLM, llama.cpp u Ollama (no aplicables a un detector de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maize-kernel-quality-yolo26s-640-v1 | no disponible (YOLO26S) | 640 px | mAP@50 67,5 % / mAP@50-95 50,3 % | AGPL-3.0 | Hugging Face (berkimren) |
| YOLOv11s (referencia del dataset, no disponible como modelo afinado en la informacion) | no disponible | no disponible | no disponible | AGPL-3.0 (Ultralytics) | Ultralytics |
| YOLOv11n (referencia del dataset, no disponible como modelo afinado en la informacion) | no disponible | no disponible | no disponible | AGPL-3.0 (Ultralytics) | Ultralytics |

No se dispone en la informacion proporcionada de resultados comparativos con otros detectores afinados sobre el mismo dataset, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO: el uso comercial requiere una licencia Enterprise de Ultralytics.
- El dataset de entrenamiento es CC BY 4.0 y exige citar a los autores originales (Romero Suquilanda, G., 2026, Zenodo DOI 10.5281/zenodo.23851669), derivado de Roboflow Universe.
- Rendimiento bajo en clases minoritarias: Immature (AP@50 27,5 %, recall 26,1 %) y Weeveled (AP@50 48,8 %, recall 42,5 %) son poco fiables para produccion.
- Recall global del 55,2 %: se pierden aproximadamente la mitad de los granos defectuosos, lo que limita su uso como unico sistema de control de calidad.
- Precision alta en Fungus (97,6 %) pero recall bajo (44,2 %): adecuado para alertas de alta confianza, no para recuento exhaustivo.
- Dataset pequeno (513 imagenes) y particion por sesion de captura: riesgo de sobreajuste a condiciones de iluminacion y fondo concretas.
- No se documentan sesgos demograficos (no aplica), pero si posibles sesgos de dominio por el preprocesado fijo (Gray World, 1280 px de lado largo).
- Riesgo de falsos positivos y negativos en imagenes con granos solapados o mal iluminados; no se aportan curvas de confianza ni umbrales recomendados.
- No hay informacion sobre robustez frente a dominios distintos (otras variedades de maiz, otros fondos, otras camaras).

## Enlaces

- Hugging Face del modelo: https://huggingface.co/berkimren/maize-kernel-quality-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/maize-kernel-quality-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.23851669
- Dataset original en Roboflow Universe: https://universe.roboflow.com/benetec-jxngb/maize-with-prev-dataset
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/saglam-ve-kusurlu-misir-tanesi-tespiti-ve-say-yolo26s
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
