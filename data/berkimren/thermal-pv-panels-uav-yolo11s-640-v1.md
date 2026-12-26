# berkimren/thermal-pv-panels-uav-yolo11s-640-v1

## Resumen

`thermal-pv-panels-uav-yolo11s-640-v1` es un modelo de deteccion de objetos basado en YOLO11S, desarrollado por el usuario `berkimren` y publicado en Hugging Face a traves de la libreria Ultralytics. Su proposito es localizar paneles fotovoltaicos (clase unica `pv_panel`) en imagenes termicas capturadas por drones (UAV). No detecta fallos ni clases de defecto: unicamente devuelve cajas delimitadoras de los paneles.

Parte de pesos preentrenados en COCO y se ajusta a 640 px durante hasta 100 epocas en una unica GPU. La relevancia practica reside en que la inspeccion termica aerea de plantas solares requiere localizar los paneles antes de aplicar analisis de anomalias termicas; este modelo cubre esa etapa de localizacion con unas metricas de validacion declaradas de 98,2 % de mAP@50 y 88,4 % de mAP@50-95.

El modelo lo distribuye su autor bajo licencia AGPL-3.0 por herencia de los pesos de Ultralytics, mientras que el dataset original de entrenamiento se publica bajo CC BY 4.0 y procede del deposito Zenodo con DOI 10.5281/zenodo.16420123.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (deteccion de objetos, familia Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (pesos Ultralytics, segun el ejemplo de uso con `best.pt`) |

## Arquitectura y entrenamiento

Se trata de una red neuronal convolucional de la familia YOLO11 en su variante small (YOLO11S), implementada con la libreria Ultralytics. El modelo parte de pesos preentrenados en COCO y se ajusta para deteccion de una unica clase (`pv_panel`) sobre imagenes termicas UAV redimensionadas a 640 px. El entrenamiento se ejecuto en la plataforma EVREN durante hasta 100 epocas en una sola GPU.

El dataset original corresponde a `berkimren/thermal-pv-panels-uav-yolo` (CC BY 4.0, DOI 10.5281/zenodo.16420123) y contiene 353 imagenes termicas con anotaciones de paneles fotovoltaicos. La model card advierte de que la particion original 235/83/35 presenta fuga de datos: 101 de las 353 imagenes son copias identicas a nivel de byte entre train, val y test; 34 de 35 imagenes de test y 73 de 83 de val tambien aparecen en train. Sobre el conjunto deduplicado (252 imagenes unicas, 19 525 cajas) se realizo una reparticion aleatoria 70/20/10 (177 / 50 / 25). No se reporta en la informacion disponible el uso de tecnicas como DPO o RLHF, ni innovaciones de decodificacion especulativa o atencion lineal.

## Capacidades

- Deteccion de cajas delimitadoras de paneles fotovoltaicos en imagenes termicas de UAV, con una unica clase (`pv_panel`).
- Inferencia de imagen unica a traves de la API de Ultralytics (`model.predict("image.jpg", imgsz=640)`).
- Integracion con el ecosistema Ultralytics mediante carga de `best.pt` desde Hugging Face Hub.
- Operacion en pipelines de vision por computador estandar (deteccion de objetos).
- No incluye deteccion de fallos termicos ni clasificacion de defectos (la model card indica explicitamente "Panel localisation only (no fault classes)").
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Localizacion previa a inspeccion termica en plantas solares: dado un conjunto de imagenes termicas capturadas por UAV, el modelo detecta las cajas de cada panel para recortar y analizar despues anomalias termicas por panel en una etapa separada.
- Inventario y conteo de paneles: al devolver una caja por panel a 640 px, permite estimar el numero de paneles visibles en cada toma aerea para control de activos.
- Ortofotomosaicos y mapeo aereo: las cajas generadas se proyectan sobre la ortofoto para georreferenciar paneles en Sistemas de Informacion Geografica.
- Control de calidad de series fotovoltaicas: comparar detecciones entre campanas de vuelo para detectar cambios en la geometria observable (paneles ausentes o desplazados).
- Automatizacion de informes de inspeccion: encadenar la deteccion con un pipeline de postprocesado que agregue conteos y zonas por seccion de la planta.
- Prototipado de mantenimiento predictivo con drones: base para modelos de vision en edge (Jetson o similar) que requieran localizar paneles antes de aplicar clasificadores de defectos.
- Investigacion en vision por computador aerea: referencia de baseline YOLO11S para deteccion de paneles en el dominio termico sobre el dataset publico CC BY 4.0.

## Benchmarks y rendimiento

Resultados declarados por el autor (modelo-index y model card; `verified: false`):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,98234 (98,2 %) |
| box mAP@50-95 | 0,88372 (88,4 %) |
| Precision (box) | 99,0 % |
| Recall (box) | 97,1 % |
| AP@50 clase `pv_panel` | 98,2 % |
| Precision clase `pv_panel` | 99,0 % |
| Recall clase `pv_panel` | 97,0 % |

Conjunto evaluado: `berkimren/thermal-pv-panels-uav-yolo` ("Photovoltaic panel detection in UAV thermal images (1 class)"). Nota de la model card: las particiones originales presentan fuga de datos entre train/val/test, por lo que las metricas deben interpretarse con cautela y recomiendan deduplicar antes de evaluar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion suministrada; por la clase del modelo (YOLO11S, a 640 px) suele ser un modelo pequeno, sin cifra oficial en la ficha.
- GPU recomendadas: no disponibles; el autor indica que el entrenamiento se realizo en una unica GPU sin especificar el modelo.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; no se aporta lista de GPUs compatibles.
- Opciones de despliegue: Ultralytics (`model.predict` con `best.pt`); despliegue via ONNX, TensorRT o similares no esta documentado en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado modelos comparables en la informacion disponible. La ficha solo referencia el propio modelo y el dataset `berkimren/thermal-pv-panels-uav-yolo`; no se aportan datos de otros detectores como alternativas contemporaneas.

## Limitaciones y advertencias

- Fuga de datos documentada en la particion original: 101 de 353 imagenes son identicas a nivel de byte entre particiones, y la mayoria de imagenes de val y test aparecen en train. Las metricas de validacion deben leerse con esta advertencia y recomiendan deduplicar antes de evaluar.
- El modelo solo localiza paneles: no clasifica fallos ni anomalias termicas.
- Entrenado sobre 252 imagenes unicas (19 525 cajas) tras deduplicar: conjunto pequeno, con riesgo de sobreajuste al dominio de las imagenes concretas de UAV y a las condiciones de captura del dataset.
- Licencia AGPL-3.0 impuesta por el uso de Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen atribucion a los autores del dataset (Christakakis, Pechlivani y Dimou, 2025, Zenodo).
- Sesgos por dominio: solo imagenes termicas de UAV; la precision sobre camaras RGB, otros sensores o condiciones de vuelo distintas no esta evaluada.
- Riesgo de alucinacion de cajas (falsos positivos) en escenas con objetos similares en termica; no se reporta analisis de falsos positivos fuera del conjunto de validacion.
- No se publican datos de calibracion, cuantizacion, ni latencias; el repo pesa 0,0 GB segun la metadata de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/thermal-pv-panels-uav-yolo11s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/thermal-pv-panels-uav-yolo
- DOI del dataset en Zenodo: https://doi.org/10.5281/zenodo.16420123
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/dron-termal-goruntulerde-gunes-paneli-tespiti-yolo11s
