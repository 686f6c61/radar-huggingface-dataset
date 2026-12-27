# LibreYOLO/LibreYOLO26l-obb

## Resumen

LibreYOLO26l-obb es el miembro de tamano grande (l) de la familia LibreYOLO26 en su variante de deteccion de objetos orientados (oriented object detection, OBB), desarrollada por el proyecto LibreYOLO. Se trata de un detector en tiempo real derivado de LibreYOLO26l mediante ajuste fino sobre el conjunto de datos aereo DOTA-v1.0, y esta entrenado para localizar las 15 clases de DOTA mediante cajas delimitadoras rotadas (con angulo), a una resolucion de entrada de 1024 x 1024 pixeles.

El modelo resuelve el problema de detectar objetos con orientacion arbitraria, habitual en imagenes aereas, satelitales o de dron, donde las cajas axis-aligned introducen solapamientos y pierden informacion geometrica. Frente a la variante de deteccion estandar, incorpora el modulo de orientacion del pipeline LibreYOLO26 y mantiene el compromiso entre precision y latencia propio de la familia: 42.0 de rotated mAP 50:95 con 32.13 M de parametros y 251.7 GFLOPs, lo que lo situa en la gama alta de la serie antes del tamano xl.

Su relevancia actual radica en que combina licencia Apache 2.0 (sin las restricciones de las implementaciones YOLO propietarias clasicas), pesos abiertos en formato PyTorch y una libreria de inferencia propia (`libreyolo`, a partir de la version 1.10.0) con pesos que se descargan automaticamente en el primer uso. La ficha refleja unicamente los datos publicados por el autor en la model card y el model-index; el resto de especificaciones se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO de una etapa con backbone HGNetv2 y cabeza de deteccion orientada (OBB); arquitectura concreta de la cabeza no detallada |
| Parametros totales | 32.13 M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; resolucion de entrada 1024 x 1024 pixeles |
| Tipos de cuantizacion | No disponible (los pesos publicados son `.pt` en PyTorch; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de vision; no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), archivo `LibreYOLO26l-obb.pt` de 129.4 MB, SHA-256 `26ad7d27ad719860dfcef95c4ecc96e9456bb9ef79c49ed4720696ddd7733575` |

Datos adicionales: coste computacional de 251.7 GFLOPs; latencia de 19.86 ms en una GPU NVIDIA T4; 15 clases de DOTA; biblioteca `libreyolo` (instalacion con `pip install -U libreyolo`); tamano del repositorio en Hugging Face de 0.1 GB.

## Arquitectura y entrenamiento

LibreYOLO26l-obb es un detector de una etapa (single-stage) que emplea un backbone HGNetv2, el mismo utilizado en los modelos D-FINE. Segun la model card, el backbone parte del checkpoint de D-FINE entrenado en Objects365, `dfine_l_obj365.pth`, que a su vez se inicializo con pesos de PaddleClas sobre ImageNet. Sobre ese backbone se construye un detector completo que posteriormente se especializa en deteccion de cajas orientadas. El modelo consume imagenes de 1024 x 1024 pixeles y produce cajas rotadas para las 15 clases de DOTA-v1.0. No se documenta en la informacion disponible el detalle de la cabeza de orientacion (parametrizacion del angulo, funcion de perdida) ni innovaciones especificas como decodificacion especulativa o atencion lineal, que no aplican a un detector convolucional de este tipo.

El entrenamiento se realizo en cuatro etapas encadenadas, tal como describe el autor: (1) inicializacion del backbone HGNetv2 con `dfine_l_obj365.pth`; (2) entrenamiento del detector completo sobre Objects365 v2, lo que da lugar a `LibreYOLO26l-obj365`; (3) ajuste fino sobre COCO train2017, que produce `LibreYOLO26l`; y (4) ajuste fino de ese detector para deteccion orientada sobre DOTA-v1.0, del que resulta este LibreYOLO26l-obb. No se indican en la model card el numero total de tokens o imagenes procesadas, la composicion detallada del dataset, ni si se emplearon tecnicas de alineacion por preferencias (RLHF/DPO), algo que no resulta habitual ni aplicable en un detector de objetos.

## Capacidades

- Deteccion de objetos en tiempo real con cajas delimitadoras orientadas (rotadas) sobre imagenes de 1024 x 1024 pixeles.
- Clasificacion y localizacion de las 15 clases del conjunto DOTA-v1.0 (por ejemplo, avion, barco, vehiculo, edificio, etc.; el listado completo de clases no se detalla en la informacion disponible).
- Especificamente disenado para escenas con objetos de orientacion arbitraria: imagenes aereas, satelitales y de dron.
- Integracion con la libreria `libreyolo` mediante la API `LibreYOLO("LibreYOLO26l-obb.pt")`, con opcion de guardado de resultados (`save=True`).
- Descarga automatica de pesos en el primer uso.
- No dispone de capacidades de generacion de texto, razonamiento simbolico, codigo, matematicas, vision-lenguaje, tool calling, agentes ni procesamiento multilingue, por tratarse de un modelo puramente visual de deteccion.
- No se documentan modos especiales como thinking mode, audio o capacidades multimodales.

## Casos de uso

- Analisis de imagenes satelitales y aereas: el modelo detecta barcos, aviones o vehiculos con orientacion arbitraria gracias a las cajas rotadas y a la resolucion de entrada de 1024 x 1024, lo que reduce solapamientos frente a cajas axis-aligned en escenas densas.
- Monitorizacion maritima y portuaria: la deteccion orientada permite estimar la direccion y el rumbo de embarcaciones en imagenes de puertos o costas, util para seguimiento y conteo de trafico.
- Inspeccion con drones de infraestructura: la variable de orientacion permite localizar y alinear paneles solares, aerogeneradores o cubiertas con precision geometrica en vuelos cenitales.
- Cartografia y teledeteccion automatica: integrado en pipelines de anotacion de imagenes georreferenciadas para extraer inventarios de edificios, carreteras o vehiculos a escala regional.
- Deteccion en produccion con latencia acotada: con 19.86 ms por imagen en una GPU T4, el modelo es apto para procesamiento en streaming de video aereo o para lotes de imagenes satelitales en servidores modestos.
- Ajuste fino sobre dominios propios: al derivar de una familia con variantes n/s/m/l/xl y licencia Apache 2.0, sirve como punto de partida para reentrenar sobre datasets aereos propios (por ejemplo, DOTA-v2.0 o datasets privados) sin restricciones de licencia comercial.
- Evaluacion comparativa de detectores: por su licencia abierta y sus metricas publicadas (rotated mAP 50:95 de 42.0), puede emplearse como linea base en estudios academicos de deteccion orientada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (dataset DOTA-v1.0 val, metrica rotated mAP 50:95; el valor del model-index figura como no verificado):

| Modelo | Rotated mAP 50:95 | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---|---|---|---|
| LibreYOLO26n-obb | 37.2 | 3.50 | 23.6 | 4.14 |
| LibreYOLO26s-obb | 40.1 | 9.49 | 73.8 | 9.20 |
| LibreYOLO26m-obb | 41.2 | 12.74 | 103.4 | 11.29 |
| LibreYOLO26l-obb (este modelo) | 42.0 | 32.13 | 251.7 | 19.86 |
| LibreYOLO26xl-obb | 43.3 | 55.99 | 454.3 | 32.73 |

El model-index oficial registra para LibreYOLO26l-obb un valor de 41.99 en Rotated mAP 50:95 sobre DOTA-v1.0 val, coincidente con el 42.0 redondeado de la tabla de la model card. No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un detector) ni comparativas cuantitativas con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 32.13 M de parametros y 251.7 GFLOPs por imagen a 1024 x 1024, la huella es moderada para la gama l, pero el autor no publica cifras de memoria.
- Latencia publicada: 19.86 ms por imagen en una NVIDIA T4, lo que implica aproximadamente 50 imagenes por segundo en esa GPU en condiciones ideales.
- GPU recomendadas: NVIDIA T4 (medida de referencia del autor) o superiores; no se indica una GPU minima.
- Cabe en GPU de consumo: no se documenta. Los datos de FLOPs y parametros sugieren que es viable en GPUs de consumo de gama media-alta, pero no hay confirmacion del autor.
- Opciones de despliegue: libreria propia `libreyolo` (version 1.10.0 o posterior) mediante `LibreYOLO("LibreYOLO26l-obb.pt")`; no se documenta soporte para vLLM, llama.cpp, Ollama, TGI u otras herramientas, ni formatos GGUF o TensorRT.
- Throughput estimado: no disponible mas alla de la latencia por imagen en T4 indicada arriba.

## Comparativa con modelos similares

Comparativa dentro de la misma familia LibreYOLO26 (OBB), con datos de la model card:

| Modelo | Tamano | Rotated mAP 50:95 | Parametros (M) | FLOPs (G) | T4 (ms) | Licencia |
|---|---|---|---|---|---|---|
| LibreYOLO26n-obb | n | 37.2 | 3.50 | 23.6 | 4.14 | Apache 2.0 |
| LibreYOLO26s-obb | s | 40.1 | 9.49 | 73.8 | 9.20 | Apache 2.0 |
| LibreYOLO26l-obb | l | 42.0 | 32.13 | 251.7 | 19.86 | Apache 2.0 |
| LibreYOLO26xl-obb | xl | 43.3 | 55.99 | 454.3 | 32.73 | Apache 2.0 |

Comparativa con modelos de deteccion orientada de terceros: no disponible en la informacion proporcionada. El autor no publica comparaciones frente a otros modelos OBB (por ejemplo, variantes orientadas de YOLOv8 o YOLO11), por lo que no es posible elaborar una tabla cruzada fiable sin inventar datos.

## Limitaciones y advertencias

- Dominio restringido: el modelo esta ajustado sobre DOTA-v1.0 y las 15 clases de ese dataset; su rendimiento fuera de escenas aereas o de clases no incluidas no esta documentado y previsiblemente se degradara.
- Resolucion fija de 1024 x 1024: el autor no documenta comportamiento con otras resoluciones ni estrategias de mosaico (tiling) para imagenes de mayor tamano.
- Riesgo de alucinacion en el sentido de falsos positivos en escenas aereas con objetos pequenos o solapados; no se publica la curva precision-recall ni umbrales recomendados.
- El resultado de 41.99 de rotated mAP 50:95 figura en el model-index con `verified: false`, es decir, declarado por el autor y no verificado de forma independiente.
- Licencia Apache 2.0 sobre los pesos; el archivo NOTICE recoge las atribuciones de trabajos previos (D-FINE, PaddleClas, Objects365, COCO y DOTA-v1.0), cuyos terminos de licencia deben revisarse para uso comercial de los datasets derivados.
- No hay documentacion sobre cuantizacion, exportacion a ONNX/TensorRT ni despliegue en dispositivos embebidos, lo cual limita su uso en produccion fuera del entorno `libreyolo`.
- El modelo tiene 0 descargas y 0 likes en el momento de esta ficha y fue creado el 2026-12-24, por lo que su madurez en produccion y su soporte por parte de la comunidad son todavia incipientes.
- No se detallan sesgos de datos ni la composicion de DOTA-v1.0 en la model card, mas alla de la referencia al dataset.
- La API requiere `libreyolo` >= 1.10.0; versiones anteriores no son compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26l-obb
- Repositorio principal en GitHub: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper: https://github.com/LibreYOLO/libreyolo26
- Documentacion de LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion en Hugging Face de todos los modelos LibreYOLO26: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Documentacion de resultados de la metodologia: https://github.com/LibreYOLO/libreyolo26#results
- Modelos de la familia OBB en Hugging Face:
  - https://huggingface.co/LibreYOLO/LibreYOLO26n-obb
  - https://huggingface.co/LibreYOLO/LibreYOLO26s-obb
  - https://huggingface.co/LibreYOLO/LibreYOLO26m-obb
  - https://huggingface.co/LibreYOLO/LibreYOLO26xl-obb
- Modelo base de la familia: https://huggingface.co/LibreYOLO/LibreYOLO26l
- Checkpoint de inicio del backbone (D-FINE): https://huggingface.co/Peterande/D-FINE/blob/main/dfine_l_obj365.pth
- Recursos graficos de la model card:
  - https://huggingface.co/datasets/LibreYOLO/LibreYOLO26-assets/resolve/main/banner-LibreYOLO26l-obb.png
  - https://huggingface.co/datasets/LibreYOLO/LibreYOLO26-assets/resolve/main/strip-LibreYOLO26l-obb.webp
  - https://huggingface.co/datasets/LibreYOLO/LibreYOLO26-assets/resolve/main/chart-obb.png
