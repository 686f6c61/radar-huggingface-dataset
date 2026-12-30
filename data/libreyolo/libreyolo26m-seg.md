# LibreYOLO/LibreYOLO26m-seg

## Resumen

LibreYOLO26m-seg es el modelo de tamano medio de la familia LibreYOLO26 para segmentacion de instancias, desarrollado por LibreYOLO y publicado bajo licencia Apache 2.0. Se trata de un detector YOLO de tercera generacion en la variante "seg" que devuelve, para cada objeto detectado, tanto su caja delimitadora como su mascara binaria de pixeles. El modelo esta entrenado sobre las 80 clases de COCO y trabaja con entradas de 640 x 640 pixeles.

Con 13,41 millones de parametros y 45,7 GFLOPs, el modelo alcanza un Mask mAP 50:95 de 45,4 sobre COCO val2017, declarado por el autor en el model-index. En una GPU NVIDIA T4 el coste de inferencia declarado es de 6,08 ms por imagen, lo que lo situa en el rango de tiempo real para pipelines de vision por computador.

Su relevancia actual radica en la combinacion de licencia permisiva (Apache 2.0), pesos de solo 54,4 MB en formato `.pt`, y una jerarquia de modelos de cinco tamanos (n, s, m, l, xl) que permite escalar entre despliegue en borde y servidores de alta precision. El modelo deriva de LibreYOLO/LibreYOLO26m mediante fine-tuning especifico de segmentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de deteccion tipo YOLO (variante de segmentacion de instancias) con backbone HGNetv2 |
| Parametros totales | 13,41 M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; resolucion de entrada fija de 640 x 640 pixeles |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch) segun el ejemplo de la model card; peso del archivo 54,4 MB, SHA-256 `10d7dee3fd6fd5ad3d487dfccaf4ae428efd8b4e78da19fbd0a922d20e36033b` |

Datos adicionales declarados por el autor: FLOPs 45,7 G, latencia 6,08 ms en T4, tarea `image-segmentation`, pipeline `image-segmentation`, libreria `libreyolo` (disponible desde LibreYOLO 1.10.0), tamano del repositorio 0,1 GB.

## Arquitectura y entrenamiento

El modelo es una red convolucional de la familia YOLO orientada a segmentacion de instancias, con backbone HGNetv2 y cabeza multi-tarea que produce cajas y mascaras. La documentacion del autor indica que el backbone parte del checkpoint de D-FINE sobre Objects365 (`dfine_m_obj365.pth`), que a su vez arranco con pesos de PaddleClas en ImageNet.

El proceso de entrenamiento documentado consta de cuatro pasos encadenados: (1) carga de pesos del backbone HGNetv2 preentrenado; (2) entrenamiento del detector completo sobre Objects365 v2, que produce LibreYOLO26m-obj365; (3) fine-tuning sobre COCO train2017, que produce LibreYOLO26m; (4) fine-tuning adicional del detector sobre COCO train2017 para la tarea de segmentacion de instancias, que da lugar a este LibreYOLO26m-seg. No se detalla en la informacion disponible el numero total de tokens, imagenes o iteraciones, ni la presencia de tecnicas como RLHF, DPO o decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Segmentacion de instancias por objeto: devuelve caja delimitadora y mascara binaria para cada instancia detectada.
- Deteccion de las 80 clases del dataset COCO.
- Entrada de imagen fija de 640 x 640 pixeles.
- Inferencia en tiempo real (6,08 ms por imagen en T4 segun el autor).
- Uso programatico mediante la libreria `libreyolo`: `LibreYOLO("LibreYOLO26m-seg.pt")`, con opcion `save=True`.
- Descarga automatica de pesos en el primer uso.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural, al ser un modelo puramente de vision.

## Casos de uso

- **Control de calidad industrial**: segmentar piezas y detectar defectos con mascaras por objeto permite contar instancias y medir areas afectadas en linea de produccion. Los 6,08 ms por imagen en T4 lo hacen compatible con cadencias de inspeccion de alta velocidad.
- **Analisis de imagenes medicas asistido**: la segmentacion por instancia permite aislar lesiones, organos o celulas en imagenes 2D. La licencia Apache 2.0 facilita su integracion en entornos hospitalarios sin restricciones virales.
- **Automatizacion de tareas en robotica movil o drones**: la combinacion de mascaras y cajas por objeto ayuda a la planificacion de trayectorias de manipulacion o de evitacion de obstaculos en tiempo real con resolucion de 640 x 640.
- **Recuento y monitorizacion de aforos**: en camaras de peatones, trafico o tiendas, la segmentacion por instancia permite contar personas o vehiculos con mayor precision que la deteccion por cajas, especialmente cuando hay solapamiento.
- **Procesamiento de imagenes de satelite y teledeteccion**: la segmentacion de instancias sirve para inventariar edificios, vehiculos, buques o cultivos. El tamano de modelo permitido escalar de la variante n a xl segun la precision requerida.
- **Sistemas de moderacion visual**: segmentar objetos en imagenes subidas por usuarios para marcar contenido no permitido o aislar regiones de interes antes de un analisis adicional con un modelo mas grande.
- **Preprocesado para pipelines de datos**: recortar objetos segmentados (personas, productos, vehiculos) para alimentar modelos de clasificacion o busqueda visual, reduciendo ruido de fondo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (Mask mAP 50:95 sobre COCO val2017, latencia en NVIDIA T4):

| Modelo | Mask mAP 50:95 | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-seg | 36,3 | 3,61 | 9,8 | 2,34 |
| LibreYOLO26s-seg | 43,5 | 9,74 | 31,6 | 4,84 |
| **LibreYOLO26m-seg** | **45,4** | **13,41** | **45,7** | **6,08** |
| LibreYOLO26l-seg | 48,0 | 33,13 | 106,1 | 10,52 |
| LibreYOLO26xl-seg | 49,5 | 57,46 | 189,0 | 16,13 |

No se han publicado en la informacion disponible otros benchmarks (por ejemplo, comparativas frente a terceros como YOLOv8-seg, YOLO11-seg o Mask R-CNN) ni resultados en otras resoluciones.

## Requisitos de hardware

- **VRAM estimada**: no proporcionada por el autor. Como referencia practica, el archivo de pesos ocupa 54,4 MB y el modelo tiene 13,41 M de parametros, lo que hace que las necesidades de VRAM sean reducidas; no se declara una cifra de VRAM concreta.
- **GPU recomendadas**: la unica GPU de referencia con latencia publicada es NVIDIA T4 (6,08 ms por imagen). No se declaran mediciones en A100, H100, RTX 4090 u otras.
- **Consumer GPU**: no se documenta explicitamente, pero por tamano (54,4 MB de pesos) y FLOPs (45,7 G) es razonable esperar que quepa en GPUs de consumo actuales; no obstante, el autor no ofrece cifras para modelos concretos.
- **Opciones de despliegue**: la libreria oficial `libreyolo` (Python, desde la version 1.10.0) es la via documentada; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a modelos de vision de este tipo.
- **Latencia y throughput**: 6,08 ms por imagen en T4 segun el autor. No se publica throughput agregado ni mediciones de latencia en CPU u otros aceleradores.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Contexto / resolucion | Mask mAP 50:95 (COCO) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| LibreYOLO26m-seg | 13,41 | 640 x 640 | 45,4 | Apache 2.0 | Hugging Face (LibreYOLO/LibreYOLO26m-seg) |
| LibreYOLO26s-seg | 9,74 | 640 x 640 | 43,5 | Apache 2.0 | Hugging Face (LibreYOLO/LibreYOLO26s-seg) |
| LibreYOLO26l-seg | 33,13 | 640 x 640 | 48,0 | Apache 2.0 | Hugging Face (LibreYOLO/LibreYOLO26l-seg) |
| Otros modelos de segmentacion tipo YOLO de terceros | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

La informacion disponible solo permite comparar dentro de la propia familia LibreYOLO26; no se han incluido comparativas con modelos de otros desarrolladores porque no aparecen datos en el material proporcionado.

## Limitaciones y advertencias

- **Sesgos**: no se documentan sesgos conocidos, pero al entrenarse sobre COCO y Objects365 hereda la distribucion y los sesgos de esos datasets (clases sesgadas hacia objetos cotidianos, predominio de imagenes de internet).
- **Riesgo de alucinacion**: como modelo de vision, el riesgo se traduce en detecciones o mascaras espurias en imagenes fuera de dominio o con objetos de clases no cubiertas por COCO.
- **Limites de contexto y entrada**: la resolucion de entrada es fija de 640 x 640 pixeles; objetos muy pequenos o imagenes de gran tamano requeriran reescalado y pueden perder precision.
- **Idiomas**: no aplica, es un modelo de imagen; no se declara soporte linguistico alguno.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial con obligacion de conservar avisos de licencia y NOTICE. El archivo NOTICE recoge los creditos de los trabajos previos (D-FINE, PaddleClas y otros), que deben mantenerse al redistribuir.
- **Uso en produccion**: los resultados de mAP y latencia estan declarados por el autor y no figuran como verificados en el model-index; conviene validar sobre un conjunto propio antes de desplegar. La variante "seg" deriva de un detector afinado sobre COCO, por lo que el rendimiento fuera de las 80 clases de COCO no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26m-seg
- Modelo base (detector): https://huggingface.co/LibreYOLO/LibreYOLO26m
- Modelo previo en la cadena de entrenamiento (Objects365): https://huggingface.co/LibreYOLO/LibreYOLO26m-obj365
- Repositorio GitHub principal: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper / metodologia: https://github.com/LibreYOLO/libreyolo26
- Documentacion de modelos LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion completa en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Checkpoint de backbone D-FINE en Objects365: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_m_obj365.pth
- Variantes hermanas de segmentacion: https://huggingface.co/LibreYOLO/LibreYOLO26n-seg, https://huggingface.co/LibreYOLO/LibreYOLO26s-seg, https://huggingface.co/LibreYOLO/LibreYOLO26l-seg, https://huggingface.co/LibreYOLO/LibreYOLO26xl-seg
