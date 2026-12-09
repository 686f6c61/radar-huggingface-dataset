# dronefreak/gc10det-yolov8s

## Resumen

`dronefreak/gc10det-yolov8s` es un detector de objetos YOLOv8s afinado sobre el conjunto de datos GC10-DET, un benchmark de inspeccion industrial de superficies metalicas con diez clases de defectos. Lo publica el autor `dronefreak` como parte de DetectionBench, un marco de trabajo cuyo objetivo es reproducir de forma controlada recetas de entrenamiento y evaluacion identicas entre distintos detectores modernos, de modo que las comparaciones entre arquitecturas sean justas y verificables.

El modelo parte de los pesos preentrenados de Ultralytics YOLOv8 y se reentrena especificamente para la deteccion de defectos superficiales en tiras y chapas de acero: arrugas, huecos en media luna, inclusiones, manchas de aceite, perforaciones, picaduras laminadas, manchas de seda, pliegues de cintura, manchas de agua y lineas de soldadura. Con 11,2 millones de parametros y 28,6 GFLOPs a 640 px, es una opcion ligera pensada para inspeccion en linea con requisitos de latencia estrictos.

Su relevancia actual radica en que forma parte de un zoo de modelos evaluados con el mismo pipeline (`detectionbench-evaluate`), lo que permite situarlo frente a alternativas como RF-DETR o la familia YOLO26 con metricas homogeneas. La licencia AGPL-3.0 y el tamaño reducido del repositorio lo hacen facil de desplegar, aunque con las cautelas propias de esa licencia en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo YOLOv8s (detector de una etapa, backbone CSPDarknet con cuello PAN-FPN y cabeza desacoplada) |
| Parametros totales | 11.159.502 (11,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no procesa texto) |
| Tipos de cuantizacion | no disponible (el autor no documenta variantes cuantizadas; al ser un modelo PyTorch/Ultralytics es compatible con exportacion a FP16 e INT8 mediante las herramientas de Ultralytics) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors en el repo; el ejemplo de uso descarga `best.pt` (PyTorch) |

## Arquitectura y entrenamiento

YOLOv8s es un detector de una sola etapa con backbone CSPDarknet, cuello PAN-FPN y cabeza de deteccion desacoplada que predice cajas y clases por separado. La variante "s" es la version pequena de la familia, con 11,2 M de parametros y 28,6 GFLOPs a una resolucion de entrada de 640 px. El modelo se inicializa desde los pesos preentrenados de Ultralytics YOLOv8 y se afina sobre GC10-DET con el framework Ultralytics.

El entrenamiento se enmarca en DetectionBench, que aplica una receta estandarizada (misma configuracion de aumento de datos, mismos hiperparametros y mismo protocolo de evaluacion) a todos los detectores del benchmark. La model card no detalla el numero exacto de epocas, el tamano del split de entrenamiento ni la composicion completa del dataset; esa informacion se remite a la ficha del dataset `dronefreak/GC10-DET`. No se documenta el uso de tecnicas especulativas ni de atencion lineal, propias de modelos generativos y no de este tipo de detector.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica diez tipos de defectos superficiales en superficies metalicas.
- Clases soportadas: crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line.
- Inferencia sobre imagenes individuales mediante `model.predict(source=..., conf=0.25)` con la libreria Ultralytics.
- Salida con cajas delimitadoras, etiquetas de clase y puntuaciones de confianza, ademas de utilidades de visualizacion (`results[0].show()`).
- Compatible con el ecosistema Ultralytics: exportacion a ONNX, TensorRT, OpenVINO y otros formatos, y entrenamiento o validacion adicionales.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingues ni modos de pensamiento: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Inspeccion en linea de tiras de acero: el detector se ejecuta sobre las imagenes capturadas por camaras industriales en la linea de laminacion para marcar en tiempo real arrugas, picaduras y manchas de aceite, con 28,6 GFLOPs por imagen a 640 px, lo que permite tasas de refresco compatibles con cadenas de produccion rapidas.
- Control de calidad automatizado en fabricacion: integrado en un pipeline de vision, genera alertas cuando la confianza supera un umbral configurable (por ejemplo, 0,25) y permite apartar lotes defectuosos antes del envio.
- Clasificacion y trazabilidad de defectos: las diez clases del modelo permiten etiquetar cada incidencia y alimentar bases de datos de calidad para analisis de causas raiz por tipo de defecto.
- Preetiquetado de datasets: el modelo sirve como anotador automatico de nuevas imagenes de superficies metalicas, reduciendo el coste de etiquetado manual antes de un reentrenamiento especifico de planta.
- Despliegue en dispositivos de borde: su tamano reducido (11,2 M de parametros) permite exportarlo a ONNX o TensorRT y ejecutarlo en GPUs de gama media o en hardware embebido junto a la camara, sin depender de la nube.
- Monitorizacion de soldadura: la clase welding_line y su mAP@50 de 88,07 permiten detectar lineas de soldadura mal formadas en componentes metalicos como parte de un control de calidad posterior al proceso.
- Investigacion y benchmarking reproducible: util como linea base en estudios que comparen detectores sobre GC10-DET, dado que DetectionBench publica recetas y metricas homogeneas para todos los modelos del zoo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de GC10-DET, con el pipeline `detectionbench-evaluate`. No estan verificados de forma independiente (`verified: false`).

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 72,54 |
| mAP@50-95 | 37,79 |
| Precision | 78,54 |
| Recall | 65,23 |
| F1 | 71,27 |
| Parametros | 11,2 M |
| FLOPs | 28,6 B (a 640 px) |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| crease | 42,08 | 20,01 |
| crescent_gap | 97,39 | 55,56 |
| inclusion | 26,10 | 7,08 |
| oil_spot | 54,88 | 23,11 |
| punching_hole | 89,64 | 51,20 |
| rolled_pit | 99,50 | 69,65 |
| silk_spot | 46,19 | 18,80 |
| waist_folding | 90,77 | 51,81 |
| water_spot | 90,79 | 55,12 |
| welding_line | 88,07 | 25,51 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para lotes pequenos a 640 px; el modelo pesa unos 11,2 M de parametros, por lo que la memoria dominante es la de las activaciones y el tamano de lote.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; para produccion con alto throughput, A100, H100 o L4; para prototipos, RTX 3060, RTX 4060 o superiores.
- Cabe holgadamente en GPU de consumo: si, incluidas GTX 1650, RTX 3050 y modelos integrados con suficiente memoria compartida para lotes pequenos.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX Runtime, TensorRT, OpenVINO y TFLite mediante las utilidades de Ultralytics; tambien es posible servirlo con TorchServe o FastAPI envolviendo el pipeline de inferencia.
- Latencia y throughput: no disponibles de forma oficial; a titulo orientativo, 28,6 GFLOPs por imagen a 640 px es un coste bajo que permite decenas o cientos de imagenes por segundo en GPUs de gama alta, pero el autor no publica mediciones concretas.

## Comparativa con modelos similares

Comparativa sobre el mismo split de test de GC10-DET, segun el zoo publicado por DetectionBench (mAP@50 / mAP@50-95):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 |
| YOLO26n | 74,25 | 38,31 | 80,50 | 67,99 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,80 |
| **YOLOv8s (este modelo)** | **72,54** | **37,79** | **78,54** | **65,23** |
| YOLOv8m | 71,88 | 38,80 | 69,77 | 70,84 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 |

En terminos de mAP@50, RF-DETR Small lidera el conjunto con 76,07, seguido de RF-DETR Medium (75,93) y YOLO26s (75,77). YOLOv8s se situa en la zona media-alta con 72,54, empatado con YOLO11s y por delante de YOLOv8m. En mAP@50-95, RF-DETR Small vuelve a destacar con 42,51, mientras que YOLOv8s queda en 37,79, ligeramente por debajo de YOLOv8m (38,80) y YOLO26n (38,31). La precision de YOLOv8s (78,54) es competitiva, aunque su recall (65,23) es de los mas bajos del grupo, lo que sugiere que tiende a omitir defectos dificiles como inclusion o crease.

## Limitaciones y advertencias

- Rendimiento desigual por clase: las clases inclusion (mAP@50 de 26,10), crease (42,08) y silk_spot (46,19) son claramente debiles, mientras que rolled_pit (99,50) y crescent_gap (97,39) son casi perfectas. En produccion, esto implica falsos negativos frecuentes en los defectos mas sutiles.
- Recall bajo (65,23): el modelo deja pasar aproximadamente un tercio de los objetos reales en el split de test, lo que puede ser inaceptable en control de calidad critico sin un umbral de confianza ajustado y revision humana.
- Metricas no verificadas: los resultados proceden del autor y estan marcados como `verified: false`; no se han reproducido de forma independiente en la informacion disponible.
- Dominio limitado: entrenado exclusivamente sobre GC10-DET (superficies metalicas); no se garantiza su generalizacion a otros materiales, iluminaciones o tipos de defecto fuera de las diez clases.
- Licencia AGPL-3.0: el uso comercial en servicios en red puede obligar a liberar el codigo fuente derivado; conviene revisar con asesoria legal antes de integrarlo en productos propietarios.
- Sin informacion sobre sesgos: la model card no documenta analisis de sesgo demografico ni de dominio, algo esperable en un detector industrial pero relevante si se reutiliza fuera de ese contexto.
- Riesgo de alucinacion en sentido estricto no aplica, pero si de falsos positivos y falsos negativos; la confusion normalizada publicada por el autor puede consultarse para calibrar umbrales.
- No disponible informacion sobre el numero de epocas, el split de entrenamiento ni la composicion exacta del dataset; la model card remite a la ficha del dataset GC10-DET.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolov8s
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench (GitHub): https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Documentacion de Ultralytics: https://docs.ultralytics.com
