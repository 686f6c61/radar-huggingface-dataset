# berkimren/masonry-building-cracks-uk-yolo11s-seg-640-v1

## Resumen

`masonry-building-cracks-uk-yolo11s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO11S-SEG, publicado por el usuario berkimren en Hugging Face. Su proposito declarado es segmentar grietas en muros de fabrica (masonry) a partir de fotografias de inspecciones de vivienda del Reino Unido, con una unica clase (`crack`). El modelo se entreno a 640 px durante un maximo de 100 epocas partiendo de pesos preentrenados en COCO.

El autor advierte explicitamente de que el entrenamiento no logro aprender un detector utilizable: los resultados de validacion son muy bajos (mAP@50 de caja del 4,8 % y de mascara del 7,2 %). El modelo se publica unicamente por transparencia y no debe emplearse para realizar predicciones en produccion.

Es relevante ahora como ejemplo documentado de un entrenamiento fallido o insuficiente sobre un conjunto de datos muy pequeno (100 fotografias y 1.122 poligonos), y como referencia para quienes trabajen en segmentacion de grietas en infraestructura, donde los datos anotados escasean y los modelos base de proposito general rinden mal sin ajuste adecuado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11S-SEG (segmentacion de instancias, familia YOLO11) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargado mediante Ultralytics |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11S-SEG de Ultralytics, una red de deteccion y segmentacion de instancias de una sola etapa que predice cajas delimitadoras y mascaras por instancia. La variante S (small) se entreno con resolucion de entrada de 640 px, durante un maximo de 100 epocas y en una sola GPU, partiendo de pesos preentrenados en COCO.

Los datos proceden del conjunto `berkimren/masonry-building-cracks-uk-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.18458458), derivado de Storey y Snowball (2026). Contiene 100 fotografias con 1.122 poligonos obtenidos a partir de mascaras binarias dibujadas a mano, divididas en regiones conectadas y convertidas a poligonos; se descartaron 368 fragmentos de menos de 40 px2 y las grietas finas pueden quedar partidas en varios poligonos. El conjunto original no tiene particion, por lo que se aplico una division aleatoria 70/15/15 con semilla 42. Los poligonos representan regiones de grieta, no grietas individuales. El entrenamiento se ejecuto en la plataforma EVREN. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Segmentacion de instancias de una sola clase (`crack`) sobre imagenes de muros de fabrica, con salida de cajas y mascaras.
- Inferencia estandar mediante la API de Ultralytics (`YOLO(...).predict(..., imgsz=640)`).
- Capacidad practica muy limitada: el propio autor indica que el modelo no aprendio un detector utilizable y no debe usarse para predicciones.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues, de audio ni de modo de razonamiento.

## Casos de uso

- Referencia negativa para depuracion de pipelines: sirve para ilustrar el comportamiento de YOLO11S-SEG con un conjunto de datos extremadamente pequeno y desbalanceado, y para calibrar expectativas antes de invertir en anotacion.
- Auditoria de reproducibilidad: permite reproducir el entrenamiento en EVREN y verificar las metricas declaradas (mAP@50 de caja del 4,8 %) como linea base de partida.
- Estudio academico sobre segmentacion de grietas en mamposteria: util como punto de comparacion documentado frente a modelos ajustados con mas datos o con tecnicas de aumento especificas para grietas finas.
- Pruebas de integracion de Ultralytics: valida la carga desde Hugging Face mediante `hf_hub_download` y la ejecucion de inferencia en un entorno local de desarrollo.
- Benchmarking de infraestructura: permite medir latencia y consumo de memoria de YOLO11S-SEG a 640 px en distintas GPU antes de desplegar un modelo entrenado correctamente.
- Formacion y divulgacion: ejemplo didactico de como leer e interpretar metricas de segmentacion (mAP de caja frente a mAP de mascara, precision y recall por clase) cuando el resultado es deficiente.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (dataset: Masonry wall crack segmentation from UK housing inspections, 1 clase; no verificados).

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 4,8 % (0,0479) | 7,2 % |
| mAP@50-95 | 2,1 % (0,0208) | 2,6 % |
| Precision | 10,0 % | 18,1 % |
| Recall | 12,2 % | 16,3 % |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| crack | 5,7 % | 10,8 % | 11,4 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano de la variante S de YOLO11 a 640 px, cabe previsiblemente en tarjetas de consumo, aunque el dato no esta documentado.
- GPU recomendadas: no disponibles; el autor indica que el entrenamiento se realizo en una sola GPU sin especificar el modelo.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: inferencia mediante la libreria Ultralytics en Python, cargando `best.pt` con `huggingface_hub`. No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni despliegue con vLLM, llama.cpp o Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| masonry-building-cracks-uk-yolo11s-seg-640-v1 | no disponible | 640 px | mAP@50 caja 4,8 % | AGPL-3.0 | Hugging Face |
| Alternativas de segmentacion de grietas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo no aprendio un detector utilizable y se publica solo por transparencia; no debe emplearse para predicciones.
- Metricas muy bajas: mAP@50 de caja del 4,8 %, precision del 10,0 % y recall del 12,2 %, lo que implica un volumen alto de falsos positivos y de grietas no detectadas.
- Conjunto de datos muy reducido (100 imagenes) y dividido aleatoriamente, sin separacion por edificio o ubicacion, lo que favorece el sobreajuste y una evaluacion optimista.
- Los poligonos representan regiones de grieta y no grietas individuales; las grietas finas pueden estar fragmentadas, lo que afecta a la definicion de la tarea.
- Sesgos conocidos: no disponibles; cabe esperar sesgo hacia las condiciones de captura de las inspecciones del Reino Unido incluidas en el conjunto.
- No hay informacion sobre cuantizacion, soporte multilingue ni otras capacidades fuera de la segmentacion.
- Restriccion de licencia: los pesos son AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a Storey y Snowball (2026).
- Repositorio de 0,0 GB y creado en diciembre de 2026, con 0 descargas y 0 likes: disponibilidad y mantenimiento no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/masonry-building-cracks-uk-yolo11s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/masonry-building-cracks-uk-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.18458458
- Entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/yigma-duvar-catlaklari-bolutleme-birlesik-kra-yolo11s-seg
- Ultralytics: https://github.com/ultralytics/ultralytics
