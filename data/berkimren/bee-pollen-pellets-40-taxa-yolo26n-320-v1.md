# berkimren/bee-pollen-pellets-40-taxa-yolo26n-320-v1

## Resumen

`bee-pollen-pellets-40-taxa-yolo26n-320-v1` es un checkpoint de deteccion de objetos publicado por el usuario berkimren en Hugging Face, basado en la arquitectura Ultralytics YOLO26N (variante nano) y entrenado para detectar y clasificar pelets de polen de abejas segun 40 taxones de plantas meliferas de Grecia. El modelo se entrenó a partir de pesos preentrenados en COCO, con entrada de 320 px y una sola época de entrenamiento sobre una GPU.

A pesar de la tarea que aborda (deteccion de pelets de polen por taxon, relevante para apicultura y trazabilidad de la miel), el propio autor advierte explicitamente que el entrenamiento no produjo un detector utilizable: todas las metricas de validacion son 0,0 %. El modelo se publica unicamente por transparencia y no debe emplearse para predicciones. Por tanto, el interes practico actual es documental (reproducibilidad, linea base fallida, trazabilidad de experimentos) y no funcional.

El dato de mayor relevancia tecnica es el de la epoca unica de entrenamiento en la plataforma EVREN, que explica el colapso de las metricas. No hay informacion sobre arquitectura interna mas alla de la etiqueta YOLO26N, ni sobre cuantizaciones, idiomas o contextos, porque se trata de un modelo de vision por computador y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26N (Ultralytics, familia YOLO26), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos publicados en formato nativo, no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de deteccion de imagenes) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (PyTorch / Ultralytics) |
| Resolucion de entrada | 320 px |
| Numero de clases | 40 taxones |
| Tarea | object-detection |
| Libreria | ultralytics |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia YOLO26 en su variante nano (sufijo `n`), que Ultralytics emplea como linea base ligera de deteccion de objetos de una etapa. Se parte de pesos preentrenados en COCO y se ajusta con la libreria `ultralytics` a imagenes de 320 px de resolucion. No se ha documentado en la informacion disponible ningun detalle adicional sobre numero de parametros, capas, backbone o mecanismos de atencion.

El entrenamiento se realizo en la plataforma EVREN, en una sola GPU y durante un maximo de 1 epoca. El conjunto de datos, `berkimren/bee-pollen-pellets-40-taxa-yolo` (CC BY 4.0, DOI 10.5281/zenodo.10017447), contiene 151 fotos de telefono movil, 4.974 cajas y 40 taxones, con particion original de 139 imagenes de entrenamiento y 12 de validacion. Un detalle metodologico relevante es que las imagenes de entrenamiento muestran un solo taxon mientras que las de validacion contienen mezclas, lo que dificulta la generalizacion. El resultado de una sola epoca fue un modelo que no aprendio ningun detector utilizable.

## Capacidades

- Deteccion de objetos en imagenes (tarea `object-detection` segun el pipeline declarado).
- Clasificacion en 40 taxones de plantas meliferas, con etiquetas que incluyen generos y especies como Erica, Pyrus, Rubus, Tilia, Vicia, Cistus, Echium, Carduus, Papaver, Quercus, Sinapis, Sonchus, Tamarix, Anthemis, Paliurus, Pinus sp, Tribulus, Cichorium, Hypericum, Lavandula, Ligustrum, Portulaca, Taraxacum, Trifolium, Verbascum, Asphodelus, Cephalaria, Helianthus, Matricaria, Rosmarinus, Chenopodium, Convolvulus, Hedera helix, Heliotropium, Daucus carota, Olea europaea, Brassica napus, Castanea sativa, Cistus salvifolius y Polygonum aviculare.
- Inferencia a traves de la libreria Ultralytics (`YOLO(...).predict("image.jpg", imgsz=320)`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision multimodal, tool calling ni soporte de agentes: es un detector de imagenes, no un modelo de lenguaje.
- No consta ninguna capacidad multilingue ni modo de pensamiento.

## Casos de uso

- Reproduccion y trazabilidad de experimentos: el checkpoint sirve como registro de una linea base fallida (una epoca, metricas a cero) para que otros investigadores documenten que configuraciones no funcionan antes de escalar a entrenamientos mas largos.
- Punto de partida para fine-tuning posterior: los pesos permiten reiniciar el entrenamiento sobre el mismo dataset con mas epocas, mayor resolucion o mayor numero de imagenes para intentar obtener un detector de pelets de polen util.
- Auditoria de calidad de datasets: el fallo de aprendizaje en un dataset con 151 imagenes y 40 clases evidencia un desequilibrio severo (aprox. 3 imagenes de entrenamiento por clase) que puede documentarse como caso de estudio metodologico.
- Validacion de pipelines de Ultralytics y del hub: sirve como ejemplo reproducible del flujo `hf_hub_download` + `YOLO.predict` con un modelo ligero de 320 px.
- Referencia para el diseno de sistemas de trazabilidad de miel: aunque el modelo no predice, la taxonomia de 40 plantas meliferas de Grecia puede reutilizarse como esquema de etiquetado en proyectos de apicultura.
- Docencia en vision por computador: el caso muestra de forma didactica el efecto de entrenar una sola epoca y de evaluar sobre imagenes de validacion con distribucion distinta (mezclas frente a un unico taxon).
- Comparativa de lineas base: puede usarse como referencia negativa al medir mejoras de futuros modelos (mAP@50 y mAP@50-95 de partida iguales a 0,0 %).

## Benchmarks y rendimiento

Validacion sobre `berkimren/bee-pollen-pellets-40-taxa-yolo` (predicciones de cajas, modelo no verificado por Hugging Face, valores declarados por el autor):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,0 % |
| box mAP@50-95 | 0,0 % |
| Precision | 0,0 % |
| Recall | 0,0 % |

Por clase, el autor reporta Precision 0,0 % y Recall 0,0 % en las 40 clases, con AP@50 sin valor (`-`). No hay otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; al tratarse de una variante `n` (nano) de YOLO a 320 px, el tamaño de los pesos es reducido, pero no consta cifra oficial.
- GPU recomendadas: no disponible; el entrenamiento se realizo en 1 GPU sin especificar modelo.
- Cabe en GPU de consumo: previsiblemente si en cualquier GPU moderna (por ser una variante nano a 320 px), aunque no hay datos oficiales de consumo.
- Opciones de despliegue: la libreria Ultralytics (`YOLO(...)`, `predict`) y el formato `best.pt`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de deteccion de objetos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Cabe senalar que, al tener metricas de 0,0 %, este checkpoint no es comparable en rendimiento con detectores funcionales; se trata de una linea base fallida.

| Modelo | Tarea | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| bee-pollen-pellets-40-taxa-yolo26n-320-v1 | Deteccion de objetos, 40 clases | Variante nano, parametros no disponibles | AGPL-3.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un detector utilizable: mAP@50, mAP@50-95, precision y recall son 0,0 %. El autor advierte que no debe emplearse para predicciones.
- Entrenamiento insuficiente: una sola epoca a 320 px impide el aprendizaje de la tarea.
- Dataset muy pequeno y desbalanceado: 151 imagenes, 4.974 cajas y 40 taxones, con 139 imagenes de entrenamiento y 12 de validacion; las imagenes de entrenamiento muestran un solo taxon y las de validacion mezclas.
- Limitacion de licencia: los pesos son AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. El dataset es CC BY 4.0 y exige citar a sus autores.
- No se documentan sesgos conocidos, riesgos de alucinacion, cuantizaciones ni requisitos de hardware; no hay informacion sobre uso en produccion.
- El modelo no gestiona idiomas ni contexto textual y no tiene capacidades generativas, por lo que no aplican las advertencias habituales de modelos de lenguaje.
- Modelo no verificado por la plataforma (`verified: false` en las metricas) y con 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/berkimren/bee-pollen-pellets-40-taxa-yolo26n-320-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/bee-pollen-pellets-40-taxa-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.10017447
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/ari-poleni-peletinde-bitki-turu-tespiti-40-aricilik-bitkisi-yunanistan-40-sinif-cc-by-40-yolo26n
