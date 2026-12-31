# berkimren/sentinel2-ship-coral-reef-yolo11s-obb-640-v1

## Resumen

`sentinel2-ship-coral-reef-yolo11s-obb-640-v1` es un detector de objetos basado en Ultralytics YOLO11 en su variante pequeña con cajas orientadas (OBB), entrenado para localizar embarcaciones en teselas Sentinel-2 de color verdadero de zonas con arrecifes de coral. Lo publica el usuario `berkimren` y se distribuye a través de Hugging Face con el pipeline `object-detection` y la librería `ultralytics`.

El problema que aborda es la detección de barcos de pocos píxeles de longitud en imágenes satelitales de 10 m por píxel, un escenario en el que los detectores convencionales tienen dificultades. El modelo se entrenó desde pesos preentrenados en COCO a 640 px durante un máximo de 100 épocas en una sola GPU, con clases únicas (`ship`).

Es relevante ahora como punto de partida reproducible y ligero: el propio autor lo describe explícitamente como línea base y no como detector terminado, dado que sus métricas de validación son bajas (mAP@50 del 27,2 %) y los datos, el entrenamiento y el código de uso están publicados. El repositorio ocupa 0,0 GB y las claves del modelo se entregan como `best.pt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-OBB (Ultralytics YOLO11 small con detección de cajas orientadas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de imagen a 640 px |
| Tipos de cuantizacion | no disponible (pesos `best.pt`, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | AGPL-3.0 para los pesos; datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (Ultralytics PyTorch) |

## Arquitectura y entrenamiento

YOLO11S-OBB es un detector de una etapa de la familia YOLO11 de Ultralytics, en configuración small, con cabeza de cajas orientadas (OBB) para rectangular rotados. Se parte de pesos preentrenados en COCO y se ajusta a una única clase (`ship`) con resolución de entrada de 640 px, hasta 100 épocas y en una sola GPU. El entrenamiento se realizó en la plataforma EVREN.

El conjunto de datos es `berkimren/sentinel2-ship-coral-reef-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.19680213): 719 teselas Sentinel-2 en color verdadero, mayoritariamente de 512x512 px, con 2.269 polígonos. Las teselas RGB de entrenamiento y validación y el primer conjunto de test del origen se fusionaron, y se excluyeron las copias en falso color de los mismos lugares. La partición es de 527 / 87 / 105 teselas, agrupando todas las teselas de una misma ubicación en el mismo split para no filtrar información entre conjuntos. El autor advierte de que los barcos miden solo unos pocos píxeles y recomienda entrenar a mayor resolución; tampoco los resultados son directamente comparables con los del artículo original.

## Capacidades

- Detección de embarcaciones con cajas orientadas (OBB) en imágenes Sentinel-2 de color verdadero, con una única clase `ship`.
- Salida orientada al plano de la imagen, adecuada para objetos alargados en escenas con múltiples orientaciones.
- Inferencia sencilla mediante Ultralytics (`YOLO(...).predict`), con visualización integrada de resultados.
- Integrable en pipelines raster y de teledetección que procesen teselas 512x512 o imágenes redimensionadas a 640 px.
- Entrenamiento y ajuste iterables desde el dataset público con DOI y licencia CC BY 4.0.
- No dispone de capacidades textuales, de razonamiento, tool calling, agentes ni multilingües: el modelo es exclusivamente visual.

## Casos de uso

- Inventario de embarcaciones en arrecifes: filtrar teselas Sentinel-2 de aguas someras y aplicar el detector para contar barcos por escena, como paso previo a un post-filtrado manual dado el bajo recall.
- Monitorización de pesca ilegal no declarada: superponer las detecciones OBB con series temporales de Sentinel-2 para localizar concentraciones recurrentes de barcos cerca de áreas protegidas.
- Línea base para comparaciones de investigación: usar las métricas públicas (mAP@50 27,2 %) como referencia al evaluar mejoras de resolución, bandas o arquitectura.
- Generación de pseudoetiquetas y revisión humana: emplear las predicciones como propuestas iniciales en un flujo de etiquetado activo que reduzca el coste de anotación de polígonos nuevos.
- Sistemas de alerta con priorización: combinarlo con reglas de negocio o con un segundo modelo más preciso para priorizar teselas que requieran inspección.
- Análisis de cobertura coralina y actividad humana: cruzar detecciones de barcos con mapas de arrecifes para estudios de presión humana sobre ecosistemas costeros.
- Prototipos en entornos con pocos recursos: el modelo small a 640 px permite pruebas en GPU de consumo o incluso en CPU para validaciones puntuales.

## Benchmarks y rendimiento

Resultados declarados por el autor (marcados como no verificados en el model-index):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,27246 (27,2 %) |
| box mAP@50-95 | 0,07624 (7,6 %) |
| Precision (box) | 47,2 % |
| Recall (box) | 25,4 % |
| AP@50 clase `ship` | 28,1 % |
| Precision clase `ship` | 46,6 % |
| Recall clase `ship` | 27,9 % |

Dataset de evaluación: `berkimren/sentinel2-ship-coral-reef-yoloseg` (segmentación de barcos en Sentinel-2 alrededor de arrecifes, 1 clase).

## Requisitos de hardware

- VRAM estimada: no disponible como dato del autor. Por el tipo de modelo (YOLO11S-OBB a 640 px) es un modelo pequeño, apto para tarjetas con pocos gigabytes, pero no se publican mediciones.
- GPU recomendadas: no indicadas por el autor. Cualquier GPU NVIDIA con soporte CUDA reciente sirve para inferencia; el entrenamiento se hizo en 1 GPU sin especificar modelo.
- GPU de consumo: por tamaño de la variante `s` y resolución 640, cabe holgadamente en GPUs de consumo tipo RTX 3060 o superiores; no hay cifras oficiales.
- Opciones de despliegue: Ultralytics (PyTorch) mediante el script publicado con `huggingface_hub`; no se publican exportaciones a ONNX, TFLite, TensorRT, GGUF ni integraciones con vLLM, TGI o Ollama (estas dos últimas no aplican a un detector de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Clases | Resolucion | Contexto | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| sentinel2-ship-coral-reef-yolo11s-obb-640-v1 | Detección OBB en Sentinel-2 | 1 (`ship`) | 640 px | no aplica | 27,2 % (declarado) | AGPL-3.0 | Hugging Face |
| YOLO11S-OBB COCO (base Ultralytics) | Detección OBB genérica | 80 COCO | configurable | no aplica | no disponible para esta tarea | AGPL-3.0 / Enterprise | Ultralytics |
| YOLO11 (variantes n/s/m/l/x) sin OBB | Detección con cajas alineadas | variable | configurable | no aplica | no disponible | AGPL-3.0 | Ultralytics |

Comparativa detallada con otros detectores específicos de barcos en Sentinel-2: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Métricas bajas: mAP@50 del 27,2 % y recall del 25,4 %. El autor indica explícitamente que debe tratarse como línea base y no como detector terminado.
- Objetos de muy pocos píxeles: los barcos en Sentinel-2 a 10 m por píxel ocupan unos pocos píxeles, lo que provoca una tasa alta de falsos negativos; se recomienda entrenar o inferir a mayor resolución.
- Clase única: solo detecta `ship`; no distingue tipos de embarcación ni otras clases (aviones, infraestructura, etc.).
- Evaluación no verificada: las métricas del model-index figuran como `verified: false` y el propio autor advierte de que la partición nueva no es comparable con los resultados del artículo original.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO. El uso comercial requiere una licencia Enterprise de Ultralytics; no es además una licencia permisiva en proyectos cerrados.
- Dependencia de licencias y atribución del dataset CC BY 4.0: si se usa el modelo en trabajos derivados, hay que citar a los autores del conjunto de datos (Hong, X., 2026, DOI 10.5281/zenodo.19680213).
- Sesgos y dominio: validado únicamente sobre Sentinel-2 en color verdadero de zonas con arrecifes; el rendimiento en otras misiones satelitales, resoluciones o latitudes no está documentado.
- Riesgo de alucinación en el sentido literal de falsos positivos sobre reflejos, crestas de arrecifes o estructuras similares a embarcaciones. El lenguaje de detección no permite "alucinación" textual, pero sí un exceso de falsos positivos.
- No se han publicado datos de rendimiento en CPU, latencia, throughput ni cuantizaciones; cualquier despliegue en producción requiere medir con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/sentinel2-ship-coral-reef-yolo11s-obb-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/sentinel2-ship-coral-reef-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.19680213
- Página de entrenamiento en EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/sentinel-2-uydu-goruntulerinde-gemi-bolutleme-yolo11s-obb
- Ultralytics YOLO: https://docs.ultralytics.com
