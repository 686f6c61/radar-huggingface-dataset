# berkimren/maize-stem-node-yolo26s-640-v1

## Resumen

`maize-stem-node-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, desarrollado por el usuario berkimren y publicado en Hugging Face. Su tarea es detectar nodos del tallo del maiz (una unica clase, `node`) en imagenes a 640 px, con el objetivo de servir de base para la medicion automatizada del diametro del tallo en fenotipado vegetal.

Se trata de un baseline entrenado desde pesos preentrenados en COCO durante hasta 100 epocas en una sola GPU, sobre un conjunto de 300 imagenes y 1.580 cajas anotadas. La relevancia actual es acotada: es un modelo de nicho, con 7 descargas y 0 likes, pero util como referencia reproducible para pipelines de fenotipado agricola.

No es un modelo de lenguaje: no tiene parametros de tipo transformer generativo, ni contexto textual, ni capacidades multilingues. Las filas de la tabla de especificaciones que no aplican a vision por computador se marcan como "no disponible" o "no aplica".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (Ultralytics), descargable como `best.pt` |
| Resolucion de entrada | 640 px |
| Numero de clases | 1 (`node`) |
| Libreria | ultralytics |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos de una etapa disenado para inferencia en tiempo real. Se parte de pesos preentrenados en COCO y se realiza un ajuste fino (fine-tuning) especifico para la clase `node` durante hasta 100 epocas en una unica GPU.

El conjunto de entrenamiento es `berkimren/maize-stem-node-yolo` (CC BY 4.0, DOI 10.5281/zenodo.24385780), compuesto por 300 imagenes con 1.580 cajas de la clase `node`, manteniendo la particion original 240/30/30 (entrenamiento/validacion/test). El entrenamiento se realizo en la plataforma EVREN. No se documenta en la informacion disponible el uso de tecnicas como aumentado de datos, RLHF/DPO (no aplica a deteccion) ni innovaciones tecnicas adicionales mas alla del propio pipeline de Ultralytics.

## Capacidades

- Deteccion de objetos de una sola clase (`node`, nodos del tallo del maiz) en imagenes a 640 px.
- Localizacion con cajas delimitadoras (bounding boxes) y puntuacion de confianza por deteccion.
- Inferencia en tiempo real mediante la libreria `ultralytics` (API `YOLO.predict`).
- Integracion directa con el ecosistema Ultralytics (entrenamiento, validacion, exportacion a otros formatos).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales mas alla de la deteccion visual.

## Casos de uso

- Medicion automatizada del diametro del tallo: el modelo detecta los nodos del tallo del maiz, que sirven como puntos de referencia para estimar el diametro en pipelines de fenotipado (es el proposito declarado en la model card, con codigo asociado en GitHub).
- Fenotipado de cultivos en campo: procesar lotes de imagenes capturadas con camaras o drones para extraer la posicion de los nodos y derivar rasgos morfologicos del tallo.
- Investigacion agronomica reproducible: usar el modelo como baseline YOLO26S de referencia para comparar experimentos de deteccion de estructuras vegetales con el mismo conjunto de datos (300 imagenes, 1.580 cajas).
- Control de calidad en pipelines de vision: validar la deteccion de nodos antes de alimentar un modulo de medicion geometrica, aprovechando la precision del 98,0 % y el recall del 97,6 % reportados.
- Prototipado rapido en aplicaciones agricolas: integrar la inferencia mediante `ultralytics` y `huggingface_hub` en scripts de Python para pruebas de concepto de analisis de plantas.
- Educacion y formacion: ejemplo practico de fine-tuning de un detector Ultralytics sobre un dataset pequeno y especifico, con metricas y particion documentadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), sobre el conjunto de validacion de `berkimren/maize-stem-node-yolo`:

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,97991 (98,0 %) |
| box mAP@50-95 | 0,5099 (51,0 %) |
| Precision | 98,0 % |
| Recall | 97,6 % |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| node | 98,0 % | 98,0 % | 97,6 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros detectores) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Por el tamano del modelo (variante S de YOLO26, 640 px), es esperable que quepa en GPUs de consumo, pero no se aportan cifras oficiales.
- GPU recomendadas: no disponible. El entrenamiento se realizo en 1 GPU, sin especificar modelo.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: libreria `ultralytics` (API `YOLO.predict`); exportacion a otros formatos no documentada en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Como referencia contextual, el dataset asociado menciona pesos YOLOv8n entrenados por los autores del dataset (Shaik, S., 2026, Zenodo), pero no se aportan metricas de esos pesos para comparar.

| Modelo | Arquitectura | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|
| maize-stem-node-yolo26s-640-v1 | YOLO26S | 1 (`node`) | AGPL-3.0 | Hugging Face |
| Pesos YOLOv8n del dataset (Shaik, 2026) | YOLOv8n | no disponible | no disponible | Zenodo (DOI 10.5281/zenodo.24385780) |

## Limitaciones y advertencias

- Entrenado con solo 300 imagenes y 1.580 cajas: el dominio de aplicacion es muy estrecho y puede degradarse con condiciones de iluminacion, angulos o variedades de maiz distintas a las del dataset.
- Riesgo de falsos positivos y falsos negativos fuera de distribucion; el mAP@50-95 del 51,0 % indica que la localizacion precisa de las cajas es moderada, aunque el mAP@50 sea alto.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics, segun indica la propia model card.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (Shaik, S., 2026, DOI 10.5281/zenodo.24385780).
- No se documentan sesgos especificos, pero al ser un modelo de vision de un unico cultivo y una unica clase, no es generalizable a otras plantas o tareas.
- Las metricas declaradas no estan verificadas (`verified: false`).
- No hay informacion sobre cuantizacion, latencia ni requisitos de hardware, lo que dificulta planificar su despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/maize-stem-node-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/maize-stem-node-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.24385780
- Codigo asociado (medicion automatizada del diametro del tallo): https://github.com/SAYEERA/automated-maize-stem-diameter-measurement
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/misir-sapinda-bogum-tespiti-yolo26s
