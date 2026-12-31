# berkimren/event-camera-drone-detection-yolo26s-640-v1

## Resumen

El modelo `event-camera-drone-detection-yolo26s-640-v1` es un detector de objetos de la familia Ultralytics YOLO26, en su variante "s" (small), entrenado especificamente para detectar drones en imagenes generadas por camaras de eventos (event cameras). Lo publica el usuario `berkimren` en Hugging Face como un baseline reproducible de una sola clase ("drone") orientado a aplicaciones de defensa y contramedidas frente a sistemas aereos no tripulados (counter-UAS).

El entrenamiento parte de pesos preentrenados en COCO y se ha realizado a 640 px durante hasta 100 epocas en una unica GPU. El modelo consume fotogramas de acumulacion de eventos de 10 ms procedentes de una camara Prophesee EVK4 y produce cajas delimitadoras sobre la clase `drone`.

Es relevante porque las camaras de eventos detectan cambios de brillo de forma asincrona y con latencia muy baja, lo que las hace utiles frente a drones pequenos y rapidos, pero no existen muchos detectores publicos especificos para este tipo de imagen. Este modelo ofrece un punto de partida abierto con metricas publicadas (mAP@50 de 0,7683) y una licencia AGPL-3.0 que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), variante "s" (small), deteccion de objetos de una etapa |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision, no lenguajal); resolucion de entrada 640 px |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento bajo CC BY 4.0 |
| Formato de pesos | `best.pt` (formato nativo de Ultralytics / PyTorch) |
| Clase detectada | `drone` (1 clase) |
| Tarea | object-detection |
| Libreria | ultralytics |

## Arquitectura y entrenamiento

Se trata de un detector YOLO26 de Ultralytics en variante `s` (small), una arquitectura de deteccion en una sola etapa basada en una "backbone" convolucional con cuellos de agregacion de caracteristicas y cabeceras de prediccion densa, tipica de la familia YOLO. El modelo se inicializa a partir de pesos preentrenados en COCO y se ajusta con la tarea de deteccion de drones a resolucion de 640 px durante un maximo de 100 epocas, en una unica GPU.

Los datos provienen del dataset `berkimren/event-camera-drone-detection-yolo` (CC BY 4.0, DOI `10.5281/zenodo.18629643`, trabajo de Gebauer y Risse sobre deteccion y segmentacion de drones con eventos). El split contiene 2.486 fotogramas de 1280x720 px capturados con una camara de eventos Prophesee EVK4 portatil, cada uno mostrando 10 ms de eventos de cambio de brillo acumulados, con 2.486 cajas etiquetadas. Se usaron todos los quintos fotogramas etiquetados de las 7 grabaciones con camara en movimiento; las grabaciones con camara estatica no tienen ficheros de cajas y quedan excluidas. La division en train/val/test es por bloques de tres segundos (1.738 / 373 / 375) y una misma grabacion puede aparecer en varios splits. El dron mediano mide 37 px de longitud y no hay imagenes de fondo. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Deteccion de drones en fotogramas de camara de eventos (10 ms de acumulacion de eventos) con cajas delimitadoras sobre una unica clase `drone`.
- Inferencia de objetos pequenos (el dron mediano es de aprox. 37 px) en escenas con camara en movimiento.
- Integracion directa con la API de Ultralytics (`YOLO(...).predict(...)`) y descarga desde Hugging Face mediante `huggingface_hub`.
- Procesamiento de imagenes a 640 px de resolucion, compatible con pipelines de vision por computador en tiempo real.
- No se declaran capacidades de segmentacion, clasificacion, seguimiento (tracking), tool calling ni razonamiento textual; no es un modelo de lenguaje.

## Casos de uso

- Contramedidas frente a drones (counter-UAS) en entornos de baja visibilidad: la camara de eventos captura cambios de brillo con alta latencia reducida, y este detector localiza drones pequenos usando los fotogramas de eventos acumulados de 10 ms.
- Vigilancia perimetral con sensores neuromorficos: despliegue en estaciones fijas con camara de eventos para disparar alertas cuando se detecta la clase `drone` en el flujo de eventos.
- Investigacion en vision basada en eventos: sirve como baseline reproducible y con metricas publicadas para comparar nuevas tecnicas de deteccion sobre el dataset EDDS.
- Integracion en sistemas de defensa embarcados: el formato `best.pt` y la API de Ultralytics facilitan exportar e integrar el modelo en pipelines existentes de deteccion en tiempo real.
- Deteccion en escenarios con camara en movimiento (dron, vehiculo o unidad portatil): el dataset de entrenamiento proviene de grabaciones con camara en movimiento y el modelo esta ajustado a esa condicion.
- Filtrado de falsos positivos en sistemas de alerta temprana: al estar entrenado sin imagenes de fondo, puede combinarse con una etapa de clasificacion para confirmar detecciones candidatas antes de activar alarmas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de validacion del dataset `berkimren/event-camera-drone-detection-yolo`, 1 clase):

| Metrica | Box | Precision | Recall |
|---|---|---|---|
| mAP@50 | 0,76832 (76,8 %) | 79,0 % | 70,8 % |
| mAP@50-95 | 0,47444 (47,4 %) | — | — |
| AP@50 clase `drone` | 76,8 % | 78,9 % | 70,8 % |

Estos valores no estan verificados de forma independiente (`verified: false` en el model-index). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- El tamano del repositorio se declara como 0.0 GB en la ficha de Hugging Face, por lo que no se dispone del peso exacto de los archivos `best.pt`.
- VRAM estimada para inferencia: no disponible (depende de la variante "s" de YOLO26 y de la resolucion de 640 px; en la practica suele ser baja, pero el dato no se proporciona).
- GPU recomendadas: no disponible; el autor indica que el entrenamiento se realizo en 1 GPU sobre la plataforma EVREN, sin especificar modelo.
- Compatibilidad con GPU consumer: no disponible de forma explicita; por el tamano de la variante "s" y la resolucion 640 px, es plausible que quepa en GPUs consumer, pero no hay dato confirmado.
- Opciones de despliegue: Ultralytics (Python), con exportacion a formatos soportados por la libreria (ONNX, TensorRT, entre otros) segun el ecosistema Ultralytics; no se han publicado configuraciones de vLLM, llama.cpp, Ollama ni TGI para este modelo (no aplica a un detector YOLO).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Como referencia contextual, el propio autor describe este modelo como un baseline "YOLO26S" frente a pesos COCO-pretrained y a otros detectores de la familia YOLO o a metodos de deteccion sobre eventos, pero no se ofrecen cifras comparativas.

| Modelo | Parametros | Contexto / entrada | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| event-camera-drone-detection-yolo26s-640-v1 | no disponible (variante `s`) | 640 px | 0,76832 | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con una unica clase (`drone`) y sin imagenes de fondo; no se ha evaluado su comportamiento en escenas sin drones, por lo que el riesgo de falsos positivos en produccion es desconocido.
- El split se realizo por bloques de tres segundos y una misma grabacion puede aparecer en varios splits, lo que podria sobreestimar el rendimiento de generalizacion.
- Las grabaciones con camara estatica fueron excluidas; el modelo no esta validado para escenarios con camara fija.
- El dron mediano mide 37 px en el dataset; objetos mas pequenos o con distinta morfologia pueden degradar la deteccion.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento estan bajo CC BY 4.0 y exigen citar a los autores (Gebauer y Risse, 2026, Zenodo DOI 10.5281/zenodo.18629643).
- Las metricas publicadas no estan verificadas de forma independiente (`verified: false`).
- No se dispone de informacion sobre cuantizacion, VRAM, latencia ni sesgos especificos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/event-camera-drone-detection-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/event-camera-drone-detection-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.18629643
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/olay-kamerasiyla-iha-tespiti-yolo26s
