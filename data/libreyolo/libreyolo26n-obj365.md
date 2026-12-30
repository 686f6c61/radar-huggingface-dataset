# LibreYOLO/LibreYOLO26n-obj365

## Resumen
LibreYOLO26n-obj365 es el detector de objetos de tamano nano de la familia LibreYOLO26, desarrollado por el proyecto LibreYOLO (autor: Xuban Ceccon) y entrenado sobre las 365 clases del conjunto Objects365 v2. Funciona sobre imagenes de 640 x 640 pixeles y esta planteado como punto de partida para fine-tuning en datos propios, mas que como modelo final para las 80 clases de COCO (para ese caso el proyecto publica LibreYOLO26n, afinado desde este mismo modelo).

Con 3,46 millones de parametros y 9,1 GFLOPs, obtiene un Box mAP 50:95 de 21,7 y un Box mAP 50 de 30,6 en la validacion de Objects365 v2. Su interes practico radica en que cubre un espacio de etiquetas mucho mas amplio que COCO con un coste computacional minimo, lo que lo convierte en un checkpoint de preentrenamiento util para dominios con objetos poco frecuentes.

Se distribuye bajo licencia Apache 2.0 con pesos en formato PyTorch (`.pt`, 14,2 MB) y se consume a traves de la libreria `libreyolo` (a partir de la version 1.10.0). Es un modelo de vision por computador, sin capacidades de lenguaje ni de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de una etapa de la familia LibreYOLO26, con backbone HGNetv2 |
| Parametros totales | 3,46 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; resolucion de entrada 640 x 640 pixeles) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos se ofrecen en `float32` estandar de PyTorch, `.pt`) |
| Idiomas soportados | No aplica (modelo de vision; no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), 14,2 MB, SHA-256 `9e2472c173a4b86d3347eba54c9c87bd34baef4bc3a93555094018383a67c5f5` |

Ficha adicional: pipeline `object-detection`, libreria `libreyolo`, 365 clases de salida, coste de 9,1 GFLOPs por inferencia a 640 x 640.

## Arquitectura y entrenamiento
LibreYOLO26n es el modelo nano de una familia de detectores de una etapa con variantes n, s, m, l y xl, y variantes de tarea (deteccion, segmentacion, pose, orientacion y clasificacion). El backbone del modelo parte del checkpoint de Objects365 de D-FINE, `dfine_s_obj365.pth`, que a su vez deriva de pesos de PaddleClas entrenados en ImageNet; las primeras capas son propias del proyecto y no provienen de ese fichero.

El entrenamiento del detector completo se realizo sobre Objects365 v2, el conjunto de 365 clases que da nombre al checkpoint. La informacion disponible no detalla el numero total de tokens ni de imagenes vistas, la composicion exacta del dataset, el esquema de aumentos ni si se empleo RLHF, DPO o tecnicas de destilacion; tampoco se documentan innovaciones como decodificacion especulativa o attention lineal. Las puntuaciones publicadas en el model card indican que son resultados de validacion no verificados (`verified: false`).

## Capacidades
- Deteccion de objetos en imagen: devuelve cajas delimitadoras con clase y puntuacion sobre 365 categorias de Objects365 v2.
- Inferencia en tiempo real: 9,1 GFLOPs y 3,46 M de parametros permiten ejecucion de alta velocidad en CPU y en GPU de gama baja.
- Entrada de imagen fija de 640 x 640 pixeles.
- Punto de partida para fine-tuning: el modelo esta pensado para reentrenarse con datos propios mediante `model.train(data="dataset.yaml", epochs=100)`.
- Base de la cadena de modelos LibreYOLO26: LibreYOLO26n (80 clases COCO) se afinó desde este checkpoint.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto, vision-lenguaje, audio ni capacidades multilingues.

## Casos de uso
- Fine-tuning para deteccion de objetos de dominio especifico: el modelo ofrece 365 clases preaprendidas y un coste de entrenamiento bajo (3,46 M de parametros), por lo que sirve como inicializacion en conjuntos propios pequenos donde un detector entrenado desde cero sobreajustaria.
- Vigilancia y analitica de video en el borde: con 9,1 GFLOPs por fotograma a 640 x 640, cabe en dispositivos embebidos y permite procesar flujos de camara sin GPU dedicada.
- Inventario y conteo de objetos en comercio: las 365 clases de Objects365 cubren una taxonomia amplia de productos y utiles, lo que reduce el trabajo de etiquetado al adaptar solo las clases de interes.
- Automatizacion de inspeccion industrial: se afina con imagenes de la linea de produccion y se despliega en inferencia local; la ventana fija de 640 x 640 obliga a trocear imagenes de alta resolucion si los defectos son pequenos.
- Trazabilidad en almacen y logistica: deteccion de palets, cajas, vehiculos y equipos en imagenes de camaras fijas, con las clases ya presentes en Objects365 como base.
- Generacion de pseudoetiquetas para acelerar el etiquetado: el modelo propone cajas sobre imagenes nuevas y un revisor humano las corrige, aprovechando las 365 categorias preentrenadas.
- Prototipado rapido de aplicaciones de vision: instalacion con `pip install -U libreyolo` y carga de un fichero de 14,2 MB permiten validar una idea de deteccion en minutos antes de comprometer recursos de entrenamiento.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre Objects365 v2 val (Box mAP 50:95 y Box mAP 50), junto con los modelos de la misma familia publicados en el model card:

| Modelo | Box mAP 50:95 | Box mAP 50 | Parametros (M) | FLOPs (G) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-obj365 | 21,7 | 30,6 | 3,46 | 9,1 |
| LibreYOLO26s-obj365 | 30,8 | 41,0 | 9,30 | 28,1 |
| LibreYOLO26m-obj365 | 32,9 | 43,1 | 12,53 | 39,6 |
| LibreYOLO26l-obj365 | 37,5 | 48,4 | 31,67 | 96,4 |
| LibreYOLO26xl-obj365 | 40,6 | 51,6 | 55,50 | 175,3 |

El model-index del repositorio declara un valor de 21,67 para Box mAP 50:95 en Objects365 v2 val, marcado como no verificado. El autor advierte explicitamente de que estas puntuaciones no son comparables con resultados de COCO. No se han publicado en la informacion disponible resultados de benchmarks de otros conjuntos (COCO, LVIS, etc.) para este checkpoint.

## Requisitos de hardware
- VRAM estimada para inferencia: entorno inferior a 1 GB en `float32`; los pesos ocupan 14,2 MB y el cuello de botella es el mapa de activaciones a 640 x 640, no los parametros.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM; el modelo se ejecuta sin problemas en RTX 3050, RTX 4060, T4, L4 o A100, aunque estas dos ultimas quedan muy sobredimensionadas.
- GPU consumer: si cabe en practicamente cualquier GPU consumer moderna, incluidas GTX 1650 o inferiores, y es viable en CPU.
- Opciones de despliegue: la via documentada es la libreria `libreyolo` (`from libreyolo import LibreYOLO`), mas el notebook de inicio rapido del repositorio. La informacion disponible no menciona exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI, que ademas no aplican a un detector.
- Latencia y throughput: no disponibles en la informacion proporcionada; los 9,1 GFLOPs por inferencia sugieren margen para tiempo real, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreYOLO26n-obj365 | 3,46 M | 640 x 640 | 21,7 Box mAP 50:95 (Objects365 v2) | Apache 2.0 | HF: LibreYOLO/LibreYOLO26n-obj365 |
| LibreYOLO26s-obj365 | 9,30 M | 640 x 640 | 30,8 Box mAP 50:95 (Objects365 v2) | Apache 2.0 | HF: LibreYOLO/LibreYOLO26s-obj365 |
| LibreYOLO26n (COCO, 80 clases) | No disponible en la informacion | 640 x 640 | 41,8 Box mAP (COCO, 80 clases) | Apache 2.0 | HF: LibreYOLO/LibreYOLO26n |
| Otros detectores preentrenados en Objects365 (p. ej. D-FINE) | No disponible en la informacion para una comparacion directa | No disponible | No disponible | No disponible | No disponible |

La comparacion con D-FINE u otros detectores preentrenados en Objects365 no puede cerrarse porque la informacion proporcionada no incluye sus parametros, contexto de entrada ni metricas bajo la misma evaluacion.

## Limitaciones y advertencias
- Las metricas declaradas (Box mAP 50:95 de 21,67) figuran como no verificadas en el model-index; conviene reproducirlas antes de tomar decisiones de produccion.
- Las puntuaciones estan medidas en Objects365 v2 y el autor advierte de que no son comparables con las de COCO; mezclar cifras de ambos conjuntos induce a error.
- La resolucion de entrada es fija a 640 x 640, lo que penaliza la deteccion de objetos muy pequenos en imagenes de alta resolucion salvo que se troceen.
- Es un modelo de vision: no procesa texto, no responde a instrucciones y no dispone de capacidades de razonamiento ni de herramientas.
- Riesgo de alucinacion entendido como falsos positivos y clasificaciones erroneas en clases poco representadas de la taxonomia de 365 categorias; no hay calibracion de confianza documentada.
- No se documentan sesgos por origen demografico, geografico o de iluminacion, pero la ausencia de esa informacion no implica ausencia de sesgo.
- Requiere la libreria `libreyolo` 1.10.0 o superior; la compatibilidad con otros formatos de despliegue no esta documentada.
- La licencia Apache 2.0 permite uso comercial, pero las atribuciones de los trabajos previos (D-FINE, PaddleClas, HGNetv2) deben conservarse segun el fichero NOTICE del repositorio.
- Repositorio de 0,0 GB y solo 97 descargas y 1 like en el momento de la consulta: ecosistema y validacion externa aun muy limitados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26n-obj365
- Modelo COCO relacionado: https://huggingface.co/LibreYOLO/LibreYOLO26n
- Coleccion completa LibreYOLO26: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Repositorio GitHub de la libreria: https://github.com/LibreYOLO/libreyolo
- Repositorio GitHub del modelo (paper repo): https://github.com/LibreYOLO/libreyolo26
- Documentacion: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Checkpoint de partida del backbone (D-FINE): https://huggingface.co/Peterande/D-FINE/blob/main/dfine_s_obj365.pth
- Imagen de portada: https://huggingface.co/datasets/LibreYOLO/LibreYOLO26-assets/resolve/main/banner-LibreYOLO26n-obj365.png
- Citacion: doi 10.5281/zenodo.25725781
