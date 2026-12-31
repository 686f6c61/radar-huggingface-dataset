# berkimren/dairy-goat-head-body-yolo11s-640-v1

## Resumen

`dairy-goat-head-body-yolo11s-640-v1` es un detector de objetos basado en Ultralytics YOLO11S (variante «small») entrenado por el usuario berkimren para identificar ganado caprino lechero en interior de nave a partir de camaras cenitales. Distingue tres clases: `goat` (animal completo), `body` (cuerpo) y `head` (cabeza), lo que permite tanto el conteo de animales como el analisis de postura y comportamiento individual.

Se trata de un baseline de 640 px entrenado hasta 150 epocas a partir de pesos preentrenados en COCO sobre un unico dataset propio de 606 fotogramas y 10 933 cajas etiquetadas (split 424/121/61, semilla 42). Sobre ese conjunto declara un mAP@50 de 0,902, lo suficientemente alto para tareas de monitorizacion en granja, aunque con la advertencia de que las imagenes proceden de los mismos videos que el entrenamiento.

Su interes practico radica en que es un modelo pequeño y desplegable en GPU de consumo o en edge, orientado a agricultura de precision y bienestar animal: conteo automatico, localizacion de cabezas para analisis de ingestion o rumia y seguimiento individual cuando se combina con un tracker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11S (detector de objetos CNN de una etapa) |
| Parametros totales | no disponible en la informacion proporcionada (variante S de YOLO11) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `best.pt`, exportable a ONNX/TensorRT/OpenVINO mediante Ultralytics) |
| Idiomas soportados | no aplica (modelo de vision; sin capacidades de texto) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), gestionado con la libreria `ultralytics` |

## Arquitectura y entrenamiento

YOLO11S es un detector de objetos de una etapa con backbone y cuello basados en bloques convolucionales de la familia YOLO11 de Ultralytics y una cabeza de deteccion ancor-free. El modelo se ha entrenado a resolucion de 640 px durante hasta 150 epocas sobre una unica GPU, partiendo de pesos preentrenados en COCO. No se indica el uso de tecnicas adicionales como decodificacion especulativa, atencion lineal ni fases de alineamiento por refuerzo, que no aplican a este tipo de modelo.

Los datos provienen del dataset `berkimren/dairy-goat-head-body-yolo` (CC BY 4.0, DOI 10.5281/zenodo.19416750), con 606 fotogramas y 10 933 cajas, divididos aleatoriamente en 424 de entrenamiento, 121 de validacion y 61 de test con semilla 42. Los fotogramas se obtuvieron de videos grabados con camaras de techo en una nave y solo se etiquetaron las cabras claramente visibles en cada fotograma. El autor advierte de que, al proceder todos los fotogramas de los mismos videos, las metricas sobre este split pueden ser optimistas. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Deteccion de objetos en imagenes con tres clases: `goat`, `body` y `head`.
- Localizacion de cabezas y cuerpos por separado, lo que habilita analisis de postura y comportamiento (por ejemplo, orientacion de la cabeza).
- Inferencia sobre imagenes individuales o lotes a traves de la API de Ultralytics (`model.predict(..., imgsz=640)`).
- Deteccion en escenas cenitales con multiples animales simultaneos en interior de nave.
- Exportacion a otros runtimes compatibles con Ultralytics (ONNX, TensorRT, OpenVINO, entre otros) para despliegue en edge, aunque no se documentan en la model card.
- No soporta generacion de texto, tool calling, agentes, razonamiento multilingue ni otras capacidades propias de modelos de lenguaje.
- No incluye capacidades de segmentacion, estimacion de pose ni seguimiento temporal nativo (requeriria un tracker externo).

## Casos de uso

- Conteo automatico de cabras en nave: detectar la clase `goat` en cada fotograma de camaras cenitales permite estimar el censo y detectar animales ausentes o desplazamientos hacia zonas concretas.
- Monitorizacion de bienestar y comportamiento: la deteccion separada de `head` y `body` permite calcular la orientacion y la distribucion de los animales, indicadores utiles de estres o cambios de rutina en el rebano.
- Analisis de ingestion y actividad en comederos: al detectar cabezas en zonas especificas se puede cuantificar cuanto tiempo pasan los animales alimentandose por secciones del establo.
- Sistemas de alerta en tiempo real en granja: el modelo es lo suficientemente ligero para ejecutarse en GPU de consumo o equipos edge junto a la camara, generando alertas cuando la densidad de animales en una zona supera un umbral.
- Investigacion en agricultura de precision: base para pipelines experimentales donde se combina la deteccion con trackers (por ejemplo ByteTrack) para obtener trayectorias individuales y metricas de actividad.
- Integracion en cuadros de mando agrarios: procesar grabaciones almacenadas y exportar detecciones en JSON para alimentar dashboards de gestion del rebano.
- Prototipos de clasificacion de conducta: usar las cajas de cabeza y cuerpo como regiones de interes para modelos posteriores que clasifiquen comportamientos (rumia, descanso, desplazamiento).

## Benchmarks y rendimiento

Metricas declaradas por el autor sobre el split de validacion del dataset `berkimren/dairy-goat-head-body-yolo` (3 clases):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,90188 |
| box mAP@50-95 | 0,56433 |
| Precision (global) | 87,8 % |
| Recall (global) | 86,6 % |

Desglose por clase (box AP@50 / Precision / Recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| goat | 94,2 % | 91,0 % | 92,1 % |
| body | 88,9 % | 87,7 % | 85,9 % |
| head | 87,7 % | 85,4 % | 81,9 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. Las metricas son las declaradas por el autor y no estan verificadas externamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por tratarse de YOLO11S a 640 px, es un modelo ligero compatible con GPU de consumo habituales, aunque el dato exacto no se declara.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una unica GPU (modelo no especificado en la model card).
- Cabe en GPU de consumo: si, al tratarse de la variante «small» de YOLO11; no se detalla el modelo concreto en la ficha del autor.
- Opciones de despliegue: inferencia en Python mediante `ultralytics` con pesos `best.pt`; el pipeline de Ultralytics permite exportar a ONNX, TensorRT u OpenVINO, aunque no estan documentadas en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Clases | mAP@50 | Contexto / entrada | Licencia |
|---|---|---|---|---|---|
| dairy-goat-head-body-yolo11s-640-v1 | Deteccion de objetos | goat, body, head | 0,902 | 640 px | AGPL-3.0 |
| YOLO11s base (Ultralytics) | Deteccion general COCO | 80 clases | no disponible en la informacion | 640 px por defecto | AGPL-3.0 |
| Otros detectores especializados en ganado caprino | Deteccion de animales | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas con modelos equivalentes de la misma categoria publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de dominio: el modelo se ha entrenado exclusivamente con imagenes de camaras cenitales en interior de nave; su rendimiento fuera de ese entorno (exteriores, otros angulos, otras razas) no esta documentado.
- Riesgo de sobreajuste y metricas optimistas: el split 424/121/61 se realizo de forma aleatoria a partir de fotogramas de los mismos videos, por lo que las metricas declaradas pueden sobreestimar el rendimiento en escenas nuevas.
- Etiquetado parcial: solo se etiquetaron cabras claramente visibles en cada fotograma, de modo que los objetos ocluidos o parciales pueden ser ignorados por el modelo.
- Riesgo de falsos positivos y falsos negativos en condiciones de iluminacion adversa, oclusion o densidad elevada; la clase `head` obtiene el recall mas bajo (81,9 %), lo que puede afectar analisis basados en orientacion.
- Licencia AGPL-3.0 en los pesos (producidos con Ultralytics YOLO): cualquier uso comercial requiere una licencia Enterprise de Ultralytics; no es apto para integracion comercial sin acuerdo previo.
- Datos de entrenamiento bajo CC BY 4.0: si se usa el modelo, debe citarse el dataset original (Udugama et al., 2026, Zenodo DOI 10.5281/zenodo.19416750).
- No es un modelo de lenguaje: no dispone de capacidades de generacion de texto, tool calling ni razonamiento; debe integrarse en un pipeline de vision.
- No se declaran datos de cuantizacion, latencia, throughput ni rendimiento en tiempo real en la model card.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/berkimren/dairy-goat-head-body-yolo11s-640-v1
- Dataset en Hugging Face: https://huggingface.co/datasets/berkimren/dairy-goat-head-body-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.19416750
- Entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/ahirda-sut-kecisi-bas-ve-govde-tespiti-yolo11s
- Repositorio Ultralytics (libreria): https://github.com/ultralytics/ultralytics
