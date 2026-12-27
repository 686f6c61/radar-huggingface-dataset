# berkimren/cellanalyzer-brightfield-nuclei-yolo26n-320-v1

## Resumen

cellanalyzer-brightfield-nuclei-yolo26n-320-v1 es un modelo de deteccion de objetos basado en la arquitectura YOLO26N de Ultralytics, publicado por el usuario berkimren en Hugging Face. Su proposito declarado es la deteccion de nucleos celulares en imagenes de microscopia de campo brillante sin tincion (brightfield), entrenado sobre el dataset CellAnalyzer de una sola clase ("nucleus"). Se trata de un baseline entrenado durante 1 epoca y a 320 px de resolucion a partir de pesos preentrenados en COCO.

El propio autor advierte de forma explicita que este entrenamiento no produjo un detector utilizable: todas las metricas de validacion (mAP@50, mAP@50-95, precision y recall) son 0,0%. El modelo se publica unicamente por transparencia, no para realizar predicciones. Es relevante ahora como registro documental de un experimento fallido dentro de una linea de trabajo sobre segmentacion de nucleos en microscopia sin tincion, no como herramienta operativa.

La ficha se completa con los datos disponibles, marcando como "no disponible" toda la informacion que el autor no ha publicado (arquitectura interna, parametros, contexto, idiomas, formatos de cuantizacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26N (Ultralytics), familia YOLO26 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 (pesos); uso comercial sujeto a licencia Enterprise de Ultralytics |
| Formato de pesos | best.pt (formato nativo de Ultralytics) |
| Resolucion de entrada | 320 px |
| Pipeline | object-detection |
| Libreria | ultralytics |
| Clases | 1 (nucleus) |

## Arquitectura y entrenamiento

El modelo es una instancia de YOLO26N, detector de objetos de la familia YOLO26 de Ultralytics, en su variante "n" (nano, la mas pequena de la familia). Se entreno a partir de pesos preentrenados en COCO, con una resolucion de entrada de 320 px y durante un maximo de 1 epoca sobre una unica GPU. La arquitectura interna (capas, bloques, cabezal) y el numero de parametros no estan detallados en la informacion proporcionada.

Los datos de entrenamiento provienen del dataset berkimren/cellanalyzer-brightfield-nuclei-yoloseg (CC BY 4.0, DOI 10.5281/zenodo.24634230), compuesto por 57 imagenes de cuatro lineas celulares y 20.753 poligonos. Las mascaras de nucleos no fueron dibujadas a mano: se generaron con Cellpose-SAM a partir de la imagen de fluorescencia Hoechst correspondiente. Las imagenes TIFF de 16 bits se escalaron a PNG de 8 bits (percentiles 0,5-99,5). Se mantuvo el split original del dataset (46 / 3 / 8 de entrenamiento / validacion / test) y no se incluyeron las mascaras de confluencia. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Deteccion de objetos de una sola clase: nucleos celulares en imagenes de microscopia de campo brillante sin tincion.
- Salida en formato de cajas delimitadoras propia de Ultralytics (pipeline object-detection).
- Las etiquetas del repositorio mencionan segmentacion de instancias, aunque el pipeline declarado y las metricas publicadas son de deteccion por cajas.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni multilingues.
- Advertencia: segun el autor, el modelo no ha aprendido un detector utilizable y no debe emplearse para predicciones.

## Casos de uso

- Documentacion de experimentos fallidos: util como registro reproducible de un baseline YOLO26N a 320 px y 1 epoca sobre el dataset CellAnalyzer, para justificar decisiones de entrenamiento posteriores.
- Punto de partida para reentrenamiento: sirve como checkpoint inicial desde el que relanzar un entrenamiento con mas epocas y mayor resolucion sobre el mismo dataset.
- Pruebas de integracion del pipeline Ultralytics: permite validar el flujo de carga (hf_hub_download + YOLO + predict a imgsz=320) antes de sustituir los pesos por un modelo funcional.
- Referencia de evaluacion: util para comparar configuraciones de entrenamiento (resolucion, epocas, dataset) frente a este baseline de metricas nulas.
- Analisis de conjuntos de datos pequenos: documenta el comportamiento de un detector con solo 46 imagenes de entrenamiento, relevante para disenar estrategias de aumento de datos en microscopia.
- Reproduccion academica: permite reproducir el experimento publicado en EVREN para auditoria metodologica y trazabilidad de resultados.
- No se recomienda su uso en aplicaciones de conteo celular, diagnostico, analisis de confluencia ni ningun escenario de produccion, dado que todas las metricas son 0,0%.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados):

| Metrica | Valor |
|---|---|
| mAP@50 (cajas) | 0,0% |
| mAP@50-95 (cajas) | 0,0% |
| Precision | 0,0% |
| Recall | 0,0% |
| AP@50 clase nucleus | no disponible (-) |

Dataset de evaluacion: Cell nucleus segmentation in unstained brightfield microscopy (CellAnalyzer, 1 clase), tipo berkimren/cellanalyzer-brightfield-nuclei-yoloseg. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; son modelos de vision, no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para una variante nano de YOLO a 320 px se espera un requerimiento bajo, pero el autor no publica cifras de memoria ni de latencia.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una unica GPU de la plataforma EVREN, sin especificar modelo.
- Cabe en GPU de consumo: muy probablemente si, por tratarse de una variante nano y resolucion 320 px, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: Ultralytics (libreria declarada), con carga via huggingface_hub y best.pt. No se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada sobre otras variantes YOLO26, otros tamanos de la familia ni alternativas de segmentacion de nucleos (por ejemplo, Cellpose-SAM, utilizado para generar las mascaras del dataset). Las metricas nulas de este modelo impiden una comparacion de rendimiento significativa. No disponible.

## Limitaciones y advertencias

- Modelo no funcional: todas las metricas de validacion son 0,0%; el autor indica explicitamente que no debe usarse para predicciones.
- Entrenamiento muy limitado: 1 epoca como maximo, 320 px y solo 46 imagenes de entrenamiento, lo que explica la ausencia de aprendizaje.
- Etiquetas generadas automaticamente: las mascaras provienen de Cellpose-SAM sobre fluorescencia Hoechst, no de anotacion manual, por lo que heredan los errores de ese modelo.
- Dataset pequeno y poco diverso: 57 imagenes de cuatro lineas celulares; sin mascaras de confluencia.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Datos de entrenamiento bajo CC BY 4.0: si se reutiliza el modelo o el dataset, debe citarse a los autores del dataset (Balyasin et al., 2026, Zenodo).
- Sin datos publicados de sesgos, alucinacion, idiomas ni cuantizacion; el modelo es de vision y no procesa texto.
- Repositorio de 0,0 GB segun los metadatos, sin informacion sobre el peso real del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/cellanalyzer-brightfield-nuclei-yolo26n-320-v1
- Dataset: https://huggingface.co/datasets/berkimren/cellanalyzer-brightfield-nuclei-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.24634230
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/boyasiz-parlak-alan-mikroskopisinde-hucre-cekirdegi-bolutleme-cellanalyzer-1-sinif-cc-by-40-yolo26n
- Ultralytics (libreria): https://github.com/ultralytics/ultralytics
