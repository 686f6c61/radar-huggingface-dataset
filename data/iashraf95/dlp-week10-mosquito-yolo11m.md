# iashraf95/dlp-week10-mosquito-yolo11m

## Resumen

`iashraf95/dlp-week10-mosquito-yolo11m` es un modelo de deteccion de objetos basado en la arquitectura YOLO11 en su variante `m` (medium), publicado por el usuario iashraf95 en Hugging Face. Se trata de un ajuste fino (fine-tuning) del checkpoint oficial `yolo11m.pt` de Ultralytics, entrenado especificamente para la deteccion y clasificacion de mosquitos en condiciones de baja luminosidad, en el marco de un trabajo academico identificado como "DLP 26T3 Week 10".

El modelo resuelve una tarea de vision por computador muy concreta: localizar mosquitos en imagenes y clasificarlos en seis categorias taxonomicas (Aedes aegypti, Aedes albopictus, Anopheles, Culex, Culiseta y el grupo Japonicus/Koreicus). Esta especializacion lo hace relevante para proyectos de salud publica, vigilancia entomologica y sistemas de alerta temprana de vectores de enfermedades, donde la identificacion automatica de especies resulta critica.

Al tratarse de un modelo derivado de YOLO11m, hereda la arquitectura de deteccion en una sola etapa de Ultralytics, orientada a inferencia en tiempo real. El repositorio tiene un tamano de 0.0 GB segun los metadatos, lo que sugiere que los pesos podrian no estar efectivamente alojados o que los metadatos no reflejan el contenido real; conviene verificar la disponibilidad de los ficheros antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante medium, `yolo11m`), deteccion de objetos en una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (YOLO11 admite exportacion a FP16, INT8 y TensorRT, pero no se documenta en la model card) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | no disponible |
| Formato de pesos | no disponible (la libreria declarada es `ultralytics`; el nombre del checkpoint base es `yolo11m.pt`) |

## Arquitectura y entrenamiento

El modelo parte de `yolo11m.pt`, el checkpoint preentrenado de tamano medium de la familia YOLO11 de Ultralytics. YOLO11 es una arquitectura de deteccion de objetos en una sola etapa que combina un backbone con modulos C3k2 y attention, un cuello de red tipo PAN y una cabeza de deteccion, disenada para equilibrar precision y latencia en inferencia. El ajuste fino se realizo sobre esta base para la tarea especifica de deteccion de mosquitos en condiciones de baja luminosidad.

La model card no detalla el numero de imagenes de entrenamiento, la composicion del dataset, el numero de epochs ni si se aplicaron tecnicas de aumento de datos especificas para baja luminosidad. Tampoco se documenta el uso de RLHF, DPO ni tecnicas de destilacion (no aplicables en un detector de objetos). La unica informacion de entrenamiento disponible son las metricas de validacion reportadas con `imgsz=800` y Test-Time Augmentation (TTA) activada, lo que indica que el autor evaluo el modelo con resolucion de entrada superior a la estandar (640) y con aumento en tiempo de test.

## Capacidades

- Deteccion de objetos en imagenes: localiza instancias de mosquitos mediante cajas delimitadoras.
- Clasificacion multi-clase en seis categorias taxonomicas: `aegypti`, `albopictus`, `anopheles`, `culex`, `culiseta` y `japonicus/koreicus`.
- Inferencia en condiciones de baja luminosidad, segun el proposito declarado del ajuste fino.
- Compatibilidad con el ecosistema Ultralytics: carga mediante la libreria `ultralytics`, exportacion a formatos como ONNX, TensorRT o CoreML (sujeto a las capacidades de YOLO11, no documentadas en la model card).
- Soporte de Test-Time Augmentation (TTA) durante la evaluacion, segun las metricas reportadas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual de deteccion.

## Casos de uso

- Vigilancia entomologica automatizada: el modelo puede procesar imagenes de trampas de mosquitos para identificar especies presentes en una zona, sustituyendo el recuento manual y reduciendo el coste de los programas de monitorizacion.
- Salud publica y alerta temprana: al clasificar especies como `aegypti` o `anopheles`, vectores de dengue, zika o malaria, permite activar protocolos de control vectorial cuando se detectan especies de riesgo en una region.
- Procesamiento de imagenes nocturnas de trampas con luz UV: el ajuste para baja luminosidad lo hace adecuado para capturas de camaras trampa que operan de noche, cuando la actividad de muchas especies es mayor.
- Investigacion academica en entomologia: sirve como linea base reproducible para experimentos de deteccion de insectos, dado que parte de un checkpoint publico de Ultralytics y reporta metricas de validacion explicitas.
- Despliegue en dispositivos de borde: la variante `m` de YOLO11 esta pensada para un equilibrio entre precision y coste computacional, lo que permite integrarla en dispositivos con GPU modesta o aceleradores dedicados para monitorizacion en campo.
- Clasificacion de muestras en laboratorio: puede asistir en la preseleccion de imagenes de especimenes capturados, priorizando las que requieren revision taxonomica manual por parte de un experto.
- Integracion en pipelines de analisis de imagenes con la libreria Ultralytics: facilita incorporar el detector a flujos existentes de Python que ya usan `ultralytics` para otras tareas de vision.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| mAP@50 | 0.6481 | imgsz=800, TTA=True |
| mAP@50-95 | 0.4703 | imgsz=800, TTA=True |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. Las metricas anteriores corresponden unicamente al conjunto de validacion del autor y no permiten una comparacion directa con alternativas sin conocer el dataset empleado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia general de la familia YOLO11m, la inferencia en FP16 suele requerir del orden de 1-2 GB de VRAM, pero este dato no esta confirmado para este checkpoint concreto.
- GPU recomendadas: no disponibles. Por la variante `m` de YOLO11, se espera que funcione en GPUs consumer modernas (por ejemplo, RTX 3060 o superiores), aunque no hay confirmacion en la informacion proporcionada.
- Compatibilidad con GPU consumer: probable por el tamano de la variante `m`, pero no verificada en la model card.
- Opciones de despliegue: la libreria declarada es `ultralytics`, por lo que el despliegue natural es mediante el paquete Python de Ultralytics. La exportacion a ONNX, TensorRT, OpenVINO o CoreML es posible en YOLO11, pero no se documenta en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `iashraf95/dlp-week10-mosquito-yolo11m` | YOLO11m fine-tuned | no disponible | no aplica | 0.6481 (validacion propia) | no disponible | Hugging Face |
| `yolo11m.pt` (Ultralytics, base) | YOLO11m | no disponible en esta ficha | no aplica | no comparable (clases COCO) | AGPL-3.0 / Enterprise (segun Ultralytics) | GitHub, docs Ultralytics |
| Otros detectores de mosquitos en Hugging Face | variable | no disponible | no aplica | no disponible | variable | Hugging Face |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa fiable con alternativas de la misma categoria. La comparacion con `yolo11m.pt` no es directa porque las clases y el dataset de evaluacion difieren.

## Limitaciones y advertencias

- El repositorio reporta un tamano de 0.0 GB, lo que puede indicar que los pesos no estan efectivamente alojados; verificar la presencia de ficheros antes de usarlo.
- La licencia no esta declarada. Aunque el modelo base YOLO11 de Ultralytics se distribuye bajo AGPL-3.0 (con opcion de licencia Enterprise), la licencia de este ajuste fino no se especifica, lo que genera incertidumbre para uso comercial.
- No se documenta el dataset de entrenamiento ni de validacion, por lo que no es posible evaluar el riesgo de sobreajuste ni la representatividad de las metricas reportadas.
- Las metricas se obtuvieron con TTA activada; el rendimiento sin TTA podria ser inferior.
- Riesgo de falsos positivos y negativos en condiciones de iluminacion, oclusion o especies morfologicamente similares; no se reportan matrices de confusion ni metricas por clase.
- El modelo no incluye informacion sobre sesgos demograficos o geograficos (por ejemplo, si el dataset de entrenamiento esta sesgado hacia una region concreta), lo que puede limitar su generalizacion a otras areas.
- No apto para uso clinico o diagnostico sin validacion independiente por expertos en entomologia.
- Al ser un modelo de vision, no procesa texto ni mantiene conversaciones; no debe confundirse con un modelo de lenguaje.
- La fecha de creacion indicada en los metadatos (2026-12-12) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/iashraf95/dlp-week10-mosquito-yolo11m
- Ultralytics YOLO11 (documentacion oficial): https://docs.ultralytics.com/models/yolo11/
- Repositorio Ultralytics en GitHub: https://github.com/ultralytics/ultralytics
