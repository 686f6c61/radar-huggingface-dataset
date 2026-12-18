# berkimren/brazilnut-burr-yolo26s-640-v1

## Resumen

`brazilnut-burr-yolo26s-640-v1` es un detector de objetos basado en la arquitectura YOLO26S de Ultralytics, publicado por el usuario berkimren, entrenado para localizar el fruto (burr) del castaño de Brasil (*Bertholletia excelsa*) en imagenes aereas capturadas con drones sobre bosque nativo de la Amazonia. El modelo parte de pesos preentrenados en COCO y se ajusta durante 100 epocas a resolucion 640 px sobre una unica GPU, con una unica clase de salida (`burr`).

El problema que aborda es la deteccion automatizada de un recurso forestal no maderable en entornos de dosel denso, una tarea que tradicionalmente requiere inspeccion visual y que la vision por computador permite escalar a inventarios forestales y monitorizacion de cosecha. Es relevante para proyectos de teledeteccion con UAV en agricultura y silvicultura que necesitan un baseline ligero y reproducible.

El repositorio tiene un tamano de 0,0 GB segun los metadatos de Hugging Face, la descarga es 0 y los likes son 0, lo que indica un modelo experimental de nicho, no un modelo de proposito general. No se dispone de informacion sobre el numero de parametros, la longitud de contexto (no aplica a un detector) ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, familia YOLO26), red de deteccion de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt`, formato PyTorch de Ultralytics) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 en los pesos; datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (checkpoint PyTorch de Ultralytics) |
| Resolucion de entrada | 640 px (`imgsz=640`) |
| Clases | 1 (`burr`) |
| Epocas de entrenamiento | 100 |
| Hardware de entrenamiento | 1 GPU |
| Libreria | ultralytics |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una etapa de la familia YOLO26S de Ultralytics, inicializado desde pesos preentrenados en COCO y ajustado (fine-tuning) durante 100 epocas a 640 px sobre una unica GPU. La tarea es de deteccion de cajas delimitadoras (`box`) con una sola clase, `burr`, correspondiente al fruto del castaño de Brasil.

El dataset de entrenamiento es "Brazil Nut Fruit Detection Dataset from UAV Imagery" (licencia CC BY 4.0, DOI 10.5281/zenodo.18393380), preparado y entrenado en la plataforma EVREN (version 1.0 del dataset, titulada "Amazon Ormanında Brezilya Cevizi Meyvesi Tespiti — Dron Görüntüleri"). La particion se realizo con un group split por foto fuente en proporcion 70/20/10, de modo que las copias aumentadas de una misma fotografia nunca cruzan entre conjuntos de entrenamiento, validacion y prueba; esto evita fuga de datos por aumento. No se dispone de informacion sobre el numero total de imagenes, la composicion del dataset ni si se aplicaron tecnicas de RLHF/DPO (no aplicables a un detector).

## Capacidades

- Deteccion de objetos de una sola clase (`burr`) en imagenes aereas de dron sobre bosque nativo.
- Localizacion mediante cajas delimitadoras con precision y recall reportados en validacion.
- Inferencia a 640 px con la API de Ultralytics (`model.predict("image.jpg", imgsz=640)`).
- Integracion con el ecosistema Ultralytics (entrenamiento, validacion, exportacion a otros formatos de despliegue).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, por ser un modelo de vision puro.
- No dispone de modo de razonamiento (thinking mode), vision multimodal, audio ni generacion de texto.

## Casos de uso

- Inventario forestal con UAV: procesar ortomosaicos o fotogramas de dron para contar y localizar frutos de castaño de Brasil en parcelas de bosque nativo, sustituyendo el recuento visual manual y reduciendo el tiempo de campo.
- Monitorizacion de cosecha: estimar la densidad de frutos por hectarea a partir de vuelos periodicos y comparar entre fechas para planificar la recoleccion.
- Investigacion ecologica: cuantificar la produccion de frutos como indicador de salud del bosque y de la relacion con la fauna dispersora en estudios de *Bertholletia excelsa*.
- Planificacion de rutas de recoleccion: generar mapas de puntos de interes a partir de las detecciones para guiar a los recolectores en zonas de dosel denso.
- Baseline para transferencia: servir como punto de partida para ajustar un YOLO26S a otras especies o frutos forestales con un dataset propio de menor tamano.
- Validacion de pipelines de teledeteccion: integrar el detector en un flujo de procesamiento por lotes de imagenes de dron para comprobar la viabilidad de la deteccion automatica antes de invertir en anotacion a gran escala.
- Docencia y prototipado: ejemplo reproducible de fine-tuning de YOLO26S con group split por foto fuente para evitar fuga de datos por aumento.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| mAP@50 | 92,4 % (0,92438) |
| mAP@50-95 | 49,3 % (0,49304) |
| Precision | 89,6 % |
| Recall | 85,8 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| burr | 92,4 % | 89,6 % | 85,8 % |

Dataset de evaluacion: "Brazil Nut Fruit Detection Dataset from UAV Imagery" (custom). No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano de la variante S de YOLO26 y la resolucion de 640 px, es esperable que sea de baja demanda, pero no se confirma con datos.
- GPU recomendadas: no disponible; el autor indica que el entrenamiento se realizo en 1 GPU sin especificar modelo.
- Cabe en GPU de consumo: no confirmado con datos; no se indica el modelo de GPU utilizado.
- Opciones de despliegue: la model card solo documenta la API de Ultralytics con `best.pt` y `imgsz=640`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia de categoria, el modelo pertenece a la familia YOLO26S de Ultralytics, pero no se dispone de cifras de otros detectores para una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brazilnut-burr-yolo26s-640-v1 | no disponible | no aplica | mAP@50 92,4 %; mAP@50-95 49,3 % | AGPL-3.0 (pesos) | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el modelo se entrena con un unico dataset de imagenes de dron sobre bosque amazonico, por lo que su generalizacion a otras regiones, sensores, altitudes o condiciones de iluminacion no esta evaluada.
- Riesgo de alucinacion: como detector, puede producir falsos positivos y falsos negativos; el recall del 85,8 % implica que aproximadamente uno de cada siete frutos presentes podria no detectarse en el conjunto de validacion.
- Limitaciones de contexto o idioma: no aplica (modelo de vision); la resolucion de entrada esta fijada en 640 px en el entrenamiento, y el rendimiento a otras resoluciones no esta documentado.
- Restricciones de licencia: los pesos se distribuyen bajo AGPL-3.0 porque se produjeron con Ultralytics YOLO26 (AGPL-3.0); el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset.
- Caveat para produccion: el modelo tiene 0 descargas y 0 likes en Hugging Face, no hay resultados de benchmarks verificados (`verified: false`) y no se documentan parametros, hardware de entrenamiento detallado ni pruebas fuera del dataset de origen; debe validarse en el dominio objetivo antes de usarlo en produccion.
- El repositorio tiene un tamano reportado de 0,0 GB, lo que puede indicar que los pesos no estan presentes o que el dato de metadatos no es fiable; conviene verificar la descarga de `best.pt`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/brazilnut-burr-yolo26s-640-v1
- Dataset (DOI): https://doi.org/10.5281/zenodo.18393380
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/brazilnut-burr-yolo26s-640-v1
- Articulo del dataset: https://doi.org/10.3390/agronomy16030341
- Ultralytics: https://github.com/ultralytics/ultralytics
