# berkimren/thermal-drone-detection-yolo26s-640-v1

## Resumen

thermal-drone-detection-yolo26s-640-v1 es un detector de objetos basado en Ultralytics YOLO26S, en su variante small, entrenado especificamente para la deteccion de drones en imagenes termicas. Lo publica el usuario berkimren en Hugging Face como linea base (baseline) reproducible: parte de pesos preentrenados en COCO, se entrena a 640 px durante hasta 100 epocas en una unica GPU y se evalua sobre un conjunto termico de una sola clase.

El modelo resuelve un problema acotado y de interes creciente: la deteccion de aeronaves no tripuladas (UAS) en condiciones de baja visibilidad o nocturnas mediante sensores termicos, un escenario propio de sistemas contra-UAS (counter-UAS) y defensa. La arquitectura YOLO26S es una CNN de deteccion en una etapa con parametros disponibles en el propio repositorio de Ultralytics; el contexto y la naturaleza del modelo son de vision por computador, no de lenguaje.

Su relevancia inmediata es que ofrece una referencia abierta y ligera (entrenable y desplegable en hardware modesto) con metricas declaradas de mAP@50 de 0,975 y mAP@50-95 de 0,550 sobre el dataset termico de origen, aunque el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y el tamano del repo figura como 0,0 GB, lo que sugiere que la publicacion es muy reciente o que los pesos no estan efectivamente subidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics YOLO, deteccion de objetos en una etapa, CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible (pesos en .pt; exportaciones tipicas de Ultralytics como ONNX/TensorRT no declaradas) |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (.pt), archivo best.pt |

## Arquitectura y entrenamiento

El modelo es un YOLO26S de Ultralytics, es decir, un detector en una etapa con backbone y cabeza de deteccion tipo YOLO en su version 26 y tamano small. Se entrenó desde pesos preentrenados en COCO, a resolucion de 640 px, durante hasta 100 epocas sobre una sola GPU, en la plataforma EVREN (evren.ssyz.org.tr). No se declara uso de RLHF/DPO ni tecnicas de decodificacion especulativa, por tratarse de un modelo de vision; la model card no detalla innovaciones tecnicas adicionales.

Los datos de entrenamiento provienen del dataset berkimren/thermal-drone-detection-yolo (CC BY 4.0), con DOI original 10.5281/zenodo.15633051. Contiene 2.144 imagenes termicas de 640x512 px tomadas desde suelo, 1.760 cajas y 384 imagenes de fondo (background). La clase original aparecia nombrada solo como "0" y se renombro a "drone" tras revisar las imagenes. Como el split original mezclaba fotogramas casi identicos entre particiones, el autor construyo un nuevo split manteniendo esos fotogramas juntos, con 1.540 / 293 / 311 imagenes (train/val/test). Se uso la version sin aumentacion del dataset.

## Capacidades

- Deteccion de objetos en imagenes termicas de una unica clase: drone.
- Localizacion con cajas delimitadoras (bounding boxes) y puntuaciones de confianza por deteccion.
- Funcionamiento con entrada a 640 px, compatible con el pipeline predict de Ultralytics.
- No incluye clasificacion de multiples clases, segmentacion, estimacion de pose ni seguimiento (tracking) declarados.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente de vision.
- Capacidades multilingues: no aplica.
- Capacidad especial: pensado para escenarios counter-UAS y defensa con sensores termicos.

## Casos de uso

- Vigilancia perimetral nocturna: integrar el modelo en un pipeline que procese flujo de una camara termica fija a 640x512 px y dispare alertas cuando la confianza supere un umbral, aprovechando la precision declarada del 97,2 % y el recall del 92,5 %.
- Sistemas contra-UAS de bajo coste: desplegar el detector en un mini-PC o GPU de gama media junto a una camara termica para alertar de la presencia de drones en instalaciones criticas.
- Pre-filtro en cadenas de defensa: usar el modelo como etapa rapida de cribado que solo envia fotogramas con detecciones a un clasificador o rastreador mas pesado aguas abajo.
- Investigacion academica en deteccion termica: el modelo sirve como linea base reproducible con split documentado (1.540/293/311) sobre el que comparar nuevas arquitecturas o tecnicas de aumentacion.
- Auditoria de sensores termicos: validar el campo de vision y la sensibilidad de una camara termica grabando vuelos controlados de drones y midiendo tasa de deteccion con este modelo.
- Prototipado en laboratorio con hardware consumer: al ser un YOLO small entrenado a 640 px, permite iterar rapido en una unica GPU; no se dispone de cifras de latencia en la informacion proporcionada.
- Educacion y formacion: ejemplo completo de fine-tuning de YOLO sobre un dataset termico de una clase, con guion de uso en Python mediante huggingface_hub y Ultralytics.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por un tercero):

| Metrica (box) | Valor |
|---|---|
| mAP@50 | 0,97521 (97,5 %) |
| mAP@50-95 | 0,55039 (55,0 %) |
| Precision | 97,2 % |
| Recall | 92,5 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| drone | 97,5 % | 98,7 % | 92,6 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- No se proporciona informacion sobre VRAM estimada ni latencia o throughput en la documentacion disponible.
- El entrenamiento se realizo en una unica GPU, sin especificar modelo (no disponible).
- Al ser un YOLO26S a 640 px, es razonable esperar despliegue en GPUs consumer tipo RTX 3060 o superiores, pero esta estimacion no esta respaldada por datos publicados.
- Opciones de despliegue: inferencia via Ultralytics (model.predict con imgsz=640); exportaciones a otros formatos (ONNX, TensorRT, TFLite) no declaradas en la informacion.
- No se indican requisitos de CPU ni de memoria RAM.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada (no disponible). No hay en el material disponible benchmarks de otros detectores termicos de drones con los que contrastar estos resultados.

## Limitaciones y advertencias

- Las metricas son declaradas por el autor y figuran como no verificadas; conviene validarlas de forma independiente antes de usarlas en decisiones criticas.
- El modelo detecta una unica clase (drone); no distingue tipos de dron, aves ni otros objetos calientes.
- El tamano del repo figura como 0,0 GB y el contador de descargas es 0; verificar la disponibilidad efectiva de best.pt antes de integrarlo.
- El split de evaluacion fue reconstruido por el autor (1.540/293/311); la comparabilidad con otros trabajos sobre el dataset original puede verse afectada.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere licencia enterprise de Ultralytics. Los datos son CC BY 4.0 y obligan a citar a los autores del dataset.
- Riesgo de sobreajuste al dominio de camaras termicas de suelo y a las condiciones del dataset (640x512 px, escenas concretas); no se declara evaluacion en otros sensores, altitudes o condiciones meteorologicas.
- Riesgo de falsos positivos y negativos propio de un detector termico de una clase en escenas con fuentes de calor; no se proporciona analisis de errores.
- No hay informacion sobre sesgos, idiomas (no aplica) ni restricciones adicionales de exportacion a terceros paises o usos militares mas alla de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/thermal-drone-detection-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/thermal-drone-detection-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.15633051
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/termal-goruntulerde-iha-tespiti-yolo26s
