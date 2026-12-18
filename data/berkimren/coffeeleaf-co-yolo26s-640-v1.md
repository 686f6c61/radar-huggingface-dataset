# berkimren/coffeeleaf-co-yolo26s-640-v1

## Resumen

`coffeeleaf-co-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, entrenado por el usuario berkimren para detectar tres problemas foliares en hojas de cafe: roya (`leaf_rust`), dano por gorgojo (`weevil_damage`) y dano por minador de hojas (`leaf_miner`). El modelo parte de pesos preentrenados en COCO y se ajusta durante 100 epocas a resolucion de 640 px sobre una unica GPU.

El entrenamiento utiliza el conjunto de datos CoffeeLeaf-CO v2.1.0 (DECAF IA), publicado en Zenodo bajo licencia CC BY 4.0, con una particion agrupada disenada para evitar fuga de datos entre entrenamiento y validacion (1.577 / 382 / 356 imagenes). Los resultados declarados por el autor son mAP@50 de 92,6 %, mAP@50-95 de 76,6 %, precision de 88,7 % y recall de 87,3 %.

Su relevancia practica radica en que ofrece un detector especializado y ligero para agricultura de precision, con tres clases agronomicas concretas y un pipeline de inferencia directo mediante la libreria `ultralytics`. No obstante, la licencia AGPL-3.0 condiciona su uso comercial y el modelo no dispone de descargas ni validacion externa de metricas en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, familia YOLO26, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision para deteccion de objetos) |
| Tipos de cuantizacion | no disponible (pesos `best.pt` en PyTorch; cuantizaciones ONNX/TensorRT/INT8 no documentadas) |
| Idiomas soportados | no disponible (etiquetas de clase en ingles: `leaf_rust`, `weevil_damage`, `leaf_miner`) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable con `ultralytics.YOLO` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos de una etapa (single-stage) que predice cajas delimitadoras y clases directamente en una pasada por imagen. Se inicializa desde pesos preentrenados en COCO y se ajusta a 640 px durante 100 epocas en una sola GPU. La model card no detalla hiperparametros de entrenamiento (tamano de lote, optimizador, aumentos de datos) ni la composicion interna de la red.

El conjunto de entrenamiento es CoffeeLeaf-CO v2.1.0 (DECAF IA), con particion oficial agrupada `split_grouped_v1` de 1.577 imagenes de entrenamiento, 382 de validacion y 356 de test. Las metricas reportadas corresponden al split de validacion. El autor advierte que las imagenes de la clase `leaf_miner` provienen unicamente de un dataset de laboratorio brasileno (Silva et al., 2020), lo que puede reducir la transferencia de esa clase a fotografias de campo. Los nombres de clase se tradujeron desde los originales `roya`, `coco` y `minador`.

## Capacidades

- Deteccion de objetos en imagenes de hojas de cafe con tres clases: `leaf_rust` (roya), `weevil_damage` (dano por gorgojo) y `leaf_miner` (dano por minador de hojas).
- Prediccion de cajas delimitadoras con puntuaciones de confianza por clase mediante `model.predict(..., imgsz=640)`.
- Inferencia a resolucion de 640 px, coherente con la resolucion de entrenamiento.
- Integracion directa con la libreria `ultralytics` (Python) y carga de pesos desde Hugging Face con `hf_hub_download`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni procesamiento multilingue: es un modelo puramente de vision.
- No se documenta modo de pensamiento, vision multimodal ni audio.

## Casos de uso

- Monitorizacion de cultivos con drones o camaras fijas: el modelo detecta roya, gorgojo y minador sobre imagenes de 640 px, lo que permite generar alertas tempranas en parcelas de cafe a partir de capturas periodicas.
- Inspeccion asistida en campo con dispositivos moviles: al ser un YOLO26S ligero, puede ejecutarse en portatiles o GPUs de consumo para que un tecnico agricola fotografíe hojas y obtenga detecciones en tiempo casi real.
- Clasificacion y conteo de severidad por clase: las cajas y puntuaciones permiten cuantificar cuantas hojas afectadas hay de cada tipo, util para informes agronomicos y seguimiento temporal de la incidencia.
- Filtrado previo en pipelines de analisis de imagenes agricolas: el detector actua como primera etapa que localiza regiones afectadas antes de un modelo mas pesado de segmentacion o clasificacion fina.
- Investigacion agronomica y validacion de datasets: sirve como linea base reproducible (mAP@50 92,6 %) para comparar nuevos modelos o ampliaciones del conjunto CoffeeLeaf-CO.
- Sistemas de alerta en cooperativas o laboratorios fitosanitarios: integrado en un servicio de inferencia por lotes sobre imagenes subidas por agricultores, con la advertencia de que la clase `leaf_miner` puede degradarse fuera de condiciones de laboratorio.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validacion de CoffeeLeaf-CO v2.1.0 (no verificados externamente):

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 0,92623 (92,6 %) |
| mAP@50-95 (box) | 0,76648 (76,6 %) |
| Precision | 88,7 % |
| Recall | 87,3 % |

Rendimiento por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| `weevil_damage` | 95,8 % | 91,0 % | 92,8 % |
| `leaf_miner` | 91,8 % | 89,3 % | 88,7 % |
| `leaf_rust` | 87,4 % | 87,0 % | 80,2 % |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Por el tamano de la variante S de YOLO26 y la resolucion de 640 px, es esperable que quepa en GPUs de consumo (el dato exacto no esta documentado).
- GPU recomendadas: no disponible. El entrenamiento se realizo en una unica GPU, sin especificar modelo.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada.
- Opciones de despliegue: inferencia con `ultralytics` en Python (`YOLO(...).predict`); no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp u Ollama (no aplicables a un detector de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, la familia Ultralytics YOLO (YOLOv8, YOLO11, YOLO26 en variantes n/s/m/l/x) comparte pipeline de entrenamiento e inferencia, pero la model card no incluye comparaciones numericas con esas variantes ni con otros detectores agricolas.

## Limitaciones y advertencias

- Sesgos de dominio: la clase `leaf_miner` se entrena solo con imagenes de laboratorio brasileno, por lo que su rendimiento en fotos de campo puede ser inferior al reportado.
- Riesgo de falsos negativos en roya: `leaf_rust` es la clase con menor recall (80,2 %) y menor AP@50 (87,4 %), lo que puede infradetectar lesiones tempranas o leves.
- Alucinacion en sentido estricto no aplica (es un detector), pero si existe riesgo de detecciones espurias o cajas mal localizadas en imagenes fuera de distribucion (iluminacion, fondo, otras especies).
- Restriccion de licencia: los pesos son AGPL-3.0 por derivar de Ultralytics YOLO26; el uso comercial requiere licencia Enterprise de Ultralytics.
- Atribucion obligatoria del dataset: si se usa el modelo, debe citarse CoffeeLeaf-CO v2.1.0 (Rosas Ruiz et al., 2026) bajo CC BY 4.0.
- Metricas no verificadas externamente (`verified: false` en el model-index) y sin descargas ni validacion de la comunidad en el momento de la ficha.
- No se documentan hiperparametros de entrenamiento ni detalles de arquitectura interna, lo que dificulta reproducir el ajuste.
- No apta para tareas fuera de deteccion de objetos en hojas de cafe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/coffeeleaf-co-yolo26s-640-v1
- Dataset CoffeeLeaf-CO v2.1.0 (Zenodo): https://doi.org/10.5281/zenodo.24691602
- Plataforma EVREN (registro del entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/coffeeleaf-co-yolo26s-640-v1
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
