# berkimren/lentil-weeds-drone-yolo26s-1280-v1

## Resumen

lentil-weeds-drone-yolo26s-1280-v1 es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, entrenado por el usuario berkimren para identificar cultivos de lenteja y malas hierbas en imagenes aereas capturadas con dron. El modelo distingue cuatro clases codificadas con nomenclatura EPPO: AMBEL (Ambrosia artemisiifolia, ambrosia), LENCU (Lens culinaris, lenteja), POLAV (Polygonum aviculare, correhuela o hierba de los caminos) y POLPE (Polygonum persicaria, pimienta de agua).

Se trata de un baseline de la familia YOLO26, entrenado a partir de pesos preentrenados en COCO, con resolucion de entrada de 1280 px y 200 epocas configuradas (detencion temprana en la epoca 163, mejor resultado en la 83). El modelo resuelve un problema de agricultura de precision: la deteccion automatica de malas hierbas en parcelas de lenteja a partir de imagenes de UAV, lo que permite mapear la infestacion y dirigir tratamientos localizados.

Su relevancia radica en que demuestra la aplicabilidad de detectores YOLO de ultima generacion a tareas agronomicas con resolucion alta, si bien las metricas deben interpretarse con cautela porque el conjunto de validacion tiene solo 45 imagenes y el conjunto de entrenamiento incluye copias aumentadas de Roboflow.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, familia YOLO26, un solo escenario, deteccion de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 1280 px) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch .pt; cuantizacion no documentada) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (.pt), archivo `best.pt` |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26S de Ultralytics, una red convolucional de una sola etapa (single-stage) disenada para deteccion de objetos en tiempo real. Se inicializo desde pesos preentrenados en COCO y se ajusto fino (fine-tuning) sobre el conjunto de datos de malas hierbas en lenteja. La resolucion de entrenamiento e inferencia es de 1280 px, superior a la habitual de 640 px, para capturar objetos pequenos en imagenes aereas de 2048x2048.

El entrenamiento se realizo durante 200 epocas configuradas, con detencion temprana en la epoca 163 (mejor resultado en la 83), en una sola GPU. El conjunto de datos es el "Ragweed (Ambrosia artemisiifolia) image datasets from central Chile for YOLO detection (four-class drone dataset)", con licencia CC BY 4.0 y DOI 10.5281/zenodo.23082720, de Leon Gutierrez et al. (2026). La division original se mantuvo: 1.780 imagenes de entrenamiento, 45 de validacion y 44 de test, con unas 130.000 cajas anotadas. Las imagenes de entrenamiento incluyen copias aumentadas de Roboflow. El modelo se preparo y entreno en la plataforma EVREN.

## Capacidades

- Deteccion de objetos en imagenes aereas de dron con cuatro clases: AMBEL, LENCU, POLAV y POLPE.
- Localizacion con cajas delimitadoras (bounding boxes) y puntuacion de confianza por clase.
- Inferencia a resolucion de 1280 px, adecuada para objetos pequenos en escenas de campo.
- Integracion directa con la libreria Ultralytics (`YOLO(...).predict(...)`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Mapeo de infestacion de malas hierbas en parcelas de lenteja: procesar ortomosaicos o fotogramas de dron para generar mapas de calor de presencia de AMBEL, POLAV y POLPE, permitiendo dirigir herbicidas solo a las zonas afectadas.
- Agricultura de precision con pulverizacion variable: integrar las detecciones en sistemas de aplicacion variable (VRA) para reducir el volumen de herbicida y el coste por hectarea.
- Monitorizacion fenologica del cultivo: contar y localizar plantas de lenteja (LENCU) para estimar densidad de siembra, emergencia y cobertura.
- Seguimiento temporal de parcelas: comparar detecciones entre vuelos sucesivos para evaluar la eficacia de tratamientos y la evolucion de la infestacion.
- Investigacion agronomica: cuantificar la presion de malas hierbas en ensayos de campo con conteos automaticos y reproducibles.
- Sistemas de alerta temprana: detectar la aparicion de ambrosia (AMBEL), especie alergenica e invasora, antes de que se expanda en la parcela.
- Integracion en pipelines de vision con Ultralytics: cargar `best.pt` mediante `hf_hub_download` y ejecutar inferencia por lotes sobre imagenes de dron con `imgsz=1280`.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados por un tercero) sobre el conjunto de validacion del dataset de dron de cuatro clases:

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 0,82905 (82,9 %) |
| mAP@50-95 (box) | 0,48817 (48,8 %) |
| Precision | 79,3 % |
| Recall | 78,5 % |

Desglose por clase (AP@50, precision, recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| LENCU | 89,7 % | 81,3 % | 89,6 % |
| AMBEL | 89,2 % | 80,0 % | 84,1 % |
| POLPE | 84,7 % | 82,3 % | 84,1 % |
| POLAV | 61,3 % | 76,3 % | 49,2 % |

La clase mas debil es POLAV (AP@50 de 61,3 % y recall de 49,2 %). El autor advierte que el conjunto de validacion tiene solo 45 imagenes y que el de entrenamiento contiene copias aumentadas de Roboflow, por lo que los resultados deben leerse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un YOLO de tamano S a 1280 px se situa tipicamente en el rango de 1 a 4 GB segun lote y precision, pero el autor no publica cifras.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizo en una sola GPU de la plataforma EVREN, sin detallar el modelo.
- Compatibilidad con GPU de consumo: por el tamano de la familia YOLO26S, es esperable que quepa en GPUs de consumo (por ejemplo, RTX 3060, RTX 4060, RTX 4090), aunque no hay datos confirmados en la informacion disponible.
- Opciones de despliegue: inferencia con la libreria Ultralytics en Python; exportacion a otros formatos (ONNX, TensorRT, etc.) no documentada en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de deteccion de malas hierbas en lenteja o en cultivos con dron. Como referencia de categoria, este modelo pertenece a la familia YOLO26S de Ultralytics, pero no se dispone de datos de otros detectores comparables (por ejemplo, versiones YOLOv8/YOLO11 o modelos especializados en agricultura) en la informacion proporcionada.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lentil-weeds-drone-yolo26s-1280-v1 | no disponible | imagen 1280 px | mAP@50 82,9 % (validacion propia, 45 imagenes) | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Conjunto de validacion muy pequeno (45 imagenes): las metricas tienen alta varianza y pueden no generalizar a otras parcelas, camaras, alturas de vuelo o condiciones de iluminacion.
- El conjunto de entrenamiento incluye copias aumentadas de Roboflow, lo que puede inflar las metricas y reducir la validez de la evaluacion.
- Clase POLAV debil (AP@50 61,3 %, recall 49,2 %): riesgo elevado de falsos negativos en Polygonum aviculare.
- Sesgos conocidos: el dataset procede del centro de Chile, por lo que el rendimiento puede degradarse en otras regiones, suelos, especies acompanantes o fenologias distintas.
- Riesgo de alucinacion en deteccion: falsos positivos y falsos negativos en escenas con solapamiento, oclusion o malas hierbas de aspecto similar.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO26: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0: es obligatorio citar a los autores del dataset (Leon Gutierrez et al., 2026, DOI 10.5281/zenodo.23082720).
- Sin informacion sobre cuantizacion, latencia ni requisitos de hardware verificados; cualquier despliegue en produccion debe validarse con datos propios.
- Modelo sin capacidades linguisticas ni multimodales: solo deteccion de objetos en imagen.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/lentil-weeds-drone-yolo26s-1280-v1
- Dataset (Zenodo): https://doi.org/10.5281/zenodo.23082720
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/lentil-weeds-drone-yolo26s-1280-v1
- Ultralytics (libreria): https://github.com/ultralytics/ultralytics
