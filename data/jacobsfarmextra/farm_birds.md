# JacobsFarmextra/farm_birds

## Resumen

Farm_birdsV1 es un modelo de detección de objetos basado en YOLO26m, desarrollado por JacobsFarmextra y ajustado mediante Ultralytics para identificar aves en imágenes procedentes de una cámara fija de granja. El modelo parte del checkpoint preentrenado en COCO `yolo26m.pt` (unos 20,4 millones de parámetros y 67,9 GFLOPs) y se ha afinado sobre un conjunto de datos propio de 263 imágenes de 1920×1080 anotadas a mano, con cuatro clases: estornino (starling), urraca (magpie), cuervo (crow) y paloma (pigeon).

Su relevancia práctica radica en un caso de uso muy concreto y acotado: el seguimiento de la presión de aves en explotaciones agrícolas, por ejemplo para monitorizar la presencia de estorninos en comederos o naves. No obstante, se trata de una primera versión (V1) entrenada con un conjunto muy pequeño y fuertemente desbalanceado, en el que aproximadamente el 97 % de las aves etiquetadas son estorninos. El modelo detecta estorninos con fiabilidad razonable (mAP@0.5 de 0,933 en la clase starling), mientras que las otras tres clases deben considerarse experimentales.

El modelo se distribuye bajo licencia AGPL-3.0, con pesos en formato PyTorch (`.pt`) y librería Ultralytics, y está pensado para inferencia sobre imágenes de cámara fija a 640 píxeles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m (detector de objetos de una etapa, familia Ultralytics YOLO) |
| Parametros totales | Aproximadamente 20,4 M (modelo base `yolo26m.pt`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión para detección de objetos) |
| Tipos de cuantizacion | No disponible (los pesos se publican en `.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`) |
| Resolución de entrada | 640×640 (imgsz=640 en el entrenamiento y en el ejemplo de inferencia) |
| Clases | 4: starling, magpie, crow, pigeon |
| Cómputo | 67,9 GFLOPs (modelo base) |
| Framework | Ultralytics 8.4.7, PyTorch 2.9.1 (CUDA 13.0), Python 3.11 |

## Arquitectura y entrenamiento

La arquitectura es un detector YOLO26m de una etapa, preentrenado en COCO y afinado para detección de aves. El entrenamiento se realizó con Ultralytics 8.4.7 sobre una única NVIDIA GeForce RTX 5060 Ti de 16 GB, con tamaño de imagen 640, batch de 16 y un máximo de 50 épocas con parada temprana (`patience=10`). El entrenamiento se detuvo tras 21 épocas (unos 7 minutos) y los mejores pesos corresponden a la época 11. Se usó el optimizador automático de Ultralytics con `lr0=0.01`, `lrf=0.01`, `momentum=0.937`, `weight_decay=0.0005` y 3 épocas de warmup, con precisión mixta (AMP).

El conjunto de datos procede de fotogramas de una cámara fija de granja (vista con zoom), capturados aproximadamente cada 30 segundos entre el 30 de noviembre y el 1 de diciembre de 2026, en JPEG de 1920×1080 con anotaciones de cajas delimitadoras hechas a mano con etiquetado asistido. Cerca del 60 % de las imágenes no contienen aves (archivo de etiquetas vacío) para reducir falsos positivos. La partición se hizo de forma estratificada por la clase más rara de cada imagen con semilla `1337` y proporción 80/15/5: 209 imágenes de entrenamiento, 41 de validación y 13 de test, con un total de 331 instancias de estornino, 4 de urraca, 4 de cuervo y 2 de paloma. El desbalance es extremo: alrededor del 97 % de las aves etiquetadas son estorninos.

Las aumentaciones aplicadas incluyen rotación de ±10°, traslación de 0,1, escala de 0,5, volteo horizontal de 0,5, sin volteo vertical, perturbaciones HSV (0,015 / 0,7 / 0,4), Mosaic a 1,0 (desactivado en las últimas 10 épocas), RandAugment y random erasing con `erasing=0.4`; Mixup, CutMix y copy-paste quedaron desactivados.

## Capacidades

- Detección de objetos en imágenes con cajas delimitadoras y puntuación de confianza por instancia.
- Clasificación en cuatro clases de aves: starling (estornino), magpie (urraca), crow (cuervo) y pigeon (paloma).
- Detección fiable de estorninos (clase principal, bien representada en el conjunto de datos).
- Funcionamiento sobre imágenes de cámara fija de granja a resolución 1920×1080, redimensionadas a 640 para inferencia.
- Umbrales de confianza y NMS configurables en la llamada a `predict` (`conf=0.25`, `iou=0.45` en el ejemplo de la model card).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No incluye modo de visión generativo, audio ni otras modalidades distintas de la detección de objetos.

## Casos de uso

- Monitorización de la presión de estorninos en comederos: el modelo se aplica a fotogramas capturados cada 30 segundos por una cámara fija y permite contar instancias de estornino con mAP@0.5 de 0,933 en esa clase, lo que sirve para estimar la afluencia de aves a lo largo del día.
- Alertas tempranas en naves o almacenes agrícolas: al procesar imágenes periódicas, se pueden generar avisos cuando el número de detecciones supera un umbral, aprovechando que el modelo se entrenó con un 60 % de imágenes sin aves para reducir falsos positivos.
- Automatización del conteo de aves en auditorías de bioseguridad: la salida estructurada (clase, confianza y coordenadas `xyxy`) permite registrar eventos y generar informes de presencia de aves por franja horaria.
- Integración en pipelines de visión existentes con Ultralytics: el modelo se carga con `YOLO(weights)` y se ejecuta con `model.predict`, por lo que encaja en scripts de procesamiento por lotes de carpetas de imágenes o en servicios de inferencia ya basados en Ultralytics.
- Prototipado de sistemas de disuasión o control: las coordenadas de las cajas permiten activar actuaciones localizadas (por ejemplo, señalización o registro de zonas calientes) cuando se detecta un estornino en una región concreta del encuadre.
- Investigación preliminar sobre presencia de córvidos y palomas: aunque las clases magpie, crow y pigeon son experimentales y cuentan con muy pocos ejemplos, el modelo puede emplearse como punto de partida para etiquetado asistido y para ampliar el conjunto de datos en futuras versiones.
- Evaluación comparativa de detectores en escenarios agrícolas: al estar basado en YOLO26m con un conjunto de datos pequeño y documentado, sirve como referencia para medir el efecto del desbalance de clases y del tamaño del conjunto en tareas de detección de fauna.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, evaluados sobre la partición de validación de `JacobsFarmextra/farm_birds` (41 imágenes, 52 instancias). Las métricas no están verificadas (`verified: false`).

| Metrica | Valor |
|---|---|
| mAP@0.5 | 0,561 |
| mAP@0.5:0.95 | 0,326 |
| Precision | 0,642 |
| Recall | 0,286 |

Desglose por clase en la partición de validación (mejores pesos, época 11):

| Clase | Imagenes | Instancias | Precision | Recall | mAP50 | mAP50-95 |
|---|---:|---:|---:|---:|---:|---:|
| all | 41 | 52 | 0,642 | 0,286 | 0,561 | 0,326 |
| starling | 17 | 49 | 0,927 | 0,857 | 0,933 | 0,452 |
| magpie | 1 | 2 | 1,000 | 0,000 | 0,750 | 0,525 |
| pigeon | 1 | 1 | 0,000 | 0,000 | 0,000 | 0,000 |
| crow | 0 | 0 | n/a | n/a | n/a | n/a |

La media global está lastrada por las clases con una o dos instancias. Para estorninos el rendimiento es sólido (mAP50 de 0,933); las cifras de urraca y paloma se apoyan en 1 o 2 instancias y tienen poca significación estadística, y el cuervo no pudo evaluarse por ausencia de ejemplos en validación. El modelo no se ha evaluado todavía en la partición de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la documentación; por el tamaño del modelo (unos 20,4 M de parámetros y 67,9 GFLOPs a 640×640), es un modelo ligero que cabe holgadamente en GPU de consumo.
- GPU de entrenamiento utilizada: 1× NVIDIA GeForce RTX 5060 Ti de 16 GB, con un entrenamiento completo de 21 épocas en unos 7 minutos.
- Cabe en GPU de consumo: sí; el propio autor entrenó con una RTX 5060 Ti de 16 GB y el modelo base es de gama media (sufijo `m`).
- Opciones de despliegue: librería Ultralytics (`pip install ultralytics`), carga de pesos mediante `huggingface_hub.hf_hub_download` y ejecución con `YOLO(weights)` y `model.predict`. No se documentan exportaciones a otros formatos (ONNX, TensorRT, OpenVINO) ni integraciones con servidores de inferencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros detectores en la información proporcionada. Como referencia estructural, el modelo parte de `Ultralytics/YOLO26` (checkpoint `yolo26m.pt`, unos 20,4 M de parámetros y 67,9 GFLOPs preentrenado en COCO), por lo que la comparación natural sería con otras variantes de la familia YOLO26 y con detectores de una etapa de tamaño similar; sin embargo, no hay datos de rendimiento de esos modelos en la información disponible para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Farm_birdsV1 (este modelo) | ~20,4 M | No aplica | mAP@0.5 0,561 (global); 0,933 (starling) | AGPL-3.0 | Hugging Face (76 descargas) |
| Ultralytics/YOLO26m (base) | ~20,4 M | No aplica | no disponible en la información | AGPL-3.0 (según el modelo base) | Hugging Face / Ultralytics |
| Otros detectores de una etapa | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Desbalance extremo de clases: alrededor del 97 % de las aves etiquetadas son estorninos; las clases magpie, crow y pigeon cuentan con 4, 4 y 2 instancias respectivamente en todo el conjunto de datos, por lo que su detección no es fiable.
- El cuervo (crow) no aparece en la partición de validación (0 instancias), por lo que no ha podido evaluarse; la paloma obtiene 0,000 en todas las métricas de validación con una única instancia.
- El recall global es bajo (0,286), lastrado por las clases minoritarias; para estorninos el recall es de 0,857.
- El modelo no se ha evaluado en la partición de test, por lo que las métricas presentadas corresponden únicamente a validación.
- Conjunto de entrenamiento muy pequeño (263 imágenes en total, 209 de entrenamiento) y capturado en un intervalo de tiempo muy corto (30 de noviembre a 1 de diciembre de 2026), lo que limita la generalización a otras condiciones de iluminación, estaciones, cámaras o emplazamientos.
- Entrenamiento con una única cámara fija con vista ampliada (zoom); el rendimiento fuera de ese encuadre y resolución no está caracterizado.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código derivado y puede condicionar el uso comercial cerrado; conviene revisar su compatibilidad antes de integrarlo en productos propietarios.
- Riesgo de falsos positivos y negativos fuera de la distribución de entrenamiento; el autor incluyó un 60 % de imágenes sin aves para mitigar falsos positivos, pero no se documentan métricas específicas de falsos positivos por imagen.
- Al ser una versión V1, el autor recomienda tratar las clases distintas de starling como experimentales.
- No se documentan cuantizaciones ni exportaciones a formatos alternativos, por lo que el despliegue en entornos sin PyTorch/Ultralytics requeriría trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JacobsFarmextra/farm_birds
- Conjunto de datos: https://huggingface.co/datasets/JacobsFarmextra/farm_birds
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
