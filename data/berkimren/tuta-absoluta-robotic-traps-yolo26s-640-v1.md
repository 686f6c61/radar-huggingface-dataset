# berkimren/tuta-absoluta-robotic-traps-yolo26s-640-v1

## Resumen

`tuta-absoluta-robotic-traps-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, entrenado por el usuario berkimren para localizar ejemplares de *Tuta absoluta* (polilla del tomate) en imagenes de trampas roboticas del conjunto PestNu. Resuelve un problema concreto de agricultura de precision: automatizar el conteo y la monitorizacion de una plaga clave del cultivo de tomate a partir de fotografias capturadas en campo.

El modelo parte de pesos preentrenados en COCO y se ajusta a una unica clase ("Tuta absoluta") a resolucion de 640 px durante hasta 100 epocas en una sola GPU. El repositorio apenas ocupa unos 0.0 GB y se distribuye en formato de pesos Ultralytics (`best.pt`) con licencia AGPL-3.0.

Es relevante ahora porque los flujos de YOLO26 (integrables via la libreria `ultralytics`) permiten desplegar deteccion de plagas en dispositivos de borde, y porque publica metricas de validacion explicitas (mAP@50 = 0.91505, mAP@50-95 = 0.51122) junto con una advertencia honesta sobre el sesgo del dataset (imagenes de dias consecutivos casi duplicadas), lo que ayuda a interpretar el rendimiento realista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de objetos de una etapa, familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas de clase estan en ingles: "Tuta absoluta") |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | Ultralytics `.pt` (PyTorch), cargado via `huggingface_hub` + `ultralytics` |

## Arquitectura y entrenamiento

Se trata de un detector YOLO26S de una etapa entrenado con la libreria Ultralytics, partiendo de pesos preentrenados en COCO y ajustado a resolucion de 640 px durante hasta 100 epocas en una sola GPU. El dataset es `berkimren/tuta-absoluta-robotic-traps-yolo` (CC BY 4.0, DOI 10.5281/zenodo.13134110), con 109 imagenes y 6.786 cajas anotadas; solo se emplea la carpeta anotada de la fuente y se mantiene el split original (87 imagenes de entrenamiento / 22 de validacion). El entrenamiento se realizo en la plataforma EVREN.

Una particularidad relevante del dataset es que se captura una imagen por dia y los insectos se acumulan en la lamina de la trampa, por lo que dias consecutivos son casi duplicados y aparecen tanto en entrenamiento como en validacion. Esto, segun el propio autor, hace que los resultados de validacion sean optimistas. No se documentan innovaciones tecnicas adicionales mas alla del pipeline estandar de Ultralytics YOLO.

## Capacidades

- Deteccion de objetos en una unica clase: localiza *Tuta absoluta* en imagenes de trampas roboticas.
- Conteo implicito de detecciones a partir de las cajas predichas (el modelo esta etiquetado como tarea de counting).
- Inferencia con la API de `ultralytics`: `model.predict("image.jpg", imgsz=640)` y visualizacion con `results[0].show()`.
- Aplicable a imagenes capturadas en campo (trampas roboticas) con resolucion de entrada de 640 px.
- No dispone de capacidades de texto, tool calling, agentes, razonamiento multi-paso, vision generativa ni multilingue: es exclusivamente un detector visual.
- No hay modo de razonamiento ni etiquetas think asociadas.

## Casos de uso

- Monitorizacion automatica de trampas roboticas: el modelo procesa cada fotografia de la trampa y devuelve las cajas de *Tuta absoluta*, permitiendo contar ejemplares sin inspeccion manual.
- Agricultura de precision y alerta temprana: integrar el conteo diario en un panel de control para detectar incrementos de plaga y activar tratamientos antes de que suba el umbral economico.
- Contaje automatizado en estudios entomologicos: sustituir o asistir el conteo manual sobre laminas adhesivas, reduciendo el tiempo de analisis de series temporales.
- Sistemas de borde en invernadero: ejecutar el modelo en dispositivos con poca VRAM (la resolucion de 640 px y el tamano S son compatibles con GPU de consumo), procesando imagenes localmente sin envio a la nube.
- Generacion de mapas de presion de plaga: agregar detecciones por trampa y fecha para construir series espaciales que informen la gestion integrada de plagas (IPM).
- Prototipado de pipelines de deteccion con Ultralytics: servir como baseline reproducible (datos y DOI publicos) para comparar futuros modelos o parametros de entrenamiento en el dominio PestNu.
- Filtrado previo en pipelines de etiquetado: usar las predicciones como preanotaciones y revisar manualmente, acelerando el aumento del dataset.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (repositorio `model-index`); no verificados de forma independiente.

| Metrica | Valor |
|---|---|
| box mAP@50 | 0.91505 (91.5%) |
| box mAP@50-95 | 0.51122 (51.1%) |
| Precision | 86.0% |
| Recall | 90.3% |

Desglose por clase (unica clase):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Tuta absoluta | 91.4% | 86.0% | 90.3% |

No se han publicado resultados de benchmarks frente a modelos comparables en la informacion disponible.

## Requisitos de hardware

- No se especifican requisitos oficiales; el autor indica que el entrenamiento se hizo en 1 GPU con resolucion de 640 px y hasta 100 epocas.
- El tamaño del repositorio es de 0.0 GB (pesos del modelo S), lo que sugiere un consumo de memoria compatible con GPU de consumo, aunque no se aportan cifras de VRAM.
- Opciones de despliegue: la libreria `ultralytics` con PyTorch es el flujo documentado en la model card (`YOLO(...)` + `model.predict`). Otros runtimes (ONNX, TensorRT, OpenVINO) no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye referencias a modelos comparables (otros detectores de la misma clase o del mismo tamano). Como referencia interna, este modelo se puede confrontar con otros modelos de la familia Ultralytics YOLO (por ejemplo, versiones n/s/m/l/x o YOLO26S entrenados conjuntamente), pero no hay datos comparativos publicados en la ficha.

## Limitaciones y advertencias

- **Sesgo del dataset y validacion optimista:** las imagenes se capturan una por dia y los insectos se acumulan, de modo que dias consecutivos son casi duplicados presentes en entrenamiento y validacion; las metricas de la model card sobreestiman el rendimiento real en campo.
- **Tamano de datos reducido:** 109 imagenes y 6.786 cajas; el modelo puede generalizar deficientemente a otras trampas, iluminaciones, camaras o especies distintas.
- **Una sola clase:** solo detecta *Tuta absoluta*; no reconoce otras plagas ni estados del cultivo.
- **Riesgo de falsos positivos/negativos:** con precision del 86.0% y recall del 90.3% en validacion, y con el sesgo anterior, el conteo real puede desviarse; conviene validar en imagenes propias antes de uso operativo.
- **Licencia AGPL-3.0 en los pesos:** producidos con Ultralytics YOLO; el uso comercial requiere licencia empresarial de Ultralytics.
- **Datos de entrenamiento CC BY 4.0:** requieren citar a Kapetas, Christakakis y Pechlivani (2024), DOI 10.5281/zenodo.13134110.
- **Sin datos de cuantizacion, VRAM ni latencia publicados:** para produccion hay que medir y validar el despliegue en el hardware objetivo.
- **Repositorio recien creado, con 0 descargas y 0 likes:** sin evidencia comunitaria de uso ni verificacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/tuta-absoluta-robotic-traps-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/tuta-absoluta-robotic-traps-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.13134110
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/domates-guvesi-tespiti-robotik-tuzak-pestnu-yolo26s
