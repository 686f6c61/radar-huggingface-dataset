# berkimren/citrus-orchard-6-yolo11s-640-v1

## Resumen

citrus-orchard-6-yolo11s-640-v1 es un modelo de deteccion de objetos basado en Ultralytics YOLO11S, entrenado para identificar seis clases de enfermedades y plagas en cultivos de citricos. Lo publica el usuario berkimren en Hugging Face y resuelve una tarea de vision por computador aplicada al sector agricola: localizar en imagenes de campo sintomas como acaro rojo, HLB en fruto, cancro, agrietamiento, acaro de la roya y antracnosis.

El modelo parte de pesos preentrenados en COCO y se ajusta a 640 px durante un maximo de 100 epocas en una unica GPU. Es una variante pequena de la familia YOLO11, pensada para inferencia en tiempo real y despliegue en dispositivos con recursos limitados, lo que resulta relevante para monitorizacion agricola en campo con drones, camaras o equipos de borde.

La ficha se publica sin resultados verificados de forma independiente: todas las metricas proceden del model-index y de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics YOLO11, variante small), red de deteccion de objetos en una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | best.pt (checkpoint PyTorch de Ultralytics) |

## Arquitectura y entrenamiento

YOLO11S es un detector de objetos de una sola etapa con backbone y cabeza basados en bloques convolucionales de la familia YOLO11 de Ultralytics, caracterizada por modulos C3k2 y mecanismos de atencion ligera. El entrenamiento parte de pesos preentrenados en COCO y se realiza un ajuste fino supervisado sobre el dataset citrus-orchard-6 con imagenes de 640 px durante hasta 100 epocas, utilizando una sola GPU en la plataforma EVREN (evren.ssyz.org.tr).

El conjunto de datos, berkimren/citrus-orchard-6-yolo, procede del dataset Citrus-Orchard-6 (CC BY 4.0, DOI 10.5281/zenodo.24974425), recopilado en campo para enfermedades y plagas de citricos. Incluye seis clases: Red_Mite, HLB_Fruit, Canker, Cracking, Rust_Mite y Anthracnose. La model card no detalla el numero de imagenes, la composicion del split ni si se aplicaron tecnicas de aumento de datos mas alla del pipeline estandar de Ultralytics.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica las seis clases de enfermedades y plagas de citricos.
- Inferencia en tiempo real sobre imagenes individuales o flujos de video mediante `model.predict`.
- Configuracion de resolucion de entrada a 640 px, ajustable en inferencia aunque el modelo se entreno a esa escala.
- Soporte de visualizacion de resultados con `results[0].show()` y exportacion estandar de Ultralytics.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.
- No es multilingue: es un modelo puramente de vision.

## Casos de uso

- Monitorizacion de huertos con drones: captura periodica de imagenes aerea o de proximidad y deteccion automatica de focos de HLB_Fruit, Canker o Cracking para activar inspecciones.
- Sistemas de vision en tractor o pulverizadora: camara montada en maquinaria agricola que detecta plagas en tiempo real y guia la aplicacion localizada de fitosanitarios.
- Clasificacion y triaje de fotos de campo: el personal agricola sube imagenes desde el movil y el modelo devuelve las detecciones para priorizar revisiones.
- Prototipos de investigacion agronomica: linea base reproducible con YOLO11S y pesos COCO para comparar con detectores mayores o con el FSD-DETR del mismo dataset.
- Despliegue en dispositivos de borde: el tamano small de YOLO11 permite exportar a formatos como ONNX o TensorRT y ejecutar en Raspberry Pi, Jetson o equipos embebidos.
- Control de calidad en estaciones de empaque: analisis de fruta en cinta para separar lotes con sintomas detectables antes del envio.
- Generacion de etiquetado asistido: preanotacion de nuevas imagenes en pipelines de anotacion humana para ampliar el dataset.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (no verificados externamente).

| Metrica | Valor |
|---|---|
| Box mAP@50 | 0,90001 (90,0 %) |
| Box mAP@50-95 | 0,80873 (80,9 %) |
| Precision | 87,8 % |
| Recall | 81,4 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Red_Mite | 97,1 % | 93,5 % | 87,1 % |
| HLB_Fruit | 94,2 % | 94,2 % | 77,9 % |
| Canker | 93,5 % | 90,2 % | 100,0 % |
| Cracking | 89,3 % | 73,9 % | 89,0 % |
| Rust_Mite | 84,0 % | 76,1 % | 69,1 % |
| Anthracnose | 82,0 % | 99,1 % | 64,7 % |

No se han publicado resultados de comparacion con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano reducido de YOLO11S es previsible que quepa en GPU de consumo, aunque no hay cifras declaradas.
- GPU recomendadas: no se indica ninguna en la documentacion; el entrenamiento se realizo en una unica GPU de la plataforma EVREN.
- Cabe en GPU de consumo: no se aporta dato explicito; por clase de modelo (YOLO11S, 640 px) se espera que sea asequible en GPU consumer y en equipos de borde, pero debe validarse.
- Opciones de despliegue: Ultralytics (`.predict`), exportacion a ONNX y TensorRT mediante la CLI de Ultralytics.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible. Como referencias de categoria podrian considerarse otras variantes de YOLO11 (n, m, l, x) y detectores de dos etapas, pero no existe evidencia cuantitativa en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| citrus-orchard-6-yolo11s-640-v1 | no disponible | no aplica (640 px) | mAP@50 90,0 %; mAP@50-95 80,9 % | AGPL-3.0 | Hugging Face |
| Alternativas de la familia YOLO11 | no disponible | no aplica | no disponible | AGPL-3.0 / Enterprise | Ultralytics |
| FSD-DETR (dataset Citrus-Orchard-6) | no disponible | no disponible | no disponible | no disponible | Zenodo (dataset) |

## Limitaciones y advertencias

- Las metricas no han sido verificadas externamente; proceden unicamente de la model card del autor.
- Las clases con menor rendimiento son Anthracnose (recall 64,7 %) y Rust_Mite (AP@50 84,0 %, recall 69,1 %), por lo que su uso en produccion exige umbrales y validacion especifica.
- Domain shift: el modelo se entreno con imagenes de campo del dataset Citrus-Orchard-6; se desconoce su generalizacion a nuevas variedades de citricos, iluminacion, camaras o geografias.
- No hay informacion sobre sesgos, calidad del split, equilibrio entre clases ni tecnicas de aumento aplicadas.
- Licencia de pesos AGPL-3.0 impuesta por Ultralytics: el uso comercial requiere licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0: obliga a atribucion segun la cita indicada (Li et al., 2026, Zenodo, DOI 10.5281/zenodo.24974425).
- No se especifica el numero de imagenes del dataset ni el tamano del conjunto de validacion, lo que dificulta juzgar la robustez estadistica de las metricas.
- Al tratarse de un modelo de deteccion no apto para tareas de texto, no debe emplearse en escenarios con instrucciones, tool calling o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/citrus-orchard-6-yolo11s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/citrus-orchard-6-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.24974425
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/citrus-orchard-6-narenciye-hastalik-ve-zararl-yolo11s
- Repositorio Ultralytics: no disponible en la informacion proporcionada
