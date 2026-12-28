# berkimren/staphylococcus-aureus-sim-cells-yolo26n-320-v1

## Resumen

`staphylococcus-aureus-sim-cells-yolo26n-320-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26N, publicado por el usuario berkimren en Hugging Face, orientado a la localizacion de celulas de *Staphylococcus aureus* en imagenes de microscopia de fluorescencia SIM (Structured Illumination Microscopy). Es una linea base de una sola clase entrenada a partir de pesos preentrenados en COCO, con resolucion de entrada de 320 px.

El modelo se entreno durante un maximo de 1 epoca sobre el conjunto `berkimren/staphylococcus-aureus-sim-cells-yoloseg`, compuesto por 198 recortes de 810x810 px con 7.378 poligonos extraidos de 22 imagenes de 2430x2430 px. Segun la propia model card, el entrenamiento no produjo un detector utilizable: todas las metricas de validacion son 0,0 %. Se publica unicamente por transparencia y no debe emplearse para inferencia real.

Su relevancia es, por tanto, documental y metodologica: sirve como referencia de un pipeline de entrenamiento fallido o incompleto (1 epoca, 1 GPU) dentro del ecosistema Ultralytics, y como advertencia sobre la necesidad de validar las metricas antes de desplegar modelos de segmentacion celular en entornos de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26N (detector de objetos de una etapa, familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje; resolucion de entrada 320 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 (pesos, producidos con Ultralytics YOLO) |
| Formato de pesos | `best.pt` (PyTorch, libreria Ultralytics) |

## Arquitectura y entrenamiento

YOLO26N es la variante nanometrica de la familia YOLO26 de Ultralytics, un detector de objetos de una sola etapa con backbone y cabeza de prediccion en formato PyTorch. El modelo parte de pesos preentrenados en COCO y se ajusta con resolucion de imagen de 320 px, una sola clase ("Staphylococcus aureus cell") y un maximo de 1 epoca de entrenamiento sobre 1 GPU.

Los datos de entrenamiento proceden del dataset `berkimren/staphylococcus-aureus-sim-cells-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.15169018), que contiene 198 tiles de 810x810 px y 7.378 poligonos anotados a partir de 22 imagenes de 2430x2430 px de celulas wild type y tratadas con PC190723. La particion fue de 72 imagenes de entrenamiento, 18 de validacion y 108 de test (se mantuvo el test original y se reservo una imagen completa por condicion para validacion). Los valores de 16 bits se escalaron a 8 bits y las mascaras de instancia se convirtieron a poligonos. El entrenamiento se ejecuto en la plataforma EVREN. No se menciona uso de RLHF, DPO ni tecnicas de aumento adicionales en la informacion disponible.

## Capacidades

- Deteccion de objetos de una sola clase: localizacion de celulas de *Staphylococcus aureus* mediante cajas delimitadoras.
- Etiquetado de instancias de celula en imagenes de microscopia de fluorescencia SIM.
- Inferencia a 320 px con pesos en formato PyTorch (`.pt`) mediante la libreria Ultralytics.
- Soporte de tool calling / function calling: no aplica (modelo de vision).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica.
- Capacidades especiales: ninguna documentada adicional; no es un modelo de thinking ni multimodal de texto.

## Casos de uso

- Referencia metodologica en pipelines de entrenamiento: documentar el comportamiento de una linea base YOLO26N entrenada 1 epoca y confirmar que las metricas nulas activan las alertas de validacion antes de un despliegue en produccion.
- Auditoria interna de repositorios de modelos: emplear este modelo como caso de control para verificar que los pipelines de MLOps bloquean artefactos con mAP@50 = 0,0 %.
- Reproducibilidad de experimentos en investigacion academica: comparar el efecto de aumentar epocas, resolucion o tamano de modelo frente a una linea base sin aprendizaje.
- Formacion y docencia sobre segmentacion celular: ilustrar la diferencia entre un modelo util y un entrenamiento insuficiente en tareas de microscopia.
- Pruebas de la cadena de carga en Ultralytics: validar el codigo de descarga via `hf_hub_download` y `.predict(imgsz=320)` en entornos aislados.
- Estudio del dataset ReScale4DL: analizar la anotacion de poligonos y la particion 72/18/108 usando el modelo como punto de partida para futuros reentrenamientos.
- Benchmark de fallo: medir latencia y uso de memoria de una inferencia YOLO26N a 320 px incluso con detecciones vacias, para dimensionar despliegues futuros.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, marcados como `verified: false` en el model-index):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,0 % |
| box mAP@50-95 | 0,0 % |
| Precision | 0,0 % |
| Recall | 0,0 % |
| AP@50 clase "Staphylococcus aureus cell" | no disponible |

Dataset de evaluacion: `berkimren/staphylococcus-aureus-sim-cells-yoloseg` (segmentacion celular en imagenes SIM, 1 clase). No se han publicado otros resultados de benchmarks comparativos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible numericamente, aunque por tratarse de YOLO26N (variante minima) a 320 px, el consumo esperado es de cientos de MB en FP32.
- GPU recomendadas: no especificadas en la model card; el entrenamiento se ejecuto en 1 GPU en la plataforma EVREN sin detallar el modelo.
- Cabe en GPU de consumo: previsiblemente si en cualquier GPU consumer moderna (RTX 30xx/40xx) o incluso en CPU, dado el tamano nanometrico, aunque no hay cifras confirmadas.
- Opciones de despliegue: libreria Ultralytics (Python); exportacion a ONNX, TensorRT, TFLite o OpenVINO no documentada para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staphylococcus-aureus-sim-cells-yolo26n-320-v1 | YOLO26N (parametros no disponibles) | 320 px | mAP@50 0,0 % | AGPL-3.0 | Hugging Face |
| YOLOv8n (Ultralytics, baseline generico) | no disponible | configurable (320-640 px) | no disponible | AGPL-3.0 | Ultralytics |
| YOLO26N COCO pretrained | no disponible | configurable | no disponible | AGPL-3.0 | Ultralytics |
| Segmentacion celular en microscopia: no disponible otro modelo comparable en la informacion |

No hay datos publicados que permitan una comparacion cuantitativa con alternativas de la misma tarea.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el run no aprendio un detector utilizable (mAP@50 = 0,0 %, precision y recall nulos). No debe usarse para predicciones reales.
- Publicado unicamente por transparencia; supone un checkpoint de referencia y no un modelo apto para produccion.
- Licencia AGPL-3.0: el uso comercial requiere una licencia enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores (Ferreira et al., 2025, Zenodo DOI 10.5281/zenodo.15169018).
- Dataset declarado "research use only": el modelo hereda esa restriccion para su aplicacion clinica o diagnostica.
- Sesgos y riesgo de alucinacion: no evaluables dado que el modelo no detecta nada; sin datos sobre sesgos por condicion (wild type vs. PC190723).
- Limitaciones de contexto o idioma: no aplica (modelo de vision); sin cobertura documentada fuera de imagenes SIM de *S. aureus*.
- No hay informacion sobre cuantizacion, exportaciones ni rendimiento en hardware especifico.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/staphylococcus-aureus-sim-cells-yolo26n-320-v1
- Dataset: https://huggingface.co/datasets/berkimren/staphylococcus-aureus-sim-cells-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.15169018
- Plataforma de entrenamiento: https://evren.ssyz.org.tr/models/u9f8927a84422/staphylococcus-aureus-hucre-bolutleme-yapilandirilmis-isik-mikroskobu-1-sinif-cc-by-40-yolo26n
