# berkimren/vinepics-grape-bunches-yolo26s-seg-640-v1

## Resumen

vinepics-grape-bunches-yolo26s-seg-640-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario berkimren, para detectar y segmentar racimos de uva en imágenes de viñedo adquiridas por robot. Resuelve la tarea de localizar y delimitar píxel a píxel cada racimo (una única clase, "grape bunch") como paso previo a sistemas de robótica agrícola, estimación de cosecha o pulverización selectiva.

El modelo parte de pesos preentrenados en COCO y se ha ajustado a 640 px durante hasta 100 épocas sobre el conjunto VINEPICs (238 imágenes y 2.403 polígonos de uvas Red Globe, Cabernet Sauvignon y Ortrugo, campañas 2021 y 2022). Es relevante porque publica una línea base reproducible con métricas de caja y máscara, además de enlaces al dataset y al entorno de entrenamiento (EVREN), lo que facilita su comparación y su uso en investigación de viticultura.

La arquitectura concreta interna de YOLO26S-SEG no se detalla en la información disponible; se trata de un detector-segmentador de la familia YOLO entrenado con la librería Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics), segmentación de instancias |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | checkpoints Ultralytics (`best.pt`) |

## Arquitectura y entrenamiento

El modelo es una instancia de YOLO26S-SEG de Ultralytics para segmentación de instancias, inicializado desde pesos preentrenados en COCO y ajustado a resolución de entrada de 640 px durante hasta 100 épocas en una única GPU. No se documenta en la información disponible la composición interna de la red (número de capas, cabeza de máscara, mecanismos de atención ni parámetros exactos).

El entrenamiento emplea el dataset berkimren/vinepics-grape-bunches-yoloseg, derivado de VINEPICs (DOI 10.5281/zenodo.7866442). Contiene 238 imágenes y 2.403 polígonos de racimos de variedades Red Globe, Cabernet Sauvignon y Ortrugo, con distintos niveles de defoliación y dos ángulos de cámara; de los 680 racimos divididos por hojas solo se conserva la parte mayor. Las imágenes PNG se convirtieron a JPEG con calidad 95. El origen no ofrece partición oficial, por lo que se usó una división en bloques contiguos por sesión (171 / 39 / 28); el propio autor advierte que una misma cepa en fechas distintas puede aparecer en varios subconjuntos, lo que puede inflar las métricas. El entrenamiento se realizó en la plataforma EVREN.

## Capacidades

- Segmentación de instancias de racimos de uva en imágenes de viñedo, con salida de caja delimitadora y máscara por instancia.
- Detección de una única clase ("grape bunch").
- Procesamiento de imágenes de entrada a 640 px, compatible con el flujo de inferencia de Ultralytics (`model.predict(..., imgsz=640)`).
- Funciona sobre imágenes adquiridas por robot con distintos ángulos de cámara, variedades y niveles de defoliación.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, texto, audio ni visión general más allá de la segmentación descrita.
- No se indica soporte multilingüe ni modo de razonamiento.

## Casos de uso

- Estimación de cosecha en viñedo: segmentar cada racimo permite contar instancias y aproximar el área de máscara para estimar carga por cepa; el modelo está entrenado específicamente sobre imágenes de robot en campo.
- Robótica agrícola de recolección: la salida de máscaras por instancia sirve para planificar puntos de agarre y trayectorias del brazo robótico sobre el racimo detectado.
- Pulverización o tratamiento selectivo: las máscaras permiten aplicar producto solo sobre los racimos segmentados y no sobre el resto de la vegetación.
- Seguimiento fenológico y defoliación: al cubrir variedades y niveles de defoliación distintos, puede usarse para monitorizar la evolución del racimo a lo largo de campañas.
- Etiquetado asistido y aumento de datos: generar máscaras preliminares sobre nuevas imágenes de viñedo para reducir el coste de anotación manual de polígonos.
- Investigación comparativa en viticultura: línea base reproducible en 640 px con métricas de caja y máscara publicadas, útil para contrastar con otros métodos de segmentación.
- Integración en pipelines de visión con Ultralytics: carga directa del checkpoint `best.pt` en Python para procesar lotes de imágenes capturadas por el robot.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Metrica | Caja (box) | Mascara (mask) |
|---|---|---|
| mAP@50 | 64,8 % | 63,3 % |
| mAP@50-95 | 32,8 % | 29,3 % |
| Precision | 71,9 % | 74,8 % |
| Recall | 55,4 % | 53,8 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| grape bunch | 64,8 % | 70,6 % | 57,0 % |

No se han publicado en la información disponible comparativas con otros modelos ni resultados en otros datasets.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de una variante YOLO "S" a 640 px, el consumo es reducido, pero el dato exacto no se documenta.
- GPU recomendadas: no disponible; el autor indica que el entrenamiento se realizó en una única GPU sin especificar el modelo.
- GPU de consumo: no se indica compatibilidad concreta; no disponible.
- Opciones de despliegue: inferencia mediante la librería Ultralytics (`from ultralytics import YOLO`), cargando `best.pt` desde Hugging Face con `hf_hub_download`. No se documentan otros formatos (ONNX, TensorRT, TFLite) ni despliegues con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han aportado modelos comparables en la información disponible. Tabla orientativa con las alternativas habituales de segmentación de instancias:

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| vinepics-grape-bunches-yolo26s-seg-640-v1 | no disponible | imagen 640 px | AGPL-3.0 (pesos) | Hugging Face |
| Alternativas de la familia YOLO-SEG | no disponible | no disponible | AGPL-3.0 | Ultralytics / Hugging Face |
| Otros segmentadores generales (p. ej. SAM) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de esos comparables para esta tarea.

## Limitaciones y advertencias

- Partición de datos no oficial: la división 171 / 39 / 28 se hizo por bloques contiguos de sesión; una misma cepa puede aparecer en varios subconjuntos, por lo que las métricas pueden ser optimistas.
- Dataset pequeño (238 imágenes) y con una sola clase; puede generalizar peor en variedades, condiciones de luz o cámaras no vistas en entrenamiento.
- Recall bajo (55,4 % de caja), con riesgo de no detectar racimos parcialmente ocultos por hojas; el autor indica que en los racimos divididos solo se conserva la parte mayor.
- Riesgo de falsos positivos y de segmentaciones imprecisas en racimos con solapamiento o mala iluminación; no hay datos de evaluación en campo con esos escenarios.
- Licencia AGPL-3.0 en los pesos (producidos con Ultralytics YOLO): el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0, por lo que es obligatorio citar a los autores del dataset (Bertoglio, Gatti, Poni y Matteucci, 2023).
- Los resultados del model-index están marcados como no verificados (`verified: false`).
- No se proporcionan datos de cuantización, latencia, requisitos de hardware ni del modelo en formatos exportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/vinepics-grape-bunches-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/vinepics-grape-bunches-yoloseg
- Dataset original VINEPICs (Zenodo): https://doi.org/10.5281/zenodo.7866442
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/robotla-cekilmis-bag-goruntulerinde-uzum-salk-yolo26s-seg
