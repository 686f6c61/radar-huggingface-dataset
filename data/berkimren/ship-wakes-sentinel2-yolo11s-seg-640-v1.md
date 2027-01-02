# berkimren/ship-wakes-sentinel2-yolo11s-seg-640-v1

## Resumen

`ship-wakes-sentinel2-yolo11s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO11S-SEG, publicado por el usuario `berkimren`, especializado en detectar y segmentar las estelas (wakes) de barcos en imagenes de satelite Sentinel-2. Resuelve una clase unica, `ship_wake`, y se distribuye como pesos `best.pt` de la libreria `ultralytics`, entrenados a partir de pesos preentrenados en COCO con una resolucion de entrada de 640 px y hasta 100 epocas en una sola GPU.

El modelo se apoya en el dataset `berkimren/ship-wakes-sentinel2-yoloseg` (CC BY 4.0, derivado del MSSWD de Zenodo, DOI 10.5281/zenodo.13870226), formado por 625 chips de Sentinel-2 y 1.058 poligonos de estelas, con una particion 439/92/94 que agrupa chips de una misma pasada y tile para evitar fuga de informacion. Es relevante para vigilancia maritima y aplicaciones de defensa u observacion de la Tierra porque las estelas permiten inferir la presencia y el rumbo de embarcaciones que, por si solas, pueden quedar por debajo de la resolucion del sensor.

Los resultados declarados por el autor (no verificados por tercera parte) son moderados: mAP@50 de 0,679 en caja y 0,544 en mascara, con mAP@50-95 de 0,406 en caja y 0,196 en mascara. El modelo se publica bajo AGPL-3.0 con pesos de Ultralytics, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics), red de segmentacion de instancias de una etapa, variante small |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; resolucion de inferencia de 640 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision; la model card no declara idiomas) |
| Licencia | AGPL-3.0 (pesos); CC BY 4.0 (datos de entrenamiento) |
| Formato de pesos | `best.pt` (Ultralytics / PyTorch), descargable via `huggingface_hub` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11S-SEG de Ultralytics, una familia de redes de una etapa con cabecera de segmentacion de instancias: predice simultaneamente cajas delimitadoras y mascaras por instancia. El prefijo `S` corresponde a la variante small y la resolucion de entrenamiento e inferencia es de 640 px. El repo de Hugging Face ocupa 0,0 GB, lo que confirma que se distribuye unicamente el checkpoint en formato `.pt`.

El entrenamiento parte de pesos preentrenados en COCO y se ejecuta durante hasta 100 epocas en 1 GPU sobre la plataforma EVREN. Los datos de entrenamiento son 625 chips de Sentinel-2 con 1.058 poligonos de estelas de barco; las bandas B8, B4 y B3 se combinan como canales rojo, verde y azul respectivamente, el realce de contraste CLAHE proviene del dataset original y los chips grandes se reducen a un maximo de 1.280 px. La particion 439/92/94 mantiene juntos los chips de una misma pasada y tile. Los poligonos encierran de forma aproximada el area de la estela en forma de V; estructuras similares como trazas de aeronaves o crestas de oleaje no estan etiquetadas. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Segmentacion de instancias de una clase (`ship_wake`) en imagenes multiespectrales de Sentinel-2 preprocesadas a tres canales RGB (B8, B4, B3) con realce CLAHE.
- Deteccion y segmentacion simultaneas: salida de cajas delimitadoras y mascaras por instancia.
- Inferencia estandar Ultralytics (`model.predict(imagen, imgsz=640)`), con visualizacion integrada via `results[0].show()`.
- Orientado a vigilancia maritima: las estelas permiten localizar embarcaciones y estimar su direccion de movimiento.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento (etiquetas think).
- Capacidades multilingues: no aplicables.
- Capacidad especial: entrenado sobre datos de observacion de la Tierra con bandas especificas de Sentinel-2; el rendimiento depende de mantener el mismo preprocesado (combinacion de bandas y CLAHE).

## Casos de uso

- Vigilancia maritima automatizada: procesamiento por lotes de escenas Sentinel-2 para inventariar estelas en zonas de interes; el modelo segmenta la estela con una resolucion de entrada de 640 px, adecuada para chips ya recortados del dataset.
- Deteccion de embarcaciones no cooperativas: las estelas permiten identificar trafico que no emite AIS, combinando la segmentacion del modelo con el contexto geoespacial del tile.
- Analisis de rutas y densidad de trafico: agregando mascaras de estelas por region y fecha se pueden estimar corredores de navegacion y cambios en el tiempo.
- Apoyo a operaciones de defensa y control costero: uso del modelo como primer filtro para priorizar tiles que requieren revision humana, dado su recall de 57,0 % en caja y 47,7 % en mascara.
- Validacion de pipelines de teledeteccion: el modelo sirve como baseline reproducible (con el dataset y la particion 439/92/94) para comparar mejoras de preprocesado o de arquitectura.
- Investigacion academica sobre deteccion de estelas: punto de partida entrenado desde COCO con pesos y script de uso publicados, util para estudios comparativos frente al MSSWD original.
- Monitorizacion de vertidos o actividades en alta mar: combinando esta deteccion con otras fuentes para senalar zonas de actividad maritima anomalas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por terceros) sobre el dataset de segmentacion de estelas en Sentinel-2 (1 clase):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 67,9 % | 54,4 % |
| mAP@50-95 | 40,6 % | 19,6 % |
| Precision | 73,2 % | 70,7 % |
| Recall | 57,0 % | 47,7 % |

Resultado por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| ship_wake | 67,4 % | 74,8 % | 56,9 % |

En el `model-index` de Hugging Face solo se publican las metricas de caja: box mAP@50 = 0,67902 y box mAP@50-95 = 0,40601, marcadas como `verified: false`. No hay datos de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano de la variante small de YOLO11-SEG y una entrada de 640 px, es esperable que quepa en GPUs consumer, aunque no hay cifra oficial.
- GPU recomendadas: el entrenamiento se realizo en 1 GPU sin especificar modelo; la inferencia puede ejecutarse en GPU consumer o en CPU, sin datos de latencia.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano del checkpoint (repo de 0,0 GB) y la resolucion de 640 px; no se indica una lista concreta de modelos de GPU.
- Opciones de despliegue: libreria Ultralytics (`YOLO(...)` en Python), con exportacion a los formatos que soporte Ultralytics; no se documentan integraciones con vLLM, Ollama, TGI ni llama.cpp (no aplicables a un modelo de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de segmentacion de estelas en Sentinel-2. El autor presenta este modelo como un baseline YOLO11S-SEG, y el unico punto de referencia citado es el dataset original MSSWD (Zenodo, DOI 10.5281/zenodo.13870226), que no incluye resultados de modelos comparables en la informacion proporcionada.

| Modelo | Tarea | Parametros | Contexto / resolucion | Metricas declaradas | Licencia |
|---|---|---|---|---|---|
| ship-wakes-sentinel2-yolo11s-seg-640-v1 | Segmentacion de instancias (1 clase) | no disponible | 640 px | box mAP@50 0,679; mask mAP@50 0,544 | AGPL-3.0 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a Del Prete, R. (2024), MSSWD, Zenodo, DOI 10.5281/zenodo.13870226.
- Los resultados son los declarados por el autor y no estan verificados; el mAP@50-95 de mascara (19,6 %) es bajo, lo que limita la precision de los contornos segmentados.
- Recall moderado (57,0 % en caja, 47,7 % en mascara): se perderan estelas, especialmente debiles o de embarcaciones lentas.
- El modelo espera chips recortados con el mismo preprocesado del dataset (bandas B8/B4/B3 como RGB, realce CLAHE, reduccion a 1.280 px); usarlo con otras composiciones de bandas o productos de Sentinel-2 sin ese tratamiento degradara el rendimiento.
- Confusiones potenciales con estructuras no etiquetadas de aspecto similar, como trazas de aeronaves o crestas de oleaje, que el dataset no marca como negativas.
- Sesgos geograficos y de escena heredados del dataset (625 chips de pasadas concretas); no hay datos sobre cobertura global ni sobre distintos tipos de mar o iluminacion.
- No es un modelo multimodal ni de lenguaje: no procesa texto ni admite tool calling; las etiquetas `ship_wake` son la unica clase de salida.
- Solo se publica el checkpoint `best.pt`; no hay informacion sobre cuantizaciones, formatos ONNX/TensorRT ni requisitos de hardware documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/ship-wakes-sentinel2-yolo11s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/ship-wakes-sentinel2-yoloseg
- Dataset original MSSWD (Zenodo): https://doi.org/10.5281/zenodo.13870226
- Plataforma de entrenamiento EVREN (pagina del modelo): https://evren.ssyz.org.tr/models/u9f8927a84422/uydu-goruntusunde-gemi-izi-bolutleme-sentinel-yolo11s-seg
- Repositorio Ultralytics YOLO: no se proporciona enlace en la informacion disponible.
