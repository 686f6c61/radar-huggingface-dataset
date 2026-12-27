# LibreYOLO/LibreYOLO26m-obb

## Resumen

LibreYOLO26m-obb es la variante de tamano medio de la familia LibreYOLO26 para deteccion de objetos orientados (OBB, *oriented object detection*), desarrollada por el proyecto LibreYOLO. Se trata de un detector en tiempo real derivado por ajuste fino del detector LibreYOLO26m sobre el conjunto DOTA-v1.0, orientado a localizar objetos con cajas delimitadoras rotadas y clasificarlos en 15 categorias (aviones, barcos, vehiculos, campos deportivos, etc.). La entrada del modelo es de 1024 x 1024 pixeles.

El modelo cuenta con 12,74 millones de parametros y 103,4 GFLOPs, y declara un mAP rotado 50:95 de 41,16 sobre la particion de validacion de DOTA-v1.0. Pertenece a una familia escalonada en cinco tamanos (n, s, m, l, xl) y cubre las tareas de deteccion, segmentacion, pose, clasificacion y OBB.

Su relevancia actual reside en que distribuye pesos bajo licencia Apache 2.0 (a diferencia de las licencias restrictivas habituales en el ecosistema YOLO), lo que facilita su uso comercial e integracion en productos, y en que se publica con pesos, metodologia documentada y notebooks de inicio rapido reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos con cajas rotadas (OBB) de la familia LibreYOLO26, con backbone HGNetv2 |
| Parametros totales | 12,74 M |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen 1024 x 1024 pixeles) |
| Tipos de cuantizacion | No disponibles datos oficiales; los pesos se distribuyen en formato PyTorch `.pt` (51,5 MB) |
| Idiomas soportados | No disponible (modelo de vision, sin modulo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (51,5 MB, SHA-256 `a6530bcb2267acf368454c24847a99f5843bf0c700aae22a65dc82ae7d2643e5`) |
| Coste computacional | 103,4 GFLOPs |
| Numero de clases | 15 clases de DOTA-v1.0 |
| Libreria | libreyolo (disponible desde LibreYOLO 1.10.0) |

## Arquitectura y entrenamiento

LibreYOLO26m-obb es un detector de cajas orientadas derivado de LibreYOLO26m. El backbone es HGNetv2, inicializado desde el checkpoint de Objects365 de D-FINE (`dfine_m_obj365.pth`), que a su vez parte de pesos de ImageNet de PaddleClas. El consiguiente proceso de entrenamiento es encadenado en cuatro etapas: (1) inicializacion del backbone, (2) entrenamiento del detector completo sobre Objects365 v2, que da lugar a LibreYOLO26m-obj365, (3) ajuste fino sobre COCO train2017, que produce LibreYOLO26m, y (4) ajuste fino especifico para deteccion orientada sobre DOTA-v1.0, que genera este modelo.

No se documentan en la informacion disponible el numero total de tokens de imagen, la composicion detallada del dataset ni el uso de tecnicas como RLHF o DPO, que no aplican a un detector de vision. Tampoco se detalla si se emplean tecnicas de atencion lineal o decodificacion especulativa. El modelo consume imagenes de 1024 x 1024 pixeles y devuelve cajas rotadas con clase asociada; la evaluacion se realiza con la metrica de mAP rotado a IoU 50:95.

## Capacidades

- Deteccion de objetos con cajas delimitadoras orientadas (rotadas), no solo axis-aligned.
- Localizacion de 15 categorias propias de DOTA-v1.0 (objetos aereos y de teledeteccion).
- Inferencia en tiempo real: 11,29 ms por imagen en una GPU NVIDIA T4, segun los datos del autor.
- Procesamiento de imagenes de alta resolucion (1024 x 1024 pixeles).
- Uso como backend de deteccion dentro de la libreria `libreyolo` (API `LibreYOLO`).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente, vision-lenguaje ni audio.
- Sin soporte multilingue declarado, al no existir componente de lenguaje.

## Casos de uso

- Analisis de teledeteccion: deteccion de aviones, barcos y vehiculos en imagenes aereas o de satelite, donde las cajas rotadas son necesarias para objetos con orientacion arbitraria y el modelo de 1024 x 1024 pixeles es adecuado para recortes de alta resolucion.
- Inventario de instalaciones deportivas: localizacion de campos de tenis, piscinas y campos de futbol en ortofotos para planificacion urbanistica o catastral, aprovechando la prediccion de orientacion de la caja.
- Monitorizacion maritima: localizacion de embarcaciones en imagenes de satelite para vigilancia costera o deteccion de actividad pesquera, con 11,29 ms por inferencia en T4 que permite procesar lotes grandes por hora.
- Control de infraestructuras lineales: reconocimiento de puentes, molinos de viento y estructuras alargadas, donde la rotacion del rectangulo reduce el area de caja y mejora la precision frente a detectores axis-aligned.
- Procesamiento por lotes en servidor con GPU de bajo consumo: despliegue en T4 o GPUs equivalentes para pipelines de analisis de imagen aerea con volumen alto, dado el coste de 103,4 GFLOPs y el bajo consumo de memoria del peso (51,5 MB).
- Integracion en sistemas de inspeccion aerea no tripulada: deteccion en tiempo real embarcada en drones con GPUs integradas, aprovechando la variante media como equilibrio entre precision (41,2 mAP rotado) y latencia.
- Ajuste fino posterior sobre datasets propios: la licencia Apache 2.0 y la disponibilidad del modelo base LibreYOLO26m permiten reentrenar sobre datos sectoriales (por ejemplo, imagenes de dron propias) y redistribuir el resultado.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre DOTA-v1.0 val (mAP rotado 50:95), junto con parametros, FLOPs y latencia en T4 medidos por el proyecto:

| Modelo | Rotated mAP 50:95 | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-obb | 37,2 | 3,50 | 23,6 | 4,14 |
| LibreYOLO26s-obb | 40,1 | 9,49 | 73,8 | 9,20 |
| LibreYOLO26m-obb | 41,2 (41,16 declarado en model-index) | 12,74 | 103,4 | 11,29 |
| LibreYOLO26l-obb | 42,0 | 32,13 | 251,7 | 19,86 |
| LibreYOLO26xl-obb | 43,3 | 55,99 | 454,3 | 32,73 |

La metrica de la model card aparece marcada como no verificada (`verified: false`) en el model-index. No se han publicado otros resultados de benchmarks (por ejemplo, comparativas con otras familias YOLO) en la informacion disponible.

## Requisitos de hardware

- Tamano del peso: 51,5 MB en `.pt`, con 12,74 M de parametros; la VRAM necesaria para inferencia con un solo lote en FP32 es del orden de cientos de megabytes, aunque este dato exacto no esta publicado.
- GPU recomendadas: NVIDIA T4 (11,29 ms por imagen segun el autor), y superiores como A100, H100, L4 o RTX 4090, dado que el coste de 103,4 GFLOPs permite latencias muy bajas en GPUs de gama media y alta.
- Cabe en GPU de consumo: si, al ser un modelo de 12,74 M de parametros y 51,5 MB de peso, es apto para GPUs de consumo como RTX 3060, RTX 4060 o superiores, aunque no hay mediciones publicadas en esas tarjetas.
- Despliegue: la ruta oficial es la libreria `libreyolo` (`pip install -U libreyolo`, clase `LibreYOLO`), con notebook de inicio rapido en Colab. No se documentan exportaciones a ONNX, TensorRT, GGUF, ni soporte en vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: 11,29 ms por imagen en NVIDIA T4 (equivalente a unas 88 imagenes por segundo antes de cuellos de botella de entrada/salida); el resto de plataformas no dispone de datos.

## Comparativa con modelos similares

| Modelo | Tamano (parametros) | Entrada | Metrica OBB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreYOLO26m-obb | 12,74 M | 1024 x 1024 | 41,2 mAP rotado (DOTA-v1.0 val) | Apache 2.0 | Hugging Face y libreria `libreyolo` |
| LibreYOLO26l-obb | 32,13 M | 1024 x 1024 | 42,0 mAP rotado | Apache 2.0 | Hugging Face y libreria `libreyolo` |
| LibreYOLO26s-obb | 9,49 M | 1024 x 1024 | 40,1 mAP rotado | Apache 2.0 | Hugging Face y libreria `libreyolo` |
| LibreYOLO26xl-obb | 55,99 M | 1024 x 1024 | 43,3 mAP rotado | Apache 2.0 | Hugging Face y libreria `libreyolo` |
| Alternativas externas (YOLOv8-OBB, YOLO11-OBB, etc.) | No disponible | No disponible | No disponible | No disponible | No disponible |

Dentro de la propia familia, el modelo medio ofrece 41,2 mAP rotado frente a 40,1 del pequeno (+1,1 puntos) y 42,0 del grande (+0,8), con un coste de 103,4 GFLOPs frente a 73,8 y 251,7. No se dispone de datos comparativos con modelos OBB de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Dominios restringidos: el modelo se ha ajustado sobre DOTA-v1.0, por lo que sus 15 clases y su comportamiento estan orientados a imagenes aereas o de teledeteccion; el rendimiento en escenas naturales o en dominios muy distintos no esta documentado.
- Metrica no verificada: el resultado de 41,16 mAP rotado consta como `verified: false` en el model-index, es decir, es un dato declarado por el autor y no auditado de forma independiente.
- Riesgo de error por orientacion: las cajas rotadas pueden sufrir ambiguedades de angulo (rotaciones de 90 grados) y duplicidades en objetos alargados o parcialmente ocluidos; no hay documentacion sobre supresion de no-maximos especifica para OBB en esta ficha.
- Sin datos de sesgo: no se publican evaluaciones de sesgo ni de rendimiento desglosado por region, sensor, altitud o clase.
- Entrada fija: la resolucion de entrada documentada es 1024 x 1024; no se indica el comportamiento con otras resoluciones ni el impacto en la precision.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero se debe conservar el aviso de licencia y los creditos de los trabajos previos recogidos en el archivo `NOTICE`.
- Reproducibilidad: la documentacion apunta a un repositorio de paper para la metodologia de evaluacion; no se detalla en esta ficha la configuracion exacta de entrenamiento (aumentos, epocas, hiperparametros).
- Sin soporte de cuantizacion publicado: no hay artefactos ONNX, TensorRT o cuantizados oficiales, lo que puede complicar el despliegue en plataformas sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26m-obb
- Repositorio GitHub de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper de LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Documentacion de LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de todos los modelos LibreYOLO26 en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo base LibreYOLO26m: https://huggingface.co/LibreYOLO/LibreYOLO26m
- Modelo previo LibreYOLO26m-obj365: https://huggingface.co/LibreYOLO/LibreYOLO26m-obj365
- Checkpoint de D-FINE de Objects365 usado para inicializar el backbone: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_m_obj365.pth
