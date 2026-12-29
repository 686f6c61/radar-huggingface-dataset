# berkimren/coyl1-wheat-midge-larvae-yolo11s-640-v1

## Resumen

`coyl1-wheat-midge-larvae-yolo11s-640-v1` es un modelo de deteccion de objetos basado en YOLO11S (Ultralytics) entrenado por el usuario berkimren para detectar y contar larvas de dos especies de mosquito del trigo: `orange_midge` (Sitodiplosis mosellana) y `yellow_midge` (Contarinia tritici). Resuelve un problema concreto de monitorizacion fitosanitaria: contar automaticamente larvas flotantes en fotografias de un recipiente de cristal con agua, una tarea que en campo se hace a mano y con alta densidad de instancias (entre 3 y 1.010 larvas por imagen).

El modelo es un baseline de tamano S (small) entrenado desde pesos preentrenados en COCO a una resolucion de 640 px durante hasta 100 epocas en una unica GPU. Se apoya en el dataset COYL-1, con 409 imagenes de movil, 69.063 cajas anotadas y una particion de 292 de entrenamiento, 51 de validacion y 66 de test. Su relevancia actual es acotada pero clara: sirve como punto de partida reproducible para pipelines de conteo de plagas con Ultralytics, y toda la cadena (dataset, pesos y codigo) es abierta y verificable.

Las metricas declaradas por el autor son box mAP@50 de 0,79711 y box mAP@50-95 de 0,46566, con precision de 87,5 % y recall de 68,8 %. La clase `orange_midge` se detecta notablemente mejor (AP@50 86,7 %) que `yellow_midge` (70,6 %), algo coherente con el desbalance de anotaciones del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics, deteccion de objetos, CNN en una etapa) |
| Parametros totales | No disponible (variante S de YOLO11 de Ultralytics; no se reporta el recuento exacto en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de imagen a 640 px) |
| Tipos de cuantizacion | No disponible (pesos entregados en `best.pt` de Ultralytics; FPGA/ONNX/INT8 no documentados en la informacion disponible) |
| Idiomas soportados | No disponible (tarea de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 en los pesos; uso comercial requiere licencia Enterprise de Ultralytics |
| Formato de pesos | PyTorch (`best.pt`, Ultralytics) |
| Tarea (pipeline) | Object detection |
| Clases | 2: `orange_midge`, `yellow_midge` |
| Resolucion de entrenamiento | 640 px |
| Epocas | Hasta 100 |
| Hardware de entrenamiento | 1 GPU (plataforma EVREN) |
| Dataset asociado | `berkimren/coyl1-wheat-midge-larvae-yolo` (CC BY 4.0) |
| Repositorio | 0,0 GB |

## Arquitectura y entrenamiento

YOLO11S es un detector de objetos de una sola etapa de la familia Ultralytics. Se entrenó a partir de pesos preentrenados en COCO, a 640 px y durante un máximo de 100 épocas en una sola GPU, sobre la plataforma EVREN. No se documenta en la información disponible el uso de aumentos de datos, técnicas de destilación, decodificación especulativa ni ninguna innovación adicional más allá del ajuste fino estándar de YOLO11S.

Los datos de entrenamiento proceden del dataset COYL-1: fotos de smartphone de larvas flotando en un recipiente de vidrio con agua, redimensionadas a un lado largo de 3.000 px y JPEG de calidad 92, con 69.063 cajas en total. La clase `orange_midge` (Sitodiplosis mosellana) aporta 48.634 cajas y `yellow_midge` (Contarinia tritici) 20.429. La partición conserva el ficheren del dataset original con test y test2 fusionados, y añade 115 imágenes no listadas (mayoritariamente solo de la clase amarilla) al conjunto de entrenamiento. No se documenta el uso de RLHF ni DPO, que no aplican a un detector de este tipo.

## Capacidades

- Deteccion de objetos en imagenes con dos clases específicas: `orange_midge` y `yellow_midge`.
- Conteo de instancias de alta densidad: el dataset original contiene entre 3 y 1.010 larvas por imagen, por lo que el modelo está expuesto a escenas con muchas cajas solapadas.
- Inferencia con la API de Ultralytics (`model.predict(..., imgsz=640)`), lo que facilita su integracion en Python.
- Salida estándar de bounding boxes con clase y confianza, apta para pipelines de conteo post-proceso.
- No se documentan capacidades de segmentación, pose, clasificación, texto, tool calling, razonamiento multi-paso ni capacidades agenticas.
- No hay soporte multilingüe porque el modelo no procesa texto.

## Casos de uso

- Monitorizacion de trampas de agua en campo: se fotografían los recipientes con el móvil y el modelo cuenta larvas de ambas especies para estimar presión de plaga sin muestreo manual intensivo; la resolución 640 px permite inferencia rápida en dispositivos modestos.
- Sistemas de alerta temprana por lote o parcela: se integra el modelo en un servicio que procesa lotes de imágenes nocturnas y genera conteos diarios por campo; la salida en bounding boxes permite almacenar densidad y distribución espacial.
- Estudio comparativo de prevalencia por especie: las dos clases por separado (`orange_midge` y `yellow_midge`) facilitan informes de proporción de especies, útiles en programas de seguimiento agronómico.
- Reentrenamiento incremental y ajuste fino: al ser YOLO11S y estar disponible el dataset con licencia CC BY 4.0, el modelo sirve como punto de partida para afinar a nuevas condiciones de iluminación, fondos o variedades de trigo.
- Verificación de calidad en laboratorio: dado el mAP@50 de 79,7 %, puede usarse como pre-etiquetado asistido para revisar conteos manuales y acelerar la anotación futura.
- Integración en aplicaciones móviles de campo: al ser un modelo pequeño (variante S) y admisible en formatos optimizados de Ultralytics, es viable empaquetarlo en una app que cuente larvas en la propia parcela; la latencia exacta no está documentada en la model card.
- Pulicación y reproducción científica: el modelo se acompaña de dataset, DOI y script de uso, lo que permite comparar resultados y reproducir experimentos en publicaciones agronómicas.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados de forma independiente, `verified: false`).

| Metric | Box | Notas |
|---|---:|---|
| mAP@50 | 0,79711 (79,7 %) | box mAP@50 |
| mAP@50-95 | 0,46566 (46,6 %) | box mAP@50-95 |
| Precision | 87,5 % | global |
| Recall | 68,8 % | global |

| Clase | AP@50 | Precision | Recall |
|---|---:|---:|---:|
| `orange_midge` | 86,7 % | 93,6 % | 74,7 % |
| `yellow_midge` | 70,6 % | 76,7 % | 61,7 % |

No hay comparación con otros modelos en la información disponible; los datos de benchmark proceden únicamente del autor.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; por tratarse de una variante S de YOLO11 a 640 px, el consumo debería ser ajustado, pero no se ofrece cifra oficial.
- GPU recomendadas: no disponibles explícitamente; el entrenamiento se hizo en 1 GPU (plataforma EVREN) sin especificar modelo.
- ¿Cabe en GPU de consumo? No se confirma en la documentación, aunque por tamaño de variante S y resolución 640 px es razonable esperar que sea viable en GPU consumer con unos pocos GB de VRAM; se trata de una estimación no validada con datos del autor.
- Opciones de despliegue: la API de Ultralytics (`YOLO(...).predict`) via `huggingface_hub.hf_hub_download`. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI (no aplican a detección de objetos). Formatos ONNX/TensorRT/OpenVINO no documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas frente a otros detectores de YOLO (p. ej. YOLOv8s, YOLO11n, RT-DETR) entrenados sobre el mismo dataset o tarea, por lo que la comparativa cuantitativa queda como no disponible. A título estructural, las filas relevantes son:

| Modelo | Tamano | Contexto/Resolucion | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coyl1-wheat-midge-larvae-yolo11s-640-v1 | YOLO11S | 640 px | mAP@50 0,79711 / mAP@50-95 0,46566 | AGPL-3.0 (comercial bajo licencia Ultralytics Enterprise) | Hugging Face |
| Otras variantes YOLO11 (n/s/m/l/x) | No disponible | No disponible | No disponible | Ultralytics (AGPL-3.0 / Enterprise) | Ultralytics |
| Detectores de plagas alternativos (no mencionados) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgo de datos: la clase `yellow_midge` tiene menos anotaciones (20.429 frente a 48.634 de `orange_midge`) y su AP@50 es 16 puntos inferior; conviene prestar atención a posible infrarrepresentación y a falsos negativos en escenas con muchas larvas amarillas.
- Las métricas están declaradas por el autor y marcadas como no verificadas (`verified: false`).
- Recall global de 68,8 %: puede haber un porcentaje relevante de larvas no detectadas, crítico en aplicaciones de conteo donde la exactitud numérica importa.
- El modelo se entrenó con imágenes de un único tipo de escena (larvas flotando en un recipiente de vidrio con agua, fotos de móvil a 3.000 px de lado largo redimensionadas a 640). No se ha demostrado comportamiento en otros fondos, iluminaciones o condiciones de campo.
- No hay información sobre rangos de confianza calibrados, umbrales de NMS recomendados ni robustez ante oclusiones extremas.
- Licencia: los pesos son AGPL-3.0 por proceder de Ultralytics YOLO; el uso comercial requiere licencia Enterprise de Ultralytics. El dataset es CC BY 4.0 y exige citar a sus autores (Dandrifosse et al., 2026, Zenodo, DOI 10.5281/zenodo.24393006).
- Riesgo de alucinación: en detección de objetos, no existe alucinación de texto, pero sí detecciones espurias con confianza baja en fondos ruidosos; validar el umbral de confianza antes de producción.
- No hay información sobre cuantización ni formato de exportación verificado, lo que dificulta estimar requisitos de despliegue en producción.

## Enlaces

- Modelo: https://huggingface.co/berkimren/coyl1-wheat-midge-larvae-yolo11s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/coyl1-wheat-midge-larvae-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.24393006
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/bugday-cicek-sinegi-larvasi-tespiti-ve-sayimi-yolo11s
