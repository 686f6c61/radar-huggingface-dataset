# berkimren/visual-drone-detection-yolo26s-640-v1

## Resumen

`visual-drone-detection-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, entrenado por el usuario berkimren para detectar drones en imagenes de luz visible. Resuelve una tarea de una sola clase (dron) en el contexto de defensa y contramedidas anti-UAS (counter-UAS), y es relevante porque demuestra un baseline reproducible de YOLO26S a 640 px entrenado con pesos preentrenados en COCO.

El modelo se entrena sobre el dataset publico `berkimren/visual-drone-detection-yolo` (2.145 imagenes a color de 640x640 px, 2.147 cajas) y reporta un mAP@50 del 94,9 % y un mAP@50-95 del 62,3 % en validacion. Incluye pesos en formato `.pt` de Ultralytics y se distribuye bajo licencia AGPL-3.0, lo que impone restricciones relevantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por imagen) |
| Tipos de cuantizacion | no disponible (checkpoint `best.pt` en Ultralytics) |
| Idiomas soportados | no disponible (modelo visual, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 (pesos); CC BY 4.0 (datos de entrenamiento) |
| Formato de pesos | `.pt` (Ultralytics) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26S de la libreria Ultralytics, inicializado desde pesos preentrenados en COCO y entrenado durante hasta 100 epocas en 1 GPU a una resolucion de entrada de 640 px. La arquitectura es un detector de objetos de una etapa orientado a inferencia de baja latencia, con la salida adaptada a una unica clase (`drone`).

El dataset de entrenamiento contiene 2.145 imagenes a color tomadas desde el suelo, con 2.147 cajas etiquetadas. Dado que la particion original del dataset incluia fotogramas casi identicos repartidos entre splits, se construyo una nueva particion que agrupa esos fotogramas juntos, con 1.502 imagenes de entrenamiento, 324 de validacion y 319 de test. Se utilizo la version sin aumento de datos. Casi todos los fotogramas contienen un unico dron y no hay imagenes de fondo sin objeto. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Deteccion de objetos en imagenes de luz visible, con una unica clase: `drone`.
- Prediccion de cajas delimitadoras y puntuaciones de confianza por instancia detectada.
- Entrada a 640 px, compatible con el pipeline de inferencia y validacion de Ultralytics.
- Soporte de las utilidades de Ultralytics (prediccion, validacion, exportacion a formatos compatibles con el framework).
- Capacidad de razonamiento, codigo, matematicas, tool calling, agentes y multilingue: no disponibles en un modelo de deteccion visual.
- Capacidades de vision adicionales (segmentacion, pose, profundidad): no disponibles.

## Casos de uso

- Vigilancia perimetral con camaras fijas: deteccion de drones en imagenes a color capturadas por camaras de seguridad o sensores electro-opticos, aprovechando la precision (96,3 %) y el recall (87,7 %) reportados para alertar de intrusiones aereas.
- Sistemas contra-UAS (counter-UAS) en entornos sensibles: integracion del modelo como primer eslabon de deteccion en pipelines que luego activan medidas de neutralizacion o seguimiento.
- Analisis forense de grabaciones: procesado por lotes de fotogramas extraidos de videos para localizar apariciones de drones en material grabado.
- Automatizacion de tareas de inspeccion aerea inversa: deteccion de otros drones en escenarios de seguridad aeroportuaria o de infraestructuras criticas.
- Prototipado rapido en investigacion: baseline YOLO26S reproducible para comparar con otros detectores de una clase en tareas anti-UAS.
- Integracion en estaciones de monitoreo con Ultralytics: exportacion del modelo a formatos optimizados y despliegue en pipelines de inferencia con `model.predict(..., imgsz=640)`.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 0,94891 (94,9 %) |
| mAP@50-95 (box) | 0,62323 (62,3 %) |
| Precision | 96,3 % |
| Recall | 87,7 % |

Rendimiento por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| drone | 93,7 % | 91,3 % | 88,0 % |

No se han publicado resultados de benchmarks frente a modelos comparables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; el autor indica que el entrenamiento se realizo en 1 GPU.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: Ultralytics (`YOLO` + `model.predict`), con exportacion a formatos soportados por el framework; no se detallan otras opciones (vLLM, llama.cpp, Ollama, TGI) por tratarse de un modelo de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| visual-drone-detection-yolo26s-640-v1 | no disponible | no aplica | mAP@50 94,9 % (dataset propio) | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dataset pequeno y sesgado a imagenes a color tomadas desde el suelo, con casi un unico dron por fotograma y sin imagenes de fondo; el rendimiento fuera de esa distribucion puede degradarse.
- El recall reportado (87,7 % global; 88,0 % en la clase drone) implica una tasa de falsos negativos no despreciable, critica en aplicaciones de seguridad.
- No se especifican sesgos conocidos, pero el modelo no ha sido evaluado en condiciones de baja luminosidad, oclusion, multiples drones o drones pequenos a gran distancia.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen cita a los autores del dataset.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- No se han publicado datos de cuantizacion, latencia ni consumo de recursos, lo que complica la planificacion de despliegues en produccion.
- Modelo en fase muy temprana de publicacion (0 descargas, 0 likes), sin validacion independiente por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/visual-drone-detection-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/visual-drone-detection-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.15632958
- Plataforma de entrenamiento: https://evren.ssyz.org.tr/models/u9f8927a84422/gorunur-isik-kamerasinda-iha-tespiti-yolo26s
