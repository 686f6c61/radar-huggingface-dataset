# berkimren/lambari-fish-counting-yolo26s-640-v1

## Resumen

lambari-fish-counting-yolo26s-640-v1 es un modelo de deteccion de objetos basado en la arquitectura YOLO26 en su variante S (small), desarrollado por el usuario berkimren y entrenado con la libreria Ultralytics. Resuelve una tarea muy concreta: detectar y contar ejemplares de lambari (Astyanax lacustris) en imagenes de un canal de paso, una aplicacion tipica de acuicultura y monitorizacion piscicola automatizada. El modelo trabaja con una unica clase ("fish", originalmente "peixe") y fue entrenado a una resolucion de entrada de 640 px durante hasta 100 epocas sobre una unica GPU, partiendo de pesos preentrenados en COCO.

La relevancia del modelo es acotada pero clara para el nicho de vision artificial aplicada a acuicultura: ofrece un baseline listo para usar con resultados de validacion muy altos sobre el dataset de origen (mAP@50 de 0.9934 y mAP@50-95 de 0.88454), lo que lo hace util como punto de partida o referencia cuando se dispone de un rig de camara y condiciones de grabacion similares. No es un modelo generalista: su utilidad fuera de ese dominio concreto es limitada por el propio autor.

El modelo se publica bajo licencia AGPL-3.0 (con la implicacion de que el uso comercial requiere licencia Enterprise de Ultralytics) y las etiquetas indican que es un modelo de object detection, sin informacion sobre parametros totales ni longitud de contexto, ya que no aplica la nocion de contexto de los modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics YOLO26, variante small), detector de objetos de una etapa |
| Parametros totales | No disponible |
| Parametros activos | no disponible |
| Longitud de contexto | No aplica (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | No disponible (pesos en formato .pt de PyTorch; sin cuantizaciones publicadas) |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt), archivo best.pt |

## Arquitectura y entrenamiento

El modelo sigue la familia YOLO en su generacion YOLO26, en la variante small, y se emplea como detector de objetos de una etapa (one-stage) con una sola clase. Se partio de pesos preentrenados en COCO y se ajusto sobre el dataset berkimren/lambari-fish-counting-yolo durante hasta 100 epocas en una sola GPU, a 640 px de entrada. Las tags y la model card lo presentan como un "baseline" YOLO26S, es decir, un punto de partida estandar sin innovaciones de entrenamiento documentadas.

Los datos de entrenamiento proceden de un dataset de 776 fotogramas de video con 5.649 cajas anotadas; 191 imagenes no contienen peces. El split se realizo por video (519 / 104 / 153) para evitar fuga de informacion entre particiones. El autor advierte explicitamente de que los ocho videos se grabaron en un mismo dia, con el mismo rig y el mismo lote de peces, por lo que la generalizacion a otras condiciones puede estar limitada. No se documenta el uso de tecnicas especificas de regularizacion, data augmentation ni funciones de perdida particulares mas alla de las del propio framework Ultralytics.

## Capacidades

- Deteccion de objetos en imagenes para una unica clase ("fish", ejemplares de Astyanax lacustris / lambari).
- Conteo de peces derivado del numero de detecciones devueltas por el modelo, util en canales de paso.
- Inferencia a resolucion 640 px (la misma usada en entrenamiento).
- Prediccion sobre imagenes individuales mediante la API de Ultralytics (`model.predict("image.jpg", imgsz=640)`).
- Soporte de visualizacion de resultados (`results[0].show()`).
- No se documenta tool calling, soporte de agentes, razonamiento multi-paso, capacidades multilingues ni modos de thinking; es un modelo puramente de vision.
- No se documentan capacidades de segmentacion, clasificacion ni pose estimation asociadas a estos pesos.

## Casos de uso

- Conteo automatizado de pasos de peces en canales piscicolas: el modelo puede procesar fotogramas capturados por una camara fija y contar ejemplares por frame gracias a su deteccion de una clase unica y a una precision/recall de ~98 %. Es adecuado porque el entrenamiento se hizo exactamente sobre ese escenario.
- Monitorizacion de lotes en instalaciones de acuicultura: integrado en un pipeline de captura de video, permite registrar la densidad de individuos en un corredor de paso y detectar cambios anormales en el flujo.
- Investigacion etologica o demografica: el modelo sirve como herramienta de anotacion asistida o para validar conteos manuales sobre videos grabados con el mismo rig de camara.
- Generacion automatica de series temporales de recuento: ejecutando inferencia sobre cada frame de un video se obteniene una traza de numero de peces por instante, util para analisis posteriores con Python.
- Prototipado rapido de un sistema de vision para pymes acuicolas: al ser un baseline Ultralytics, se puede desplegar en pocas lineas de codigo y reentrenar sobre datos propios para adaptarlo a otras especies o condiciones.
- Validacion de pipelines de anotacion y reentrenamiento: dado que la licencia de datos es CC BY 4.0 y el dataset esta publicado, el modelo sirve como referencia reproducible para comparar nuevas propuestas de codigo o nuevos entrenamientos sobre el mismo split.
- Docencia y talleres de vision por computador: como ejemplo sencillo de fine-tuning de YOLO con un dataset pequeno y una sola clase que alcanza metricas altas en validacion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el dataset `berkimren/lambari-fish-counting-yolo` (conjunto de validacion). No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 0.9934 (99.3 %) |
| mAP@50-95 (box) | 0.88454 (88.5 %) |
| Precision (box) | 98.3 % |
| Recall (box) | 98.1 % |

Resultados por clase, segun la model card:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| fish | 98.8 % | 98.4 % | 97.7 % |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; al tratarse de un YOLO26S a 640 px, es esperable un consumo moderado, pero el dato no figura en la informacion proporcionada.
- GPU recomendadas: no especificadas por el autor. El propio autor indica que el entrenamiento se realizo en 1 GPU sin detallar el modelo.
- GPU consumer: no se confirma explicitamente, pero la variante S a 640 px de la familia YOLO suele caber en GPUs consumer; no obstante, este dato no figura en la informacion disponible y no debe tomarse como afirmacion del autor.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama, TGI no aplican a un detector de vision; se infiere el uso mediante la libreria Ultralytics y `huggingface_hub` para descargar `best.pt`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos en la informacion disponible. Como alternativa generica de la misma familia cabe citar otras variantes de YOLO (por ejemplo, YOLOv8, YOLO11 o YOLO26 en otros tamanos), pero no se dispone de datos verificados en esta informacion para elaborar una tabla comparativa.

## Limitaciones y advertencias

- Los ocho videos del dataset se grabaron en un mismo dia, con el mismo rig y el mismo lote de peces: la generalizacion a otras iluminaciones, camaras, especies o condiciones de agua puede degradarse significativamente, como advierte el propio autor.
- El modelo es mono-clase ("fish"): no distingue especies, tamanos ni estadios de desarrollo.
- Los benchmarks declarados corresponden al conjunto de validacion del dataset de origen y no estan verificados de forma independiente.
- Riesgo de falsos positivos o negativos en escenarios visualmente distintos (reflejos, turbidez, aglomeraciones densas de peces, oclusiones), dado que el modelo no ha sido evaluado en otros dominios.
- Licencia AGPL-3.0 en los pesos: cualquier uso comercial de este modelo en productos o servicios implica obligaciones de la AGPL y, segun el autor, requiere una licencia Enterprise de Ultralytics.
- El dataset de entrenamiento es CC BY 4.0; cualquier uso que derive de el debe citar a los autores: Clemente, E. M., Oliveira, G. A. D., & Marques, L. G. (2026), Zenodo, https://doi.org/10.5281/zenodo.22044046.
- El modelo cuenta con 0 descargas y 0 likes en el momento de redactar la ficha; no hay evidencia publica de uso en produccion.
- No se dispone de informacion sobre sesgos, latencia, throughput ni cuantizaciones precomputadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/lambari-fish-counting-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/lambari-fish-counting-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.22044046
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/gecis-kanalinda-balik-tespiti-ve-sayimi-astya-yolo26s
