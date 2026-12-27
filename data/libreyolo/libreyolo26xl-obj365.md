# LibreYOLO/LibreYOLO26xl-obj365

## Resumen
LibreYOLO26xl-obj365 es un detector de objetos en tiempo real de la familia LibreYOLO26, desarrollado por LibreYOLO (autor del modelo: Xuban Ceccon). Se trata del modelo de mayor tamano de la serie (variante extra large) y esta preentrenado sobre Objects365 v2, un dataset de 365 clases, lo que lo convierte en un punto de partida pensado para el fine-tuning en dominios propios.

El modelo procesa imagenes de 640 x 640 pixeles y esta implementado sobre la libreria `libreyolo` (a partir de la version 1.10.0), con pesos de 223,3 MB y un total de 55,50 M de parametros y 175,3 GFLOPs. Alcanza 40,65 de Box mAP 50:95 sobre la validacion de Objects365 v2, el mejor resultado de la familia en ese dataset.

Su relevancia actual radica en que combina licencia Apache 2.0 con un modelo preentrenado de cobertura amplia (365 clases frente a las 80 de COCO), lo que reduce el coste de adaptacion a tareas de deteccion especificas. La variante COCO de 80 clases, LibreYOLO26xl, se fine-tuneo precisamente desde este checkpoint.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO de la familia LibreYOLO26 con backbone HGNetv2 (inicializado desde D-FINE Objects365) |
| Parametros totales | 55,50 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; resolucion de entrada de 640 x 640 pixeles |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (libreria `libreyolo`), fichero `LibreYOLO26xl-obj365.pt` de 223,3 MB |

## Arquitectura y entrenamiento
LibreYOLO26xl-obj365 es un detector de objetos de una etapa, del tipo YOLO, con backbone HGNetv2. El backbone parte del checkpoint de D-FINE entrenado sobre Objects365 (`dfine_x_obj365.pth`), que a su vez se inicializo con pesos de PaddleClas sobre ImageNet. Sobre esa base, el detector completo se entreno sobre Objects365 v2, con 365 clases y resolucion de entrada de 640 x 640 pixeles.

Los datos de entrenamiento son exclusivamente Objects365 v2 (version 2 del dataset de Objects365). No se indica en la informacion disponible el numero total de tokens, imagenes ni composicion detallada del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un detector). Tampoco se detallan innovaciones como decodificacion especulativa o mecanismos de atencion lineal. La familia LibreYOLO26 incluye variantes para deteccion, segmentacion, pose, orientacion (OBB) y clasificacion, con cinco tamanos (n, s, m, l, xl); este modelo corresponde a la variante extra large especializada en Objects365.

## Capacidades
- Deteccion de objetos en tiempo real sobre imagenes de 640 x 640 pixeles, con 365 clases de Objects365 v2.
- Salidas de cajas delimitadoras con puntuaciones de confianza (pipeline `object-detection`).
- Preentrenamiento para fine-tuning: el modelo esta concebido como inicializacion para entrenar sobre datasets propios con la API `model.train(data="dataset.yaml", epochs=100)` de `libreyolo`.
- Integracion en la familia LibreYOLO26, que ofrece variantes de segmentacion, pose, rotacion y clasificacion bajo la misma libreria.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje).
- Capacidades multilingues: no disponibles (modelo de vision).
- Capacidad especial: el modelo es la base de la que deriva LibreYOLO26xl (variante COCO de 80 clases), lo que permite reutilizar el checkpoint en problemas con clases distintas.

## Casos de uso
- Fine-tuning para deteccion de objetos en un dominio propio: el checkpoint cubre 365 clases de Objects365 v2 y sirve como inicializacion para entrenar un detector con las clases concretas de un cliente (por ejemplo, piezas industriales o productos de retail) con menos datos y menos epocas que desde cero.
- Deteccion generica en aplicaciones de vision en produccion: el modelo puede desplegarse en pipelines de camara o video para localizar objetos de las 365 clases con 40,65 de Box mAP 50:95, suficiente como capa de deteccion en sistemas de conteo o supervision.
- Inspeccion industrial: adaptando las clases a defectos o componentes, se emplea el backbone preentrenado en objetos genericos para acelerar la convergencia de un detector de defectos en linea de produccion.
- Retail y analisis de estanterias: la cobertura de 365 clases de Objects365 (mucha de ellas relacionadas con objetos cotidianos y productos) permite reconocer articulos y elementos de mobiliario sin entrenamiento adicional, o like base para afinar la taxonomia de SKUs.
- Sistemas de vigilancia y seguridad: deteccion de personas, vehiculos y objetos de interes en secuencias de video, con la posibilidad de reentrenar las clases para un entorno concreto (parkings, almacenes, recintos).
- Automatizacion de anotacion / preetiquetado: usar el modelo como generador de propuestas de cajas sobre imagenes nuevas para acelerar la creacion de datasets propios, que despues alimentan el fine-tuning de la variante afinada.
- Prototipos con la API de `libreyolo`: por su licencia Apache 2.0 y la simplicidad de la libreria, es adecuado para prototipar rapido un detector en un entorno de investigacion antes de decidir el tamano de modelo definitivo (n, s, m, l o xl).

## Benchmarks y rendimiento
Resultados declarados por el autor en el `model-index` de la model card (Box mAP 50:95 = 40,65 sobre Objects365 v2 val; el autor marca el resultado como no verificado). La tabla de la model card compara las cinco variantes de la familia sobre Objects365 v2:

| Modelo | Box mAP 50:95 | Box mAP 50 | Parametros (M) | FLOPs (G) |
|:--|--:|--:|--:|--:|
| LibreYOLO26n-obj365 | 21,7 | 30,6 | 3,46 | 9,1 |
| LibreYOLO26s-obj365 | 30,8 | 41,0 | 9,30 | 28,1 |
| LibreYOLO26m-obj365 | 32,9 | 43,1 | 12,53 | 39,6 |
| LibreYOLO26l-obj365 | 37,5 | 48,4 | 31,67 | 96,4 |
| LibreYOLO26xl-obj365 | 40,6 | 51,6 | 55,50 | 175,3 |

Nota del autor: las puntuaciones son sobre las imagenes de validacion de Objects365 v2 y no son comparables con las de COCO. No se han publicado resultados de benchmarks en otros datasets (COCO, MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; los modelos de la familia tienen puntuaciones COCO propias, pero corresponden a las variantes especificas de 80 clases (por ejemplo, LibreYOLO26xl con 57,7 de box mAP COCO), no a este checkpoint.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 55,50 M de parametros y pesos de 223,3 MB en `.pt`, la inferencia en precision completa (fp32) requiere aproximadamente 0,22 GB solo para los pesos, mas activaciones y buffers; el equivalente en fp16 es de unos 0,11 GB de pesos. La huella efectiva de memoria no se ha publicado.
- GPU recomendadas: no disponible. Por tamano de modelo y FLOPs (175,3 GFLOPs a 640 x 640), el perfil encaja con GPU de datacenter o de gama alta (A100, H100, L40S) para entrenamiento y con GPU consumer de gama alta (RTX 4090, RTX 4080) para inferencia.
- Cabe en GPU consumer: si, presumiblemente, por el tamano de pesos (223,3 MB); la informacion disponible no incluye mediciones que lo confirmen.
- Opciones de despliegue: la libreria oficial `libreyolo` (`pip install -U libreyolo`, desde la version 1.10.0), con carga mediante `LibreYOLO("LibreYOLO26xl-obj365.pt")`. La informacion disponible no menciona integracion con vLLM, llama.cpp, Ollama ni TGI (lo cual es esperable al no ser un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros (M) | Dataset de evaluacion | Box mAP 50:95 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| LibreYOLO26xl-obj365 | 55,50 | Objects365 v2 val | 40,65 | Apache 2.0 | Hugging Face (`LibreYOLO/LibreYOLO26xl-obj365`) |
| LibreYOLO26l-obj365 | 31,67 | Objects365 v2 val | 37,5 | Apache 2.0 | Hugging Face (`LibreYOLO/LibreYOLO26l-obj365`) |
| LibreYOLO26xl | no disponible | COCO (80 clases) | 57,7 | Apache 2.0 | Hugging Face (`LibreYOLO/LibreYOLO26xl`) |
| D-FINE (checkpoint inicial `dfine_x_obj365.pth`) | no disponible | no disponible | no disponible | no disponible | Hugging Face (`Peterande/D-FINE`) |

La comparativa justa es con las demas variantes de LibreYOLO26 sobre el mismo dataset Objects365 v2; frente a COCO no es comparable, segun advierte el propio autor. No se dispone de datos de otros detectores de referencia (YOLO de otras familias, DETR, etc.) sobre Objects365 v2 en la informacion proporcionada.

## Limitaciones y advertencias
- Las puntuaciones de la model card estan marcadas como no verificadas en el `model-index` (`"verified": false`).
- El modelo esta preentrenado sobre Objects365 v2 y no esta afinado para las 80 clases de COCO; para ese uso hay que emplear LibreYOLO26xl.
- Las metricas sobre Objects365 v2 no son comparables con las de COCO, segun indica el autor.
- No se especifican sesgos conocidos ni analisis de errores del modelo en la informacion disponible.
- Riesgo de falsos positivos o alucinaciones de deteccion en dominios fuera de la distribucion de Objects365: no hay datos publicados; es un caveat general de los detectores preentrenados en un dataset generico.
- La resolucion de entrada es fija a 640 x 640 pixeles; no se documentan esquemas multi-escala ni resoluciones alternativas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, pero exige incluir el aviso de licencia y los creditos de trabajos derivados (recogidos en el fichero NOTICE del repositorio).
- El modelo esta disponible unicamente en formato `.pt` para la libreria `libreyolo`; no se documentan conversiones a ONNX, TensorRT u otros formatos para despliegue en produccion.
- El modelo es de fecha reciente (creado el 24 de diciembre de 2026) y no registra descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Enlaces
- Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26xl-obj365
- Repositorio GitHub de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio GitHub del paper/repo LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Documentacion oficial de LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de todos los modelos LibreYOLO26: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo derivado para COCO (80 clases), LibreYOLO26xl: https://huggingface.co/LibreYOLO/LibreYOLO26xl
- Checkpoint inicial del backbone HGNetv2 (D-FINE): https://huggingface.co/Peterande/D-FINE/blob/main/dfine_x_obj365.pth
- Variantes de la familia Objects365: https://huggingface.co/LibreYOLO/LibreYOLO26n-obj365, https://huggingface.co/LibreYOLO/LibreYOLO26s-obj365, https://huggingface.co/LibreYOLO/LibreYOLO26m-obj365, https://huggingface.co/LibreYOLO/LibreYOLO26l-obj365
