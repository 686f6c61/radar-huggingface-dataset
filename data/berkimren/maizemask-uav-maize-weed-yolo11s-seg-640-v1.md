# berkimren/maizemask-uav-maize-weed-yolo11s-seg-640-v1

## Resumen
maizemask-uav-maize-weed-yolo11s-seg-640-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO11S-SEG, desarrollado por el usuario berkimren y publicado en Hugging Face. Está entrenado para segmentar cultivo de maíz y regiones de malas hierbas en imágenes RGB de UAV (drones de bajo coste). Resuelve el problema de la monitorización agrícola automatizada con drones, donde es necesario identificar instancias de plantas de maíz en distintos estados de apariencia y regiones de cubierta vegetal de malas hierbas.

El modelo se entrena desde pesos preentrenados en COCO a una resolución de 640 píxeles durante hasta 100 épocas en una sola GPU sobre el conjunto de datos MaizeMask v1.1 (5 clases). Por su tamaño "S" y su resolución moderada, es adecuado para despliegue en hardware de campo o GPUs de gama media, con un enfoque directo en aplicaciones de agricultura de precisión.

Su relevancia actual radica en la combinación de un modelo ligero, entrenado sobre datos específicos de UAV con licencia CC BY 4.0, que permite prototipar pipelines de detección y segmentación de malas hierbas en explotaciones agrícolas sin requerir infraestructura de cómputo pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics, segmentación de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (visión por computador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de visión, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (.pt; best.pt) |

## Arquitectura y entrenamiento
El modelo es un YOLO11S-SEG de la librería Ultralytics, una red de segmentación de instancias en una etapa con resolución de entrada de 640×640 píxeles. Se inicializa desde pesos preentrenados en COCO y se afina durante hasta 100 épocas en una única GPU. No se documentan innovaciones arquitectónicas adicionales frente al YOLO11S-SEG estándar.

El conjunto de entrenamiento es MaizeMask v1.1 (CC BY 4.0, DOI 10.5281/zenodo.23683960), compuesto por 332 teselas de 640×640 provenientes de tres campos, con 5 clases: maize_u (maíz incierto u ocluido), maize2, maize4, maize6 (grupos de apariencia, no etapas V) y weed (región de cubierta de malas hierbas, no plantas individuales). Las 12.892 máscaras COCO RLE se convirtieron a 13.286 polígonos YOLO, dividiendo máscaras multiparte y descartando fragmentos pequeños. Se conserva el split espacialmente protegido del origen (235/48/49) para entrenamiento, validación y prueba. No se indica el uso de RLHF ni DPO (no aplica en tareas de visión).

## Capacidades
- Segmentación de instancias de plantas de maíz y regiones de malas hierbas en imágenes RGB de UAV.
- Clasificación en 5 clases: maize_u, maize2, maize4, maize6 y weed.
- Generación de máscaras de segmentación por instancia (formato compatible con Ultralytics/YOLO).
- Inferencia directa con la API de Ultralytics (`model.predict`) a 640 px.
- Integración con la librería `ultralytics` y descarga vía `huggingface_hub`.
- No dispone de capacidades de texto, tool calling, agentes, multilingüismo, visión general ni modo de razonamiento.

## Casos de uso
- Monitorización aérea de campos de maíz: el modelo segmenta cada planta de maíz y las regiones de malas hierbas en las imágenes capturadas por un dron, permitiendo cuantificar el área afectada por malas hierbas en mapas geoespaciales.
- Agricultura de precisión con UAV de bajo coste: al estar entrenado sobre imágenes RGB de drones económicos, se puede desplegar en inspecciones periódicas de campo sin sensores multiespectrales.
- Generación de mapas de prescripción para herbicida: las máscaras de la clase weed delimitadas por el modelo permiten superponerlas a un SIG y generar zonas de tratamiento variable.
- Conteo y seguimiento de plantas de maíz: la segmentación por instancia de las clases maize2/maize4/maize6/maize_u facilita la estimación de densidad y cobertura de cultivo por parcela.
- Validación de protocolos de muestreo en ensayos agronómicos: el modelo permite segmentar grandes volúmenes de imágenes de ensayos de campo de forma automatizada, reduciendo el trabajo manual.
- Prototipado en investigación agronómica: al ser un baseline YOLO11S-SEG documentado con métricas por clase, sirve como punto de partida reutilizable para comparar con otros modelos o datasets.
- Integración en plataformas de gestión agrícola: mediante la API de Ultralytics, se puede incorporar la inferencia en un backend que reciba imágenes de drones y devuelva máscaras y estadísticas por parcela.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de validación de MaizeMask v1.1:

| Metrica | Caja | Máscara |
|---|---|---|
| mAP@50 | 66,0 % | 65,9 % |
| mAP@50-95 | 48,7 % | 37,6 % |
| Precision | 59,8 % | 59,5 % |
| Recall | 67,6 % | 67,0 % |

Resultados por clase (AP@50, precisión, recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| maize4 | 77,1 % | 68,4 % | 77,1 % |
| maize2 | 71,6 % | 59,5 % | 72,7 % |
| maize_u | 66,8 % | 63,0 % | 64,3 % |
| maize6 | 63,1 % | 48,5 % | 78,5 % |
| weed | 51,3 % | 60,7 % | 43,7 % |

Los valores de mAP50 (0,66019) y mAP50-95 (0,48662) corresponden a las métricas de caja declaradas en el model-index.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la documentación; por el tamaño YOLO11S-SEG y la resolución 640 px, es adecuado para GPUs de gama media (dato no confirmado por el autor).
- GPU recomendadas: no disponible.
- GPU de consumo: no disponible.
- Opciones de despliegue: inferencia con Ultralytics (`ultralytics.YOLO`), descarga vía `huggingface_hub`. No se documentan otros métodos (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.
- Hardware de entrenamiento: 1 GPU (modelo entrenado en la plataforma EVREN).

## Comparativa con modelos similares
No se han proporcionado modelos comparables en la información disponible.

## Limitaciones y advertencias
- Los resultados no están verificados (`verified: false` en el model-index); son métricas declaradas por el autor.
- La clase weed es la de peor rendimiento (AP@50 = 51,3 %, recall = 43,7 %), lo que limita su uso en aplicaciones donde la detección de malas hierbas sea crítica.
- Las clases maize2/maize4/maize6 son grupos de apariencia, no etapas de desarrollo V; no interpretar como estadio fenológico.
- La clase weed representa regiones de cubierta vegetal, no plantas individuales.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación de máscaras: no disponible; como modelo de segmentación, puede producir falsos positivos/negativos en condiciones de iluminación, oclusión o resolución distintas a las del dataset.
- Restricciones de licencia: los pesos están bajo AGPL-3.0; el uso comercial requiere una licencia enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y requieren citar a los autores del dataset.
- Cualquier uso en producción debe tener en cuenta que el entrenamiento se realizó con un único split espacialmente protegido y sobre tres campos, por lo que la generalización a otras parcelas o cultivos no está garantizada.
- No hay información sobre idiomas ni procesamiento de texto (tarea exclusivamente de visión).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/berkimren/maizemask-uav-maize-weed-yolo11s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/maizemask-uav-maize-weed-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.23683960
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/iha-goruntulerinde-misir-ve-yabani-ot-bolutle-yolo11s-seg
