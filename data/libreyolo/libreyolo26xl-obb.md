# LibreYOLO/LibreYOLO26xl-obb

## Resumen

LibreYOLO26xl-obb es la variante extra large del detector LibreYOLO26 orientada a deteccion de objetos con cajas giradas (oriented object detection, OBB), desarrollada por el proyecto LibreYOLO. Resuelve la localizacion de objetos con orientacion arbitraria mediante rectangulos rotados en lugar de cajas alineadas a los ejes, lo que es imprescindible en imagenes aereas o remotas donde los objetos aparecen a cualquier angulo.

El modelo parte de LibreYOLO26xl y se ha afinado sobre DOTA-v1.0 con 15 clases, con entrada de 1024 x 1024 pixeles. Es relevante ahora porque alcanza un rotated mAP 50:95 de 43,3 con 55,99 millones de parametros y 454,3 GFLOPs, publicado bajo licencia Apache 2.0, lo que facilita su uso comercial y su despliegue en pipelines de percepcion en tiempo real. El repositorio ocupa 0,2 GB e incluye pesos en formato .pt (225,3 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO con backbone HGNetv2 y cabecera de deteccion orientada (OBB) |
| Parametros totales | 55,99 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo visual, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos publicados en .pt de precision completa) |
| Idiomas soportados | No disponible (procesa imagenes, sin etiquetas de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | .pt (PyTorch) |
| Entrada | 1024 x 1024 pixeles |
| Clases | 15 clases de DOTA-v1.0 |
| FLOPs | 454,3 GFLOPs |
| Latencia (T4) | 32,73 ms |
| Tarea | object-detection (oriented-object-detection / OBB) |
| Libreria | libreyolo |

## Arquitectura y entrenamiento

El modelo sigue la familia LibreYOLO26 de deteccion en tiempo real, con un backbone HGNetv2 y una cabeza de prediccion adaptada a cajas orientadas. El entrenamiento se escalono en cuatro etapas: el backbone parte del checkpoint de D-FINE entrenado en Objects365 (dfine_x_obj365.pth, a su vez derivado de pesos ImageNet de PaddleClas); el detector completo se entreno en Objects365 v2 (LibreYOLO26xl-obj365); despues se afino en COCO train2017 (LibreYOLO26xl); y finalmente se afino para deteccion orientada sobre DOTA-v1.0 para producir esta version.

La informacion disponible no detalla tecnicas como decodificacion especulativa, atencion lineal ni otros componentes internos mas alla de la arquitectura YOLO y el backbone HGNetv2. Tampoco se especifica el numero de tokens o muestras de imagen vistas en cada etapa, ni si se emplearon tecnicas de RLHF/DPO (no aplicables al tratarse de deteccion).

## Capacidades

- Deteccion de objetos con cajas giradas (rectangulos rotados) en lugar de cajas alineadas a ejes.
- Identificacion de 15 clases del dataset DOTA-v1.0 (clases tipicas de imagen aerea: aviones, barcos, vehiculos, puentes, etc.).
- Procesamiento de imagenes de 1024 x 1024 pixeles.
- Inferencia rapida con latencia medida de 32,73 ms en GPU T4.
- Uso mediante la liberia libreyolo (a partir de la version 1.10.0) con API Python sencilla.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step ni vision general fuera de la deteccion.

## Casos de uso

- Analisis de imagenes de satelite: el modelo detecta objetos con orientacion arbitraria, lo que permite localizar barcos, aviones o vehiculos en ortofotos donde las cajas alineadas a ejes serian imprecisas.
- Vigilancia maritima y inspeccion portuaria: la prediccion de rectangulos rotados con 15 clases de DOTA facilita el conteo y seguimiento de embarcaciones en imagenes de 1024 x 1024.
- Cartografia y SIG: extraccion de edificios, puentes y vias en imagen aerea para actualizar mapas vectoriales gracias a la informacion de angulo que aporta OBB.
- Monitorizacion agricola: identificacion de parcelas, invernaderos o estructuras con orientacion variable a partir de vuelos de dron.
- Control de calidad industrial con imagenes de camara en alta resolucion: la latencia de ~32,73 ms en T4 permite procesar flujos cercanos a tiempo real para deteccion de piezas y defectos orientados.
- Investigacion en vision por computador: como punto de partida afinable con Apache 2.0 para nuevas clases o datasets OBB, aprovechando el checkpoint base LibreYOLO26xl.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (dataset DOTA-v1.0 val, metrica rotated mAP 50:95, no verificado):

| Modelo | Rotated mAP 50:95 | Parametros (M) | FLOPs (G) | Latencia T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-obb | 37,2 | 3,50 | 23,6 | 4,14 |
| LibreYOLO26s-obb | 40,1 | 9,49 | 73,8 | 9,20 |
| LibreYOLO26m-obb | 41,2 | 12,74 | 103,4 | 11,29 |
| LibreYOLO26l-obb | 42,0 | 32,13 | 251,7 | 19,86 |
| LibreYOLO26xl-obb | 43,3 | 55,99 | 454,3 | 32,73 |

Comparado con la variante l, gana 1,3 puntos de rotated mAP a cambio de casi duplicar parametros (de 32,13 M a 55,99 M) y aumentar la latencia en T4 de 19,86 ms a 32,73 ms.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentacion proporcionada; con 55,99 M de parametros y 1024 x 1024 de entrada, cabe en GPU de gama media-alta consumer.
- GPU recomendadas: la medicion publicada corresponde a una NVIDIA T4 (32,73 ms). Se espera mejor velocidad en GPUs mas modernas, pero no hay datos publicados para A100, H100 o RTX 4090 en la informacion disponible.
- Consumer GPU: el tamano de pesos (225,3 MB) sugiere que el modelo cabe en GPUs consumer como RTX 3060 o superiores, aunque no se publican cifras verificadas.
- Despliegue: la libreria libreyolo (pip install -U libreyolo) expone la API Python; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector visual, salvo integracion de inferencia via frameworks como ONNX que no se menciona).
- Latencia y throughput: 32,73 ms por imagen en T4 segun el autor; el throughput por segundo no esta publicado.

## Comparativa con modelos similares

| Modelo | Rotated mAP 50:95 | Parametros | FLOPs | Latencia T4 | Licencia |
|---|---:|---:|---:|---:|---|
| LibreYOLO26xl-obb | 43,3 | 55,99 M | 454,3 G | 32,73 ms | Apache 2.0 |
| LibreYOLO26l-obb | 42,0 | 32,13 M | 251,7 G | 19,86 ms | Apache 2.0 |
| LibreYOLO26m-obb | 41,2 | 12,74 M | 103,4 G | 11,29 ms | Apache 2.0 |
| LibreYOLO26s-obb | 40,1 | 9,49 M | 73,8 G | 9,20 ms | Apache 2.0 |

No se dispone en la informacion proporcionada de datos de modelos OBB de otros proyectos (por ejemplo, variantes de YOLOv8/YOLO11-obb) para una comparacion cruzada, por lo que esta comparativa se limita a la propia familia LibreYOLO26.

## Limitaciones y advertencias

- Los resultados del model-index estan marcados como no verificados (verified: false) por el autor.
- El modelo solo cubre las 15 clases de DOTA-v1.0; no generaliza automaticamente a clases fuera de ese conjunto sin reentrenamiento.
- Entrada fija de 1024 x 1024: imagenes de mayor o menor resolucion requeriran redimensionado, con posible perdida de detalle en objetos pequenos o deformacion segun el aspecto.
- No se documentan sesgos especificos ni riesgos de alucinacion en el sentido de modelos generativos; el riesgo se reduce a falsos positivos/negativos propios de la deteccion.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; las atribuciones de terceros estan en NOTICE.
- No se especifican requisitos de precision numerica (FP16/INT8) ni cuantizaciones soportadas; la cuantizacion podria afectar al rendimiento.
- No hay datos publicados de semilla de datos, composicion exacta del dataset mas alla de DOTA-v1.0 ni de procesos de calibracion; la informacion de entrenamiento es de alto nivel.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26xl-obb
- GitHub LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Documentacion LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook Colab de inicio rapido: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de modelos LibreYOLO26: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Checkpoint base D-FINE (Objects365): https://huggingface.co/Peterande/D-FINE/blob/main/dfine_x_obj365.pth
