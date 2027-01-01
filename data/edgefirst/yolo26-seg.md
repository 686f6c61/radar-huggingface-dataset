# EdgeFirst/yolo26-seg

## Resumen

YOLO26-seg es la variante de segmentacion de instancias de la familia YOLO26, distribuida por EdgeFirst dentro de su Model Zoo para despliegue en hardware de borde. El modelo realiza deteccion y segmentacion simultaneas sobre 80 clases de COCO y se publica en formatos orientados a aceleradores embebidos (ONNX, TFLite INT8 y compilados para NPU de NXP, Hailo y Jetson). Los pesos son los oficiales de Ultralytics, sin reentrenamiento, reempaquetados y validados por EdgeFirst sobre hardware real.

La relevancia de esta ficha radica en su enfoque de despliegue: en lugar de publicar unicamente las metricas de validacion en servidor, cada cifra enlaza a una sesion de EdgeFirst Studio que incluye el artefacto, la version del dataset, el trazado de Perfetto y la descripcion del host (SoC, NPU, version del kernel). Existen cinco tamanos: Nano (2,7 M parametros, 7,6 GFLOPs), Small (10,3 M, 27,0 GFLOPs), Medium (24,5 M, 74,4 GFLOPs), Large (42,5 M, 155,0 GFLOPs) y XLarge (67,5 M, 244,0 GFLOPs), aunque solo Nano, Small y Medium estan validados actualmente.

El pipeline es `image-segmentation` y la licencia es AGPL-3.0, un aspecto critico para uso comercial. El repositorio ocupa 2,4 GB y suma 747 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 con cabeza de segmentacion de instancias y cabeza de atencion end-to-end |
| Parametros totales | 2,7 M (Nano), 10,3 M (Small), 24,5 M (Medium), 42,5 M (Large), 67,5 M (XLarge) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32 (ONNX de referencia), INT8 (TFLite y compilados NPU) |
| Idiomas soportados | No disponible (no aplica; interfaz de texto en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite, HEF y artefactos compilados para NPU; safetensors no disponible |

Datos adicionales: coste computacional de 7,6 GFLOPs (Nano), 27,0 GFLOPs (Small), 74,4 GFLOPs (Medium), 155,0 GFLOPs (Large) y 244,0 GFLOPs (XLarge). Tamano del repositorio: 2,4 GB.

## Arquitectura y entrenamiento

YOLO26-seg es un modelo de deteccion y segmentacion de instancias de la familia YOLO, con una cabeza de segmentacion que produce mascaras por instancia ademas de cajas delimitadoras. La model card menciona una "cabeza de atencion end-to-end" y advierte que es necesario `end2end=False` para exportar a INT8, lo que indica que la rama end-to-end (asignacion directa de predicciones sin NMS) no es compatible con la cuantizacion en ese formato.

Los pesos son los oficiales de Ultralytics "byte a byte": no ha habido reentrenamiento por parte de EdgeFirst. El entrenamiento se realizo sobre COCO 2017 con 80 clases, y existe un experimento de entrenamiento publico en EdgeFirst Studio (experimento `exp-c21`, con artefactos y configuracion). La model card menciona tambien un experimento de entrenamiento "2026 Q2" (`exp-887`) cuyos pesos quedan bajo la etiqueta `2026Q2` del repositorio.

La validacion sigue la convencion COCO `AP@[maxDets=100]` sobre `val2017` (5.000 imagenes) con `pycocotools`, usando un grafo ONNX de entrada fija con letterbox cuadrado (`rect=False`) y puntuando las regiones `crowd` como detecciones normales. Esto difiere del validador interno de Ultralytics (inferencia rectangular, `crowd` ignorado, `maxDets=300`), de modo que la diferencia de 1-2 puntos porcentuales respecto a las cifras publicadas de Ultralytics se atribuye a la metodologia de despliegue y no a una perdida de precision.

## Capacidades

- Segmentacion de instancias y deteccion de cajas sobre 80 clases de COCO en una sola pasada.
- Salida doble: cajas delimitadoras y mascaras por instancia.
- Ejecucion en aceleradores de borde: NPU de NXP, Hailo y Jetson, con artefactos TFLite INT8 y ONNX.
- Inferencia de entrada fija con letterbox cuadrado (`rect=False`), pensada para despliegue realista.
- Cabeza de atencion end-to-end opcional (con `end2end=True`); `end2end=False` obligatorio para exportar a INT8.
- Perfilado en dispositivo con EdgeFirst Profiler, con trazas Perfetto por etapa.
- No dispone de tool calling, razonamiento multi-paso, capacidades de lenguaje, audio ni vision-lenguaje.

## Casos de uso

- Inspeccion industrial en linea: el modelo segmenta piezas y defectos en imagenes fijas de una camara de produccion; la entrada cuadrada fija encaja con una estacion de vision con encuadre constante y la variante Nano (2,7 M parametros, 7,6 GFLOPs) permite ejecutar a frecuencia de camara en una NPU de bajo consumo.
- Roboques y automatizacion en almacen: la segmentacion por instancia permite obtener la mascara y la pose aproximada de cajas y palets para planificacion de agarre; las variantes Small y Medium elevan la mAP de mascara de 38,71 a 42,48 sin salir del rango de una NPU embebida.
- Analisis de imagenes de camaras de trafico en el borde: deteccion y segmentacion de vehiculos y peatones directamente en el dispositivo, evitando enviar video a la nube; el perfilado Perfetto de cada sesion de validacion permite dimensionar el presupuesto de latencia por etapa.
- Sector agricola con drones o estaciones autonomas: conteo y delimitacion de cultivos y vegetacion con modelos Small o Medium compilados a HEF para Hailo; el bajo consumo del acelerador facilita despliegues alimentados por bateria o solar.
- Prototipado rapido en Jetson: ONNX FP32 como referencia de precision y TFLite INT8 como opcion cuantizada permiten medir en la propia placa la perdida de mAP frente al float y decidir el tamaño antes de integrar el pipeline.
- Segmentacion de objetos genericos en un servicio local con pycocotools: el formato Ocho/ONNX de entrada fija y la metodologia documentada facilitan reproducir las cifras publicadas y comparar artefactos cuantizados en el mismo dataset.
- Retos academicos de segmentacion: uso como linea base reproducible con sesiones de validacion publicas enlazadas, lo que permite auditar el despliegue completo, no solo las metricas.

## Benchmarks y rendimiento

Precision de referencia en ONNX FP32 sobre COCO val2017 (5.000 imagenes, `pycocotools`), declarada por el autor:

| Tamano | Parametros | GFLOPs | Box mAP@0.5 | Box mAP@0.5-0.95 | Mask mAP@0.5 | Mask mAP@0.5-0.95 |
|---|---|---|---|---|---|---|
| Nano | 2,7 M | 7,6 | 56,06 % | 40,13 % | 53,09 % | 33,25 % |
| Small | 10,3 M | 27,0 | 64,44 % | 47,58 % | 61,09 % | 38,71 % |
| Medium | 24,5 M | 74,4 | 69,85 % | 52,59 % | 66,39 % | 42,48 % |
| Large | 42,5 M | 155,0 | No disponible | No disponible | No disponible | No disponible |
| XLarge | 67,5 M | 244,0 | No disponible | No disponible | No disponible | No disponible |

Los resultados en hardware de borde (TFLite INT8, HEF y otros compilados) no se proporcionan en la informacion disponible; la model card indica que cada fila enlaza a una sesion de EdgeFirst Studio con el artefacto y el host, y que algunas configuraciones pueden caer mas de 10 puntos porcentuales por debajo de la referencia FP32. No se han publicado resultados de benchmarks de modelos comparables en la informacion disponible.

## Requisitos de hardware

- Memoria: el repositorio ocupa 2,4 GB, pero los pesos individuales son ligeros (desde 2,7 M parametros para Nano); con FP32 son pocos megas por variante y con INT8 se reducen aproximadamente a la cuarta parte. El consumo de memoria de inferencia en activaciones no se detalla en la informacion disponible.
- GPU de servidor: A100, H100 o RTX 4090 sobran para cualquiera de los cinco tamanos; el uso previsto, sin embargo, es el borde, no el centro de datos.
- GPU de consumo: cualquier GPU RTX moderna puede ejecutar el ONNX FP32; no hay datos de latencia publicados.
- Aceleradores de borde objetivo: NPU de NXP, Hailo (formato HEF) y NVIDIA Jetson, segun las etiquetas de la model card.
- Despliegue: ONNX Runtime, TFLite, compiladores HEF y el runtime de EdgeFirst (`library_name: edgefirst`); no se detallan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput: no disponible en la informacion proporcionada; la model card remite a las trazas Perfetto de cada sesion de EdgeFirst Studio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Benchmarks comparables | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26-seg (este) | 2,7 M a 67,5 M | Entrada fija con letterbox cuadrado | COCO val2017: Mask mAP 33,25-42,48 en Nano-Medium | AGPL-3.0 | Hugging Face, EdgeFirst Model Zoo; ONNX, TFLite, HEF |
| YOLO26-seg oficial de Ultralytics | Mismos pesos byte a byte | Inferencia rectangular, `maxDets=300` | Cifras oficiales de Ultralytics con su validador interno | AGPL-3.0 | Repositorio y pesos de Ultralytics |
| Otros modelos de segmentacion de instancias para borde | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica alternativa documentada en la informacion disponible es el propio modelo oficial de Ultralytics, con los mismos pesos: las diferencias de mAP publicadas provienen de la metodologia de validacion (entrada fija, `crowd` puntuado como deteccion normal, `maxDets=100`) y no de una recontruccion del modelo.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft muy estrictas; el uso en productos propietarios o servicios de red requiere revision legal previa. No hay oferta de licencia comercial alternativa mencionada.
- Solo tres de los cinco tamanos estan validados (Nano, Small, Medium); Large y XLarge se listan con parametros y GFLOPs pero sin precision medida.
- Las cifras de la tabla de referencia son en ONNX FP32; no se aportan metricas de los artefactos INT8 o compilados en la informacion disponible, y la model card advierte de sesiones con caidas superiores a 10 puntos porcentuales respecto al float.
- `end2end=True` no es compatible con la exportacion a INT8, lo que obliga a usar la cabeza end2end desactivada en despliegues cuantizados.
- La evaluacion se limita a las 80 clases de COCO y a imagenes de `val2017`; no hay datos de rendimiento en dominios personalizados.
- Riesgo de fallos en objetos pequenos, ocluidos o en regiones de multitud, agravado por la puntuacion de regiones `crowd` como detecciones normales en la metodologia de validacion.
- Variables tipeadas como `verified: false` en el model-index: los resultados no estan verificados de forma independiente por el hub.
- La model card menciona un aviso de precision para ciertas plataformas por debajo de las expectativas, con investigacion en curso; conviene revisar la version actualizada de la tarjeta antes de fijar un despliegue.
- No aplica a tareas de lenguaje, agentes, razonamiento ni multimodal texto-imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EdgeFirst/yolo26-seg
- EdgeFirst Model Zoo (Space): https://huggingface.co/spaces/EdgeFirst/Models
- Blog de presentacion del Model Zoo: https://huggingface.co/blog/EdgeFirst/model-zoo-intro
- Proyecto y dataset COCO 2017 (EdgeFirst Studio): https://edgefirst.studio/public/projects/p-695/home
- Experimento de entrenamiento: https://edgefirst.studio/public/p-695/exp-c21/trainings
- Experimento 2026 Q2: https://edgefirst.studio/public/p-695/exp-887/trainings
- Validacion Nano ONNX FP32 (v-195b): https://edgefirst.studio/public/validation/v-195b/details?mode=charts
- Validacion Small ONNX FP32 (v-195f): https://edgefirst.studio/public/validation/v-195f/details?mode=charts
- Validacion Medium ONNX FP32 (v-1964): https://edgefirst.studio/public/validation/v-1964/details?mode=charts
- Encuestas de la comunidad sobre proximas mediciones: https://github.com/orgs/EdgeFirstAI/discussions/categories/polls
