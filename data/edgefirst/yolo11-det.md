# EdgeFirst/yolo11-det

## Resumen

EdgeFirst/yolo11-det es una colección de modelos de detección de objetos de la familia YOLO11, publicada por EdgeFirst dentro de su Model Zoo orientado a inteligencia artificial en el borde (edge AI). El repositorio redistribuye pesos preentrenados oficiales de Ultralytics, byte a byte, sin reentrenamiento, y los empaqueta en formatos pensados para despliegue en hardware embebido: ONNX, TFLite, cuantización INT8 y artefactos compilados para NPU de plataformas como NXP, Hailo y Jetson.

El problema que resuelve es la brecha entre el modelo de investigación y el despliegue real en dispositivo: los pesos originales se validan mediante las sesiones públicas de EdgeFirst Studio, que ejecutan el pipeline completo en el propio hardware y calculan la precisión con `pycocotools` sobre COCO val2017. La arquitectura emplea bloques de atención C3k2 y se ofrece en cinco variantes (Nano, Small, Medium, Large y XLarge), con un rango de 2,6 M a 56,9 M de parámetros y de 6,5 a 195,0 GFLOPs.

Es relevante ahora porque las variantes Nano, Small y Medium cuentan con resultados de validación en dispositivo trazables a sesiones concretas, lo que facilita estimar la degradación real al cuantizar a INT8 o compilar para NPU. El repositorio ocupa 2,2 GB y acumula 825 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 con bloques de atencion C3k2 (CNN de deteccion de una etapa) |
| Parametros totales | 2,6 M (Nano), 9,4 M (Small), 20,1 M (Medium), 25,3 M (Large), 56,9 M (XLarge) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32 (ONNX), INT8 (TFLite y artefactos compilados para NPU), HEF para Hailo |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite, HEF (Hailo) y otros artefactos compilados para NPU |

## Arquitectura y entrenamiento

La arquitectura corresponde a YOLO11 en su tarea de detección, con bloques de atención C3k2 según indica la model card. El modelo consume una entrada fija cuadrada con letterbox (`rect=False`) y produce detecciones con decodificación estándar; los pesos son los preentrenados oficiales de Ultralytics, sin reentrenamiento. Los GFLOPs declarados son 6,5 para Nano, 21,5 para Small, 68,0 para Medium, 87,6 para Large y 195,0 para XLarge.

Los entrenamientos se documentan como experimentos públicos en EdgeFirst Studio: un experimento base (`exp-be4`) y un experimento del segundo trimestre de 2026 (`exp-843`), cuyos pesos están etiquetados como `2026Q2` en el repositorio. El dataset de entrenamiento es COCO 2017 con 80 clases. La validación de referencia se realiza sobre COCO val2017 (5.000 imágenes) con `pycocotools`, usando `AP@[maxDets=100]` y puntuando las regiones de multitud como detecciones normales. La diferencia de aproximadamente 1 punto porcentual frente a las cifras oficiales de Ultralytics (39,5 % de mAP@0.5:0.95 en Nano frente a 38,69 % en esta metodología) se atribuye a la metodología de validación (letterbox cuadrado, tratamiento de multitudes y `maxDets`) y a la decodificación de despliegue, no a diferencias de pesos. No se menciona el uso de RLHF ni DPO, algo por otra parte ajeno a un detector.

## Capacidades

- Detección de objetos sobre las 80 clases de COCO en imágenes.
- Inferencia en dispositivo con ejecución sobre NPU en plataformas NXP, Hailo y Jetson.
- Distribución en múltiples formatos y precisiones: ONNX FP32, TFLite INT8 y artefactos compilados.
- Perfilado y validación reproductibles mediante EdgeFirst Studio (sesiones con trazas Perfetto por etapa y descripción del hardware anfitrión).
- Cinco escalas de modelo (Nano, Small, Medium, Large, XLarge) para ajustar precisión frente a coste computacional.
- No dispone de generación de texto, razonamiento, tool calling, agentes ni capacidades multilingües: es exclusivamente un detector de objetos.

## Casos de uso

- Vigilancia y control de accesos en dispositivos empotrados: la variante Nano (2,6 M de parámetros, 6,5 GFLOPs) cabe en NPU de bajo consumo y permite detección en tiempo real de personas y vehículos en cámaras IP, con métrica de precisión conocida tras cuantizar a INT8.
- Automatización industrial: la variante Small (9,4 M de parámetros, 21,5 GFLOPs) puede ejecutarse en un Jetson para inspección de línea de producción, detectando piezas o defectos sobre imágenes fijas tras letterbox, con la referencia de mAP@0.5 del 62,44 %.
- Sistemas de asistencia a la conducción: la variante Medium (20,1 M de parámetros, 68,0 GFLOPs) ofrece 67,10 % de mAP@0.5 y está validada sobre NPU, adecuada para detección de peatones y obstáculos en plataformas de automoción con presupuesto térmico limitado.
- Analítica de vídeo en el borde sin subida a la nube: el pipeline completo puede validarse con EdgeFirst Profiler directamente en el dispositivo, lo que permite desplegar detección en instalaciones con conectividad limitada y auditar la precisión real embarcada.
- Investigación en cuantización y compilación para NPU: el repositorio incluye referencias FP32 ONNX y mediciones INT8 con sus sesiones de validación, sirviendo como banco de pruebas para medir la pérdida de precisión de distintas herramientas de cuantización y cadenas de compilación.
- Prototipado de sistemas con Hailo o NXP: la disponibilidad de artefactos HEF y de referencias validadas reduce el trabajo de integración cuando el destino es un acelerador concreto, al evitar recalibrar el modelo desde cero.
- Extracción de metadatos en archivos de imágenes: la variante Nano puede etiquetar grandes volúmenes de imágenes en CPU mediante ONNX o TFLite, por ejemplo para clasificar automáticamente un archivo fotográfico por contenido detectado.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre COCO val2017 (5.000 imágenes), medidos con `pycocotools` sobre ONNX FP32. No están verificados por un tercero (`verified: false`).

| Variante | GFLOPs | mAP@0.5 | mAP@0.5-0.95 | mAP@0.75 | Sesión |
|---|---|---|---|---|---|
| Nano | 6,5 | 54,19 % | 38,69 % | 42,10 % | v-1930 |
| Small | 21,5 | 62,44 % | 45,88 % | 49,47 % | v-1931 |
| Medium | 68,0 | 67,10 % | 50,55 % | 54,97 % | v-1935 |
| Large | 87,6 | No disponible | No disponible | No disponible | No evaluada |
| XLarge | 195,0 | No disponible | No disponible | No disponible | No evaluada |

Conciliación de la métrica de Nano (mAP@0.5:0.95, COCO val2017, FP32):

| Fuente | mAP@0.5:0.95 | Qué mide |
|---|---|---|
| EdgeFirst (este zoo) | 38,69 % | Ruta completa de despliegue: ONNX de entrada fija y `pycocotools` |
| Proxy del validador de Ultralytics | 38,67 % | Reimplementación portable del validador de Ultralytics |
| Ultralytics (oficial) | 39,5 % | Cifra COCO publicada por Ultralytics |

La model card indica que la diferencia se descompone en aproximadamente 0,6-0,7 puntos porcentuales por metodología (letterbox cuadrado, multitudes y `maxDets`) y 0,5-0,9 puntos por la decodificación de despliegue. No se publican cifras de latencia ni de throughput en la información disponible, solo referencias a trazas Perfetto por sesión.

## Requisitos de hardware

- Memoria: el rango de parámetros va de 2,6 M a 56,9 M; la huella en memoria de los artefactos cuantizados a INT8 es proporcionalmente reducida, aunque no se publican cifras exactas de consumo. El repositorio completo ocupa 2,2 GB por incluir todas las variantes y formatos.
- GPU y aceleradores: el modelo está pensado para NPU de NXP y Hailo, y para Jetson; también puede ejecutarse en CPU mediante TFLite u ONNX Runtime. No se detallan GPU de escritorio (A100, H100, RTX 4090) en la información disponible.
- GPU de consumo: las variantes Nano y Small son ligeras y previsiblemente ejecutables en cualquier GPU de consumo vía ONNX, aunque el autor no publica mediciones al respecto.
- Opciones de despliegue: ONNX Runtime, TFLite, runtime de Hailo para artefactos HEF, y las herramientas de EdgeFirst Studio junto con EdgeFirst Profiler para perfilado. No se mencionan vLLM, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; las sesiones de validación enlazadas contienen trazas por etapa, pero no se ha incluido su contenido.

## Comparativa con modelos similares

| Modelo | Parámetros | mAP@0.5:0.95 (COCO) | Licencia | Notas |
|---|---|---|---|---|
| EdgeFirst/yolo11-det Nano | 2,6 M | 38,69 % (metodología EdgeFirst) | AGPL-3.0 | Pesos oficiales de Ultralytics empaquetados para NPU |
| YOLO11 Nano (Ultralytics) | 2,6 M | 39,5 % (cifra oficial) | AGPL-3.0 | Mismos pesos; validación con el validador de Ultralytics |
| EdgeFirst/yolo11-det Medium | 20,1 M | 50,55 % | AGPL-3.0 | Validado en dispositivo (sesión v-1935) |
| YOLO11 Large | 25,3 M | No disponible | AGPL-3.0 | Presente en el repositorio pero sin evaluación publicada |
| YOLO26 (mencionado en la model card) | No disponible | No disponible | No disponible | La model card señala que es NMS-free y que su cifra coincide con la oficial |

La comparativa se limita a variantes de la propia familia YOLO11 y a la referencia de YOLO26 citada de pasada en la documentación; no se aportan datos de otras familias de detectores.

## Limitaciones y advertencias

- Licencia AGPL-3.0: uso comercial posible solo cumpliendo las obligaciones de copyleft de la licencia; conviene revisar el impacto en productos distribuidos o servicios en red antes de integrarlo.
- Las métricas están declaradas por el autor y marcadas como no verificadas (`verified: false`); la model card reconoce además un desfase de aproximadamente 1 punto porcentual frente a las cifras oficiales de Ultralytics por diferencias de metodología y decodificación.
- Solo las variantes Nano, Small y Medium tienen validación publicada; Large y XLarge figuran sin precisión evaluada.
- Las filas de validación en dispositivo con una diferencia mayor de 10 puntos porcentuales respecto a la referencia FP32 están marcadas con advertencia en la model card, lo que indica que determinadas combinaciones de plataforma y cuantización degradan la precisión de forma notable.
- Evaluación restringida a COCO val2017 con entrada cuadrada fija; el rendimiento en dominios distintos (imágenes médicas, satelitales, térmicas) no está documentado.
- Riesgo de falsos positivos y negativos propio de un detector de una etapa con cuantización INT8; las regiones de multitud se puntúan como detecciones normales en la metodología empleada.
- La model card advierte de que los pesos son los de Ultralytics sin reentrenamiento, por lo que arrastran los sesgos del dataset COCO y de las clases cubiertas.
- El tamaño del repositorio (2,2 GB) obliga a seleccionar solo los artefactos de la variante y el formato necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/EdgeFirst/yolo11-det
- EdgeFirst Model Zoo (Space): https://huggingface.co/spaces/EdgeFirst/Models
- Blog de presentación del Model Zoo: https://huggingface.co/blog/EdgeFirst/model-zoo-intro
- Proyecto y dataset COCO 2017: https://edgefirst.studio/public/projects/p-694/home
- Experimento de entrenamiento base: https://edgefirst.studio/public/p-694/exp-be4/trainings
- Experimento de entrenamiento 2026 Q2: https://edgefirst.studio/public/p-694/exp-843/trainings
- Sesión de validación Nano: https://edgefirst.studio/public/validation/v-1930/details?mode=charts
- Sesión de validación Small: https://edgefirst.studio/public/validation/v-1931/details?mode=charts
- Sesión de validación Medium: https://edgefirst.studio/public/validation/v-1935/details?mode=charts
- Encuestas de la comunidad sobre próximas mediciones: https://github.com/orgs/EdgeFirstAI/discussions/categories/polls
