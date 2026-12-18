# berkimren/thermal-pv-panels-yolo26s-640-v1

## Resumen

thermal-pv-panels-yolo26s-640-v1 es un detector de objetos basado en la arquitectura YOLO26S de Ultralytics, ajustado para localizar paneles fotovoltaicos en imagenes termicas capturadas desde drones (UAV). Lo publica el usuario berkimren en Hugging Face como un baseline reproducible entrenado desde pesos preentrenados en COCO durante 100 epocas a 640 px sobre una unica GPU.

El modelo resuelve una tarea concreta de inspeccion aerea: la deteccion de la posicion de paneles solares en imagenes termograficas, con una unica clase (`pv_panel`). No incorpora clases de fallo, por lo que su utilidad se limita a la localizacion de paneles y no al diagnostico de defectos. Es relevante ahora porque demuestra un flujo de trabajo reproducible con un dataset publico (Zenodo, CC BY 4.0) y documenta explicitamente una fuga de datos presente en el split original del dataset, corregida mediante deduplicacion y reparto aleatorio 70/20/10 (177/50/25 imagenes unicas).

El repositorio tiene un tamano de 0.0 GB y no registra descargas ni likes en el momento de la consulta. La licencia de los pesos es AGPL-3.0, heredada de Ultralytics, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 (pesos); dataset de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (checkpoint Ultralytics, PyTorch) |

Otras especificaciones relevantes: tarea `object-detection`, libreria `ultralytics`, resolucion de entrenamiento e inferencia 640 px, 100 epocas, entrenado en 1 GPU, una unica clase (`pv_panel`).

## Arquitectura y entrenamiento

El modelo se basa en YOLO26S, un detector de objetos de una etapa de la familia Ultralytics YOLO26. Se parte de pesos preentrenados en COCO y se ajusta durante 100 epocas a resolucion de 640 px sobre una sola GPU. La model card no detalla la composicion interna de la red (backbone, neck, cabezas) ni hiperparametros de entrenamiento mas alla de epocas, resolucion y numero de GPUs.

El dataset de entrenamiento es el "Thermal PV Panel Detection and Fault Detection Dataset for UAV-Based Inspection" (Christakakis et al., 2025, Zenodo, DOI 10.5281/zenodo.16420123, CC BY 4.0). El autor documenta que el split original presentaba fuga de datos: 101 de 353 imagenes eran identicas byte a byte entre train/val/test, incluyendo 34 de 35 imagenes de test y 73 de 83 de validacion presentes tambien en train. Tras deduplicar, quedaron 252 imagenes unicas con 19.525 cajas, repartidas aleatoriamente 70/20/10 en 177/50/25 imagenes. El entrenamiento se preparo y ejecuto en la plataforma EVREN (dataset version v1.0, "Dron Termal Goruntulerde Gunes Paneli Tespiti - Sindos GES"). No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a un detector de objetos.

## Capacidades

- Deteccion de objetos en imagenes termicas: localiza paneles fotovoltaicos (`pv_panel`) con cajas delimitadoras.
- Inferencia sobre imagenes a 640 px mediante la API de Ultralytics (`model.predict(..., imgsz=640)`).
- Salida con metricas de caja y visualizacion integrada (`results[0].show()`).
- Clase unica: solo localizacion de paneles, sin clasificacion de fallos ni subtipos.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general ni capacidades multilingues.
- No soporta tool calling, function calling ni comportamiento de agente.
- No dispone de modo de razonamiento (etiquetas think) ni de capacidades de audio.

## Casos de uso

- Inspeccion aerea de plantas fotovoltaicas: procesar imagenes termicas capturadas por UAV para localizar y contar paneles, permitiendo inventariar la superficie instalada y planificar rutas de vuelo sobre la planta.
- Inventario y cartografiado de activos solares: generar poligonos o cajas de paneles a partir de vuelos termicos para construir mapas de planta y estimar numero de modulos por zona.
- Control de calidad de vuelos de inspeccion: verificar automaticamente que las imagenes termicas contienen paneles detectables y descartar tomas sin cobertura util antes de pasarlas a revision humana.
- Preprocesado para pipelines de diagnostico de fallos: usar las cajas de panel como regiones de interes para un segundo modelo o reglas termicas que evaluen anomalias de temperatura, ya que este modelo no clasifica fallos.
- Monitorizacion de cambios en plantas existentes: comparar detecciones entre campanas de vuelo para detectar paneles anadidos, retirados o desplazados.
- Prototipado rapido de soluciones de inspeccion con Ultralytics: cargar `best.pt` y ejecutar inferencia en Python con pocas lineas, util para validar la viabilidad de un flujo de deteccion antes de invertir en entrenamiento propio.
- Investigacion academica sobre deteccion termica de paneles: punto de partida reproducible con metricas documentadas y dataset publico citado, util para comparar tecnicas de deduplicacion y reparto de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por terceros) sobre el dataset "Thermal PV Panel Detection and Fault Detection Dataset for UAV-Based Inspection" tras deduplicacion y reparto 177/50/25:

| Metrica | Valor (caja) |
|---|---|
| mAP@50 | 97,801 % |
| mAP@50-95 | 86,667 % |
| Precision | 99,5 % |
| Recall | 96,5 % |
| F1 | 97,9 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| pv_panel | 97,9 % | 99,4 % | 96,6 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros detectores) en la informacion disponible. Las cifras proceden de un unico conjunto de validacion de 50 imagenes de una sola planta y una sola campana de vuelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Por el tamano de la variante S de YOLO26 y la resolucion de 640 px, es un modelo ligero apto para GPUs de consumo, pero el dato exacto no se ha publicado.
- GPU recomendadas: no disponible. El entrenamiento se realizo en 1 GPU sin especificar modelo.
- GPU de consumo: no se confirma el modelo concreto; por la familia YOLO26S es esperable que quepa en GPUs consumer, pero no hay dato verificado en la informacion.
- Opciones de despliegue: Ultralytics (Python, `ultralytics.YOLO`), carga del checkpoint `best.pt` via `huggingface_hub.hf_hub_download`. No se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector de objetos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La model card no incluye comparativas frente a otros detectores (por ejemplo, variantes YOLO de otros tamanos u otros frameworks de deteccion) ni frente a otros modelos entrenados sobre el mismo dataset termico. Tampoco consta una comparativa con el baseline COCO-pretrained sin ajuste.

## Limitaciones y advertencias

- Clase unica: solo detecta la posicion de paneles (`pv_panel`); no identifica fallos, puntos calientes ni subtipos de defecto, pese a que el dataset de origen contiene clases de fallo.
- Generalizacion limitada: entrenado y validado sobre una unica planta fotovoltaica (Sindos GES) y una unica campana de vuelo; el autor recomienda revalidar en otras plantas.
- Conjunto de validacion pequeno: 50 imagenes y 25 de test tras deduplicacion, lo que reduce la robustez estadistica de las metricas.
- Fuga de datos corregida: el split original del dataset presentaba 101 imagenes duplicadas entre particiones; cualquier comparacion con resultados previos sobre el split original no es directamente equivalente.
- Riesgo de falsos positivos y negativos en condiciones termicas distintas (hora del dia, temperatura ambiente, angulo de vuelo, oclusiones), no cuantificado en la informacion disponible.
- Licencia AGPL-3.0 en los pesos, heredada de Ultralytics YOLO26: el uso comercial requiere una licencia Enterprise de Ultralytics.
- El dataset de entrenamiento es CC BY 4.0 y exige citar a Christakakis, Pechlivani y Dimou (2025).
- No se han publicado sesgos especificos ni evaluaciones de robustez fuera del conjunto de validacion.
- El repositorio no registra descargas ni likes, sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/thermal-pv-panels-yolo26s-640-v1
- Dataset de entrenamiento (Zenodo): https://doi.org/10.5281/zenodo.16420123
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/thermal-pv-panels-yolo26s-640-v1
- Ultralytics (libreria y licencia): https://github.com/ultralytics/ultralytics
