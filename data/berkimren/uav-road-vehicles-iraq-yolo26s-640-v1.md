# berkimren/uav-road-vehicles-iraq-yolo26s-640-v1

## Resumen

`uav-road-vehicles-iraq-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, entrenado para localizar vehiculos de carretera en imagenes aereas capturadas con UAV (drones). Lo publica el usuario de Hugging Face `berkimren` y parte de pesos preentrenados en COCO, ajustados durante hasta 100 epocas con imagenes de 640 px en una unica GPU.

El modelo resuelve la deteccion de trafico rodado en imagenes de dron de Irak, diferenciando cinco clases: `car`, `truck`, `motorcycle`, `taxi` y `bus`. Es relevante porque ofrece un punto de partida ligero y de baja huella para aplicaciones de vigilancia aerea, analisis de trafico y monitorizacion de infraestructuras en contextos de baja visibilidad o alta densidad.

La arquitectura es de tipo detector convolucional YOLO de la generacion 26 (variante `s`, la pequena). El contexto de entrada efectivo es de 640 px por lado. La licencia de los pesos es AGPL-3.0 al estar generados con Ultralytics YOLO, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; resolucion de entrada de 640 px |
| Tipos de cuantizacion | no disponible (pesos `best.pt` de Ultralytics) |
| Idiomas soportados | no disponible (modelo de vision, sin capa linguistica) |
| Licencia | AGPL-3.0 (pesos); datos CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` de Ultralytics (`best.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la familia YOLO26S de Ultralytics, un detector de una etapa con backbone, neck y cabeza de deteccion anclado a la libreria `ultralytics`. La model card indica que se parte de pesos COCO preentrenados y se hace un ajuste fino supervisado hasta 100 epocas en una sola GPU, a 640 px. No se documentan tecnicas adicionales como RLHF, DPO, atencion lineal ni decodificacion especulativa, por ser un modelo de vision sin componente generativo.

El entrenamiento emplea el dataset `berkimren/uav-road-vehicles-iraq-yolo`, compuesto por 2.160 imagenes (mayoritariamente 1920x1080 px) capturadas en Sulaimaniyah y Erbil, en condiciones de dia y noche, con 8.502 cajas etiquetadas. La distribucion por clase es `car` (5.352), `taxi` (1.500), `truck` (1.192), `motorcycle` (282) y `bus` (176), lo que evidencia un fuerte desbalance. El autor reconstruyo la particion para mantener juntas las secuencias del mismo plano, con 1.520 / 366 / 274 imagenes en entrenamiento, validacion y test. Se utilizo la version sin aumento de datos y se entreno en la plataforma EVREN.

## Capacidades

- Deteccion de objetos en imagenes aereas de dron con cinco clases: vehiculos ligeros (`car`), camiones (`truck`), motocicletas (`motorcycle`), taxis (`taxi`) y autobuses (`bus`).
- Salida con cajas delimitadoras y confianza por clase, directamente compatible con la API de prediccion de Ultralytics (`model.predict`).
- Funcionamiento en horario diurno y nocturno dentro del dominio de entrenamiento (drones sobre vias urbanas de Irak).
- Inferencia a 640 px con imagenes de entrada redimensionadas.
- No soporta tool calling, agentes, razonamiento multimodal ni generacion de texto: es un modelo exclusivamente de vision por computador.
- No dispone de capacidades multilingues porque no procesa lenguaje.

## Casos de uso

- Vigilancia de trafico aereo con drones: en vuelos sobre carreteras urbanas de Irak, el modelo detecta y cuenta vehiculos por clase a 640 px, integrable en pipelines de video en tiempo casi real sobre la API de Ultralytics.
- Analisis de afluencia en zonas de riesgo o conflicto: la variedad diurna y nocturna del set de entrenamiento permite monitorizar trafico en horarios de baja luz, util para planificacion humanitaria y seguridad.
- Planificacion de infraestructura viaria: usando imagenes de dron de Sulaimaniyah y Erbil se puede cuantificar densidad de taxis, autobuses y camiones por corredor para priorizar obras o control de emisiones.
- Auditoria de flotas y transporte: la deteccion especifica de `taxi`, `bus` y `truck` permite inventariar flotas sobre areas metropolitanas a partir de capturas periodicas.
- Integracion en sistemas de alertas de trafico: combinado con un backend de conteo, permite disparar alertas cuando el numero de vehiculos en una zona supera un umbral predefinido.
- Base para reentrenamiento en dominios cercanos: al estar en formato `.pt` de Ultralytics, puede servir como punto de partida para un ajuste fino con imagenes de otros paises o con nuevas clases de vehiculos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion del dataset `berkimren/uav-road-vehicles-iraq-yolo` (no verificados por terceros):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,65077 (65,1 %) |
| box mAP@50-95 | 0,39264 (39,3 %) |
| Precision (box) | 70,3 % |
| Recall (box) | 63,5 % |

Resultados por clase (declarados por el autor):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| car | 81,4 % | 70,8 % | 83,8 % |
| truck | 69,7 % | 53,1 % | 72,7 % |
| motorcycle | 65,4 % | 76,2 % | 55,2 % |
| taxi | 55,6 % | 53,1 % | 74,0 % |
| bus | 54,2 % | 79,7 % | 42,9 % |

No se han publicado resultados de benchmarks adicionales (comparativas con otros detectores, latencias o throughput) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor indica entrenamiento en una unica GPU a 640 px, lo que sugiere un perfil de consume propio de un modelo YOLO de tamano `s` (por debajo de los 4-6 GB en la mayoria de configuraciones, cifra no confirmada en la ficha).
- GPU recomendadas originales: entrenado en una sola GPU en la plataforma EVREN; no se especifica el modelo concreto de GPU.
- Compatibilidad con GPU de consumo: cabe en tarjetas de consumo habituales tipo RTX 3060, 4060 o 4090 (estimacion razonable para la variante `s` a 640 px; no confirmada por el autor).
- Opciones de despliegue: libreria `ultralytics` (PyTorch), con conversion potencial a ONNX/TensorRT/OpenVINO ya que Ultralytics lo soporta; no se documentan recetas en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye comparativas con otros detectores YOLO (p.ej. variantes `n`, `m` o `l` de YOLO26, YOLOv8 de Ultralytics o modelos como DETR/DINO) ni con detectores especificos de vehiculos aereos.

## Limitaciones y advertencias

- El conjunto de validacion original mezclaba fotogramas consecutivos entre particiones; aunque el autor reconstruyo la particion, los resultados deben interpretarse con cautela hasta que un tercero los reproduzca.
- Desbalance severo de clases en entrenamiento (`bus` con 176 cajas frente a `car` con 5.352), lo que se refleja en un recall bajo de `bus` (42,9 %) y de `motorcycle` (55,2 %).
- Dominio limitado: el modelo se entreno con imagenes de Sulaimaniyah y Erbil (Irak); su rendimiento puede degradarse en otras regiones, tipos de vehiculo o altitudes de dron.
- Riesgo de falsos positivos y negativos en condiciones adversas (oclusion, niebla, dron en movimiento) no evaluado por el autor.
- Licencia AGPL-3.0 en los pesos: su uso comercial exige licencia Enterprise de Ultralytics.
- La licencia CC BY 4.0 de los datos obliga a citar a los autores del dataset (`Mustafa, N. E. & Alizadeh, F., 2022, Zenodo DOI 10.5281/zenodo.7401615`).
- No se proporciona tarjeta de modelo con metricas de calibracion, curvas PR ni version cuantizada; no esta verificado por terceros.
- Repositorio sin descargas ni likes en el momento de consulta, lo que reduce la evidencia de uso publico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/uav-road-vehicles-iraq-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/uav-road-vehicles-iraq-yolo
- DOI del dataset original (Zenodo): https://doi.org/10.5281/zenodo.7401615
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/iha-goruntulerinde-kara-araci-tespiti-irak-yolo26s
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
