# berkimren/uavvaste-yolo26s-seg-640-v1

## Resumen

uavvaste-yolo26s-seg-640-v1 es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario berkimren y publicado en Hugging Face. Su proposito es detectar y segmentar residuos y basura en imagenes aereas tomadas por drones a baja altitud, un caso de uso relevante para tareas de limpieza ambiental, monitorizacion de vertederos y gestion de residuos en entornos urbanos y naturales.

El modelo parte de pesos preentrenados en COCO y se ajusta durante hasta 100 epocas a 640 px sobre el conjunto de datos uavvaste-coco, derivado del trabajo de Kraft et al. (2021) sobre deteccion de basura desde UAV. Se distribuye en formato nativo de Ultralytics (best.pt) bajo licencia AGPL-3.0, lo que condiciona su uso comercial. Es una pieza practica para pipelines de vision por computador embebidos en drones o sistemas de inspeccion aerea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics), red de deteccion y segmentacion de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (.pt, formato Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, una red de deteccion y segmentacion de instancias en una sola etapa, disenada para inferencia en tiempo real. La variante "S" corresponde al tamano small de la familia YOLO26. La entrada se procesa a 640 px de resolucion.

El entrenamiento parte de pesos preentrenados en COCO y se ajusta hasta 100 epocas sobre el conjunto berkimren/uavvaste-coco, con una unica GPU. El dataset contiene imagenes aereas de baja altitud con anotaciones de instancias en formato COCO, con una unica clase: rubbish (basura). El dataset original procede de Kraft et al. (2021), publicado en Remote Sensing bajo DOI 10.3390/rs13050965. El entrenamiento se realizo en la plataforma EVREN. No se dispone de informacion detallada sobre la composicion exacta del split, aumentos de datos ni hiperparametros de entrenamiento.

## Capacidades

- Segmentacion de instancias de residuos y basura en imagenes aereas de drones a baja altitud.
- Deteccion con cajas delimitadoras (box) y mascaras de segmentacion (mask) por instancia.
- Clasificacion de una unica clase: rubbish.
- Inferencia a 640 px de resolucion, adecuada para procesamiento en tiempo real o casi real.
- Integracion directa con la libreria Ultralytics (`YOLO(...).predict(...)`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision.
- No dispone de modo thinking ni capacidades de audio o texto.

## Casos de uso

- Monitorizacion ambiental con drones: el modelo puede procesar fotogramas capturados por un UAV a baja altitud para localizar y segmentar basura en playas, parques o riberas, facilitando inventarios automatizados de residuos.
- Gestion de vertederos y escombreras: integrado en un pipeline de inspeccion aerea periodica, permite cuantificar la superficie ocupada por residuos y detectar cambios en el tiempo mediante comparacion de mascaras.
- Limpieza urbana inteligente: los ayuntamientos pueden desplegar el modelo en vuelos programados para identificar puntos criticos de acumulacion de basura y priorizar rutas de limpieza.
- Investigacion en vision por computador: sirve como baseline reproducible para experimentos de segmentacion de instancias en imagenes aereas, con metricas publicadas y dataset de referencia.
- Sistemas de robotica aerea: el modelo puede embarcarse en drones con capacidad de computo limitada para tareas de recogida o mapeo de residuos en tiempo real.
- Analisis de impacto medioambiental: permite generar mapas de densidad de basura a partir de vuelos repetidos y alimentar estudios sobre contaminacion de ecosistemas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 70.0 % | 60.4 % |
| mAP@50-95 | 40.2 % | 26.7 % |
| Precision | 82.9 % | 74.9 % |
| Recall | 62.3 % | 56.3 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| rubbish | 69.9 % | 83.8 % | 61.4 % |

En el model-index oficial solo se declaran las metricas de caja: box mAP@50 = 0.69999 y box mAP@50-95 = 0.40174 sobre el dataset berkimren/uavvaste-coco. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano "S" de YOLO26 y la resolucion de 640 px, es previsible que quepa en GPUs de gama media, pero no se aporta cifra concreta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; el modelo se entreno en una unica GPU, pero no se especifica el modelo.
- Opciones de despliegue: libreria Ultralytics (Python), con exportacion potencial a formatos como ONNX o TensorRT segun el soporte estandar de Ultralytics (no confirmado en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Como referencias de la misma categoria podrian considerarse otras variantes YOLO-SEG de Ultralytics (por ejemplo, YOLOv8-SEG o YOLO11-SEG) y modelos de segmentacion de instancias como Mask R-CNN, pero no se aportan datos comparativos en la model card ni en el model-index.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uavvaste-yolo26s-seg-640-v1 | no disponible | no aplica | box mAP@50 70.0 %, mask mAP@50 60.4 % | AGPL-3.0 | Hugging Face |
| Alternativas YOLO-SEG de Ultralytics | no disponible | no aplica | no disponible | AGPL-3.0 | Hugging Face / Ultralytics |
| Mask R-CNN | no disponible | no aplica | no disponible | variable | variable |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse sobre un unico dataset aereo de baja altitud, el rendimiento puede degradarse en dominios distintos (imagenes satelitales, interiores, otras altitudes).
- Riesgo de alucinacion: como modelo de vision, el riesgo se traduce en falsos positivos y falsos negativos; el recall de caja es del 62.3 %, lo que implica una tasa apreciable de residuos no detectados.
- Limitaciones de contexto o idioma: no aplica idioma; la resolucion de entrada esta fijada a 640 px, lo que puede limitar la deteccion de objetos muy pequenos.
- Clase unica: solo detecta la clase rubbish; no distingue tipos de residuo.
- Restricciones de licencia: los pesos se distribuyen bajo AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset.
- Caveat para produccion: las metricas declaradas no estan verificadas (verified: false en el model-index); conviene validar el modelo en el dominio objetivo antes de desplegarlo.
- Repositorio con muy pocas descargas (7) y 0 likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/uavvaste-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/uavvaste-coco
- Paper del dataset (DOI): https://doi.org/10.3390/rs13050965
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/uavvaste-dron-goruntulerinde-atik-tespiti-yolo26s-seg
