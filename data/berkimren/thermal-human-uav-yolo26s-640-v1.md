# berkimren/thermal-human-uav-yolo26s-640-v1

## Resumen

`thermal-human-uav-yolo26s-640-v1` es un modelo de deteccion de objetos publicado por el usuario berkimren en Hugging Face, basado en la arquitectura Ultralytics YOLO26S. Su proposito declarado es la deteccion de personas (clase unica `person`) en imagenes termicas capturadas desde vehiculos aereos no tripulados (UAV), un escenario tipico de busqueda y rescate.

El modelo se entrena desde pesos preentrenados en COCO a una resolucion de 640 px durante un maximo de 100 epocas sobre una unica GPU, usando el conjunto de datos `berkimren/thermal-human-uav-yolo` (3.787 fotogramas de video de 640x512 px, 3.429 cajas y 1.443 fotogramas sin personas como fondo negativo). El autor advierte explicitamente que el entrenamiento no convergio a un detector utilizable: todas las metricas de validacion son 0,0 %.

Por ello, su relevancia no es funcional sino de trazabilidad: se publica por transparencia como linea base negativa de una experimentacion con YOLO26S sobre imagenes termicas de dron, consistente con el pipeline `object-detection` y la libreria `ultralytics`. No debe emplearse para inferencia en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de objetos de la familia YOLO26, libreria Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto de texto) |
| Tipos de cuantizacion | no disponible (se distribuye `best.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos); el uso comercial requiere licencia Enterprise de Ultralytics |
| Formato de pesos | PyTorch `.pt` (checkpoint Ultralytics `best.pt`) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26S de Ultralytics, una red de deteccion de un solo paso de la familia YOLO. Se inicializa con pesos preentrenados en COCO y se ajusta a una resolucion de entrada de 640 px durante un maximo de 100 epocas en una sola GPU, con una unica clase objetivo (`person`).

Los datos proceden del dataset `berkimren/thermal-human-uav-yolo` (CC BY 4.0, DOI 10.5281/zenodo.21515906), compuesto por 3.787 fotogramas de video termico de 640x512 px con 3.429 cajas anotadas y 1.443 fotogramas sin personas como fondo. Se eliminaron 20 duplicados exactos y se rehizo la particion sobre segmentos de 60 fotogramas para evitar fuga de informacion entre conjuntos, resultando en 2.671 / 628 / 488 fotogramas (entrenamiento / validacion / prueba). Los fotogramas provienen de siete grabaciones y las personas aparecen muy pequenas en la imagen. No se documentan tecnicas de aumento, funcion de perdida especifica ni procesos de RLHF/DPO (no aplicables a un detector). El entrenamiento se realizo en la plataforma EVREN (ssyz.org.tr).

## Capacidades

- Deteccion de objetos en imagenes termicas orientada a una unica clase: `person`.
- Pensado para el dominio de UAV (dron) con personas de tamano muy reducido en el plano de imagen.
- Inferencia mediante la API `YOLO` de Ultralytics (`model.predict(..., imgsz=640)`).
- No soporta generacion de texto, razonamiento linguistico ni procesamiento de lenguaje natural.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento ("thinking") ni etiquetas think.
- No soporta vision general multilingue ni audio; su salida son cajas delimitadoras por clase.
- Necesita configuracion adicional (NMS, umbrales de confianza) propia del pipeline Ultralytics para produccion, pero el checkpoint entregado no produce detecciones utiles por sus metricas nulas.

## Casos de uso

- **Linea base de referencia en experimentos de deteccion termica con UAV:** sirve como punto de partida documentado para comparar el efecto de reentrenamientos, cambios de aumento o ajustes hiperparametricos, ya que fija el estado inicial de YOLO26S con el dataset y las condiciones concretas de este entrenamiento.
- **Diagnostico de fallos de entrenamiento:** permite reproducir y analizar por que un detector YOLO26S inicializado en COCO no converge sobre imagenes termicas con objetos muy pequenos, como referencia de casos negativos.
- **Auditoria de particiones de dataset:** la particion por segmentos de 60 fotogramas documentada en la model card sirve de ejemplo reproducible para evitar fuga temporal en datasets de video aereo.
- **Estudio de reproducibilidad en plataforma EVREN:** el checkpoint y la ficha permiten repetir el entrenamiento en el entorno documentado y verificar la reproducibilidad de los resultados (todos 0,0 %).
- **Investigacion metodologica sobre deteccion de personas en termica:** es un ejemplo publicado para discutir la dificultad de entrenar detectores sobre objetos de muy pocos pixeles y sobre fondos sin personas.
- **Referencia para evaluar el dataset `thermal-human-uav-yolo`:** el fallo de convergencia informa sobre la dificultad intrínseca del conjunto de datos y sobre la necesidad de ajustes adicionales antes de obtener un modelo utilizable en busqueda y rescate.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (task: object detection, dataset: Human detection in thermal UAV images, 1 class):

| Metrica | Valor (box) |
|---|---|
| mAP@50 | 0,0 % |
| mAP@50-95 | 0,0 % |
| Precision | 0,0 % |
| Recall | 0,0 % |
| AP@50 clase `person` | no disponible (marcado con guion en la tabla de clase) |

No se han publicado resultados adicionales de benchmarks ni comparaciones con modelos alternativos en la informacion disponible. El autor indica explicitamente que este entrenamiento no logro un detector utilizable y que el modelo se publica solo por transparencia.

## Requisitos de hardware

- **VRAM estimada para inferencia:** no disponible en la documentacion del modelo. Como referencia general de la familia YOLO S a 640 px, los requisitos tipicos rondan 1–3 GB dependiendo de batch y backend, aunque este dato no se declara para este checkpoint concreto.
- **GPU recomendadas:** no disponibles en la informacion proporcionada; el entrenamiento se realizo en una unica GPU en la plataforma EVREN sin detallar el modelo.
- **Compatibilidad con GPU de consumo:** no documentada.
- **Opciones de despliegue:** la libreria oficial es `ultralytics` (PyTorch). No se documentan exportaciones a ONNX, TensorRT, TFLite, OpenVINO ni integraciones con vLLM, llama.cpp o TGI (HTTP no aplicable). La carga se realiza con `huggingface_hub.hf_hub_download` seguido de `YOLO(...)`.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con otros detectores termicos de la familia YOLO en la informacion disponible. A modo de referencia estructural (no como comparacion de rendimiento, dado que las metricas del modelo aqui descrito son nulas):

| Modelo | Tarea | Dataset | Licencia | Metricas publicadas |
|---|---|---|---|---|
| `berkimren/thermal-human-uav-yolo26s-640-v1` | Deteccion de `person` en termica UAV | `berkimren/thermal-human-uav-yolo` | AGPL-3.0 | mAP@50 0,0 %, mAP@50-95 0,0 % |
| Otros detectores YOLO26S termicos | no disponible | no disponible | no disponible | no disponible |
| Detectores termicos UAV de referencia | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor declara que el entrenamiento no convergio a un detector utilizable: precision y recall son 0,0 % y mAP es 0,0 %. **No debe usarse para predicciones ni en produccion.**
- Riesgo evidente de falsos negativos: al no producir cajas utiles, un despliegue que dependa de este modelo fallaria silenciosamente en la deteccion de personas, con implicaciones criticas en escenarios de busqueda y rescate.
- Las personas en las imagenes del dataset son muy pequenas y provienen de solos siete grabaciones; existe riesgo de sesgo de dominio si se aplica a drones distintos, altitudes alternativas, condiciones meteorologicas diferentes o sensores termicos con otra calibracion.
- No se documentan sesgos demograficos porque no hay predicciones; sin embargo, la variabilidad de incendios, temperatura ambiente o superficie puede afectar la deteccion termica en general.
- Restriccion de licencia: los pesos heredan AGPL-3.0 por haberse producido con Ultralytics YOLO. El uso comercial descrito por el autor requiere licencia Enterprise de Ultralytics.
- La licencia de los datos es CC BY 4.0 y exige citar a Guettala, W., Kahloul, L., Tibermacine, A., & Sayah, A. (2022), Dataset for: Real Time Human Detection by Unmanned Aerial Vehicles, Zenodo, DOI 10.5281/zenodo.21515906.
- La particion del dataset puede contener segmentos temporales de una misma grabacion repartidos entre splits, lo que puede inflar los resultados en caso de reentrenar; el autor documenta esta limitacion.
- El repo tiene un tamano de 0,0 GB y 0 descargas: no hay evidencia de replicacion externa ni validacion comunitaria.
- No hay informacion sobre latencia ni sobre requisitos de memoria, lo que impide planificar despliegues en tiempo real sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/thermal-human-uav-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/thermal-human-uav-yolo
- DOI del dataset original: https://doi.org/10.5281/zenodo.21515906
- Entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/termal-iha-goruntusunde-insan-tespiti-yolo26s
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
