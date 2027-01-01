# berkimren/nocturnal-insect-light-traps-yolo11s-640-v1

## Resumen

`nocturnal-insect-light-traps-yolo11s-640-v1` es un detector de objetos basado en YOLO11S desarrollado por el usuario de Hugging Face `berkimren`, orientado a la deteccion automatica de insectos nocturnos en trampas de luz con camara. El modelo resuelve una tarea de una sola clase ("insect") sobre imagenes capturadas en trampas fotograficas con iluminacion artificial, un escenario habitual en estudios de biodiversidad y monitorizacion entomologica.

Se trata de un baseline de Ultralytics YOLO11 en su variante S (small), entrenado desde pesos preentrenados en COCO a una resolucion de 640 px durante un maximo de 100 epocas en una unica GPU dentro de la plataforma EVREN. El modelo es relevante para equipos de investigacion que necesitan un punto de partida ligero y reproducible para contar o localizar insectos en imagenes nocturnas, antes de abordar clasificacion taxonomica mas fina.

Al ser un modelo de deteccion y no de lenguaje, no dispone de contexto textual ni de capacidades de generacion; su rendimiento debe evaluarse en terminos de mAP y precision/recall sobre el dataset de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics, familia YOLO11, variante small) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision para deteccion de objetos) |
| Tipos de cuantizacion | no disponible (pesos `.pt` en precision de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision; sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), libreria `ultralytics` |
| Resolucion de entrada | 640 px (configurada en entrenamiento y en la llamada de inferencia) |
| Clases | 1 (`insect`) |
| Pipeline | `object-detection` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11S de Ultralytics, un detector de una sola etapa con backbone y cuello convolucionales y cabecera de deteccion anclada, en su variante "small". Se inicializo desde pesos preentrenados en COCO y se ajusto durante hasta 100 epocas a resolucion de 640 px sobre una unica GPU. El entrenamiento se realizo en la plataforma EVREN. No se detallan hiperparametros adicionales (learning rate, batch size, augmentation, funcion de perdida) en la informacion disponible.

Los datos de entrenamiento provienen del dataset `berkimren/nocturnal-insect-light-traps-yolo` (CC BY 4.0), procedente a su vez del registro de Zenodo con DOI 10.5281/zenodo.15105293 (Bjerge, Karstoft y Hoye, 2025). Solo se utilizo la parte `insectDetector` del registro original. El conjunto cuenta con 777 imagenes y 5.817 cajas, de las cuales 86 imagenes no contienen etiquetas de insecto. Se respeto la division original de la fuente: 700 imagenes de entrenamiento y las 77 imagenes de test de la fuente empleadas como validacion. El autor advierte de que imagenes pertenecientes a una misma trampa pueden aparecer tanto en entrenamiento como en validacion, y que los insectos muy pequenos no estan etiquetados, incluso en imagenes sin etiquetas. No se menciona uso de RLHF, DPO ni tecnicas de entrenamiento por refuerzo (no aplican a esta tarea).

## Capacidades

- Deteccion de objetos de una unica clase: localiza insectos con cajas delimitadoras en imagenes de trampas de luz.
- Inferencia sobre imagenes a 640 px mediante la API de Ultralytics (`model.predict`).
- Salida de cajas con puntuacion de confianza y clase (`insect`).
- Integracion directa con el ecosistema Ultralytics (entrenamiento, validacion, exportacion a otros formatos soportados por la libreria).
- Capacidad para procesar imagenes sin insectos (etiquetadas como fondo), aunque no se reportan metricas especificas de falsos positivos sobre ese subconjunto.
- No dispone de capacidades de generacion de texto, razonamiento simbolico, codigo, tool calling, agentes ni vision multimodal. Tampoco soporta etiquetas de razonamiento tipo think.
- Capacidades multilingues: no aplica.

## Casos de uso

- Monitorizacion de biodiversidad entomologica: el modelo permite contar y localizar insectos en imagenes nocturnas de trampas de luz, facilitando series temporales de actividad sin revision manual completa.
- Inventario rapido en estudios ecologicos: procesado por lotes de imagenes de camara trampa para estimar abundancia relativa de insectos por noche y por localizacion.
- Triaje previo a clasificacion taxonomica: al detectar la region de cada insecto con cajas, se puede recortar cada deteccion y pasarla a un clasificador taxonomico posterior (por ejemplo, el clasificador de 15 categorias de artropodos del dataset fuente).
- Filtrado de imagenes vacias: descartar automaticamente imagenes sin insectos etiquetables para reducir coste de almacenamiento y de revision humana.
- Investigacion reproducible y baseline comparativo: sirve como punto de partida para experimentos con otros tamanos de YOLO11, resoluciones o conjuntos de datos, dado que la configuracion de entrenamiento esta documentada.
- Integracion en pipelines de investigacion en Python: la carga via `hf_hub_download` y `ultralytics.YOLO` permite incorporar el detector en scripts de analisis sin infraestructura adicional.
- Prototipos de estaciones autonomas de monitorizacion (no GPU de datacenter): al ser un modelo "small" de 640 px, es plausible ejecutarlo en hardware modesto, aunque el autor no reporta latencias medidas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados por Hugging Face):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0.95741 (95,7 %) |
| box mAP@50-95 | 0.7034 (70,3 %) |
| Precision (global) | 90,8 % |
| Recall (global) | 87,8 % |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| insect | 95,8 % | 90,8 % | 87,8 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparaciones con otros detectores) en la informacion disponible. Se debe tener en cuenta que la division de validacion procede del split de test de la fuente y que imagenes de una misma trampa pueden estar en entrenamiento y validacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor indica entrenamiento en "1 GPU" sin especificar modelo.
- GPU recomendadas: no disponible en la informacion proporcionada. Dado el tamano "small" y la resolucion de 640 px, es un modelo del orden de decenas de MB en pesos, apto para GPUs de consumo, pero no se documentan mediciones.
- Cabe en consumer GPU: previsiblemente si (variante small de YOLO11), aunque no se aportan datos concretos de VRAM ni de modelos como RTX 4090 o similares.
- Opciones de despliegue: inferencia nativa con `ultralytics` (PyTorch). Al ser un modelo Ultralytics, es exportable a formatos como ONNX, TensorRT u OpenVINO segun lo soporte la libreria, aunque el autor no lo documenta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado comparativas con otros detectores en la informacion disponible. Como referencias de la misma familia cabe citar otras variantes de YOLO11 (N, M, L, X) de Ultralytics, pero no se dispone de sus metricas sobre este dataset ni de versiones equivalentes para insectos nocturnos.

| Modelo | Parametros | Contexto | Rendimiento (mAP@50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nocturnal-insect-light-traps-yolo11s-640-v1 | no disponible (variante S) | no aplica | 0.95741 | AGPL-3.0 | Hugging Face |
| YOLO11S base (Ultralytics) | no disponible en la informacion | no aplica | no disponible para este dataset | AGPL-3.0 | Ultralytics |
| Otras variantes YOLO11 (N, M, L, X) | no disponible en la informacion | no aplica | no disponible para este dataset | AGPL-3.0 | Ultralytics |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena con un conjunto pequeno (777 imagenes, 5.817 cajas) procedente de un registro concreto y del subconjunto `insectDetector`. Su comportamiento en otras condiciones de iluminacion, camaras, trampas o regiones geograficas no esta documentado.
- Solapamiento potencial entre entrenamiento y validacion: imagenes de una misma trampa pueden aparecer en ambos splits, lo que puede inflar las metricas reportadas respecto a una evaluacion estrictamente independiente.
- Insectos muy pequenos no estan etiquetados (tambien en imagenes sin etiquetas), por lo que el modelo puede no detectarlos o tratarlos como ruido; 86 imagenes sin etiquetar forman parte del conjunto.
- Riesgo de falsos positivos y de alucinacion de cajas en imagenes sin insectos: no se reportan metricas especificas sobre el subconjunto negativo.
- Clase unica: no distingue taxones; para clasificacion fina debe combinarse con un clasificador posterior.
- Restricciones de licencia: los pesos se distribuyen bajo AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a sus autores (Bjerge, Karstoft y Hoye, 2025) si se utiliza el modelo.
- Caveat de produccion: el modelo se publica con 0 descargas y 0 likes en el momento de la consulta y sin verificacion independiente de las metricas; conviene validarlo sobre un conjunto propio antes de desplegarlo.
- No aplica soporte multilingue ni de contexto textual; cualquier necesidad de razonamiento o generacion debe cubrirse con otro sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/nocturnal-insect-light-traps-yolo11s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/nocturnal-insect-light-traps-yolo
- DOI del dataset original (Zenodo): https://doi.org/10.5281/zenodo.15105293
- Referencia del dataset: Bjerge, K., Karstoft, H., & Hoye, T. T. (2025). Dataset for detecting nocturnal insects and a broad taxon classifier with 15 arthropod categories. Zenodo. https://doi.org/10.5281/zenodo.15105293 (CC BY 4.0).
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/isikli-kamera-tuzaklarinda-gece-bocegi-tespit-yolo11s
