# LibreYOLO/LibreYOLO26s

## Resumen

LibreYOLO26s es un detector de objetos en tiempo real de tamano pequeno (9,18 millones de parametros) desarrollado por el proyecto LibreYOLO, entrenado para detectar las 80 clases del conjunto COCO con entradas de 640 x 640 pixeles. Forma parte de la familia LibreYOLO26, que cubre cinco escalas (n, s, m, l, xl) y seis tareas (deteccion, segmentacion, pose, orientacion, clasificacion y pretrain en Objects365).

El modelo resuelve el problema de la deteccion de objetos en produccion con requisitos de baja latencia: sobre una GPU T4 declara 3,78 ms por imagen con una precision de 50,69 mAP box 50:95 en COCO val2017, lo que lo situa en una relacion precision/latencia competitiva dentro de su rango de parametros. Ademas, se distribuye bajo licencia Apache 2.0, una alternativa permisiva frente a licencias mas restrictivas habituales en la familia YOLO.

Es relevante ahora porque el modelo es un fine-tune sobre un pretrain de Objects365 v2 (LibreYOLO26s-obj365), lo que mejora la capacidad de aprendizaje con datos propios: el autor reporta 59,7 mAP en la evaluacion RF100-VL de fine-tuning, por encima de otros YOLO populares del mismo tamano segun el grafico de la model card. No se dispone de informacion sobre arquitectura interna mas alla del backbone citado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de una etapa de la familia YOLO con backbone HGNetv2 (detalles internos no disponibles) |
| Parametros totales | 9,18 M |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision); resolucion de entrada 640 x 640 pixeles |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint `.pt` (PyTorch) consumido por la libreria `libreyolo` |

Coste computacional declarado: 27,5 GFLOPs.

## Arquitectura y entrenamiento

LibreYOLO26s es un detector de una etapa orientado a inferencia en tiempo real, con un backbone HGNetv2. La model card indica que el backbone parte del checkpoint de Objects365 de D-FINE (`dfine_m_obj365.pth`), que a su vez se inicializo con pesos de PaddleClas entrenados en ImageNet. No se detalla en la informacion disponible la estructura del cuello (neck) ni de la cabeza de deteccion, ni si emplea asignacion dinamica de etiquetas, NMS libre u otras tecnicas de la familia YOLO.

El entrenamiento se describe en tres etapas: inicializacion del backbone desde D-FINE/Objects365, entrenamiento completo del detector sobre Objects365 v2 (que produce el checkpoint `LibreYOLO26s-obj365`) y, como modelo final, un fine-tune sobre el dataset COCO. La model card se trunca en el tercer punto, por lo que no se dispone de informacion sobre numero de tokens o imagenes vistas, aumentos de datos, funcion de perdida, ni sobre si se aplico alguna fase de ajuste adicional. Tampoco hay datos publicados sobre tecnicas de decodificacion especulativa o mecanismos de atencion.

## Capacidades

- Deteccion de objetos en tiempo real sobre las 80 clases de COCO, con entradas de 640 x 640 pixeles.
- Salida de cajas delimitadoras con puntuaciones de confianza; el pipeline declarado es `object-detection`.
- Integracion con la libreria `libreyolo` (version 1.10.0 o superior) mediante la clase `LibreYOLO`, con guardado de resultados visuales (`save=True`).
- Capacidad de fine-tuning sobre datos propios: el autor reporta 59,7 mAP en la evaluacion RF100-VL, pensada para medir la adaptacion a conjuntos de imagenes reales.
- Variantes relacionadas en la misma familia para otras tareas: segmentacion de instancias, estimacion de pose, deteccion orientada (OBB) y clasificacion de imagen.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni procesamiento de lenguaje, al ser un modelo exclusivamente de vision.

## Casos de uso

- Videovigilancia y analisis de aforo: el modelo procesa fotogramas de 640 x 640 en 3,78 ms sobre una T4, lo que permite analizar multiples flujos de camara por GPU y contar personas o vehiculos en tiempo real.
- Sistemas de control de calidad industrial: con 9,18 M de parametros y 27,5 GFLOPs, puede desplegarse en GPU de gama de entrada o incluso en dispositivos edge con cuantizacion, detectando defectos tras un fine-tune con imagenes de la propia linea de produccion.
- Deteccion de obstaculos en robotica y vehiculos: la latencia de milisegundos y la licencia Apache 2.0 facilitan la integracion en sistemas embebidos y en productos comerciales sin obligaciones de copyleft.
- Inventario y analisis de estanterias en comercio minorista: el pretrain en Objects365 v2 mejora la adaptacion a dominios nuevos, de modo que un fine-tune con fotografias del propio catalogo identifica productos con poco etiquetado.
- Preprocesado para pipelines de vision por computador: generar cajas y recortes de objetos para alimentar modelos posteriores de OCR, reconocimiento o clasificacion, reduciendo el coste computacional sobre regiones de interes.
- Aplicaciones de seguridad y movilidad en entornos urbanos: la variante OBB de la misma familia permite detectar vehiculos orientados en imagenes aereas o satelitales, mientras que la variante s de deteccion cubre el caso general.
- Prototipado rapido y desarrollo con Colab: el modelo se carga con una sola llamada en `libreyolo` y los pesos se descargan en el primer uso, lo que reduce la friccion para evaluaciones academicas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (perdida de precision en magnitud, sin verificar de forma independiente: `verified: false`):

| Modelo | COCO Box mAP 50:95 | Parametros (M) | FLOPs (G) | Latencia T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n | 41,8 | 3,38 | 8,7 | 1,80 |
| LibreYOLO26s | 50,69 (50,7 en la tabla) | 9,18 | 27,5 | 3,78 |
| LibreYOLO26m | 52,4 | 12,37 | 38,7 | 4,70 |
| LibreYOLO26l | 56,0 | 31,39 | 95,1 | 8,54 |
| LibreYOLO26xl | 57,7 | 55,18 | 173,8 | 14,00 |

Datos adicionales declarados en la model card:

| Metrica | Valor |
|---|---:|
| COCO val2017, Box mAP 50:95 (model-index) | 50,69 |
| RF100-VL fine-tuning mAP | 59,7 |
| Objects365 mAP de la variante pretrain `LibreYOLO26s-obj365` | 30,8 |
| Mask mAP (variante seg) | 43,5 |
| Keypoint mAP (variante pose) | 66,3 |
| Rotated mAP (variante obb) | 40,1 |
| Top-1 (variante cls) | 75,4 |

Metodologia de los benchmarks: documentada en el repositorio del paper (`libreyolo26#results` y `libreyolo26#fine-tuning`), no detallada en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 9,18 M de parametros en precision completa, el peso de los pesos ronda unas decenas de MB; el consumo real vendra dominado por las activaciones a 640 x 640 y por el espacio de trabajo de la libreria.
- GPU recomendadas: el fabricante publica latencia sobre una NVIDIA T4 (3,78 ms por imagen), lo que indica un diseno orientado a inferencia en GPU de centros de datos de gama media y dispositivos edge.
- GPU de consumo: por tamano y FLOPs, es previsible que quepa en tarjetas de consumo actuales (RTX 3060, RTX 4090), aunque no se han publicado mediciones concretas.
- Opciones de despliegue: la ruta oficial es la libreria `libreyolo` (Python, PyTorch, formatos `.pt`). No se documentan exportaciones a ONNX, TensorRT, OpenVINO, TFLite, GGUF ni soporte en vLLM, llama.cpp u Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: 3,78 ms por imagen sobre T4 segun el autor (no se indica tamano de lote, precision numerica ni si incluye pre/postprocesado). No se publica throughput agregado en imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Prestaciones declaradas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreYOLO26s | 9,18 M | 640 x 640 | 50,69 mAP COCO; 3,78 ms en T4 | Apache 2.0 | Hugging Face + libreria `libreyolo` |
| LibreYOLO26n | 3,38 M | 640 x 640 | 41,8 mAP COCO; 1,80 ms en T4 | Apache 2.0 | Hugging Face + libreria `libreyolo` |
| LibreYOLO26m | 12,37 M | 640 x 640 | 52,4 mAP COCO; 4,70 ms en T4 | Apache 2.0 | Hugging Face + libreria `libreyolo` |
| Otros YOLO populares del mismo tamano | No disponible en la informacion proporcionada | No disponible | La model card afirma que LibreYOLO26s supera a otros YOLO de tamano similar en RF100-VL (59,7 mAP), sin cifras de los competidores | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados numericos de modelos comparables de terceros (por ejemplo, variantes de Ultralytics o RT-DETR) para construir una comparativa cuantitativa.

## Limitaciones y advertencias

- Ambito cerrado de clases: el modelo esta entrenado para las 80 clases de COCO; cualquier dominio nuevo exige fine-tuning.
- Verificacion de resultados: los benchmarks del model-index estan marcados con `verified: false`; las cifras proceden del propio autor y no de una evaluacion independiente.
- Sesgos del dataset: no se documenta la composicion ni el balance geografico de COCO ni de Objects365 v2, por lo que pueden persistir sesgos de representacion de objetos y escenas.
- Riesgo de alucinacion y falsos positivos: como todo detector, puede producir detecciones espurias con baja confianza y fallar en objetos muy pequenos, ocluidos o con iluminacion adversa; no se publican curvas de precision/recall ni umbrales recomendados.
- Limitaciones de informacion de entrenamiento: la model card se trunca en la descripcion del entrenamiento y no detalla hiperparametros, epocas ni tecnicas de aumentos.
- Limitaciones de despliegue: solo se documenta el formato `.pt` con la libreria `libreyolo`; quien necesite ONNX o TensorRT debera exportar y validar por su cuenta.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, pero conviene revisar las licencias de los datasets y checkpoints de origen (COCO, Objects365 v2, pesos de D-FINE y PaddleClas) si se reentrena o redistribuye el modelo.
- Corto historial del modelo: el repositorio se creo el 24 de diciembre de 2026 y registra 0 descargas y 0 likes en el momento de redactar esta ficha, por lo que aun no existe validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26s
- Repositorio principal: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper (metodologia de resultados y fine-tuning): https://github.com/LibreYOLO/libreyolo26
- Documentacion: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion completa de modelos: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Checkpoint base Objects365: https://huggingface.co/LibreYOLO/LibreYOLO26s-obj365
- Variantes de la familia: [LibreYOLO26n](https://huggingface.co/LibreYOLO/LibreYOLO26n), [LibreYOLO26s-seg](https://huggingface.co/LibreYOLO/LibreYOLO26s-seg), [LibreYOLO26s-pose](https://huggingface.co/LibreYOLO/LibreYOLO26s-pose), [LibreYOLO26s-obb](https://huggingface.co/LibreYOLO/LibreYOLO26s-obb), [LibreYOLO26s-cls](https://huggingface.co/LibreYOLO/LibreYOLO26s-cls), [LibreYOLO26m](https://huggingface.co/LibreYOLO/LibreYOLO26m), [LibreYOLO26l](https://huggingface.co/LibreYOLO/LibreYOLO26l), [LibreYOLO26xl](https://huggingface.co/LibreYOLO/LibreYOLO26xl)
- Pesos de referencia de D-FINE: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_m_obj365.pth
- Benchmark RF100-VL: https://rf100-vl.org
