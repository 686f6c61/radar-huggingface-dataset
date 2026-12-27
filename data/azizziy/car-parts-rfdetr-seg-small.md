# azizziy/car-parts-rfdetr-seg-small

## Resumen

`azizziy/car-parts-rfdetr-seg-small` es un modelo de segmentacion de instancias (instance segmentation) basado en RF-DETR, desarrollado por el usuario `azizziy` y publicado en Hugging Face. Su tarea es delimitar por pixel 19 piezas exteriores de un automovil (parabrisas, puertas, capo, ruedas, parachoques, faros, etc.) a partir de una imagen RGB.

El modelo parte del RF-DETR Seg Small preentrenado en COCO por Roboflow y se ha ajustado (fine-tuning) con las 998 imagenes de la parte de piezas de coche del conjunto "Car Parts and Car Damages" de Humans in the Loop (licencia CC0 1.0). La resolucion de entrenamiento es 384x384 y el repositorio ocupa 0,1 GB, con pesos en formato `.pth` (PyTorch) cargables con la libreria `rfdetr` (version 1.14.0).

Es relevante porque propone un baseline ligero y con licencia Apache 2.0 para tareas de vision en el sector asegurador y de taller (evaluacion de danos, tasacion, control de calidad), con metricas publicadas sobre un split de test de 100 imagenes y 1.565 piezas anotadas: 0,691 mAP 50:95 en cajas y 0,615 mAP 50:95 en mascaras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Seg Small (DETR de deteccion y segmentacion de instancias, backbone preentrenado en COCO, resolucion 384x384) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones GGUF/AWQ/INT8 en la informacion proporcionada) |
| Idiomas soportados | no disponible (modelo de imagen; no depende de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch), cargable con `rfdetr==1.14.0` via `RFDETR.from_checkpoint` |
| Tarea (pipeline) | image-segmentation (segmentacion de instancias) |
| Resolucion de entrada | 384x384 |
| Clases | 19 piezas exteriores de coche |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un RF-DETR Seg Small, variante de la familia RF-DETR de Roboflow basada en DETR (Detection Transformer) con un backbone preentrenado sobre COCO y una cabeza de segmentacion de instancias que produce mascaras por objeto. La entrada se procesa a 384x384, y su ajuste se ha realizado sobre las 998 imagenes de piezas de coche del dataset "Car Parts and Car Damages" de Humans in the Loop (CC0 1.0), obtenido a traves de su copia en Hugging Face (`DrBimmer/car-parts-and-damage-dataset`).

El split es aleatorio: 799 imagenes de entrenamiento, 99 de validacion y 100 de test. Seis clases originales se fusionan en cuatro: las ventanas delanteras y traseras en `side_window`, y las ruedas delanteras y traseras en `wheel`, resultando en 19 clases finales. El autor indica que no se utilizaron otros datos para el fine-tuning y que no se comprobo la existencia de imagenes casi duplicadas entre splits. No se documenta el numero de tokens, el uso de RLHF/DPO (no aplica en un modelo de vision) ni innovaciones tecnicas adicionales mas alla del propio RF-DETR.

## Capacidades

- Segmentacion de instancias de 19 piezas exteriores de coche: `windshield`, `front_door`, `back_windshield`, `hood`, `back_door`, `wheel`, `front_bumper`, `back_bumper`, `fender`, `headlight`, `rocker_panel`, `side_window`, `grille`, `quarter_panel`, `tail_light`, `trunk`, `mirror`, `roof` y `license_plate`.
- Devuelve, por cada pieza detectada, `class_id`, `confidence` y mascara binaria (array `mask`), con umbral de confianza configurable en `model.predict(..., threshold=0.35)`.
- Deteccion de instancias multiples por imagen (varias ruedas, puertas, etc.), sin distinguir izquierda/derecha.
- Percepcion visual en una sola pasada (single-shot), adecuada para pipelines de procesado por lotes.
- No realiza deteccion de danos; no es un modelo multimodal (no genera texto) ni dispone de tool calling, agentes, razonamiento o capacidad multilingue.

## Casos de uso

- **Tasacion y estimacion de danos en aseguradoras**: segmentar automaticamente las piezas visibles de un vehiculo siniestrado permite asignar danos detectados por tecnicos o por otro modulo de deteccion de danos a la pieza concreta (capo, fender, parachoques), agilizando peritajes y comparando con catas de piezas.
- **Lineas de inspeccion en taller o centro de ITV**: clasificar y localizar piezas exteriores en imagenes de entrada para verificar que las zonas a revisar (faros, lunas, parachoques) aparecen correctamente en las capturas y detectar piezas faltantes.
- **Control de calidad en produccion de automocion**: en cadenas de montaje, comprobar en imagen que todas las piezas exteriores esperadas (parabrisas, capo, retrovisores, ruedas) estan presentes tras el ensamblaje.
- **Buscadores visuales de recambios**: segmentar piezas concretas en fotos de vehiculos subidas por usuarios para enrutar la consulta al catalogo de repuestos correspondiente (p. ej. faro delantero, aleta, puerta).
- **Anonimizacion y pre-procesado de imagenes**: usar las mascaras de `license_plate` o `side_window` como paso previo para difuminar matricula o ventanillas en imagenes publicadas, aunque la precision en matricula es baja (0,480 AP 50:95).
- **Etiquetado asistido (pre-anotacion)**: generar mascaras automaticas de piezas exteriores para acelerar el etiquetado manual en nuevos datasets de automocion, revisando despues los resultados con umbral bajo de confianza.
- **Analitica de flotas o seguros por imagen**: extraer la visibilidad de cada pieza en capturas de vehiculos para estimar daños encubiertos o comparar imagenes antes/despues de un siniestro.

## Benchmarks y rendimiento

Metricas publicadas por el autor sobre el split de test reservado: 100 imagenes y 1.565 piezas anotadas.

| Metrica | mAP 50:95 | mAP 50 |
|---|---|---|
| Box | 0.691 | 0.904 |
| Mask | 0.615 | 0.871 |

| Clase | Box AP 50:95 | Precision | Recall |
|---|---|---|---|
| windshield | 0.930 | 0.969 | 0.984 |
| front_door | 0.853 | 0.976 | 0.932 |
| back_windshield | 0.840 | 0.844 | 0.931 |
| hood | 0.829 | 0.931 | 0.931 |
| back_door | 0.827 | 0.942 | 0.956 |
| wheel | 0.819 | 0.988 | 0.994 |
| front_bumper | 0.763 | 0.956 | 0.878 |
| back_bumper | 0.744 | 0.974 | 0.776 |
| fender | 0.715 | 0.929 | 0.848 |
| headlight | 0.696 | 0.923 | 0.783 |
| rocker_panel | 0.681 | 0.837 | 0.889 |
| side_window | 0.623 | 0.869 | 0.881 |
| grille | 0.621 | 0.793 | 0.764 |
| quarter_panel | 0.586 | 0.857 | 0.750 |
| tail_light | 0.547 | 0.746 | 0.627 |
| trunk | 0.547 | 0.620 | 0.660 |
| mirror | 0.533 | 0.967 | 0.889 |
| roof | 0.488 | 0.844 | 0.813 |
| license_plate | 0.480 | 0.677 | 0.719 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos de segmentacion de piezas de coche en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explicita; el repo pesa 0,1 GB y es un modelo tipo "small" a 384x384, por lo que en practica cabe en GPU de 4-8 GB en FP16/FP32.
- **GPU recomendadas**: no hay recomendaciones del autor. Por tamano (RFDETR-Seg-Small), cualquier GPU con al menos 4 GB de VRAM deberia ser suficiente para inferencia en batch pequeno; se espera que funcione en GPUs consumer como GTX 1650, RTX 3060 o RTX 4090, aunque no hay datos de velocidad publicados.
- **Cabe en consumer GPU**: si, segun el tamano del checkpoint (0,1 GB) y el propio calificativo "small" del modelo; sin mediciones publicadas.
- **Opciones de despliegue**: libreria `rfdetr==1.14.0` (PyTorch). No se documenta soporte para vLLM, llama.cpp, Ollama, TGI, ONNX ni TensorRT en la informacion disponible.
- **Latencia y throughput**: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se han proporcionado alternativas comparables en la informacion disponible. Como referencia cercana, el propio autor cita como modelo base RF-DETR (Roboflow, licencia Apache 2.0), pero no se han aportado metricas directas de comparacion frente a este ni frente a otros detectores/segmentadores (p. ej. Mask R-CNN, YOLOv8-seg, SegFormer) sobre el mismo dataset.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad | Rendimiento comparado |
|---|---|---|---|---|---|
| azizziy/car-parts-rfdetr-seg-small | no disponible | 384x384 imagen | Apache 2.0 | Hugging Face (0.1 GB) | 0.691 mAP 50:95 box / 0.615 mask (test propio) |
| RF-DETR Seg Small (Roboflow, base) | no disponible | no disponible | Apache 2.0 | GitHub Roboflow / ecosistema rfdetr | no disponible en la informacion proporcionada |
| Mask R-CNN, YOLOv8-seg, etc. | no disponible | no disponible | varias | varias | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- **Dataset de entrenamiento pequeno y sesgo de dominio**: solo 998 imagenes de un unico dataset; el autor advierte de que la precision puede bajar con fotos de otras fuentes, condiciones de iluminacion o vehiculos distintos.
- **Split aleatorio sin depuracion de casi-duplicados**: las metricas pueden ser optimistas respecto a un uso real con imagenes fuera de distribucion.
- **No distingue izquierda/derecha**: no identifica si una rueda o puerta es del lado izquierdo o derecho del vehiculo.
- **No detecta danos**: el modelo solo segmenta piezas exteriores; no hay inferencia sobre abolladuras, rayones o roturas.
- **Clases con baja precision**: `license_plate` (0,480 AP), `roof` (0,488) y `trunk` (0,547) presentan rendimiento notablemente inferior al de clases principales como `windshield` (0,930) o `front_door` (0,853); conviene aplicar umbrales altos o revision manual para estas clases.
- **Alta precision pero bajo recall en algunas clases**: `mirror` (0,967 precision / 0,889 recall), `back_bumper` (0,974 / 0,776) o `headlight` (0,923 / 0,783) indican que el modelo puede omitir piezas en ciertas condiciones.
- **Comportamiento no medido en vehiculos muy danados ni en primeros planos**: el autor lo declara explicitamente.
- **Licencia Apache 2.0**: permite uso comercial y modificacion con las condiciones de Apache 2.0 (atribucion, aviso de cambios, etc.); el modelo base RF-DETR de Roboflow tambien es Apache 2.0. Conviene revisar si el dataset de origen, aunque CC0 1.0, impone alguna atribucion recomendada.
- **Umbral de confianza**: el ejemplo oficial usa `threshold=0.35`; valores mas bajos incrementan falsos positivos y valores mas altos pueden eliminar piezas pequenas o parcialmente ocultas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/azizziy/car-parts-rfdetr-seg-small
- Dataset en Hugging Face: https://huggingface.co/datasets/DrBimmer/car-parts-and-damage-dataset
- Dataset original (Humans in the Loop): https://humansintheloop.org/resources/datasets/car-parts-and-car-damages-dataset/
- Repositorio RF-DETR (Roboflow): https://github.com/roboflow/rf-detr
