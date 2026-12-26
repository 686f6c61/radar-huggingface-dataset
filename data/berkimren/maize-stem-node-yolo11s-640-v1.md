# berkimren/maize-stem-node-yolo11s-640-v1

## Resumen

maize-stem-node-yolo11s-640-v1 es un modelo de deteccion de objetos basado en Ultralytics YOLO11S, desarrollado por el usuario berkimren, especializado en la deteccion de nudos del tallo de maiz (una unica clase, `node`). El problema que resuelve es la localizacion automatica de nudos en imagenes de tallos de maiz como paso previo a la medicion automatizada del diametro del tallo, una tarea de fenotipado vegetal en agricultura.

El modelo parte de pesos preentrenados en COCO y se ha afinado a una resolucion de 640 px durante un maximo de 100 epocas sobre una unica GPU, empleando el dataset `berkimren/maize-stem-node-yolo` (300 imagenes y 1.580 cajas). La relevancia actual reside en su uso como componente de pipelines de fenotipado de bajo coste: un detector pequeno (variante S) que puede ejecutarse en hardware modesto y que reporta un mAP@50 del 97,7 % en validacion.

Al ser un modelo de vision especifico y no un LLM, no dispone de ventana de contexto ni de parametros activos; los datos de idioma, parametros exactos y cuantizaciones no estan publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics, familia YOLO11), red de deteccion de objetos de una sola etapa, backbone y cabeza segun Ultralytics |
| Parametros totales | no disponible (variante S de YOLO11; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible en la informacion; los pesos se distribuyen en `best.pt` (formato PyTorch/UItralytics), exportable a otros formatos con Ultralytics |
| Idiomas soportados | no disponible (modelo de vision; sin entrada o salida de texto) |
| Licencia | AGPL-3.0 (pesos); dataset de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (PyTorch, libreria `ultralytics`) |
| Tarea | Deteccion de objetos (`object-detection`), 1 clase: `node` |
| Resolucion de entrenamiento | 640 px |
| Dataset de entrenamiento | `berkimren/maize-stem-node-yolo` (300 imagenes, 1.580 cajas; split 240/30/30) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO11 en su variante S, una arquitectura de deteccion de objetos de una sola etapa que predice cajas y clases directamente sobre la imagen. Se inicializo desde pesos preentrenados en COCO y se ajusto con la libreria Ultralytics a 640 px de resolucion, durante un maximo de 100 epocas, sobre una unica GPU. No se emplea un mecanismo MoE ni un modelo de lenguaje; no hay datos publicados sobre funciones de perdida concretas, aumentos de datos ni cronograma de learning rate.

Los datos de entrenamiento consisten en 300 imagenes con 1.580 cajas anotadas de la clase unica `node`, tomadas del dataset `berkimren/maize-stem-node-yolo` (CC BY 4.0, DOI 10.5281/zenodo.24385780), manteniendo el split original de 240/30/30 imagenes (entrenamiento/validacion/prueba). El proposito declarado es servir como base para la medicion automatizada del diametro del tallo, con codigo asociado en el repositorio de GitHub del autor. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Deteccion de objetos en imagenes: localiza nudos del tallo de maiz con la clase unica `node`.
- Salida de cajas delimitadoras con puntuacion de confianza y clase, segun la API de Ultralytics.
- Inferencia por imagen via `model.predict(..., imgsz=640)`.
- Exportacion a formatos de despliegue soportados por Ultralytics (no documentada en la model card).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues (es un modelo puramente visual).
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio o video como flujo nativo.

## Casos de uso

- Medicion automatizada del diametro del tallo: el modelo localiza los nudos como puntos de referencia para calibrar la anchura del tallo en un pipeline de fenotipado, tarea para la que fue disenado de forma explicita.
- Estimacion de la altura de insercion de la mazorca: detectar los nudos permite contar posiciones a lo largo del tallo y relacionarlas con la ubicacion de la mazorca en imagenes de campo.
- Analisis fenotipico en ensayos de mejora vegetal: procesar lotes de imagenes de parcelas para extraer caracteristicas morfologicas de forma objetiva y repetible.
- Automatizacion de laboratorio o invernadero: usar el detector en un sistema de camaras sobre bancos de cultivo para registrar el desarrollo del tallo a lo largo del tiempo.
- Inspeccion con drones o robots agricolas: la variante S y la resolucion de 640 px permiten ejecutar la inferencia en dispositivos con recursos limitados dentro de un vehiculo terrestre o aereo.
- Apoyo a la anotacion semiautomatica: emplear los nudos predichos como propuestas iniciales para reducir el trabajo manual de etiquetado de nuevos datasets de maiz.

## Benchmarks y rendimiento

Resultados de validacion declarados por el autor en la model card (dataset `berkimren/maize-stem-node-yolo`, metricas de caja, no verificadas por terceros):

| Metricas | Valor |
|---|---|
| box mAP@50 | 0,97693 (97,7 %) |
| box mAP@50-95 | 0,51858 (51,9 %) |
| Precision (box) | 98,7 % |
| Recall (box) | 96,4 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| node | 97,7 % | 98,7 % | 96,4 % |

No se han publicado resultados de benchmarks frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion; para un YOLO11S a 640 px se espera del orden de 1-2 GB en FP16, pero el autor no publica cifras.
- GPU recomendadas: no especificadas; el entrenamiento se realizo en una unica GPU (modelo no desvelado).
- Compatibilidad con GPU de consumo: la variante S y la resolucion de 640 px son compatibles con GPU de consumo con 4-8 GB de VRAM; el autor no confirma modelos concretos.
- Opciones de despliegue: `ultralytics` (PyTorch, carga de `best.pt` via `YOLO(...)`); exportacion a ONNX, TensorRT u otros formatos soportados por Ultralytics, no documentada en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se proporcionan comparativas oficiales en la informacion disponible. Como referencia de categoria, el propio autor cita en el DOI del dataset unos pesos YOLOv8n entrenados sobre el mismo conjunto, sin metricas detalladas en la informacion facilitada.

| Modelo | Arquitectura | Clase(s) | Dataset | mAP@50 | mAP@50-95 | Licencia |
|---|---|---|---|---|---|---|
| maize-stem-node-yolo11s-640-v1 | YOLO11S | node | maize-stem-node-yolo | 0,977 | 0,519 | AGPL-3.0 |
| Pesos YOLOv8n del dataset (Shaik, 2026) | YOLOv8n | no detallado | maize-stem-node-yolo | no disponible | no disponible | no disponible en la informacion |

## Limitaciones y advertencias

- Modelo de una sola clase (`node`) y dominio restringido al tallo de maiz; no reconoce otras clases ni otras especies sin reentrenamiento.
- Rendimiento reportado sobre un split pequeno (30 imagenes de validacion, 30 de prueba); el mAP@50-95 de 0,519 sugiere precision de localizacion limitada y posible sensibilidad a cambios de iluminacion, fondo o resolucion.
- Riesgo de alucinacion entendido como falsos positivos o detecciones espurias: no hay datos de evaluacion en dominios distintos al de entrenamiento.
- Licencia de pesos AGPL-3.0: el uso comercial requiere una licencia Enterprise de Ultralytics, segun indica la propia model card.
- El dataset de entrenamiento es CC BY 4.0; el uso del modelo exige citar a los autores del dataset (Shaik, S., 2026, DOI 10.5281/zenodo.24385780).
- No se publican parametros exactos, cuantizaciones, requisitos de hardware ni metricas de latencia, lo que dificulta estimar el coste de produccion.
- Al ser un detector de vision, no dispone de capacidades de lenguaje, razonamiento ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/maize-stem-node-yolo11s-640-v1
- Dataset en Hugging Face: https://huggingface.co/datasets/berkimren/maize-stem-node-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.24385780
- Repositorio de codigo: https://github.com/SAYEERA/automated-maize-stem-diameter-measurement
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/misir-sapinda-bogum-tespiti-yolo11s
