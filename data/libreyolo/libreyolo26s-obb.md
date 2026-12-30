# LibreYOLO/LibreYOLO26s-obb

## Resumen
LibreYOLO26s-obb es un modelo de deteccion de objetos orientados (oriented object detection, OBB) desarrollado por LibreYOLO, un proyecto de codigo abierto centrado en detectores en tiempo real. Se trata del ajuste fino del modelo base LibreYOLO26s sobre el conjunto de datos DOTA-v1.0 para localizar objetos mediante cajas delimitadoras rotadas en lugar de rectangulos alineados a los ejes. Cubre las 15 clases de DOTA y trabaja con entradas de 1024 x 1024 pixeles.

El modelo pertenece a la familia LibreYOLO26, disponible en cinco tamanos (n, s, m, l, xl) y seis tareas (deteccion, segmentacion, pose, orientacion, clasificacion y Objects365). Con 9,49 millones de parametros y 73,8 GFLOPs, la variante s ofrece un equilibrio entre precision y coste computacional: alcanza un mAP rotado de 40,1 en la validacion de DOTA-v1.0 con una latencia de 9,20 ms en una GPU NVIDIA T4. Es relevante porque propone una alternativa de licencia Apache 2.0 en un ecosistema de deteccion orientada tradicionalmente dominado por modelos con restricciones de uso (como las variantes AGPL de Ultralytics) o de arquitecturas mas pesadas.

Publicado el 24 de diciembre de 2026, el modelo registra 173 descargas y 1 me gusta en Hugging Face. La libreria libreyolo (a partir de la version 1.10.0) permite cargarlo con una API de Python sencilla y descarga los pesos automaticamente en el primer uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO de una etapa con backbone HGNetv2 y cabeza de prediccion de cajas rotadas (OBB) |
| Parametros totales | 9,49 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); resolucion de entrada de 1024 x 1024 pixeles |
| Tipos de cuantizacion | No disponible (pesos en PyTorch .pt) |
| Idiomas soportados | No aplica (modelo de vision; las clases son identificadores de objeto, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt), tamano 38,5 MB, SHA-256 036827766fb4c5eb066b1de7414bc7089df37c35a9123c51de39300b96e9d735 |

## Arquitectura y entrenamiento
LibreYOLO26s-obb es un detector de objetos de una sola etapa con backbone HGNetv2 y una cabeza que predice cajas delimitadoras rotadas sobre las 15 clases de DOTA. La cadena de entrenamiento del modelo comienza en los pesos ImageNet de PaddleClas, pasa por el checkpoint Objects365 de D-FINE (`dfine_m_obj365.pth`), que inicializa el backbone HGNetv2. Sobre esa base, LibreYOLO entreno el detector completo en Objects365 v2 para obtener LibreYOLO26s-obj365, lo ajusto en COCO train2017 para obtener LibreYOLO26s y, finalmente, realizo un ajuste fino especifico para deteccion orientada sobre DOTA-v1.0, que da lugar a este modelo.

El resultado del ajuste es un modelo de 9,49 M de parametros y 73,8 GFLOPs con una entrada fija de 1024 x 1024 pixeles, optimizado para inferencia en tiempo real (9,20 ms por imagen en una NVIDIA T4). La model card no detalla hiperparametros de entrenamiento, funcion de perdida ni tecnicas de aumento de datos especificas para DOTA.

## Capacidades
- Deteccion de objetos orientados (cajas rotadas) en imagenes de 1024 x 1024 pixeles.
- Cobertura de las 15 clases del conjunto DOTA-v1.0 (aviones, barcos, vehiculos, puentes, instalaciones deportivas, entre otras).
- Inferencia en tiempo real: 9,20 ms por imagen en una GPU T4.
- Ejecucion local con la libreria libreyolo (`from libreyolo import LibreYOLO`), compatible con la descarga automatica de pesos.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling ni agentes; es exclusivamente un modelo de vision.
- No soporta vision multimodal, audio ni modo thinking.

## Casos de uso
- Monitorizacion de satelite y teledeteccion: el modelo detecta aviones, barcos, puentes y otras infraestructuras en imagenes aereas de 1024 x 1024. El uso de cajas rotadas permite ajustar la orientacion real de los objetos, algo crucial en imagenes donde los objetos aparecen en angulos arbitrarios.
- Analisis de trafico maritimo: la deteccion de barcos con cajas rotadas facilita estimar el rumbo de las embarcaciones y su tamano a partir del alineamiento con la caja, lo que resulta util en sistemas de vigilancia portuaria y conteo de buques.
- Inspeccion de infraestructuras con drones: en imagenes capturadas por drones con orientaciones variables, las cajas rotadas reducen el area de solapamiento y permiten contabilizar elementos como puentes, tanques o instalaciones deportivas con mayor precision que la deteccion con cajas alineadas.
- Inventario de aeronaves en pistas y aparcamientos: el modelo puede clasificar y localizar aviones en imagenes aereas de aeropuertos, con la orientacion de la caja indicando la direccion de la aeronave.
- Procesamiento por lotes en entornos sin GPU de gama alta: con 73,8 GFLOPs y 9,2 ms en T4, el modelo es viable para pipelines de procesamiento de imagenes en GPUs de gama media o en instancias cloud con aceleradores economicos.
- Integracion en aplicaciones de cartografia automatica: la salida de cajas rotadas puede alimentar procesos de vectorizacion y actualizacion de mapas, ya que la orientacion de la caja aporta informacion geometrica que las cajas alineadas no capturan.

## Benchmarks y rendimiento
Los datos proceden del model-index declarado por el autor y de la tabla comparativa de la model card. El indicador principal es el mAP rotado 50:95 sobre DOTA-v1.0 val.

| Modelo | Rotated mAP 50:95 | Parametros (M) | FLOPs (G) | Latencia T4 (ms) | Verificado |
|---|---:|---:|---:|---:|---|
| LibreYOLO26n-obb | 37,2 | 3,50 | 23,6 | 4,14 | No verificado |
| LibreYOLO26s-obb | 40,14 (40,1 en tabla) | 9,49 | 73,8 | 9,20 | No verificado |
| LibreYOLO26m-obb | 41,2 | 12,74 | 103,4 | 11,29 | No verificado |
| LibreYOLO26l-obb | 42,0 | 32,13 | 251,7 | 19,86 | No verificado |
| LibreYOLO26xl-obb | 43,3 | 55,99 | 454,3 | 32,73 | No verificado |

Nota: el model-index declara el valor 40,14 para LibreYOLO26s-obb, mientras que la tabla de la model card redondea a 40,1. No hay otros benchmarks publicados en la informacion disponible (ni MMLU, HumanEval, GSM8K ni resultados sobre otros conjuntos).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la documentacion. Con 9,49 M de parametros en precison FP32, los pesos ocupan aproximadamente 38 MB; la memoria de activaciones para una entrada de 1024 x 1024 x 3 es el factor dominante y no se especifica en la informacion disponible.
- GPU recomendadas: NVIDIA T4 como referencia oficial de latencia (9,20 ms por imagen). Por tamano aparece de forma natural en GPUs de gama media como RTX 3060 o RTX 4090, aunque no se aportan medidas.
- Cabida en GPU de consumo: no se indica explicitamente. Con el tamano de pesos y la huella de activaciones propia de un detector de una etapa a 1024 x 1024, es esperable que quepa en GPUs de consumo con 8 GB o mas, pero este dato no aparece en la informacion disponible.
- Opciones de despliegue: libreria libreyolo (instalacion `pip install -U libreyolo`, version 1.10.0 o superior), con carga via `LibreYOLO("LibreYOLO26s-obb.pt")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de vision de este tipo.
- Latencia y throughput: 9,20 ms por imagen en NVIDIA T4 segun la model card; no se aportan cifras de throughput ni de latencia para otras GPUs.

## Comparativa con modelos similares
No hay modelos comparables con datos en la informacion disponible mas alla de los propios miembros de la familia LibreYOLO26-obb. La comparativa con alternativas externas (por ejemplo, detectores orientados de otras librerias) no se puede realizar con datos verificados en esta ficha.

| Modelo | Parametros (M) | FLOPs (G) | Contexto/entrada | Rotated mAP 50:95 (DOTA-v1.0) | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| LibreYOLO26n-obb | 3,50 | 23,6 | 1024 x 1024 | 37,2 | Apache 2.0 | Hugging Face |
| LibreYOLO26s-obb | 9,49 | 73,8 | 1024 x 1024 | 40,14 | Apache 2.0 | Hugging Face |
| LibreYOLO26m-obb | 12,74 | 103,4 | 1024 x 1024 | 41,2 | Apache 2.0 | Hugging Face |
| LibreYOLO26l-obb | 32,13 | 251,7 | 1024 x 1024 | 42,0 | Apache 2.0 | Hugging Face |
| LibreYOLO26xl-obb | 55,99 | 454,3 | 1024 x 1024 | 43,3 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Sesgos conocidos: no hay informacion sobre sesgos en la model card. Al estar ajustado sobre DOTA-v1.0, las clases se limitan a las 15 categorias aereas del conjunto y el modelo puede degradarse fuera de ese dominio de imagenes aereas o de satelite.
- Riesgo de alucinacion: como detector, el riesgo se traslada a falsos positivos y detecciones con cajas mal orientadas o de clase incorrecta; no se aportan tasas de falsos positivos ni curvas de precision-recall.
- Limitaciones de contexto o idioma: el modelo solo procesa imagenes de 1024 x 1024 pixeles segun la model card; no es un modelo de lenguaje, por lo que la nocion de idioma no aplica. Objetos muy pequenos en imagenes de alta resolucion pueden perderse si se reescalan a la resolucion de entrada.
- Restricciones de licencia para uso comercial: la licencia Apache 2.0 permite uso comercial, pero el autor remite a NOTICE para los creditos de trabajos previos (PaddleClas, D-FINE, DOTA, entre otros), cuyas condiciones deben respetarse en la distribucion de derivados.
- Caveats para produccion: los resultados de benchmark no estan verificados (`verified: false` en el model-index), por lo que procede validar el rendimiento en el dominio de destino antes de desplegarlo. La libreria libreyolo debe ser version 1.10.0 o superior, y los pesos se descargan desde Hugging Face en el primer uso, lo que anade una dependencia de red en el arranque. El repo tiene 0,0 GB, lo que sugiere pesos almacenados fuera del repositorio o en un espacio distinto. No se documentan datos de calibracion, robustez a cambios de iluminacion ni comportamiento en dominios distintos de DOTA.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26s-obb
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26s
- Modulo n-obb: https://huggingface.co/LibreYOLO/LibreYOLO26n-obb
- Modulo m-obb: https://huggingface.co/LibreYOLO/LibreYOLO26m-obb
- Modulo l-obb: https://huggingface.co/LibreYOLO/LibreYOLO26l-obb
- Modulo xl-obb: https://huggingface.co/LibreYOLO/LibreYOLO26xl-obb
- Repositorio GitHub de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper de LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Documentacion de LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de modelos LibreYOLO26: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Checkpoint Objects365 de D-FINE: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_m_obj365.pth
