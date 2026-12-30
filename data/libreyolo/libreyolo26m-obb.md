# LibreYOLO/LibreYOLO26m-obb

## Resumen
LibreYOLO26m-obb es la variante de tamano medio de la familia LibreYOLO26 de LibreYOLO especializada en deteccion de objetos orientados (oriented bounding boxes, OBB). Se trata de un detector en tiempo real que predice cajas delimitadoras rotadas, lo que permite localizar objetos con orientacion arbitraria en lugar de ajustarlos a rectangulos alineados con los ejes. El modelo esta entrenado sobre las 15 clases del conjunto DOTA-v1.0 y trabaja con entradas de 1024 x 1024 pixeles.

Con 12,74 millones de parametros y 103,4 GFLOPs, ocupa el punto medio de la escala LibreYOLO26 (de n a xl) y alcanza un rotated mAP 50:95 de 41,16 en la validacion de DOTA-v1.0, segun los datos declarados por el autor. Su relevancia practica esta en que ofrece una alternativa de licencia Apache 2.0 para tareas de teledeteccion y analisis aereo donde los detectores clasicos de cajas horizontales pierden precision por la rotacion de los objetos.

El modelo se distribuye como fine-tune del detector general LibreYOLO26m (a su vez derivado de LibreYOLO26m-obj365), y se integra en la libreria `libreyolo` a partir de la version 1.10.0, con pesos de 51,5 MB y descarga automatica en el primer uso.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO orientado (OBB) con backbone HGNetv2 (familia LibreYOLO26) |
| Parametros totales | 12,74 M |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no aplica; resolucion de entrada 1024 x 1024 pixeles |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidad linguistica) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch), 51,5 MB, SHA-256 `a6530bcb2267acf368454c24847a99f5843bf0c700aae22a65dc82ae7d2643e5` |

Datos adicionales: coste computacional de 103,4 GFLOPs y latencia de 11,29 ms en GPU NVIDIA T4 (según la tabla del autor). Pipeline: `object-detection`; libreria: `libreyolo`.

## Arquitectura y entrenamiento
El modelo sigue la arquitectura LibreYOLO26, un detector de una etapa con backbone HGNetv2, especializado en prediccion de cajas orientadas. El encadenamiento de entrenamiento documentado es el siguiente:

1. El backbone HGNetv2 parte del checkpoint de D-FINE entrenado en Objects365 (`dfine_m_obj365.pth`), que a su vez se inicializa desde pesos de PaddleClas en ImageNet.
2. Se entrena el detector completo en Objects365 v2, lo que produce LibreYOLO26m-obj365.
3. Se hace fine-tuning sobre COCO train2017, obteniendo LibreYOLO26m.
4. Finalmente se hace fine-tuning para deteccion orientada sobre DOTA-v1.0, que da lugar a este modelo.

Los datos de entrenamiento detallados (numero exacto de imagenes, epocas, aumentacion, funciones de perdida) no estan disponibles en la informacion proporcionada. Tampoco se documenta el uso de RLHF o DPO, algo esperable en un modelo de vision. La innovacion relevante es la rama de prediccion de cajas rotadas (OBB) con resolucion de entrada de 1024 x 1024, adaptada a objetos de gran extension y orientacion arbitraria. El metodo se describe en el repositorio de paper del proyecto.

## Capacidades
- Deteccion de objetos con cajas delimitadoras orientadas (rotadas) en imagenes de 1024 x 1024 pixeles.
- Prediccion sobre las 15 clases del conjunto DOTA-v1.0 (clases de teledeteccion; el listado completo no esta en la informacion disponible).
- Inferencia en tiempo real: 11,29 ms por imagen en T4 y 103,4 GFLOPs.
- Integracion con la libreria `libreyolo` mediante la clase `LibreYOLO`, con soporte de guardado de resultados (`save=True`).
- No dispone de generacion de texto, tool calling, agentes, capacidades multilingues, vision generativa ni modo de razonamiento; es exclusivamente un modelo de deteccion.
- No se documentan modos especiales (thinking, audio, vision-language) ni soporte de function calling.

## Casos de uso
- Teledeteccion aerea: deteccion de barcos, aviones, vehiculos y puentes en imagenes de satelite o dron. Las cajas orientadas reducen la perdida de precision de los detectores horizontales cuando los objetos aparecen rotados y a 1024 x 1024 se resuelven objetos pequenos en escenas amplias.
- Inspeccion de infraestructuras: localizacion orientada de elementos como paneles solares, tejados o gruas en vuelos de dron, donde la orientacion es informativa para medir area real y alineamiento.
- Analisis de trafico y logistica: orientacion de vehiculos y contenedores en imagenes aereas de puertos o aparcamientos, con latencia de ~11 ms en T4 apta para procesado en streaming.
- Cadena de preprocesado en sistemas GIS: integracion como paso de deteccion en pipelines que georreferencian detecciones y calculan poligonos rotados; la entrada 1024 x 1024 facilita el mosaico de teselas.
- Vigilancia maritima: deteccion de embarcaciones con rumbo aproximado a partir de la orientacion de la caja, util para estimar direccion de movimiento entre fotogramas.
- Prototipado rapido en investigacion: al estar disponible en la libreria `libreyolo` con licencia Apache 2.0, sirve como punto de partida para fine-tuning en datasets OBB propios sin restricciones de licencia.
- Despliegue en borde: el tamano de 12,74 M de parametros y 51,5 MB de pesos permite ejecucion en GPUs modestas o dispositivos integrados dentro de flotas de drones o camaras.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card (no verificados):

| Modelo | Rotated mAP 50:95 (DOTA-v1.0 val) | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-obb | 37,2 | 3,50 | 23,6 | 4,14 |
| LibreYOLO26s-obb | 40,1 | 9,49 | 73,8 | 9,20 |
| LibreYOLO26m-obb | 41,2 (41,16 en model-index) | 12,74 | 103,4 | 11,29 |
| LibreYOLO26l-obb | 42,0 | 32,13 | 251,7 | 19,86 |
| LibreYOLO26xl-obb | 43,3 | 55,99 | 454,3 | 32,73 |

En la model card, el valor de rotated mAP se cita como 41,2 y en el model-index como 41,16; ambos proceden del mismo autor y no estan verificados. No se han publicado resultados de benchmarks frente a terceros (por ejemplo, modelos OBB de otras familias) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia indirecta, 51,5 MB de pesos en precision original y 103,4 GFLOPs por imagen de 1024 x 1024.
- GPU recomendadas: las referencias del autor usan una NVIDIA T4 (11,29 ms). Por tamano, deberia ejecutarse en GPUs de gama media; no se aportan mediciones en A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: plausible dado el tamano de 12,74 M de parametros, pero el proyecto no confirma modelos concretos ni cuantizaciones. No disponible.
- Opciones de despliegue: la ruta documentada es la libreria `libreyolo` en Python; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables o no documentados para este modelo).
- Latencia y throughput: 11,29 ms por imagen en T4 segun el autor; throughput no disponible.

## Comparativa con modelos similares
| Modelo | Parametros (M) | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| LibreYOLO26m-obb | 12,74 | 1024 x 1024 px | 41,16 rotated mAP 50:95 (DOTA-v1.0) | Apache 2.0 | Hugging Face, libreria libreyolo |
| LibreYOLO26s-obb | 9,49 | 1024 x 1024 px | 40,1 rotated mAP 50:95 | Apache 2.0 | Hugging Face, libreria libreyolo |
| LibreYOLO26l-obb | 32,13 | 1024 x 1024 px | 42,0 rotated mAP 50:95 | Apache 2.0 | Hugging Face, libreria libreyolo |
| Detector OBB de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de comparativas con detectores OBB externos en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos: no disponibles; el modelo esta entrenado sobre DOTA-v1.0 y Objects365, por lo que su rendimiento en dominios muy distintos (imagenes interiores, escenas no aereas) no esta documentado y puede degradarse.
- Riesgo de alucinacion: en deteccion se traduce en falsos positivos y cajas mal orientadas; los resultados del autor no estan verificados y no se aporta analisis de errores.
- Limitacion de dominio: las clases estan fijadas a las 15 clases de DOTA-v1.0; no detecta objetos fuera de ese conjunto salvo fine-tuning.
- Limitacion de entrada: la resolucion de trabajo es 1024 x 1024; el comportamiento con otras resoluciones no esta documentado.
- Licencia: Apache 2.0 permite uso comercial; las atribuciones a trabajos previos (D-FINE, PaddleClas, HGNetv2) figuran en el fichero NOTICE del repositorio y conviene revisarlas antes de redistribuir.
- Advertencia para produccion: las metricas provienen de un model-index no verificado, similar al propio autor; no hay datos de cuantizacion ni de robustez en entornos de produccion.
- Idiomas: no aplica para un modelo de vision, aunque el pipeline de la model card no documenta idiomas de ninguna clase.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26m-obb
- Repositorio GitHub de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper (libreyolo26): https://github.com/LibreYOLO/libreyolo26
- Documentacion oficial: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de todos los modelos en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26m
- Modelos hermanos: LibreYOLO26n-obb, LibreYOLO26s-obb, LibreYOLO26l-obb, LibreYOLO26xl-obb (en el mismo espacio de nombres)
- Checkpoint de partida del backbone: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_m_obj365.pth
