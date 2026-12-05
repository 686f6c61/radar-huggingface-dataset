# KlyffInc/metal-surface-inspection

## Resumen

Klyff Metal Surface Defect Detector es un modelo de deteccion de objetos especializado en la inspeccion de superficies metalicas industriales, desarrollado por KlyffInc. Detecta ocho categorias de defectos visuales (Patches, Uneven, Blowhole, Break, Crack, Crescent_Gap, Punching y Scratches) sobre imagenes RGB de 640x640 pixeles, devolviendo cajas delimitadoras, puntuaciones de clase e identificadores de clase. El modelo se distribuye como artefacto OpenVINO IR en precision FP16, lo que lo hace desplegable en CPU, GPU e aceleradores compatibles con OpenVINO sin necesidad de GPU dedicada.

Tecnicamente deriva de la familia YOLOv8 (exportacion DEFECT-YOLO) y fue exportado con Ultralytics 8.2.87 sobre OpenVINO Runtime 2026.3.0. La cabeza original de 23 clases se recorto a ocho canales de salida sin reentrenamiento, un detalle relevante porque implica que las clases no expuestas siguen presentes en los pesos pero no se emiten. El modelo se publica como release candidate: las metricas de inferencia y evaluacion se han reproducido sobre el artefacto de produccion, pero el propio autor advierte que la propiedad, los terminos del dataset, el hardware objetivo y las puertas operativas aun no estan cerrados.

Su relevancia actual reside en el nicho: control de calidad industrial automatizado con inferencia en hardware de consumo o edge, sin dependencia de GPUs de datacenter. No es un modelo de lenguaje ni un modelo generativo; es un detector de vision por computador de proposito especifico, y debe evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8-family / exportacion DEFECT-YOLO, grafo OpenVINO IR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (vision, entrada fija 1x3x640x640) |
| Tipos de cuantizacion | FP16 (pesos), FP32 (tensores de entrada/salida); no se documentan otras |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | OpenVINO IR (`model.xml` + `model.bin`), par obligatorio e inseparable |

Otros datos tecnicos: entrada `1 x 3 x 640 x 640` RGB escalada por `1/255`, redimensionado con letterbox preservando aspecto y padding 114. Salida `1 x 12 x 8400` (`xywh` + 8 puntuaciones de clase). NMS externo, class-aware, IoU por defecto 0.70. Version `metal_surface_obj_v0.01`. Runtime de conversion: OpenVINO Runtime 2026.3.0. Exportador: Ultralytics 8.2.87.

## Arquitectura y entrenamiento

El modelo es un detector de objetos de la familia YOLOv8, una arquitectura CNN de una sola etapa con cabeza de deteccion anclada. El artefacto distribuido es el grafo OpenVINO IR resultante de la exportacion, con pesos en FP16 y tensores de E/S en FP32. La operacion final del grafo selecciona ocho canales de clase de una cabeza original de 23 clases; los metadatos del artefacto indican explicitamente que esta restriccion no implico reentrenamiento, por lo que los pesos subyacentes siguen siendo los de un modelo de 23 clases y solo se recorta la salida.

Los materiales de entrenamiento locales describen el dataset DEFECT-DET como una combinacion curada de Aluminum Defect, Magnetic Tile Surface Defects, GC-DET y NEU-DET. Una instantanea local limpia contiene 4.717 imagenes tras eliminar 18 duplicados exactos por bytes: 3.817 de entrenamiento, 426 de validacion y 474 de test. El modelo expone solo ocho de las 23 clases anotadas. No se documentan en la informacion disponible el numero de tokens (no aplica), la composicion detallada del dataset, ni si hubo RLHF/DPO (no aplica a vision). No se documentan innovaciones tecnicas destacables mas alla del pipeline de exportacion a OpenVINO y el recorte de cabeza.

## Capacidades

- Deteccion de objetos en imagenes RGB de superficies metalicas, con salida de cajas delimitadoras `xywh`, puntuaciones de clase e identificadores de clase.
- Clasificacion en ocho categorias de defecto: Patches, Uneven, Blowhole, Break, Crack, Crescent_Gap, Punching y Scratches.
- Inferencia en CPU, GPU y aceleradores compatibles con OpenVINO, con seleccion de dispositivo explicita (`AUTO`, etc.).
- NMS externo class-aware configurable (IoU por defecto 0.70) y umbral de confianza configurable.
- Salida en JSON de detecciones y opcion de guardar imagen anotada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de vision de proposito especifico.
- No dispone de modo thinking, vision generativa, audio ni procesamiento de lenguaje.

## Casos de uso

- Inspeccion de calidad en linea de produccion metalica: el modelo puede integrarse en una camara industrial y un sistema OpenVINO para detectar defectos como Crack, Blowhole o Scratches en piezas metalicas, con inferencia en CPU a ~148 ms/imagen en un i5-1135G7, adecuado para cadenas de inspeccion de baja o media cadencia.
- Triaje automatizado con revision humana: dado que el autor advierte que las predicciones no deben ser la unica base para aceptacion o rechazo en seguridad critica, el modelo encaja como primera pasada que marca piezas sospechosas para inspeccion por personal cualificado.
- Despliegue en edge sin GPU dedicada: al ser un artefacto OpenVINO FP16, puede ejecutarse en mini-PC industriales o equipos con CPU Intel, reduciendo coste de infraestructura frente a soluciones que requieren GPU de datacenter.
- Pruebas de integracion en pipelines OpenVINO: util para equipos que ya usan OpenVINO Runtime y quieren validar un detector de defectos en su cadena de preprocesado, inferencia y postprocesado antes de comprometerse con un modelo propio.
- Prototipado de sistemas de control de calidad: con 4.717 imagenes y ocho clases, sirve como base para evaluar viabilidad de un proyecto de vision industrial antes de invertir en anotacion y entrenamiento propios.
- Monitorizacion de deriva de datos: el modelo puede usarse para detectar cambios en la distribucion de clases o en las condiciones de captura (iluminacion, optica, material) en una linea de produccion, tal como sugiere el autor al recomendar monitorizar input drift y distribucion de clases.
- Evaluacion comparativa de detectores: sus metricas publicadas (mAP@0.50 de 0.9214, mAP@0.50:0.95 de 0.5494) permiten usarlo como referencia en experimentos de deteccion de defectos con NEU-DET y datasets similares.

## Benchmarks y rendimiento

Resultados reproducidos con el artefacto OpenVINO exacto sobre el split de test limpio de 474 imagenes, restringido a las ocho clases expuestas (257 instancias ground-truth). AP con interpolacion de 101 puntos y matching uno a uno.

| Metrica | Resultado | Protocolo |
|---|---:|---|
| mAP@0.50 | 0.9214 | IoU 0.50, media por clase |
| mAP@0.50:0.95 | 0.5494 | IoU 0.50 a 0.95 en pasos de 0.05 |
| Precision micro | 0.8217 | confianza 0.25, IoU de matching 0.50 |
| Recall micro | 0.9144 | confianza 0.25, IoU de matching 0.50 |

| Clase | Instancias test | AP@0.50 | AP@0.50:0.95 |
|---|---:|---:|---:|
| Patches | 116 | 0.9316 | 0.5668 |
| Uneven | 12 | 0.8001 | 0.6376 |
| Blowhole | 18 | 0.9495 | 0.4433 |
| Break | 11 | 0.8882 | 0.4651 |
| Crack | 6 | 1.0000 | 0.6517 |
| Crescent_Gap | 26 | 0.9227 | 0.6072 |
| Punching | 29 | 0.9474 | 0.5166 |
| Scratches | 39 | 0.9317 | 0.5068 |

Latencia medida en un Intel Core i5-1135G7 con OpenVINO 2026.4.1: 147,76 ms/imagen de media (preprocesado + inferencia sincrona + postprocesado, excluyendo compilacion del modelo y E/S de imagen). Es una medicion en maquina de desarrollo, no un SLA de produccion. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al ser un artefacto FP16 de deteccion YOLOv8, el consumo es bajo, pero no se documenta cifra concreta.
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU, GPU o aceleradores compatibles con OpenVINO.
- Cabe en GPU de consumo: si, al ser un modelo de deteccion de una etapa en FP16 y ejecutable en CPU; no se detallan modelos concretos de GPU de consumo.
- Opciones de despliegue: OpenVINO Runtime (CPU, GPU, aceleradores), con seleccion de dispositivo explicita (`--device AUTO`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput estimados: 147,76 ms/imagen en Intel Core i5-1135G7 con OpenVINO 2026.4.1 (preprocesado + inferencia + postprocesado). No se documenta throughput en otras plataformas.

## Comparativa con modelos similares

No se dispone de datos de comparacion con otros modelos en la informacion proporcionada. Como referencia cualitativa, este modelo se situa en la categoria de detectores YOLOv8 de proposito especifico para defectos de superficie, pero no se han publicado comparaciones con alternativas concretas (por ejemplo, otros detectores entrenados sobre NEU-DET) en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Klyff Metal Surface Defect Detector | no disponible | no aplica (vision) | mAP@0.50 0.9214 | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo puede emitir las ocho categorias listadas; cualquier otro tipo de defecto queda fuera de la taxonomia de salida publicada.
- El rendimiento puede variar con camara, optica, iluminacion, enfoque, escala, material, acabado superficial y condiciones de linea de produccion.
- Las clases pequenas estan desbalanceadas en las anotaciones de test: Crack tiene solo seis instancias, por lo que su AP@0.50 de 1.0000 no debe interpretarse como prueba de generalizacion perfecta.
- Las predicciones no deben ser la unica base para aceptacion o rechazo en seguridad critica sin un proceso cualificado y una ruta de revision humana.
- Se recomienda monitorizar deriva de entrada, distribucion de clases y cambios en las condiciones de captura.
- El modelo es un release candidate: la propiedad, los terminos del dataset, el hardware objetivo y las puertas operativas no estan cerrados segun el autor.
- El dataset no esta incluido en el repositorio y sus licencias de componentes y terminos de redistribucion deben revisarse de forma independiente.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el software que lo incorpora o lo expone como servicio en red; revisar implicaciones antes de uso comercial en produccion.
- El umbral de confianza 0.25 es un punto de operacion de ejemplo, no un umbral calibrado; debe seleccionarse y documentarse con datos representativos del sitio.
- Antes de promover el release candidate, el autor recomienda comparar las salidas de OpenVINO con un checkpoint fuente de confianza sobre fixtures fijos y hacer benchmark en el dispositivo de produccion previsto bajo concurrencia y condiciones termicas representativas.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de falsos positivos y falsos negativos en deteccion.
- No se documentan sesgos conocidos mas alla del desbalance de clases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KlyffInc/metal-surface-inspection
- Artefactos internos citados en la model card: `artifacts/model.xml`, `artifacts/model.bin`, `artifacts/metadata.yaml`, `artifacts/model_metadata.json`, `CHECKSUMS.sha256`
- Evaluacion: `evaluation/test-metrics.json`, `evaluation/evaluate.py`, `evaluation/dataset-audit.json`
- Script de inferencia: `inference.py` (incluido en el repositorio)
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios adicionales ni demos.
