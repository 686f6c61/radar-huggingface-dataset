# ksafiul123/halyid-bmsb-yolo11s

## Resumen

Halyid-bmsb-yolo11s es un detector de objetos basado en YOLO11s, desarrollado por MD. Safiul Karim (usuario ksafiul123), especializado en la deteccion de adultos de *Halyomorpha halys* (chinche apestosa marron marmorada, BMSB), una plaga invasora de perales. El modelo parte de los pesos preentrenados en COCO de Ultralytics `yolo11s.pt` y se ha ajustado con imagenes de dron del conjunto de datos abierto Haly.ID (subconjuntos UAV de 2021 a 2023) a una resolucion de 1280 px.

La relevancia del modelo radica en su aplicacion a la agricultura de precision: permite detectar automaticamente una plaga en imagenes aereas de huertos, lo que facilita el seguimiento temprano y la reduccion de pesticidas. El repositorio pesa 0,1 GB e incluye pesos en PyTorch (.pt) y una exportacion ONNX estatica de 1280x1280. No es un modelo de lenguaje, sino un detector visual especifico de un unico objeto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics), red convolucional de deteccion de objetos en una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP32 (PyTorch .pt), ONNX, TensorRT FP16 (.engine) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt), ONNX, TensorRT (.engine) |

## Arquitectura y entrenamiento

El modelo es una red YOLO11s de Ultralytics, una arquitectura de deteccion de objetos en una sola etapa basada en convoluciones, con un backbone y una cabeza de deteccion que predicen cajas delimitadoras y clases directamente. Se parte de los pesos preentrenados en COCO (`yolo11s.pt`) y se realiza un ajuste fino sobre el conjunto Haly.ID.

Los datos de entrenamiento son los subconjuntos UAV de 2021, 2022 y 2023 del dataset Haly.ID, con divisiones oficiales 70/20/10 con semilla 42 e imagenes reducidas a 2048 px en el lado mayor. El entrenamiento se realizo durante un maximo de 100 epocas con paciencia de parada temprana de 25, tamano de lote 8, programacion de tasa de aprendizaje coseno y en una GPU Tesla T4 de Google Colab. No se menciona el uso de tecnicas como RLHF o DPO, que no aplican a un detector visual.

## Capacidades

- Deteccion de adultos de *Halyomorpha halys* (BMSB) en imagenes aereas de huertos de perales.
- Localizacion mediante cajas delimitadoras con puntuacion de confianza.
- Inferencia sobre imagenes de dron a 1280 px de resolucion.
- Exportacion a multiples formatos: PyTorch (.pt), ONNX estatico 1280x1280 y TensorRT FP16.
- Integracion con la libreria Ultralytics para entrenamiento, validacion y prediccion.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, por tratarse de un modelo de vision especializado.

## Casos de uso

- Monitorizacion de plagas en huertos de perales: el modelo procesa imagenes capturadas por dron y localiza individuos de BMSB para elaborar mapas de infestacion por parcela.
- Agricultura de precision y tratamiento dirigido: al identificar focos concretos de la plaga, permite aplicar pesticidas solo en las zonas afectadas, reduciendo el volumen de producto y el coste.
- Seguimiento temporal de la evolucion de la plaga: al comparar detecciones entre campanas (2021, 2022, 2023), se pueden analizar tendencias estacionales y evaluar la eficacia de medidas de control.
- Sistemas de alerta temprana: integrado en un pipeline que procesa vuelos periodicos, el modelo puede disparar avisos cuando la densidad de detecciones supera un umbral definido.
- Investigacion agronomica: sirve como linea base para estudios de distribucion espacial de BMSB y para comparar con otros metodos de muestreo manual.
- Automatizacion en plataformas embarcadas: la exportacion ONNX y TensorRT permite desplegar el detector en estaciones de procesamiento en campo o en servidores con GPU para analisis casi en tiempo real (13,1 ms por imagen en TensorRT FP16 sobre Tesla T4).
- Generacion de datasets etiquetados: las detecciones con alta confianza pueden usarse como preetiquetado para acelerar la anotacion de nuevas imagenes.

## Benchmarks y rendimiento

Resultados en el conjunto de test reservado:

| Subconjunto | Imagenes de test | Precision | Recall | mAP50 | mAP50-95 |
|---|---:|---:|---:|---:|---:|
| all | 124 | 0,766 | 0,634 | 0,697 | 0,367 |
| uav-2021 | 65 | 0,842 | 0,755 | 0,820 | 0,523 |
| uav-2022 | 41 | 0,836 | 0,696 | 0,736 | 0,312 |
| uav-2023 | 18 | 0,436 | 0,518 | 0,379 | 0,197 |

Rendimiento por formato de exportacion (conjunto de test, Tesla T4):

| Formato | Tamano (MB) | mAP50 | mAP50-95 | Inferencia (ms/imagen) |
|---|---:|---:|---:|---:|
| PyTorch .pt (FP32) | 19,3 | 0,6974 | 0,3671 | 27,6 |
| ONNX | 38,4 | 0,7052 | 0,3715 | 1210,2 |
| TensorRT .engine (FP16) | 316,1 | 0,7039 | 0,3647 | 13,1 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un modelo YOLO11s de 19,3 MB en FP32, el consumo es bajo y cabe en GPU consumer.
- GPU recomendadas: Tesla T4 (usada en el entrenamiento y las mediciones), cualquier GPU NVIDIA con soporte CUDA; TensorRT FP16 ofrece 13,1 ms por imagen en T4.
- Cabe en GPU consumer: si, al tratarse de un modelo pequeno (19,3 MB en .pt); no se especifican modelos concretos de consumer GPU.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, OpenCV DNN, TensorRT.
- Latencia y throughput: 27,6 ms/imagen en PyTorch FP32, 13,1 ms/imagen en TensorRT FP16 y 1210,2 ms/imagen en ONNX sobre Tesla T4 (el valor de ONNX es anormalmente alto y probablemente refleje una configuracion sin optimizar).

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el modelo deriva de `yolo11s.pt` de Ultralytics, pero no se dispone de metricas de otros detectores especializados en BMSB para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Los insectos ocupan solo unos pocos pixeles; los individuos pequenos o parcialmente ocultos se pierden (recall de 0,63).
- La precision varia segun la temporada: el subconjunto de 2023 obtiene mAP50 de 0,379 frente a 0,820 en 2021, y su test es muy pequeno (18 imagenes), por lo que la cifra es incierta.
- No validado fuera de este huerto, configuracion de camara o region; el rendimiento en otros entornos no esta garantizado.
- Licencia AGPL-3.0 (heredada de Ultralytics YOLO): impone obligaciones de copyleft que pueden afectar al uso comercial en productos propietarios; conviene revisar las implicaciones antes de integrarlo en produccion.
- Riesgo de falsos positivos y negativos en condiciones de iluminacion, oclusion o resolucion distintas a las de entrenamiento.
- El modelo detecta una unica clase (BMSB adulto) y no esta disenado para otras plagas ni para estadios juveniles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ksafiul123/halyid-bmsb-yolo11s
- Demo en vivo: https://huggingface.co/spaces/ksafiul123/bmsb-stink-bug-detector
- Codigo y resultados completos: https://github.com/ksafiul123/halyid-bmsb-yolo
- Dataset Haly.ID (Zenodo): https://doi.org/10.5281/zenodo.20431348
