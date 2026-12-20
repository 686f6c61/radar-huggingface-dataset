# dronefreak/rdd2022-yolov8n

## Resumen

`dronefreak/rdd2022-yolov8n` es un modelo de deteccion de objetos basado en YOLOv8n (la variante nano de Ultralytics) ajustado sobre el dataset RDD2022 de danos en carreteras. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, una iniciativa que agrupa una familia de detectores entrenados con la misma receta y evaluados bajo el mismo protocolo para facilitar comparaciones homogeneas entre arquitecturas.

El modelo detecta cuatro tipos de deterioro del pavimento: grieta longitudinal, grieta transversal, grieta de cocodrilo y bache. Con 3,02 millones de parametros y 8,7 GFLOPs a 640 px, es el miembro mas ligero del zoo publicado por el autor y esta pensado para escenarios con restricciones fuertes de computo, como inspeccion de carreteras desde vehiculo, dron o dispositivo embebido.

Su relevancia actual radica en que ofrece una linea base reproducible y de bajo coste para mantenimiento predictivo de infraestructura viaria, con metricas declaradas de forma transparente (mAP@50 de 58,8 % y mAP@50-95 de 32,05 % en el split de test) y una comparativa abierta frente a RF-DETR y otras variantes de YOLOv8 y YOLO26.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector de objetos de una etapa, familia Ultralytics) |
| Parametros totales | 3.022.028 (3,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 640 px en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `best.pt`; no se documentan recetas de cuantizacion) |
| Idiomas soportados | no aplica (modelo de vision sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (metadatos del Hub) y `best.pt` (Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

YOLOv8n es un detector de objetos de una etapa con backbone y cabeza anchor-free, disenado por Ultralytics para inferencia de baja latencia. El modelo parte de los pesos preentrenados de `Ultralytics/YOLOv8` y se ajusta con la receta de DetectionBench sobre el dataset RDD2022 de danos en carreteras.

El entrenamiento se realizo durante 50 epocas con paciencia de 10, batch de 32, resolucion de 640 px, optimizador Adam con learning rate de 0,001 y semilla 0. El split utilizado es una particion 70/15/15 de las imagenes con etiquetas publicas, agregando imagenes de seis paises. La taxonomia se reduce a cuatro clases (se descarta la quinta categoria "other" del dataset original, con unos 6.500 cuadros). El autor advierte que los resultados no son comparables con el leaderboard oficial de CRDDC2022, ya que el test set de la competicion no tiene etiquetas publicas.

## Capacidades

- Deteccion de objetos en imagenes de carretera con cuatro clases: `longitudinal_crack`, `transverse_crack`, `alligator_crack` y `pothole`.
- Inferencia sobre imagenes individuales o lotes mediante la API de Ultralytics (`model.predict`).
- Salida con cajas delimitadoras, etiquetas de clase y puntuaciones de confianza.
- Integracion directa con el ecosistema Ultralytics (entrenamiento, validacion, exportacion a otros formatos).
- Modelo puramente visual: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision-lenguaje ni procesamiento de audio.

## Casos de uso

- Inspeccion automatizada de carreteras desde vehiculo: el modelo procesa fotogramas capturados por camara de salpicadero o dron y localiza grietas y baches en tiempo real, aprovechando su reducido coste computacional (8,7 GFLOPs a 640 px) para ejecutarse a bordo.
- Mantenimiento predictivo de infraestructura: integrado en un pipeline de analisis de inventario viario, permite priorizar tramos con mayor densidad de danos y planificar reparaciones con datos objetivos.
- Despliegue en dispositivos embebidos: con 3,2 M de parametros, cabe en placas como Jetson Nano o Raspberry Pi con acelerador, habilitando inspeccion en campo sin conexion.
- Procesamiento por lotes de archivos historicos: el modelo puede recorrer grandes volumenes de imagenes de inventario para generar mapas de deterioro a escala regional.
- Base para ajuste fino adicional: al ser la variante nano, sirve como punto de partida barato para adaptar la deteccion a convenciones locales de dano o a nuevos paises con pocos datos.
- Evaluacion comparativa de arquitecturas: dentro del zoo de DetectionBench, permite contrastar el rendimiento de un detector ligero frente a variantes mayores (YOLOv8s/m, RF-DETR) bajo el mismo protocolo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (640 px, validacion de Ultralytics con conf 0,001 e IoU 0,7; precision y recall al mejor F1):

| Metrica | Valor |
|---|---:|
| mAP@50 | 58,8 % |
| mAP@50-95 | 32,05 % |
| Precision | 62,03 % |
| Recall | 56,08 % |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| longitudinal_crack | 52,74 | 28,56 |
| transverse_crack | 50,57 | 24,24 |
| alligator_crack | 61,13 | 31,92 |
| pothole | 70,76 | 43,48 |

Comparativa dentro del zoo de DetectionBench (mismo split y receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 |
| YOLO26s | 61,27 | 33,3 | 64,42 | 57,13 |
| YOLO26m | 61,24 | 33,38 | 63,7 | 57,27 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,3 |
| YOLOv8n (este modelo) | 58,8 | 32,05 | 62,03 | 56,08 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo en si; en la practica, el consumo depende del tamano de la imagen de entrada y del batch. No se han publicado mediciones concretas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o aceleradores embebidos (Jetson Orin Nano, Jetson Nano). Tambien es viable en CPU para procesamiento por lotes.
- Cabe en GPU consumer: si, con margen amplio; el modelo es de 3,2 M de parametros.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX, TensorRT, OpenVINO y TFLite mediante las utilidades de Ultralytics; tambien es posible usar `huggingface_hub` para descargar `best.pt` y cargarlo con `YOLO`.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| YOLOv8n (este modelo) | 3,2 M | 58,8 | 32,05 | AGPL-3.0 | Hugging Face |
| RF-DETR Nano | no disponible | 60,85 | 33,22 | no disponible | Zoo de DetectionBench |
| YOLOv8s | no disponible | 61,45 | 33,53 | AGPL-3.0 | Zoo de DetectionBench |
| RF-DETR Small | no disponible | 64,71 | 35,73 | no disponible | Zoo de DetectionBench |

El modelo es el mas ligero del zoo y, en consecuencia, el de menor mAP@50 (58,8 % frente a 60,85 % de RF-DETR Nano y 61,45 % de YOLOv8s). Su ventaja es el coste computacional minimo (8,7 GFLOPs a 640 px) y la integracion directa con Ultralytics.

## Limitaciones y advertencias

- Sesgos por composicion del dataset: las imagenes provienen de seis paises y de varias configuraciones de captura (smartphone, camara de salpicadero, dron) en proporciones desiguales; el rendimiento puede variar mucho por pais y la generalizacion a regiones o convenciones de dano no vistas no esta evaluada.
- Desequilibrio de clases: `longitudinal_crack` representa el 44,0 % de las cajas, mientras que `pothole` (18,1 %) y `alligator_crack` (17,9 %) son las mas raras; la precision por clase difiere notablemente.
- Taxonomia limitada: solo cuatro clases; los tipos de dano incluidos en la categoria "other" del dataset original (grietas en bloque, reparaciones, codigos especificos de pais) no se detectan.
- Objetivos finos y dispersos: alrededor de un tercio de las imagenes no contienen dano dentro de la taxonomia, con 1,5 cajas por imagen de media; las grietas son estructuras finas que se pierden facilmente al reducir imagenes de mas de 4000 px a la resolucion de entrada.
- No comparable con el leaderboard oficial de CRDDC2022: el split de test es una particion retenida del 15 % de las imagenes con etiquetas publicas, no el test set oficial.
- Riesgo de falsos positivos y negativos en imagenes de baja calidad o con iluminacion adversa; no se han publicado estudios de robustez.
- Restricciones de licencia: el modelo se distribuye bajo AGPL-3.0, lo que impone obligaciones de share-alike en caso de uso comercial o distribucion de software derivado. Los datos RDD2022 estan bajo CC BY-SA 4.0, con requisitos de atribucion y share-alike adicionales.
- No apto para uso como unico criterio en decisiones de seguridad vial sin validacion humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-yolov8n
- Dataset RDD2022: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper RDD2022 (arXiv:2209.08538): https://arxiv.org/abs/2209.08538
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
