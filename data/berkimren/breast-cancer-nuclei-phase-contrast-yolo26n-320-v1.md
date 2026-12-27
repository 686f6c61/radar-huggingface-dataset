# berkimren/breast-cancer-nuclei-phase-contrast-yolo26n-320-v1

## Resumen

`breast-cancer-nuclei-phase-contrast-yolo26n-320-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26N, entrenado por el usuario berkimren para la tarea de segmentar nucleos celulares de cancer de mama en imagenes de microscopia de contraste de fases. Se entrenó a partir de pesos preentrenados en COCO, a una resolución de entrada de 320 px, sobre el conjunto de datos `berkimren/breast-cancer-nuclei-phase-contrast-yoloseg`, que contiene 108 imagenes de celulas MDA-MB-231 y HCC38 con 1.206 nucleos anotados.

El modelo es relevante como registro transparente de un experimento fallido: según la propia model card, la ejecucion no aprendio un detector utilizable. Todos los valores declarados de mAP@50, mAP@50-95, precision y recall son 0,0%, y el autor advierte explicitamente que el modelo se publica solo para transparencia y no debe usarse para realizar predicciones.

Con apenas un epoch de entrenamiento, un backend de 320 px y un dataset pequeno (96 parches de 160x160 px y 12 frames completos de 1408x1040 px), la ficha sirve como referencia para entender los requisitos minimos y los puntos de fallo de un pipeline de deteccion de nucleos en microscopia sin fluorescencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26N (detector de objetos, libreria `ultralytics`), entrenado desde pesos COCO |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada 320 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible (la model card usa `best.pt` de Ultralytics) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26N de Ultralytics, entrenado con la libreria `ultralytics` y una resolucion de entrada de 320 px. Se partio de pesos preentrenados en COCO y se ajusto sobre un conjunto de datos de microscopia de contraste de fases con una unica clase (`nucleus`). La model card indica que el entrenamiento se realizo durante un maximo de 1 epoch en 1 GPU, en la plataforma EVREN.

Los datos de entrenamiento provienen del dataset `berkimren/breast-cancer-nuclei-phase-contrast-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.25129361). El conjunto consta de 108 imagenes de celulas MDA-MB-231 y HCC38: 96 parches de 160x160 px y 12 frames completos de 1408x1040 px, con 1.206 nucleos anotados. Las mascaras se propusieron con Cellpose-SAM sobre el canal de fluorescencia y fueron revisadas manualmente en micro-SAM; la entrada del modelo es unicamente el canal de contraste de fases. Las imagenes de 16 bits se normalizaron a PNG de 8 bits (percentiles 1-99.8) y las mascaras de instancia se convirtieron a poligonos. La particion se hizo por campo de vision (24 / 24 / 60), incluyendo 32 parches vacios.

## Capacidades

- Deteccion de objetos en imagenes de microscopia de contraste de fases (clase unica: nucleo celular).
- Arquitectura YOLO26N con pipeline de deteccion estandar de Ultralytics.
- Entrada de imagen a 320 px; no soporta texto, audio ni modalidades adicionales.
- Capacidad de generacion de texto: no.
- Soporte de tool calling o function calling: no.
- Soporte de agentes o razonamiento multi-paso: no.
- Capacidades multilingues: no aplica.
- Capacidades especiales: no disponibles.

## Casos de uso

- **Exploracion de pipelines de investigacion**: el modelo puede servir como ejemplo de referencia para documentar configuraciones de entrenamiento (1 epoch, 320 px, YOLO26N) y comparar con ejecuciones posteriores. Dado que sus metricas son 0,0%, no es adecuado para inferencia real.
- **Reproduccion de experimentos fallidos**: util para estudiar por que un detector de nucleos no converge con tan pocos datos y un regimen de entrenamiento minimo, y para disenar protocolos de entrenamiento mas largos.
- **Pruebas de integracion con Ultralytics**: el fragmento de la model card permite verificar que el flujo `hf_hub_download` + `YOLO` + `model.predict` funciona correctamente sobre un checkpoint real.
- **Auditoria de calidad de datasets**: el modelo puede servir como linea base trivial (todo ceros) frente a la que medir futuras mejoras sobre el mismo dataset de 108 imagenes.
- **Validacion de anotaciones**: al conocer el dataset de origen (mascaras revisadas manualmente de Cellpose-SAM), se puede usar el pipeline para comprobar la coherencia entre mascaras y poligonos de entrenamiento.
- **Docencia y formacion**: ejemplo didactico de un entrenamiento de 1 epoch que no aprende, util para ensenar como interpretar mAP, precision y recall y cuando descartar un checkpoint.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y la model card (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0.0% |
| box mAP@50-95 | 0.0% |
| Precision | 0.0% |
| Recall | 0.0% |
| AP@50 clase `nucleus` | no disponible (`-`) |
| Precision clase `nucleus` | 0.0% |
| Recall clase `nucleus` | 0.0% |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. El autor indica que el modelo no aprendio un detector utilizable.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la model card; por el tamano de la variante N de YOLO26 y la resolucion de 320 px, es esperable un consumo bajo (inferior a 1 GB en FP32 en GPU consumer), aunque no hay cifras confirmadas.
- **GPU recomendadas**: no especificadas. El entrenamiento se realizo en 1 GPU en la plataforma EVREN; no se detalla el modelo de GPU.
- **GPU consumer**: presumiblemente cabe en cualquier GPU consumer moderna (RTX 30/40/50, incluso inferencia en CPU), pero no se aportan datos verificados.
- **Opciones de despliegue**: libreria `ultralytics` (carga de `best.pt`); los formatos exportados a ONNX, TensorRT, OpenVINO o TFLite no se mencionan en la informacion disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de comparacion en la informacion proporcionada. El modelo es una variante YOLO26N de Ultralytics para deteccion de un objeto, y podria compararse con otras variantes YOLO (YOLOv8, YOLO11) o con segmentadores de nucleos como Cellpose-SAM, pero no hay resultados publicados en esta ficha para realizar una comparativa numerica.

## Limitaciones y advertencias

- **Modelo no utilizable**: el propio autor advierte que la ejecucion no aprendio un detector competente; todas las metricas son 0,0%. No usar para predicciones.
- **Riesgo de alucinacion / falsos positivos**: con recall y precision nulas, el modelo no detecta nucleos de forma fiable.
- **Restricciones de licencia**: los pesos se distribuyen bajo AGPL-3.0 porque fueron producidos con Ultralytics YOLO. El uso comercial requiere una licencia Enterprise de Ultralytics.
- **Datos de entrenamiento**: el dataset subyacente es CC BY 4.0 y exige citar a Paul et al. (2026), DOI 10.5281/zenodo.25129361.
- **Dominio limitado**: el entrenamiento se realizo sobre imagenes de contraste de fases de celulas MDA-MB-231 y HCC38; no hay evidencia de generalizacion a otras lineas celulares o modalidades.
- **Entrenamiento minimo**: solo 1 epoch en 1 GPU, sobre 108 imagenes con 1.206 nucleos, lo que explicaria la ausencia de aprendizaje.
- **Idiomas**: no aplica (modelo de vision); no hay informacion sobre soporte multimodal.
- **Formato de salida y cuantizacion**: no documentados; solo se menciona `best.pt`.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/breast-cancer-nuclei-phase-contrast-yolo26n-320-v1
- Dataset: https://huggingface.co/datasets/berkimren/breast-cancer-nuclei-phase-contrast-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.25129361
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/faz-kontrast-mikroskobunda-meme-kanseri-hucre-cekirdegi-bolutleme-1-sinif-cc-by-40-yolo26n
- Ultralytics (libreria): no disponible en la informacion proporcionada
