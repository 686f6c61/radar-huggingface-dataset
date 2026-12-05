# kenantabak/yolo26s-uav-aerial-vehicle-detection-tr

## Resumen

`yolo26s-uav-aerial-vehicle-detection-tr` es un modelo de deteccion de objetos basado en la arquitectura YOLO26S de Ultralytics, ajustado por Kenan Tabak dentro de la plataforma turca EVREN (SSYZ) para detectar dos clases de vehiculos —`Car` y `Truck`— en imagenes aereas capturadas desde dron o vista cenital. El modelo parte de los pesos preentrenados de YOLO26S y se ha reentrenado sobre un conjunto de 1.403 imagenes con 6.639 cajas delimitadoras, etiquetado como Grade A por la propia plataforma.

El objetivo es cubrir tareas de monitorizacion de trafico aereo no tripulado, vigilancia de intersecciones y conteo de vehiculos pesados en imagenes de alta altitud, donde los objetos son pequenos y aparecen con rotaciones arbitrarias. Para ello el autor aplica aumentacion especifica para vista cenital (volteos horizontal y vertical, rotaciones de hasta 15 grados) y desactiva el borrado aleatorio (`erasing=0.0`) para no eliminar vehiculos pequenos durante el entrenamiento.

Es relevante por su caracter de modelo de nicho: cubre un caso de uso muy concreto (deteccion aerea de vehiculos en dos clases) con un tamano reducido (19,4 MB de pesos) y una licencia permisiva CC BY 4.0, lo que facilita su integracion en pipelines de vision por computador sin las restricciones de AGPL que afectan al framework Ultralytics subyacente. La model card esta redactada en turco e ingles y el modelo se distribuye con pesos `.pt` compatibles con la libreria `ultralytics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (detector de una etapa, familia Ultralytics YOLO26) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 640x640) |
| Tipos de cuantizacion | no disponible (pesos `.pt`; compatible con exportacion a ONNX segun tags) |
| Idiomas soportados | tr, en (etiquetas de clase y documentacion) |
| Licencia | CC BY 4.0 (framework Ultralytics bajo AGPL-3.0) |
| Formato de pesos | `.pt` (PyTorch/Ultralytics); tag ONNX en el repositorio |
| Tamano del repositorio | 0,1 GB |
| Tamano de pesos declarado | 19,4 MB |
| Resolucion de entrada | 640x640 |
| Clases | 2 (`Car`, `Truck`) |
| Epocas de entrenamiento | 60 |
| Dataset | Hava Goruntusunden Arac Tespiti (2 Sinif), 1.403 imagenes / 6.639 BBox |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S, un detector de objetos de una sola etapa de la familia Ultralytics, sucesora de YOLO11. Se trata de una red convolucional con cabeza de deteccion densa que predice cajas y clases directamente sobre una rejilla multiescala, optimizada para inferencia en tiempo real. El prefijo `s` indica la variante "small" de la familia, con un equilibrio entre precision y coste computacional adecuado para despliegue en GPU de gama media o incluso en dispositivos de borde.

El ajuste se realizo sobre el dataset "Hava Goruntusunden Arac Tespiti (2 Sinif)" de la plataforma EVREN, con 1.403 imagenes y 6.639 cajas anotadas para las clases `Car` y `Truck`. El autor aplica una aumentacion adaptada a vista aerea: `fliplr=0.5`, `flipud=0.5`, `degrees=15.0` y `erasing=0.0`. La desactivacion del borrado aleatorio es una decision tecnica relevante, ya que en imagenes aereas los vehiculos ocupan pocos pixeles y el recorte aleatorio podria eliminar instancias positivas del entrenamiento. El entrenamiento se ejecuto durante 60 epocas con un coste declarado de 0,99 CR (0,099 horas). No se especifica en la informacion disponible el numero de tokens ni la composicion detallada del dataset mas alla del recuento de imagenes y cajas.

## Capacidades

- Deteccion de objetos en imagenes aereas y de dron para dos clases: `Car` y `Truck`.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por clase.
- Robustez a rotaciones y orientaciones arbitrarias gracias a la aumentacion con volteos y rotaciones de hasta 15 grados.
- Conservacion de objetos pequenos (vehiculos a alta altitud) al no aplicar borrado aleatorio durante el entrenamiento.
- Inferencia en tiempo real con entrada de 640x640, adecuada para procesamiento de video o lotes de imagenes.
- Compatibilidad con el ecosistema Ultralytics (`YOLO(...).predict(...)`) y exportacion a ONNX segun los tags del repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales mas alla de la vision: es un detector puro.

## Casos de uso

- Monitorizacion de trafico aereo con drones: el modelo permite contar y localizar coches y camiones en fotogramas capturados por UAV, con la ventaja de que la aumentacion con volteos y rotaciones lo hace robusto a la orientacion variable de la camara respecto al suelo.
- Vigilancia de intersecciones y carreteras: sobre imagenes cenitales de camaras elevadas o satelite, el modelo distingue entre turismos y vehiculos pesados, util para analisis de flujo y planificacion urbana.
- Conteo de vehiculos pesados en infraestructuras: la clase `Truck` permite estimar la carga de trafico de mercancias en accesos a puertos, poligonos o autopistas, aunque con menor fiabilidad que la clase `Car` (mAP@50 del 73,51 % frente al 90,98 %).
- Analisis de ocupacion de aparcamientos aereos: la deteccion de `Car` con alta precision (95,20 %) facilita estimar plazas ocupadas en parkings vistos desde dron.
- Procesamiento por lotes de imagenes historicas de dron: al ser un modelo ligero (19,4 MB) y compatible con ONNX, puede integrarse en pipelines de inferencia por lotes en CPU/GPU para clasificar y anotar grandes volumenes de imagenes aereas.
- Prototipado rapido en investigacion de vision aerea: sirve como linea base reproducible (60 epocas, hiperparametros documentados) para comparar tecnicas de aumentacion o arquitecturas en tareas de deteccion de vehiculos desde UAV.
- Integracion en sistemas de alerta temprana sobre imagenes de satelite o dron de bajo coste, siempre que el dominio de las imagenes se parezca al del dataset de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| mAP@50 (%) | 82,21 |
| mAP@50-95 (%) | 49,89 |
| Precision (%) | 76,89 |
| Recall (%) | 77,11 |
| F1 (%) | 75,55 |
| Mejor epoca | 60/60 |

Rendimiento por clase:

| Clase | mAP@50 (%) | Precision (%) | Recall (%) | F1 (%) |
|---|---|---|---|---|
| `Car` | 90,98 | 95,20 | 75,25 | 84,06 |
| `Truck` | 73,51 | 59,04 | 77,57 | 67,05 |

No se han publicado en la informacion disponible comparaciones con otros modelos sobre el mismo dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de pesos (19,4 MB) y la resolucion 640x640, el modelo cabe holgadamente en GPUs consumer de 4-6 GB.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien A100/H100 para despliegues de alto throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna; tambien es viable en CPU para inferencia por lotes no critica en latencia.
- Opciones de despliegue: Ultralytics (nativo, `.pt`), exportacion a ONNX (tag del repositorio), TensorRT, OpenVINO y otros runtimes compatibles con ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kenantabak/yolo26s-uav-aerial-vehicle-detection-tr` | no disponible (pesos 19,4 MB) | 640x640 | mAP@50 82,21 % (2 clases, dataset propio) | CC BY 4.0 (framework AGPL-3.0) | Hugging Face |
| YOLO26S preentrenado (Ultralytics) | no disponible | 640x640 | no comparable (COCO, 80 clases) | AGPL-3.0 | Ultralytics |
| YOLO11S (Ultralytics) | no disponible | 640x640 | no comparable (COCO, 80 clases) | AGPL-3.0 | Ultralytics |
| YOLOv8S (Ultralytics) | no disponible | 640x640 | no comparable (COCO, 80 clases) | AGPL-3.0 | Ultralytics |

No se dispone de datos de benchmarks comparables sobre el mismo dataset aereo de dos clases en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo detecta dos clases (`Car` y `Truck`); no reconoce otros tipos de vehiculos, personas ni objetos.
- El rendimiento en `Truck` es notablemente inferior al de `Car` (mAP@50 73,51 % frente a 90,98 %; precision 59,04 %), lo que puede generar falsos positivos en esa clase.
- Entrenado sobre un dataset pequeno (1.403 imagenes), lo que limita la generalizacion a dominios visuales distintos (otra altitud, iluminacion, sensores o regiones geograficas).
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- Riesgo de alucinacion en el sentido de detecciones espurias en imagenes fuera de distribucion (texturas, sombras o estructuras que se parezcan a vehiculos).
- Licencia CC BY 4.0 para los pesos, pero el framework Ultralytics subyacente es AGPL-3.0: el uso comercial del pipeline completo puede requerir licencia comercial de Ultralytics.
- Documentacion principalmente en turco; las etiquetas de clase y la model card estan en turco e ingles.
- No se especifican sesgos demograficos ni geograficos mas alla del origen del dataset (Turquia), lo que puede introducir sesgo hacia tipos de vehiculos y entornos de esa region.
- No apto para tareas de texto, razonamiento, codigo o agentes: es exclusivamente un detector de objetos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenantabak/yolo26s-uav-aerial-vehicle-detection-tr
- Pagina del modelo en EVREN: https://evren.ssyz.org.tr/models/u19979974710e/hava-ve-iha-goruntulerinden-otomobil-ve-kamyon-tespiti-2-sinif
- Dataset en EVREN: https://evren.ssyz.org.tr/datasets/u19979974710e/hava-goruntusunden-arac-tespiti-2-sinif
- Perfil del autor en EVREN: https://evren.ssyz.org.tr/users/u19979974710e
- Catalogo de datasets de vision por computador turcos: https://huggingface.co/datasets/kenantabak/evren-turkish-computer-vision-316-datasets
- Framework Ultralytics: https://github.com/ultralytics/ultralytics
