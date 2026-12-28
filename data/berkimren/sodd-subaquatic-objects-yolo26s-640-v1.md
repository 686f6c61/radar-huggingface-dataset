# berkimren/sodd-subaquatic-objects-yolo26s-640-v1

## Resumen

sodd-subaquatic-objects-yolo26s-640-v1 es un detector de objetos basado en Ultralytics YOLO26S, entrenado a partir de pesos preentrenados en COCO y ajustado a 640 px durante un maximo de 100 epocas en una unica GPU. Lo publica el usuario de Hugging Face berkimren y esta especializado en la deteccion de objetos en instalaciones subacuaticas (SODD, BlueROV2), con seis clases: pipe_type2, red_fin, net, propeller, qr_codes y pipe. El problema que resuelve es la localizacion fiable de elementos de infraestructura submarina en imagenes captadas por vehiculos ROV en entornos de piscina.

El modelo se apoya en el dataset berkimren/sodd-subaquatic-objects-yolo (CC BY 4.0, derivado del SODD original con DOI 10.5281/zenodo.10230328). El autor aplica una correccion de fuga de datos respecto al split original: conserva solo los fotogramas originales y reparte 1.992 fotogramas y 2.883 cajas en un nuevo split de 1.432/280/280 por bloques consecutivos de 40 fotogramas. Los resultados declarados son muy altos en validacion, con un mAP@50 del 98,4 % y un mAP@50-95 del 80,1 %.

Es relevante para desarrolladores de robotica marina y vision subacuatica porque ofrece un punto de partida listo para usar con la libreria Ultralytics, con metricas desglosadas por clase y una infraestructura de entrenamiento documentada. No obstante, las limitaciones son importantes: el entrenamiento se realizo en una unica piscina interior, con marca de fecha en las imagenes y sin datos de generalizacion a mar abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics YOLO, deteccion de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no especificado; el ejemplo de uso descarga best.pt (formato Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, una red de deteccion de objetos de una sola etapa que predice cajas delimitadoras y clases directamente sobre la imagen. Se parte de pesos preentrenados en COCO y se realiza un ajuste fino supervisado a resolucion de 640 px durante hasta 100 epocas en una sola GPU. No se indica el numero de parametros, el numero de tokens de imagen ni detalles de la funcion de perdida en la informacion disponible.

Los datos de entrenamiento proceden del dataset SODD adaptado a formato YOLO, con 1.992 fotogramas y 2.883 cajas etiquetadas en seis clases: propulsor (319), tuberia tipo 2 (282), aleta roja (224), red (389), codigos QR (665) y tuberia (1.004). El autor documenta un problema de fuga en el split original: 1.176 fotogramas tenian copia aumentada y las copias de 403 fotogramas caian en particiones distintas. Para evitarlo, se descartaron las copias aumentadas y se genero un nuevo split a partir de bloques consecutivos de 40 fotogramas en orden temporal de video, con 1.432 fotogramas de entrenamiento, 280 de validacion y 280 de prueba. Todo el material se grabo en una piscina cubierta y las imagenes llevan marca de fecha.

## Capacidades

- Deteccion de objetos en imagenes subacuaticas en seis clases concretas: pipe_type2, red_fin, net, propeller, qr_codes y pipe.
- Localizacion de cajas delimitadoras con precision y recall altos en validacion (95,8 % y 94,5 % globales).
- Inferencia a 640 px con la API de Ultralytics, compatible con `model.predict("image.jpg", imgsz=640)`.
- No dispone de capacidades de generacion de texto, razonamiento simbolico, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No dispone de modos de razonamiento multi-paso ni de agentes.
- No tiene capacidades multilingues ni de vision generativa: solo vision para deteccion.
- No incorpora modo de pensamiento (etiquetas think) ni capacidades de audio.

## Casos de uso

- Inspeccion de infraestructura subacuatica en piscina: el modelo detecta tuberias, propulsores y redes con mAP@50 del 96-99 % por clase, lo que permite automatizar la revision de instalaciones de entrenamiento de ROV antes de pasar a mar abierto.
- Automatizacion de inventario en un BlueROV2: integrando best.pt en la carga de la libreria Ultralytics, el ROV puede etiquetar cada fotograma en tiempo de ejecucion y registrar la posicion de cada objeto para generar un mapa de la instalacion.
- Deteccion de codigos QR en estructuras sumergidas: la clase qr_codes, con un AP@50 del 96,8 % y 665 cajas en entrenamiento, permite localizar marcas de referencia para calibracion o identificacion de componentes.
- Control de calidad de redes y aparejos: la clase net (AP@50 98,5 %, 389 cajas) y red_fin (99,0 %, 224 cajas) permiten detectar elementos de pesca o enganches en las inmediaciones de maquinaria sumergida.
- Monitorizacion de propulsores: la clase propeller (98,3 % AP@50) permite inspeccionar visualmente las helices de un ROV o de bombas sumergidas y detectar su presencia y ubicacion en el fotograma.
- Linea base para nuevos entrenamientos: al ser un ajuste fino desde COCO con un pipeline documentado y un split corregido sin fuga, sirve como referencia reproducible para proyectos de deteccion subacuatica que quieran reentrenar sobre datos propios.
- Sistema de alertas en tiempo real embarcado: por el tamano reducido de YOLO26S y la resolucion 640 px es viable ejecutar inferencia en un equipo ligero junto al ROV, siempre que se disponga de licencia compatible.

## Benchmarks y rendimiento

Resultados declarados por el autor en validacion sobre el dataset SODD (BlueROV2, 6 clases). Las metricas no estan verificadas de forma independiente (`verified: false` en el model-index).

| Metrica | Box |
|---|---|
| mAP@50 | 0,9836 (98,4 %) |
| mAP@50-95 | 0,80143 (80,1 %) |
| Precision | 95,8 % |
| Recall | 94,5 % |

Desglose por clase (AP@50 / Precision / Recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| pipe_type2 | 99,1 % | 96,3 % | 97,9 % |
| red_fin | 99,0 % | 91,8 % | 96,9 % |
| net | 98,5 % | 93,0 % | 96,6 % |
| propeller | 98,3 % | 93,9 % | 95,5 % |
| qr_codes | 96,8 % | 94,9 % | 93,6 % |
| pipe | 96,6 % | 98,6 % | 90,8 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un modelo de la familia YOLO26S a 640 px se espera un consumo bajo, pero no se han publicado cifras en la informacion disponible.
- GPU recomendadas: el entrenamiento se realizo en una unica GPU (modelo no especificado). No se indican modelos concretos.
- Cabe en GPU de consumo: si, es un modelo de deteccion de tamano S pensado para inferencia ligera; no se especifica que tarjetas concretas.
- Opciones de despliegue: libreria Ultralytics; el ejemplo descarga best.pt con `hf_hub_download`. No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni despliegue con vLLM, llama.cpp, Ollama o TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia generica de categoria, este modelo compite con otros detectores de una etapa como YOLOv8s, YOLO11s o versiones de YOLO26 de distintos tamanos, pero no se han facilitado cifras de parametros, contexto ni rendimiento de esas alternativas en esta ficha.

| Modelo | Parametros | Contexto | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sodd-subaquatic-objects-yolo26s-640-v1 | no disponible | no aplica | 98,4 % (SODD validacion) | AGPL-3.0 | Hugging Face |
| Alternativas YOLO26 / YOLOv8 / YOLO11 | no disponible | no aplica | no disponible | AGPL-3.0 / Enterprise | no disponible |

## Limitaciones y advertencias

- Sesgos y dominio: todos los datos se grabaron en una unica piscina interior, con marca de fecha en las imagenes. El rendimiento en mar abierto, con turbidez, visibilidad variable, corrientes o iluminacion cambiante, es desconocido y podria degradarse de forma significativa.
- Tamano del dataset limitado: 1.992 fotogramas y 2.883 cajas en seis clases, con desbalance (pipe tiene 1.004 cajas frente a 224 de red_fin). La clase pipe es ademas la de menor recall (90,8 %).
- Riesgo de alucinacion y falsos positivos: propio de los detectores de una etapa; no se han publicado tasas de falsos positivos en datos fuera de dominio.
- Overfitting potencial al dominio: las metricas de validacion son muy altas y el split, aunque corregido frente a fuga por aumentacion, se realizo por bloques temporales de 40 fotogramas, lo que puede seguir compartiendo escenas entre particiones.
- Metricas no verificadas: el model-index marca `verified: false` en mAP@50 y mAP@50-95.
- Restriccion de licencia: los pesos son AGPL-3.0 por haberse producido con Ultralytics YOLO. El uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen atribucion a los autores del SODD.
- Sin informacion de cuantizacion ni exportaciones: no se documentan formatos cuantizados ni limites de latencia, lo que dificulta planificar despliegues en hardware embarcado.
- No aplica a tareas de lenguaje: no genera texto ni admite capacidades de razonamiento o agentes.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/berkimren/sodd-subaquatic-objects-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/sodd-subaquatic-objects-yolo
- DOI del dataset SODD original: https://doi.org/10.5281/zenodo.10230328
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/sualti-tesislerinde-nesne-tespiti-sodd-bluero-yolo26s
