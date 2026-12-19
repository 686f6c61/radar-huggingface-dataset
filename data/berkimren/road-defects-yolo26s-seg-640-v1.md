# berkimren/road-defects-yolo26s-seg-640-v1

## Resumen

`road-defects-yolo26s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, entrenado por el usuario berkimren para detectar y segmentar defectos en superficies de carretera. Concretamente, identifica cuatro clases: grietas (Crack), marcas viales (Lane), baches (Pothole) y reductores de velocidad (Speed_Breaker). El modelo parte de pesos preentrenados en COCO y se ajusta durante 150 epochs a 640 px sobre una unica GPU.

El modelo se publica como baseline, no como solucion de produccion: sus metricas son moderadas (mAP@50 de caja del 54,0% y de mascara del 41,9%) y la clase mas debil, las grietas finas, apenas alcanza un AP@50 del 32,0%. Su relevancia radica en servir como punto de partida reproducible para tareas de mantenimiento de infraestructuras viarias, con un pipeline de inferencia sencillo via la libreria `ultralytics`.

El repositorio tiene un tamano practicamente nulo (0,0 GB reportados en Hugging Face) y no se declaran idiomas soportados, algo esperable en un modelo de vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics, segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (formato Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, una red de deteccion y segmentacion de instancias en una sola etapa. Se inicializa desde pesos preentrenados en COCO y se ajusta durante 150 epochs con imagenes de 640 px en una unica GPU sobre la plataforma EVREN.

Los datos de entrenamiento provienen del dataset **RoadDefects-ISeg: A Dataset for Instance Segmentation of Road Surface Defects** (CC BY 4.0, DOI 10.5281/zenodo.17194814), con particion de origen de 800/100/100 imagenes y 3.431 poligonos. Un caveat importante documentado por el autor: cada clase proviene de una coleccion de imagenes distinta, por lo que clase y fuente de imagen estan confundidas (confounded), lo que puede inflar o sesgar el rendimiento aparente por clase.

## Capacidades

- Segmentacion de instancias de cuatro clases de defectos viarios: Crack, Lane, Speed_Breaker y Pothole.
- Deteccion de cajas delimitadoras (box) ademas de mascaras de segmentacion.
- Inferencia sobre imagenes individuales a 640 px mediante `ultralytics.YOLO.predict`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).
- No dispone de modo de razonamiento, vision multimodal ni audio.

## Casos de uso

- Inventario automatizado de carreteras: procesar lotes de imagenes de camaras vehiculares para contar y localizar baches y grietas, usando las mascaras de segmentacion para estimar el area afectada.
- Priorizacion de mantenimiento: agregar detecciones por tramo para clasificar carreteras segun densidad de defectos y planificar reparaciones.
- Deteccion de marcas viales para navegacion asistida: la clase Lane obtiene el mejor AP@50 (66,3%), por lo que es la mas fiable para tareas de seguimiento de carril.
- Monitorizacion de reductores de velocidad: la clase Speed_Breaker rinde bien (AP@50 64,3%) y puede emplearse para inventariar y verificar su presencia en mapas.
- Punto de partida para fine-tuning: al ser un baseline publicado con receta reproducible, sirve como inicializacion para datasets propios de defectos viarios.
- Prototipado en inspeccion con drones: desplegar el modelo en pipelines de imagen aerea para una primera pasada de deteccion, con revision humana posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de validacion de RoadDefects-ISeg (no verificados):

| Metrica | Caja (box) | Mascara (mask) |
|---|---|---|
| mAP@50 | 54,0% (0,53991) | 41,9% |
| mAP@50-95 | 36,6% (0,36631) | 23,1% |
| Precision | 65,2% | 61,2% |
| Recall | 47,0% | 41,5% |

Desglose por clase (AP@50 / Precision / Recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Lane | 66,3% | 82,4% | 59,7% |
| Speed_Breaker | 64,3% | 75,8% | 53,6% |
| Pothole | 52,5% | 79,3% | 39,5% |
| Crack | 32,0% | 46,8% | 27,7% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo YOLO26S-SEG a 640 px, es un modelo pequeno que cabe con holgura en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos ~4-8 GB de VRAM es suficiente para inferencia; el entrenamiento se realizo en una unica GPU (modelo no especificado).
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: libreria `ultralytics` (PyTorch); exportacion a otros formatos (ONNX, TensorRT) no documentada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de segmentacion de defectos viarios en la informacion proporcionada. Como referencia cualitativa, dentro de la propia familia Ultralytics, las variantes YOLO26 de mayor tamano (m/l/x) ofrecerian mayor precision a costa de mas computo, pero no hay cifras disponibles para comparar.

| Modelo | Parametros | Contexto/entrada | mAP@50 | Licencia |
|---|---|---|---|---|
| road-defects-yolo26s-seg-640-v1 | no disponible | 640 px | 54,0% (box) | AGPL-3.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento moderado: mAP@50 de caja del 54,0% y de mascara del 41,9%; el autor lo presenta explicitamente como baseline.
- Clase Crack muy debil (AP@50 32,0%, recall 27,7%): las grietas finas se detectan mal.
- Confusion entre clase y fuente de imagen: cada clase proviene de una coleccion distinta, lo que puede sesgar el rendimiento y limitar la generalizacion a imagenes de otras fuentes.
- Recall bajo en general (47,0% box), lo que implica falsos negativos frecuentes.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0, por lo que se debe citar a los autores del dataset si se usa el modelo.
- No hay informacion sobre sesgos, idiomas ni robustez frente a condiciones de iluminacion o clima adversas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/road-defects-yolo26s-seg-640-v1
- Dataset (DOI): https://doi.org/10.5281/zenodo.17194814
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/road-defects-yolo26s-seg-640-v1
