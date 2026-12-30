# LibreYOLO/LibreYOLO26n-obb

## Resumen

LibreYOLO26n-obb es el modelo nano de la familia LibreYOLO26 para deteccion de objetos orientada (oriented object detection, OBB), es decir, prediccion de cajas delimitadoras rotadas. Lo desarrolla el proyecto LibreYOLO y se distribuye con licencia Apache 2.0. Detecta las 15 clases del conjunto DOTA a partir de imagenes de entrada de 1024 x 1024 pixeles.

El modelo parte del detector LibreYOLO26n (entrenado en Objects365 v2 y ajustado en COCO train2017) y se especializa mediante fine-tuning sobre DOTA-v1.0. Con 3,50 millones de parametros y 23,6 GFLOPs, ocupa una posicion de maxima eficiencia dentro de la familia: 37,2 de mAP rotado en la validacion de DOTA-v1.0 con solo 4,14 ms por imagen en una GPU T4.

Su relevancia para desarrolladores reside en que ofrece deteccion orientada en tiempo real bajo una licencia permisiva, en un nicho donde las alternativas mas conocidas suelen tener terminos restrictivos. Es adecuado para escenarios donde los objetos aparecen rotados o con proporciones muy alargadas (imagenes aereas, satelitales, planos, documentos), casos en los que las cajas axis-aligned introducen demasiado ruido en la localizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de una etapa de la familia YOLO con prediccion de cajas rotadas; backbone HGNetv2 (inicializado desde el checkpoint Objects365 de D-FINE) |
| Parametros totales | 3,50 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; resolucion de entrada 1024 x 1024 pixeles) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No aplica (modelo de vision; no hay datos de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (Pesos PyTorch para la libreria `libreyolo`); tamano del fichero 14,4 MB |

## Arquitectura y entrenamiento

LibreYOLO26n-obb es un detector de una etapa con predicciones de caja orientada (formato rotado) sobre 15 clases de DOTA. El backbone es HGNetv2, inicializado desde el checkpoint `dfine_s_obj365.pth` de D-FINE, que a su vez partia de pesos ImageNet de PaddleClas; las primeras capas del backbone son propias del proyecto LibreYOLO. No se dispone de informacion sobre el cuello de conexion, la cabeza de deteccion ni detalles de la funcion de perdida rotada en la documentacion disponible.

El proceso de entrenamiento es incremental en cuatro fases: primero se entrena el detector completo sobre Objects365 v2 (origen de LibreYOLO26n-obj365), despues se ajusta sobre COCO train2017 (origen de LibreYOLO26n) y finalmente se fine-tunea para deteccion orientada sobre DOTA-v1.0, dando lugar a este modelo. No se indican en la informacion disponible el numero total de tokens o imagenes, la composicion exacta del dataset, el uso de RLHF/DPO (no aplica en un modelo de vision) ni tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Deteccion de objetos orientada (cajas delimitadoras rotadas) sobre imagenes de 1024 x 1024 pixeles.
- Reconocimiento de las 15 clases del conjunto DOTA.
- Inferencia en tiempo real: 4,14 ms por imagen en una GPU T4 con 23,6 GFLOPs, lo que permite procesamiento en flujo.
- Modelo nano de bajo coste computacional, apto para dispositivos con recursos limitados.
- Uso directo mediante la libreria `libreyolo` (a partir de la version 1.10.0), con descarga automatica de pesos al primer uso.
- No incluye, segun la informacion disponible, tool calling, agentes, razonamiento multi-paso, generacion de texto o capacidades multimodales fuera de la vision.

## Casos de uso

- Analisis de imagenes aereas y satelitales: el modelo predice cajas rotadas sobre objetos como barcos, aviones o vehiculos en DOTA, lo que permite obtener orientacion y dimensiones alineadas con la geometria real del objeto, algo imprescindible cuando las cajas axis-aligned introducen demasiado ruido.
- Extraccion de buques en imagenes de satelite: la deteccion orientada permite estimar eslora y rumbo de cada barco para seguimiento y conteo en puertos y costas con latencia de milisegundos por imagen en GPU T4.
- Inspeccion industrial y conteo en cintas transportadoras: con 3,50 M de parametros y 23,6 GFLOPs, el modelo cabe en GPUs de consumo y puede ejecutarse en tiempo real sobre video para localizar piezas con orientacion arbitraria.
- Documentos y planos tecnicos: la deteccion orientada permite localizar elementos de un plano o documento escaneado que aparecen rotados, sirviendo de base para procesos de digitalizacion e indexacion.
- Analisis de imagenes de dron para agricultura o cartografia: la entrada de 1024 x 1024 y la orientacion de cajas facilitan la localizacion de parcelas, arboles o infraestructuras en ortomosaicos, con la posibilidad de reentrenar sobre datos propios dado el backbone ligero.
- Prototipado rapido en entornos con recursos limitados: el tamaño de 14,4 MB y la licencia Apache 2.0 permiten desplegar el modelo en ordenadores de un solo uso, Jetson o Raspberry Pi con aceleracion para pruebas de concepto de deteccion orientada.
- Integracion en pipelines de vision personalizados: al ser un modelo de la familia LibreYOLO, se puede reentrenar sobre datasets propios con cajas rotadas y usar el resto de variantes (s, m, l, xl) para escalar precision segun el presupuesto de latencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (no verificados por un tercero):

| Modelo | Rotated mAP 50:95 (DOTA-v1.0 val) | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-obb | 37,22 | 3,50 | 23,6 | 4,14 |
| LibreYOLO26s-obb | 40,1 | 9,49 | 73,8 | 9,20 |
| LibreYOLO26m-obb | 41,2 | 12,74 | 103,4 | 11,29 |
| LibreYOLO26l-obb | 42,0 | 32,13 | 251,7 | 19,86 |
| LibreYOLO26xl-obb | 43,3 | 55,99 | 454,3 | 32,73 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, respecto a modelos de otras familias) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; con 3,50 M de parametros y catorce megabytes de pesos en punto flotante, el consumo de memoria es muy reducido y cabe con holgura en GPUs de consumo.
- GPU recomendadas: el autor reporta latencia de 4,14 ms por imagen en una NVIDIA T4. Por el bajo numero de FLOPs (23,6 G), es adecuado tambien para NVIDIA RTX 4090 y GPUs de gama media de escritorio, aunque no se proporcionan mediciones para esas tarjetas.
- Cabe en GPU de consumo: si, cualquier GPU comercial con memoria suficiente para la entrada de 1024 x 1024 cumple el presupuesto descrito en la model card; las cifras concretas de VRAM no estan disponibles.
- Opciones de despliegue: la ruta oficial es la libreria `libreyolo` (`LibreYOLO("LibreYOLO26n-obb.pt")`), disponible desde la version 1.10.0. No se indican en la informacion proporcionada opciones de exportacion a ONNX, TensorRT, vLLM, llama.cpp, Ollama o TGI, ni resultados de cuantizacion.
- Latencia y throughput estimados: 4,14 ms por imagen en T4 segun el autor; el throughput exacto (imagenes por segundo) no se indica, aunque a partir de esa latencia se situa en torno a varias decenas de imagenes por segundo en lote, cifra no confirmada por el autor.

## Comparativa con modelos similares

| Modelo | Rotated mAP 50:95 (DOTA-v1.0) | Parametros | Velocidad en T4 (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| LibreYOLO26n-obb | 37,22 | 3,50 M | 4,14 | Apache 2.0 | Hugging Face (ciertas descargas) |
| LibreYOLO26s-obb | 40,1 | 9,49 M | 9,20 | Apache 2.0 | Hugging Face |
| LibreYOLO26m-obb | 41,2 | 12,74 M | 11,29 | Apache 2.0 | Hugging Face |
| LibreYOLO26l-obb | 42,0 | 32,13 M | 19,86 | Apache 2.0 | Hugging Face |
| LibreYOLO26xl-obb | 43,3 | 55,99 M | 32,73 | Apache 2.0 | Hugging Face |

No se proporcionan en la informacion disponible resultados de modelos orientados de otras familias para comparar de forma directa.

## Limitaciones y advertencias

- La metrica de 37,22 de mAP rotado en DOTA-v1.0 val esta marcada como no verificada (`verified: false`) en el model-index, por lo que proviene del autor y no de una evaluacion independiente.
- El modelo esta restringido a las 15 clases de DOTA; para otras categorias o dominios sera necesario reentrenar o ajustar.
- El modelo es un nano de 3,50 M de parametros: la precision es la mas baja de la familia, con 2,9 a 6,1 puntos de mAP rotado por debajo de las variantes s y superiores.
- La entrada esta fijada en 1024 x 1024 pixeles; no se describe en la informacion disponible el manejo de resoluciones muy distintas ni de objetos muy pequenos en imagenes de gran tamano.
- No se detallan sesgos conocidos ni metodos de calibracion de confianza; como cualquier detector, puede producir falsos positivos en escenas fuera de distribucion.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar el aviso de creador y nota de cambios; las atribuciones de terceros estan en el fichero `NOTICE`.
- El tamano del repo figura como 0.0 GB y las descargas del modelo son reducidas (105) en la fecha de consulta, lo que limita la evidencia de uso en produccion por terceros.
- El idioma y las tareas de texto no aplican: este modelo no genera lenguaje y no debe evaluarse como modelo de conversacion.

## Enlaces

- [Modelo en Hugging Face: LibreYOLO/LibreYOLO26n-obb](https://huggingface.co/LibreYOLO/LibreYOLO26n-obb)
- [Repositorio GitHub de LibreYOLO](https://github.com/LibreYOLO/libreyolo)
- [Repositorio del paper de LibreYOLO26](https://github.com/LibreYOLO/libreyolo26)
- [Documentacion de LibreYOLO26](https://www.libreyolo.com/docs/models/libreyolo26)
- [Notebook de inicio rapido en Google Colab](https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb)
- [Coleccion de todos los modelos LibreYOLO26 en Hugging Face](https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80)
- [Modelo base: LibreYOLO/LibreYOLO26n](https://huggingface.co/LibreYOLO/LibreYOLO26n)
- [Variantes orientadas: s, m, l, xl](https://huggingface.co/LibreYOLO/LibreYOLO26s-obb), [m](https://huggingface.co/LibreYOLO/LibreYOLO26m-obb), [l](https://huggingface.co/LibreYOLO/LibreYOLO26l-obb), [xl](https://huggingface.co/LibreYOLO/LibreYOLO26xl-obb)
- [Checkpoint base de D-FINE en Hugging Face](https://huggingface.co/Peterande/D-FINE/blob/main/dfine_s_obj365.pth)
