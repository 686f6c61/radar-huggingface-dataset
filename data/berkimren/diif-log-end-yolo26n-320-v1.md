# berkimren/diif-log-end-yolo26n-320-v1

## Resumen

`diif-log-end-yolo26n-320-v1` es un punto de control de deteccion de objetos de la familia YOLO26, en su variante nano (`yolo26n`), publicado por el usuario `berkimren` sobre la libreria Ultralytics. Su tarea objetivo es la deteccion de la cara frontal de los troncos apilados (`logend`), una clase unica orientada al conteo de madera en entornos forestales y selvicultura.

El modelo parte de pesos preentrenados en COCO y se ha ajustado a 320 px de resolucion durante hasta 1 epoca sobre el conjunto de datos `berkimren/diif-log-end-yolo`, con 130 imagenes de entrenamiento, 12 de validacion y 4 de test. La relevancia de esta ficha no es su rendimiento, sino su valor como registro de transparencia: los propios autores advierten de que el entrenamiento no ha producido un detector utilizable.

Con metricas de caja de mAP@50 = 1,19 % y mAP@50-95 = 0,42 %, el modelo no debe emplearse para inferencia en produccion. Se publica como referencia reproducible de una ejecucion base sobre la plataforma EVREN y para dejar constancia de la infraestructura, los datos y los hiperparametros del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 variante nano (detector de objetos de una etapa, Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (resolucion de entrada de 320 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (`best.pt`) |
| Biblioteca | ultralytics |
| Tarea (pipeline) | object-detection |
| Clases | 1 (`logend`) |
| Tamano del repositorio | 0.0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

Se trata de un detector de una etapa de la familia YOLO, en concreto la generacion YOLO26 de Ultralytics y el modelo nano (`yolo26n`), entrenado a partir de pesos preentrenados en COCO. La entrada se fija a 320 px, lo que reduce el coste computacional. El ajuste consistio en un entrenamiento corto, de hasta 1 epoca, ejecutado en una unica GPU dentro de la plataforma EVREN (identificador de modelo `diif-kutuk-alni-tespiti-ormancilik-1-sinif-cc-by-40-yolo26n`).

El conjunto de datos `berkimren/diif-log-end-yolo`, derivado del dataset DIIF (DOI 10.5281/zenodo.22894169, licencia CC BY 4.0), contiene 130 / 12 / 4 imagenes en los splits de entrenamiento, validacion y test. La particion de validacion es muy pequena, por lo que las metricas tienen alta varianza. No consta informacion sobre composicion de datos, aumento de datos, funcion de perdida, esquema de optimizacion ni tecnicas como RLHF o DPO, que no aplican a un detector de vision. Tampoco se documenta ninguna innovacion tecnica destacable mas alla del esquema base de YOLO26.

## Capacidades

- Deteccion de cajas delimitadoras de una unica clase: caras frontales de troncos apilados (`logend`).
- Inferencia sobre imagenes a resolucion de 320 px.
- Integracion directa con el paquete `ultralytics` para prediccion y visualizacion.
- No dispone de generacion de texto, razonamiento, codigo ni matematicas.
- No dispone de soporte de tool calling, agentes ni razonamiento multietapa.
- No dispone de capacidades multilingues.
- No dispone de vision de lectura documental, audio ni modo reflexivo.
- En la practica, el modelo no detecta objetos de forma fiable (ver limitaciones).

## Casos de uso

- Registro de ejecuciones base: el modelo documenta una ejecucion de referencia con los pesos COCO, la resolucion y los datos empleados, utile para reproducir el experimento y comparar frente a entrenamientos posteriores.
- Auditoria de infraestructura: sirve para verificar el comportamiento de la plataforma EVREN y de los pipelines de Ultralytics con el conjunto DIIF.
- Punto de partida para reentrenamiento: permite continuar el itinerario con mas epocas, mayor resolucion u optimizacion de hiperparametros para alcanzar un detector util de caras de troncos.
- Evaluacion de conjuntos de datos: los bajos resultados son un diagnostico de la dificultad del dataset y del desequilibrio del split de validacion, lo que orienta la revision de anotaciones y particiones.
- Analisis de sensibilidad al numero de epocas: la ficha permite comparar contra versiones entrenadas con mas presupuesto para cuantificar la ganancia.
- Docencia y formacion: es un ejemplo claro de por que un modelo con pesos preentrenados no equivale a un modelo entrenado correctamente, con metricas de precision y recall publicadas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto `berkimren/diif-log-end-yolo` (una clase, `logend`). No figuran como verificados.

| Metrica | Valor |
|---|---|
| Box mAP@50 | 0,01186 (1,19 %) |
| Box mAP@50-95 | 0,00422 (0,42 %) |
| Precision | 0,7 % |
| Recall | 13,2 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| `logend` | 1,5 % | 0,7 % | 13,2 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no hay datos publicados. Con arquitectura nano a 320 px, el modelo cae generosamente en GPU consumer; no se aporta cifra concreta en la informacion disponible.
- GPU recomendadas: no disponible por parte del autor. La ejecucion se realizo en una unica GPU de la plataforma EVREN sin detallar el modelo.
- Encaje en GPU consumer: previsiblemente si, por tamano nano y resolucion 320 px, pero no documentado en la informacion disponible.
- Opciones de despliegue: `ultralytics` (python) con `best.pt`; otras vias como exportacion a ONNX, TensorRT o TFLite no vienen documentadas en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Rendimiento en DIIF | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `berkimren/diif-log-end-yolo26n-320-v1` | no disponible (familia YOLO26 nano) | 320 px | mAP@50 1,19 %; mAP@50-95 0,42 % | AGPL-3.0 (pesos) | Hugging Face |
| Otros puntos de control YOLO26 / YOLO de Ultralytics | no disponible | 320 px o superior | sin datos en la informacion disponible | AGPL-3.0 | Hugging Face / Ultralytics |
| Detector personalizado entrenado en DIIF (mismo dataset) | no disponible | no disponible | sin datos en la informacion disponible | dependiente del autor | no disponible |

No se dispone de modelos comparables con metricas publicadas en el mismo conjunto en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que esta ejecucion no ha aprendido un detector utilizable y recomienda no usarlo para predicciones.
- Las metricas publicadas (mAP@50 cercano al 1,2 % y precision por debajo del 1 %) son incompatibles con cualquier uso en produccion.
- El conjunto de validacion tiene solo 12 imagenes, con lo que la estimacion del rendimiento tiene una varianza muy alta.
- El entrenamiento de 1 epoca no permite convergencia; no se puede inferir la capacidad real de la arquitectura a partir de este punto de control.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible.
- Restricciones de licencia: los pesos se distribuyen bajo AGPL-3.0 por haberse generado con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y requieren cita a Adopticum, Bomark, P., & Holmlund, J. (2026), DIIF - Log-End Image Dataset and Reproducibility Code (v1.0.0), Zenodo, DOI 10.5281/zenodo.22894169.
- Idiomas no disponibles: el modelo no tiene componente de lenguaje.
- Caveat importante: la ficha de Hugging Face aparece con 0 descargas y 0 likes al momento de la publicacion; no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/diif-log-end-yolo26n-320-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/diif-log-end-yolo
- DOI del dataset DIIF: https://doi.org/10.5281/zenodo.22894169
- Ejecucion en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/diif-kutuk-alni-tespiti-ormancilik-1-sinif-cc-by-40-yolo26n
