# berkimren/honeybee-comb-cells-yolo26n-320-v1

## Resumen

`honeybee-comb-cells-yolo26n-320-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26N, entrenado por el usuario berkimren para detectar celdas de panal de abeja (visibles y ocluidas) en imagenes de 320 px. Se publica como linea base (*baseline*) experimental sobre el conjunto de datos abierto `berkimren/honeybee-comb-cells-yoloseg`, orientado a robotica agricola y mapeo de colmenas.

El modelo parte de pesos preentrenados en COCO y se entreno durante como maximo 1 epoca en una sola GPU. Segun la propia model card, el entrenamiento no produjo un detector utilizable: todas las metricas de validacion son 0.0 %, por lo que el artefacto se publica unicamente por transparencia y no debe emplearse para inferencia real.

Su relevancia actual es documental y de trazabilidad: sirve como referencia reproducible del pipeline de entrenamiento (plataforma EVREN, dataset CC BY 4.0, licencia AGPL-3.0) y como punto de partida para futuros entrenamientos mas largos en la misma tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26N (detector tipo YOLO, single-stage, linea "n" nano) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuye `best.pt` en punto flotante; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 (pesos, por uso de Ultralytics YOLO); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (`best.pt`), cargable con `ultralytics.YOLO` |

## Arquitectura y entrenamiento

Se trata de un detector **YOLO26N** de Ultralytics, del cual no se detallan en la informacion disponible la estructura interna (bloques, cabezales), el numero de parametros ni la innovacion arquitectonica concreta respecto a versiones previas. La model card indica que se partio de pesos preentrenados en COCO y se ejecuto un entrenamiento de hasta 1 epoca a resolucion de 320 px en una unica GPU, dentro de la plataforma EVREN.

El conjunto de entrenamiento es `berkimren/honeybee-comb-cells-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.15042164): 182 imagenes en escala de grises de 1920x1080 px con 10.543 poligonos anotados, distribuidos en dos clases: *visible cell* (3.703) y *occluded cell* (6.840). Las mascaras originales se generaron con Segment Anything (SAM) y fueron clasificadas por los autores; se convirtio la region mas grande de cada mascara RLE en poligono y se descartaron las mascaras que no correspondian a celdas. Se eliminaron 78 imagenes sin etiquetas de celdas y se conservo la division original en 136/22/24 (entrenamiento/validacion/test). Las imagenes PNG se convirtieron a JPEG con calidad 95. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales; no consta informacion sobre composicion lingueistica ni de datos adicionales.

## Capacidades

- Deteccion de objetos en imagenes **en escala de grises**, especificamente celdas de panal de abeja.
- Clasificacion en **dos clases**: *visible cell* y *occluded cell* (celdas visibles y ocluidas).
- Inferencia a **320 px** (resolucion de entrenamiento), mediante la API `ultralytics.YOLO.predict`.
- Soporte de **mascaras/poligonos** en el dataset de origen y tag `instance-segmentation`, aunque la tarea declarada del modelo es `object-detection`; no se detalla si la salida incluye segmentacion.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingue: es un modelo puramente visual de deteccion.
- Advertencia del autor: el modelo **no aprendio un detector utilizable** (metricas 0.0 %) y se publica solo por transparencia.

## Casos de uso

- **Referencia reproducible de pipeline**: usar este checkpoint como ejemplo documentado del flujo de entrenamiento YOLO26N + Ultralytics sobre el dataset de celdas de panal, replicando hiperparametros, resolucion y division de datos para construir una version funcional.
- **Linea base experimental en investigacion agricola**: comparar nuevos entrenamientos (mas epocas, mayor resolucion, data augmentation) frente a este baseline de 1 epoca y 320 px para medir la ganancia real de cada cambio.
- **Validacion de la cadena de datos**: aunque no detecte celdas de forma fiable, permite verificar que el dataset, las etiquetas poligonales y los scripts de carga/entrenamiento funcionan en el entorno objetivo.
- **Pruebas de integracion de infraestructura**: integrar `hf_hub_download` + `ultralytics.YOLO` en un pipeline de despliegue de robotica agricola para comprobar descarga, carga y ejecucion de inferencia a 320 px, sin evaluar calidad de detecciones.
- **Documentacion de licenciamiento en produccion**: servir como caso de estudio para evaluar las implicaciones de AGPL-3.0 en pesos YOLO y la obligacion de citar los datos CC BY 4.0 en publicaciones y productos derivados.
- **Prototipo de mapeo de colmenas**: en combinacion con una version posterior reentrenada, encajar en un sistema de mapeo robotico de panal que detecte celdas visibles y ocluidas para construir mapas de la colmena.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y en la model card (no verificados):

| Metric | Box |
|---|---|
| mAP@50 | 0.0 % |
| mAP@50-95 | 0.0 % |
| Precision | 0.0 % |
| Recall | 0.0 % |

Por clase:

| Class | AP@50 | Precision | Recall |
|---|---|---|---|
| visible cell | no disponible | 0.0 % | 0.0 % |
| occluded cell | no disponible | 0.0 % | 0.0 % |

No hay resultados comparativos con otros modelos en la informacion disponible; los valores reflejan que el entrenamiento de 1 epoca no logro aprendizaje util.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al ser la variante "n" (nano) de YOLO y operar a 320 px, es previsible que quepa en GPU de consumo, pero no hay cifras publicadas.
- GPU recomendadas: no disponible; el autor indica que el entrenamiento se hizo en 1 GPU, sin especificar modelo.
- Compatibilidad con GPU de consumo: no documentada; por tamano de modelo (variante nano) y resolucion de 320 px, el despliegue en GPUs de consumo es plausible, aunque sin cifras confirmadas.
- Opciones de despliegue: `ultralytics` (Python, carga via `hf_hub_download("berkimren/honeybee-comb-cells-yolo26n-320-v1", "best.pt")` y `YOLO.predict(..., imgsz=320)`). No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni despliegue con vLLM, llama.cpp o TGI (no aplicables a un detector YOLO).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `berkimren/honeybee-comb-cells-yolo26n-320-v1` | Deteccion de celdas de panal (2 clases) | no disponible | no aplica | mAP@50 = 0.0 %, mAP@50-95 = 0.0 % | AGPL-3.0 (pesos), CC BY 4.0 (datos) | Hugging Face |
| Ultralytics YOLO26N preentrenado en COCO | Deteccion general (80 clases COCO) | no disponible en la informacion | no aplica | no disponible en la informacion | AGPL-3.0 | GitHub / documentacion Ultralytics |
| Otros detectores de celdas de panal | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

No constan en la informacion proporcionada modelos comparables especificos para deteccion de celdas de panal de abeja con los que contrastar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- **Modelo no funcional**: el autor advierte explicitamente que el entrenamiento de 1 epoca no genero un detector utilizable (mAP@50 y mAP@50-95 = 0.0 %, precision y recall = 0.0 %). No debe usarse para predicciones reales.
- **Licencia AGPL-3.0 en los pesos**: derivados de Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Es una restriccion relevante para integrar el modelo en productos propietarios.
- **Datos CC BY 4.0**: cualquier uso debe citar a los autores del dataset (Janota et al., 2025, DOI 10.5281/zenodo.15042164).
- **Riesgo de sesgo del dataset**: las anotaciones provienen de Segment Anything (SAM) y de la clasificacion manual de los autores; las celdas que SAM no detecto quedan sin etiquetar, lo que introduce sesgo hacia celdas mejor delimitadas y a las imagenes en escala de grises de 1920x1080.
- **Dominio limitado**: disenado para imagenes de panal en escala de grises; no hay evaluacion en color, otras resoluciones, iluminacion variable ni otras especies de abejas.
- **Sin informacion de cuantizacion, latencia ni hardware**: impide planificar despliegues en produccion sin pruebas propias.
- **Tarea mixta**: el tag declara `instance-segmentation` pero el `pipeline_tag` es `object-detection`; conviene verificar el tipo de salida antes de integrarlo en un pipeline de segmentacion.
- **Idioma**: no aplica; al no ser un modelo de lenguaje, no hay cobertura linguistica que evaluar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/honeybee-comb-cells-yolo26n-320-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/honeybee-comb-cells-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.15042164
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/bal-arisi-peteginde-goz-bolutleme-robotik-petek-haritalama-2-sinif-cc-by-40-yolo26n
- Repositorio Ultralytics (libreria): https://github.com/ultralytics/ultralytics
