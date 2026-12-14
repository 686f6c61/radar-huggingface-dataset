# MCCbena/yolo-v7-tiny-4s

## Resumen

YOLOv7-tiny 4s es un detector de objetos derivado de YOLOv7-tiny, ajustado por el usuario MCCbena sobre un conjunto local denominado `open-images-4s-yolo` para 35 clases. No se trata de un lanzamiento oficial del repositorio original de YOLOv7 (WongKinYiu), sino de un fine-tuning independiente publicado en Hugging Face bajo licencia GPL-3.0. El modelo se distribuye en formato PyTorch (`.pt`) y esta pensado para tareas de deteccion de objetos en tiempo real.

La relevancia de esta ficha es limitada: el repositorio tiene cero descargas y un unico like en el momento de la consulta, y la model card documenta un proceso de entrenamiento en curso con hitos de entrega futuros (fecha de entrega programada para 2026-10-07). El checkpoint recomendado para inferencia es `best.pt`, correspondiente a la epoca de validacion 261, con mAP@0.5 del 62,79 % y mAP@0.5:0.95 del 48,84 % sobre un conjunto de validacion de 1.181 imagenes.

La arquitectura subyacente es la de YOLOv7-tiny, un detector de una etapa con backbone tipo CSP y cabezas de deteccion ancladas, optimizado para bajo coste computacional. El modelo declara soporte de idiomas en ingles y japones, lo cual es poco habitual en un detector de objetos y probablemente refleja el idioma de la documentacion o de las etiquetas, no capacidades linguisticas del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv7-tiny (detector de una etapa, backbone CSP, cabezas ancladas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos PyTorch `.pt`) |
| Idiomas soportados | en, ja (segun metadatos; no aplica a la tarea de deteccion) |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch (`.pt`); no se ofrece GGUF, ONNX ni safetensors |
| Clases detectadas | 35 |
| Resolucion de entrada evaluada | 640, 960 y 1280 pixeles (comparativa de inferencia) |
| Tamano del repositorio | 5,8 GB |
| Epocas de entrenamiento | 270 completadas de 300 planificadas (checkpoint `last.pt`) |

## Arquitectura y entrenamiento

El modelo parte de YOLOv7-tiny, un detector de objetos de una sola etapa con backbone basado en bloques CSP (Cross Stage Partial) y conexiones de agregacion tipo ELAN, disenado para minimizar el coste computacional manteniendo una precision razonable en deteccion en tiempo real. La cabeza de deteccion produce predicciones ancladas sobre multiples escalas. No se dispone de informacion sobre el numero exacto de parametros ni sobre la configuracion `cfg/tra...` referenciada en la model card, que aparece truncada.

El entrenamiento se realizo sobre un conjunto local llamado `open-images-4s-yolo`, derivado de Open Images, con 55.121 imagenes auditadas en el pool original y una validacion fija de 1.181 imagenes. La model card describe un proceso por etapas: 300 epocas iniciales, seguidas de hasta 150 epocas adicionales de fine-tuning inicializadas desde el mejor checkpoint con un optimizador nuevo. A partir de la epoca 162 se aplico un refinamiento controlado con tasa de aprendizaje a 0,3x del esquema base, probabilidad de mosaic de 0,5, mixup y paste-in desactivados, y aumento de escala de 0,35. Se documentan tambien experimentos de expansion del dataset con un subconjunto suplementario Hammer/Drill de Zenodo bajo licencia CC BY 4.0, y pruebas de inferencia con NMS a IoU 0,65. No se menciona uso de RLHF ni DPO (no aplica a un detector).

## Capacidades

- Deteccion de objetos en imagenes para 35 clases, con salida de cajas delimitadoras y puntuaciones de confianza.
- Inferencia a multiples resoluciones: 640, 960 y 1280 pixeles, con comparativas documentadas en `INFERENCE_COMPARISON.json`.
- Inferencia aumentada (test-time augmentation) con NMS configurable a IoU 0,65.
- Evaluacion multi-etiqueta y mono-etiqueta segun la configuracion de la libreria de NMS empleada.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente de vision por computador.
- No dispone de modo thinking, vision multimodal ni audio.
- El etiquetado multilingue (en, ja) no implica capacidades linguisticas; es un artefacto de los metadatos del repositorio.

## Casos de uso

- Deteccion en tiempo real en dispositivos de borde: YOLOv7-tiny esta disenado para bajo coste computacional, por lo que puede ejecutarse en GPUs modestas o incluso CPU para flujos de video a baja resolucion, siempre que las 35 clases del modelo cubran las categorias de interes.
- Monitorizacion de video en vigilancia: el modelo puede procesar fotogramas a 640 pixeles y emitir detecciones con NMS ajustado; la model card documenta recall del 67,46 % a confianza 0,25 con precision del 48,21 %, lo que exige validacion previa en el dominio concreto.
- Automatizacion de inventario o conteo de objetos: para escenas controladas con clases bien representadas, el modelo puede contar instancias por fotograma; conviene fijar umbrales de confianza altos para limitar falsos positivos.
- Preetiquetado para anotacion humana: el detector puede generar cajas candidatas que un anotador revise, acelerando la creacion de datasets; la licencia GPL-3.0 condiciona la distribucion del pipeline resultante.
- Prototipos de investigacion en deteccion: util como linea base fine-tuneada sobre Open Images para comparar con otros detectores tiny; los ficheros JSON de la model card facilitan la reproducibilidad de las metricas.
- Filtrado previo en pipelines de vision: usar el detector como primera etapa para recortar regiones de interes que alimenten un modelo de clasificacion posterior, reduciendo el coste del segundo modelo.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card, medidos sobre la validacion fija de 1.181 imagenes:

| Metrica | Valor | Contexto |
|---|---|---|
| mAP@0.5 | 62,79 % | Checkpoint `best.pt`, epoca 261 |
| mAP@0.5:0.95 | 48,84 % | Checkpoint `best.pt`, epoca 261 |
| Recall | 67,46 % | Confianza 0,25, inferencia 640 px + aumento + NMS IoU 0,65 |
| Precision | 48,21 % | Confianza 0,25, misma configuracion |
| Recall | 91,03 % | Confianza 0,001, precision 3,94 % (2.283 aciertos / 58.010 detecciones) |

No se han publicado comparaciones con otros modelos en la informacion disponible. El objetivo declarado de recall (85 % minimo, 90 % preferido) no se presenta como alcanzado; la model card indica explicitamente que no debe inferirse de mAP ni de falsos positivos excesivos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por el tamano tipico de YOLOv7-tiny (unos 6 millones de parametros en la version estandar), la inferencia en FP32 requiere del orden de 1-2 GB de VRAM a 640 px, pero este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no especificadas. Por la naturaleza tiny del modelo, cabria esperar buen rendimiento en RTX 3060/4060 y superiores, pero no hay datos publicados.
- Compatibilidad con GPU de consumo: probable, pero no confirmada en la model card.
- Opciones de despliegue: solo se distribuyen pesos PyTorch (`.pt`); no se ofrecen exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp u Ollama (no aplicables a un detector).
- Latencia y throughput: no disponibles. La model card menciona comparativas de tiempo de ejecucion en `INFERENCE_COMPARISON.json`, pero no se incluyen cifras en el texto extractado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv7-tiny 4s (este) | no disponible | 640-1280 px | mAP@0.5 62,79 % (val. propia) | GPL-3.0 | Hugging Face, 0 descargas |
| YOLOv7-tiny oficial (WongKinYiu) | ~6 M (referencia externa) | 640 px | COCO mAP no citado aqui | GPL-3.0 | GitHub oficial |
| YOLOv8n (Ultralytics) | no disponible en esta busqueda | 640 px | no disponible | AGPL-3.0 | Ultralytics |

La comparativa es limitada: no se dispone de metricas de los modelos alternativos en la informacion proporcionada, y las metricas de este modelo se miden sobre una validacion propia de 1.181 imagenes, no sobre COCO, por lo que no son directamente comparables.

## Limitaciones y advertencias

- Modelo no oficial: es un fine-tuning independiente, sin validacion por parte del equipo de YOLOv7; la model card lo declara explicitamente.
- Entrenamiento incompleto: `last.pt` contiene 270 de 300 epocas; el proceso sigue en curso con hitos de entrega futuros.
- Objetivo de recall no alcanzado de forma demostrada: la model card indica que el 85-90 % de recall es un objetivo, no un resultado; el recall practico a confianza 0,25 es del 67,46 %.
- Precision baja a umbrales bajos: a confianza 0,001 el recall sube al 91,03 % pero con precision del 3,94 %, lo que genera decenas de miles de detecciones falsas.
- Dependencia de la configuracion de NMS: las metricas cambian entre NMS multi-etiqueta y mono-etiqueta; hay que validar con la configuracion de la libreria elegida.
- Licencia GPL-3.0: impone obligaciones de copyleft sobre el codigo derivado; puede ser incompatible con productos propietarios que no liberen su codigo.
- Dataset suplementario con licencia distinta: el subconjunto Hammer/Drill procede de Zenodo bajo CC BY 4.0, con reglas de atribucion propias.
- Riesgo de sesgo y alucinacion: no documentado en la model card; al ser un detector, el riesgo se traduce en falsos positivos y clases mal representadas en el dataset de entrenamiento.
- Idiomas en, ja: sin relevancia para la tarea; no debe interpretarse como soporte linguistico.
- Sin cuantizaciones ni formatos alternativos: dificulta el despliegue en entornos que no acepten PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MCCbena/yolo-v7-tiny-4s
- Repositorio oficial de YOLOv7 (referencia de la arquitectura base): https://github.com/WongKinYiu/yolov7
- Plan de entrega citado en la model card: `DELIVERY_PLAN.json` (en el repositorio del modelo)
- Informe de recall: `RECALL_TARGET_BEST_LATEST.json` (en el repositorio del modelo)
- Comparativa de inferencia: `INFERENCE_COMPARISON.json` (en el repositorio del modelo)
- Dataset suplementario Hammer/Drill (Zenodo, CC BY 4.0): referencia citada sin URL directa en la informacion disponible
