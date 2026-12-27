# berkimren/woodcarving-tools-egocentric-yolo26n-320-v1

## Resumen

woodcarving-tools-egocentric-yolo26n-320-v1 es un detector de objetos basado en Ultralytics YOLO26N, entrenado por el usuario de Hugging Face berkimren para identificar tres clases de herramientas de talla tradicional en madera (cincel, gubia y mazo) en imagenes egocentricas de 1920x1080. El modelo parte de pesos preentrenados en COCO y se ajusta a 320 px durante un maximo de 1 epoca sobre una GPU.

El propio autor advierte de forma explicita que el entrenamiento no produjo un detector utilizable: todas las metricas de validacion (mAP@50, mAP@50-95, precision y recall) son 0,0 %. El modelo se publica unicamente por transparencia, como linea base reproducible del flujo de entrenamiento en la plataforma EVREN, y no debe emplearse para inferencia real.

Su relevancia es, por tanto, metodologica y documental: sirve como referencia negativa y como ejemplo de integracion del dataset berkimren/woodcarving-tools-egocentric-yoloseg (30 fotogramas egocentricos, 367 poligonos) en el ecosistema Ultralytics, ademas de ilustrar las implicaciones de la licencia AGPL-3.0 en pesos derivados de YOLO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26N (detector de objetos de una etapa, familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la model card no declara idiomas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (best.pt), cargable con la libreria ultralytics |

## Arquitectura y entrenamiento

Se trata de una variante pequena de la familia YOLO26 de Ultralytics (sufijo N), orientada a deteccion de objetos en una sola etapa. La model card indica que los pesos iniciales provienen de un checkpoint preentrenado en COCO y que el ajuste se realizo a una resolucion de entrada de 320 px durante un maximo de 1 epoca en una sola GPU, sobre la plataforma EVREN. Los tags del repositorio incluyen instance-segmentation, aunque la tarea declarada en la pipeline y en el model-index es object-detection; no se detalla si el checkpoint final incorpora cabeza de segmentacion.

Los datos de entrenamiento proceden del dataset berkimren/woodcarving-tools-egocentric-yoloseg (CC BY 4.0, DOI 10.5281/zenodo.23601252), compuesto por 30 fotogramas egocentricos de 1920x1080 con 367 poligonos anotados: 127 de chisel (cincel), 210 de gouge (gubia) y 30 de mallet (mazo). El conjunto original no tiene particion definida; el autor genero una division por video con semilla 42, resultando en 23 muestras de entrenamiento y 7 de validacion. Los poligonos en formato COCO se convirtieron a YOLO. No se documenta uso de RLHF, DPO ni tecnicas de aumento o regularizacion adicionales.

## Capacidades

- Deteccion de objetos en imagenes: el pipeline declarado es object-detection, con tres clases definidas (chisel, gouge, mallet).
- Inferencia sobre imagenes egocentricas de 1920x1080 reescaladas a 320 px, segun el ejemplo de uso de la model card.
- Carga e integracion mediante la libreria ultralytics y huggingface_hub (hf_hub_download + YOLO).
- Los tags del repositorio mencionan instance-segmentation, pero no hay evidencia en las metricas ni en la model card de que la cabeza de segmentacion funcione.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente, soporte multilingue ni modos de pensamiento: es un modelo puramente visual.
- En la practica, sus metricas son 0,0 % en todas las clases, por lo que no tiene capacidad predictiva demostrada.

## Casos de uso

- Referencia negativa en experimentos de deteccion: sirve para documentar el comportamiento de un ajuste de 1 epoca a 320 px sobre un dataset muy pequeno (23 imagenes de entrenamiento), como linea base frente a entrenamientos mas largos o con mayor resolucion.
- Reproducibilidad del pipeline EVREN: permite verificar el flujo completo de descarga del dataset, conversion COCO a YOLO, particion por video con semilla 42 y exportacion de pesos a Hugging Face.
- Auditoria de licencias en proyectos de patrimonio cultural: ilustra el efecto de AGPL-3.0 en pesos derivados de Ultralytics y la necesidad de una licencia Enterprise para uso comercial.
- Docencia y formacion: ejemplo practico de por que una sola epoca y un conjunto de validacion de 7 imagenes no bastan para obtener un detector funcional.
- Pruebas de integracion de codigo: el snippet de la model card (hf_hub_download + YOLO + predict con imgsz=320) permite validar entornos de inferencia y dependencias sin riesgo de resultados enganosos, ya que el modelo no produce detecciones.
- Trazabilidad de datasets academicos: enlaza de forma explicita el dataset CC BY 4.0 y su DOI, util para citar correctamente en publicaciones sobre deteccion de herramientas tradicionales.
- No es adecuado para produccion, asistencia en tiempo real, robotica, guiado de artesanos ni ninguna tarea que requiera detecciones fiables.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados):

| Metrica | Caja (box) |
|---|---|
| mAP@50 | 0,0 % |
| mAP@50-95 | 0,0 % |
| Precision | 0,0 % |
| Recall | 0,0 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| gouge | no disponible | 0,0 % | 0,0 % |
| chisel | no disponible | 0,0 % | 0,0 % |
| mallet | no disponible | 0,0 % | 0,0 % |

No se han publicado otros resultados de benchmarks ni comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por la familia YOLO26N y la resolucion de 320 px, es previsible que quepa en GPU de gama de entrada, pero no hay cifras oficiales.
- GPU recomendadas: no disponibles; el entrenamiento se realizo en 1 GPU sin especificar modelo.
- GPU de consumo: no hay datos oficiales; el tamano del repositorio es de 0,0 GB segun la ficha de Hugging Face, lo que sugiere pesos ligeros.
- Opciones de despliegue: Ultralytics (libreria Python, formato .pt) mediante YOLO(...).predict(..., imgsz=320); no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos.
- Latencia y throughput: no disponibles.
- Entrenamiento: 1 epoca como maximo en una sola GPU, a 320 px.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| woodcarving-tools-egocentric-yolo26n-320-v1 | no disponible | 320 px de entrada | mAP@50 = 0,0 % | AGPL-3.0 | Hugging Face (0 descargas) |
| YOLO26N preentrenado en COCO (Ultralytics) | no disponible | configurable (por defecto 640 px) | no disponible en esta ficha | AGPL-3.0 / Enterprise | Ultralytics |
| Otros detectores especializados en herramientas de talla | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma tarea; la unica referencia objetiva es que este modelo obtiene 0,0 % en todas las metricas, frente a cualquier detector entrenado con exito.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo no aprendio un detector utilizable: todas las metricas son 0,0 %. No debe usarse para predicciones.
- Entrenamiento extremadamente corto (hasta 1 epoca) y a baja resolucion (320 px) sobre imagenes fuente de 1920x1080.
- Dataset muy pequeno: 30 fotogramas, 367 poligonos, con particion de 23 entrenamiento y 7 validacion; el conjunto de validacion es demasiado reducido para conclusiones fiables.
- Fuerte desbalance de clases: 210 poligonos de gouge, 127 de chisel y solo 30 de mallet.
- Dominio muy restringido: imagenes egocentricas de talla en madera, sin evidencia de generalizacion a otros puntos de vista, iluminaciones o herramientas.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO: el uso comercial requiere licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (Partarakis, N., & Protopapadakis, E., 2026, DOI 10.5281/zenodo.23601252).
- No se documentan sesgos, riesgos de alucinacion (no aplica a un detector) ni limitaciones de idioma; la ausencia de metricas por clase de AP@50 impide analizar el comportamiento granular.
- El repositorio figura con 0 descargas y 0 likes, y no se declara verificacion de las metricas (verified: false).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/woodcarving-tools-egocentric-yolo26n-320-v1
- Dataset: https://huggingface.co/datasets/berkimren/woodcarving-tools-egocentric-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.23601252
- Pagina del entrenamiento en EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/geleneksel-ahsap-oymacilik-aletleri-bolutleme-keski-oluklu-keski-tokmak-3-sinif-cc-by-40-yolo26n
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
