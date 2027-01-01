# EdgeFirst/yolo26-det

## Resumen

YOLO26 Detection es un conjunto de modelos de detección de objetos de la familia YOLO26 publicados por EdgeFirst dentro de su Model Zoo, orientado a despliegue en hardware de borde (NXP, Hailo, NVIDIA Jetson) mediante formatos TFLite y ONNX con cuantización INT8. Se distribuye en cinco escalas (Nano, Small, Medium, Large y XLarge), con 2,7 M a 67,5 M de parámetros y entre 7,6 y 244,0 GFLOPs, entrenadas sobre COCO 2017 (80 clases).

El modelo resuelve el problema de llevar detección de objetos a dispositivos embebidos con aceleradores NPU, priorizando artefactos exportables y validados directamente sobre el hardware objetivo. La relevancia actual radica en que EdgeFirst publica, para cada medición, el enlace a la sesión de validación en EdgeFirst Studio, lo que permite reproducir la precisión en el dispositivo en lugar de confiar únicamente en métricas de laboratorio.

No es un modelo de lenguaje: no maneja contexto textual ni parámetros activos. Los pesos son los de Ultralytics sin reentrenamiento; el trabajo de EdgeFirst consiste en exportación, cuantización y validación en hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector convolucional de una etapa, sin NMS en la variante YOLO26), con cabeza de atención end-to-end desactivada para exportación INT8 (`end2end=False`) |
| Parametros totales | Nano 2,7 M; Small 10,3 M; Medium 24,5 M; Large 42,5 M; XLarge 67,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | INT8 (TFLite INT8, HEF para Hailo), además de ONNX FP32 de referencia |
| Idiomas soportados | no disponible (detección sobre 80 clases de COCO 2017) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (FP32) y TFLite (INT8); HEF y otros artefactos compilados para NPU |

## Arquitectura y entrenamiento

La arquitectura corresponde a YOLO26, un detector de objetos de una sola etapa de la familia YOLO. En la configuración distribuida, la cabeza de atención end-to-end está desactivada (`end2end=False`), requisito indicado por el autor para poder exportar a INT8. Los modelos se ofrecen en cinco escalas con coste computacional creciente: Nano (7,6 GFLOPs), Small (27,0 GFLOPs), Medium (74,4 GFLOPs), Large (155,0 GFLOPs) y XLarge (244,0 GFLOPs).

No hay reentrenamiento por parte de EdgeFirst: la model card indica que se emplean los pesos preentrenados oficiales de Ultralytics byte a byte, entrenados sobre COCO 2017 con 80 clases. El valor añadido está en la metodología de medición: grafo ONNX de entrada fija con letterbox cuadrado (`rect=False`), convención estándar `AP@[maxDets=100]` y regiones *crowd* de COCO puntuadas como detecciones normales. El autor documenta que la diferencia de aproximadamente 1 punto porcentual frente a las cifras oficiales de Ultralytics se descompone en unos 0,6-0,7 pp de metodología y 0,5-0,9 pp de decodificación en despliegue, no en diferencias de pesos o entrenamiento. No se mencionan RLHF, DPO ni datos adicionales de entrenamiento.

## Capacidades

- Detección de objetos sobre las 80 clases de COCO 2017 con cajas delimitadoras y puntuaciones de confianza.
- Ejecución en NPU y aceleradores de borde mediante artefactos TFLite INT8, ONNX y HEF (Hailo), con soporte declarado para NXP y NVIDIA Jetson.
- Funcionamiento sin NMS en la variante YOLO26, lo que simplifica el postprocesado en dispositivos con recursos limitados.
- Validación integrada con EdgeFirst Profiler, que ejecuta el pipeline y calcula la precisión sobre el propio dispositivo.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, capacidades de agente ni multilingüismo: es exclusivamente un detector de objetos.

## Casos de uso

- Inspección industrial en línea de producción: el modelo Nano o Small en INT8 puede ejecutarse sobre NPU de un SoC NXP para detectar defectos o piezas en cinta transportadora, con 7,6 a 27,0 GFLOPs por inferencia y latencia compatible con cámaras de alta cadencia.
- Videovigilancia y analítica de aforo en cámaras IP: el modelo Medium (52,43 % mAP@0.5-0.95 en FP32) ofrece un equilibrio entre precisión y coste para contar personas y vehículos en dispositivos Jetson sin servidor central.
- Robótica móvil y drones: la variante Nano, con 2,7 M de parámetros, cabe en presupuestos de cómputo y energía muy ajustados y permite detección de obstáculos a bordo sin conexión a la nube.
- Sistemas de ayuda a la conducción en vehículo embebido: detección de peatones, señales y vehículos con modelos exportados a HEF para Hailo, aprovechando la validación en hardware real que publica el autor.
- Automatización de comercio minorista: detección de productos en estanterías o control de inventario con cámaras fijas, usando TFLite INT8 sobre hardware de bajo coste y sin dependencia de GPU dedicada.
- Pipeline de analítica de vídeo en el borde con EdgeFirst Studio: integración del modelo en el flujo de validación y perfilado del proveedor para medir precisión y trazas Perfetto por etapa antes de pasar a producción.
- Prototipado rápido de aplicaciones de visión: al estar disponibles los cinco tamaños y formatos ONNX y TFLite, permite escalar de Nano a Medium según la precisión exigida sin cambiar de arquitectura ni de pipeline de preprocesado.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre COCO val2017 (5.000 imágenes), medidos con `pycocotools` sobre ONNX FP32 de entrada fija. Ninguno de los valores está marcado como verificado en el model-index.

| Tamano | Parametros | GFLOPs | mAP@0.5 | mAP@0.5-0.95 | mAP@0.75 |
|---|---|---|---|---|---|
| Nano (ONNX FP32) | 2,7 M | 7,6 | 55,91 % | 40,25 % | 43,49 % |
| Small (ONNX FP32) | 10,3 M | 27,0 | 64,47 % | 47,80 % | 51,79 % |
| Medium (ONNX FP32) | 24,5 M | 74,4 | 69,64 % | 52,43 % | 57,04 % |
| Large | 42,5 M | 155,0 | no disponible | no disponible | no disponible |
| XLarge | 67,5 M | 244,0 | no disponible | no disponible | no disponible |

Conciliación publicada por el autor para Nano, mAP@0.5:0.95 en COCO val2017:

| Fuente | Nano mAP@0.5-0.95 | Que mide |
|---|---|---|
| EdgeFirst Model Zoo | 40,25 % | Ruta completa de despliegue: ONNX de entrada fija + pycocotools |
| Proxy con validador Ultralytics | 40,22 % | Reimplementación portable del validador de Ultralytics |
| Ultralytics (oficial) | 39,8 % | Cifra COCO publicada por Ultralytics |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por tamaño de pesos, Nano (2,7 M de parámetros) ocupa del orden de decenas de MB en FP32 y menos en INT8; Medium (24,5 M) del orden de 100 MB en FP32 y aproximadamente 25 MB en INT8. Son estimaciones por parámetros, no cifras publicadas.
- GPU recomendadas: no se publica una lista de GPU. Los tags del repositorio apuntan a aceleradores NPU de NXP, Hailo y NVIDIA Jetson como plataformas objetivo.
- Cabida en GPU de consumo: sí, incluso la variante Medium (74,4 GFLOPs) es manejable en cualquier GPU de consumo moderna; Nano y Small se ejecutan en CPU sin dificultad. No hay mediciones publicadas de latencia en GPU de consumo.
- Opciones de despliegue: artefactos TFLite INT8, ONNX FP32, HEF para Hailo y flujo de perfilado y validación con EdgeFirst Profiler / EdgeFirst Studio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada. La model card remite a las sesiones de validación por hardware (por ejemplo v-1936, v-193a, v-1940) para consultar trazas Perfetto y el detalle por etapa.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@0.5-0.95 (COCO val2017) | Formatos | Licencia |
|---|---|---|---|---|
| EdgeFirst yolo26-det Nano | 2,7 M | 40,25 % | ONNX FP32, TFLite INT8, HEF | AGPL-3.0 |
| EdgeFirst yolo26-det Small | 10,3 M | 47,80 % | ONNX FP32, TFLite INT8, HEF | AGPL-3.0 |
| EdgeFirst yolo26-det Medium | 24,5 M | 52,43 % | ONNX FP32, TFLite INT8, HEF | AGPL-3.0 |
| Ultralytics YOLO26 Nano (cifra oficial) | no disponible en la información | 39,8 % | pesos Ultralytics, exportación a ONNX/TFLite | AGPL-3.0 |
| Otros detectores de borde (YOLOv5n, YOLOv8n) | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información |

La comparativa significativa disponible es con Ultralytics, ya que los pesos son los mismos y la diferencia de la cifra medida (40,25 % frente a 39,8 %) se explica por metodología y decodificación en despliegue. El autor cita además una comprobación de paridad con YOLOv5n (34,4 % medido frente a 34,3 % oficial) como evidencia de que el desfase metodológico es reproducible.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft en red, lo que afecta seriamente al uso comercial propietario; conviene revisar con asesoría legal antes de integrarlo en productos cerrados. Los pesos subyacentes son de Ultralytics, sujeta a la misma licencia.
- Solo se validan Nano, Small y Medium: Large y XLarge figuran con parámetros y GFLOPs, pero sin precisión medida.
- Sesgos conocidos: al entrenarse sobre COCO 2017, hereda el desequilibrio de clases y la distribución del conjunto (escenas cotidianas, predominio de clases occidentales), con cobertura limitada de dominios industriales, médicos o de condiciones de iluminación atípicas.
- Riesgo de falsos positivos y negativos en objetos pequeños, ocluidos o con clases poco representadas en COCO; el umbral de confianza y el postprocesado deben calibrarse por escenario.
- Precisión de los INT8 y HEF compilados: la model card indica que las filas con marca de advertencia (`⚠`) quedan más de 10 puntos porcentuales por debajo de la referencia FP32; debe consultarse la sesión de validación de la plataforma concreta antes de comprometerse a un despliegue.
- La cifra del leaderboard/model-index no está verificada de forma independiente (`verified: false`); procede de la validación del propio autor.
- La cabeza de atención end-to-end debe desactivarse para la exportación INT8, por lo que no se aprovecha esa característica en los artefactos cuantizados.
- No hay información sobre rendimiento fuera de las plataformas validadas (NXP, Hailo, Jetson); en otras NPU será necesario revalidar la precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EdgeFirst/yolo26-det
- EdgeFirst Model Zoo: https://huggingface.co/spaces/EdgeFirst/Models
- Blog de presentación del Model Zoo: https://huggingface.co/blog/EdgeFirst/model-zoo-intro
- Proyecto y conjunto de datos COCO 2017: https://edgefirst.studio/public/projects/p-694/home
- Experimento de entrenamiento: https://edgefirst.studio/public/p-694/exp-be5/trainings
- Experimento de entrenamiento 2026 Q2: https://edgefirst.studio/public/p-694/exp-844/trainings
- Validación Nano (v-1936): https://edgefirst.studio/public/validation/v-1936/details?mode=charts
- Validación Small (v-193a): https://edgefirst.studio/public/validation/v-193a/details?mode=charts
- Validación Medium (v-1940): https://edgefirst.studio/public/validation/v-1940/details?mode=charts
- Encuestas sobre próximas mediciones: https://github.com/orgs/EdgeFirstAI/discussions/categories/polls
