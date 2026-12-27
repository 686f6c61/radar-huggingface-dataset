# LibreYOLO/LibreYOLO26s-obj365

## Resumen

LibreYOLO26s-obj365 es un detector de objetos en tiempo real de la familia LibreYOLO26, desarrollado por LibreYOLO y publicado en diciembre de 2026. Se trata de la variante de tamano "small" preentrenada sobre Objects365 v2, un dataset de 365 clases, y esta pensada como punto de partida para fine-tuning en datos propios en lugar de como detector final para las 80 clases de COCO.

El modelo procesa entradas de 640 x 640 pixeles con un backbone HGNetv2 inicializado desde el checkpoint Objects365 de D-FINE y despues entrenado de extremo a extremo sobre Objects365 v2. Cuenta con 9,30 millones de parametros y 28,1 GFLOPs, y alcanza un box mAP 50:95 de 30,83 en la validacion de Objects365 v2, cifra que lo situa entre la variante "n" (21,7) y la "m" (32,9) dentro de la propia familia.

Su relevancia practica reside en que cubre 365 categorias -mucho mas alla de las 80 de COCO- con un coste computacional bajo y licencia Apache 2.0, lo que facilita el ajuste fino en dominios especificos (retail, industria, logistica) sin partir de cero. El modelo se distribuye como pesos PyTorch (`.pt`) a traves de la libreria `libreyolo` a partir de la version 1.10.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para deteccion de objetos (backbone HGNetv2, familia YOLO) |
| Parametros totales | 9,30 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de 640 x 640 pixeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`, 37,7 MB) |
| FLOPs | 28,1 G |
| Clases | 365 (Objects365 v2) |
| Resolucion de entrada | 640 x 640 |
| SHA-256 | `f1715a29c3c7e0352ae177a2680e7584239a88c8de515cc424bc194c45126f3b` |

## Arquitectura y entrenamiento

LibreYOLO26s-obj365 es un detector de objetos de la familia YOLO con backbone HGNetv2. El backbone se inicializa con los pesos del checkpoint de Objects365 de D-FINE (`dfine_m_obj365.pth`), que a su vez parte de pesos ImageNet de PaddleClas. Sobre esa base, el detector completo se entrena sobre Objects365 v2. La model card no detalla la composicion exacta del dataset de entrenamiento, el numero de epocas, el numero de imagenes ni el uso de tecnicas como RLHF o DPO, que no aplican a un detergente de deteccion.

No se documentan innovaciones tecnicas adicionales, decodificacion especulativa ni mecanismos de atencion especiales en la informacion disponible. La model card se limita a indicar el procedimiento de inicializacion y el dataset de entrenamiento. Tampoco se publica el rendimiento con cuantizacion de la libreria `libreyolo` ni datos de latencia medidos.

## Capacidades

- Deteccion de objetos con cajas delimitadoras sobre 365 clases de Objects365 v2.
- Entrada de imagenes fija de 640 x 640 pixeles.
- Punto de partida para fine-tuning sobre datasets propios porque cubre mas clases que COCO.
- Integracion en el ecosistema `libreyolo` (la version 1.10.0 o superior es necesaria; los pesos se descargan en el primer uso).
- No hay soporte de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, multilingue, vision multimodal, audio, thinking mode ni otras capacidades fuera de la deteccion de objetos.

## Casos de uso

- **Fine-tuning en dominios especificos de retail**: el modelo puede reentrenarse con imagenes de productos propios para detectar categorias no presentes en COCO (por ejemplo, tipos de envase o de estanteria), ya que su preentrenamiento en Objects365 cubre 365 clases y proporciona representaciones mas generales que un detector COCO de 80 clases.
- **Deteccion de objetos en logistica y almacenes**: se puede utilizar como base para detectar pallets, cajas y equipos de manipulacion en imagenes de 640 x 640; sus 28,1 GFLOPs permiten ejecutar inferencia en tiempo real en GPU de gama media.
- **Preprocesado de pipelines de vision en produccion**: sirve como etapa de deteccion previa a tareas de clasificacion, recorte o medicion de dimensiones, aprovechando la salida de cajas en el formato de la libreria `libreyolo`.
- **Prototipado rapido de proyectos de deteccion**: con `LibreYOLO("LibreYOLO26s-obj365.pt")` y `model.train(data="dataset.yaml", epochs=100)` se puede lanzar un fine-tuning en pocas lineas, lo que lo hace adecuado para validar ideas de investigacion con presupuesto computacional limitado.
- **Transferencia hacia variantes especializadas de la familia**: al ser el checkpoint Objects365 precursado del modelo `LibreYOLO26s` de 80 clases COCO, puede usarse como punto intermedio para construir detectores de segmentacion, pose, orientacion o clasificacion si se dispone de capacidad de entrenamiento.
- **Sistemas de vigilancia y conteo de clases poco frecuentes**: las 365 clases de Objects365 incluyen categorias que no aparecen en COCO, lo que permite cubrir escenarios con objetos diversos sin reentrenar desde cero.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (valor `verified: false`):

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| LibreYOLO26s-obj365 | Objects365 v2 val | Box mAP 50:95 | 30,83 |
| LibreYOLO26s-obj365 | Objects365 v2 val | Box mAP 50 | 41,0 |

Comparativa dentro de la familia LibreYOLO26 en Objects365 v2 val, segun la model card:

| Modelo | Box mAP 50:95 | Box mAP 50 | Parametros (M) | FLOPs (G) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-obj365 | 21,7 | 30,6 | 3,46 | 9,1 |
| LibreYOLO26s-obj365 | 30,8 | 41,0 | 9,30 | 28,1 |
| LibreYOLO26m-obj365 | 32,9 | 43,1 | 12,53 | 39,6 |
| LibreYOLO26l-obj365 | 37,5 | 48,4 | 31,67 | 96,4 |
| LibreYOLO26xl-obj365 | 40,6 | 51,6 | 55,50 | 175,3 |

La model card advierte expresamente de que estas puntuaciones son sobre Objects365 v2 y no son comparables con metricas COCO. No se han publicado resultados de benchmarks en la informacion disponible para tareas distintas de la deteccion en Objects365 v2.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la informacion publicada; con 9,30 M de parametros y 28,1 GFLOPs por imagen a 640 x 640, la huella de pesos es inferior a 100 MB y la mayor parte del consumo de memoria vendra de las activaciones y del tamaño de lote.
- **GPU recomendadas**: no disponible; no se especifican modelos de GPU en la model card.
- **Cabe en GPU de consumo**: si, previsiblemente en cualquier GPU de consumo reciente con suficientes unidades de computo; no se publica la memoria minima requerida.
- **Opciones de despliegue**: la libreria `libreyolo` (version 1.10.0 o superior) con PyTorch; no se documentan exportaciones a ONNX, TensorRT, GGUF ni otros formatos.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Contexto / entrada | Rendimiento (Objects365 v2) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| LibreYOLO26s-obj365 | 9,30 | 640 x 640 | 30,8 mAP 50:95 / 41,0 mAP 50 | Apache 2.0 | Hugging Face, libreria `libreyolo` |
| LibreYOLO26n-obj365 | 3,46 | 640 x 640 | 21,7 mAP 50:95 / 30,6 mAP 50 | Apache 2.0 (segun familia) | Hugging Face |
| LibreYOLO26m-obj365 | 12,53 | 640 x 640 | 32,9 mAP 50:95 / 43,1 mAP 50 | Apache 2.0 (segun familia) | Hugging Face |
| LibreYOLO26s (COCO) | no disponible en la ficha | 640 x 640 | 50,7 box mAP COCO | Apache 2.0 (segun familia) | Hugging Face |

No se dispone de datos de modelos de otras familias (por ejemplo, D-FINE, YOLOv11 u otros) en la informacion proporcionada, por lo que no se incluye comparacion directa.

## Limitaciones y advertencias

- Las metricas declaradas tienen `verified: false` en el model-index, es decir, no estan verificadas de forma independiente.
- Las puntuaciones de Objects365 v2 no son comparables con las de COCO; no se deben mezclar en evaluaciones.
- No se documentan sesgos conocidos, riesgo de alucinacion (no aplica a un detector) ni limitaciones de idioma, porque el modelo no procesa texto.
- El modelo esta disenado como checkpoint de preentrenamiento para fine-tuning; usarlo directamente para las 80 clases COCO no es el proposito declarado (para ello la model card remite a `LibreYOLO26s`).
- No se publican datos de cuantizacion, exportacion a otros formatos, latencia ni requisitos de hardware.
- El repo de Hugging Face aparece con 0 descargas y 0 likes y con un tamano de 0,0 GB, lo que sugiere un despliegue reciente y sin traccion publica documentada.
- La licencia Apache 2.0 permite uso comercial, pero las atribuciones de trabajos previos (D-FINE, PaddleClas, HGNetv2) se recogen en el fichero `NOTICE` del repositorio, que conviene revisar antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26s-obj365
- Repositorio GitHub de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio GitHub de LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Documentacion: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de modelos LibreYOLO26 en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo COCO equivalente: https://huggingface.co/LibreYOLO/LibreYOLO26s
- Checkpoint base de D-FINE: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_m_obj365.pth
