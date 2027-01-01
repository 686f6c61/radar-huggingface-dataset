# EdgeFirst/yolo11-seg

## Resumen

YOLO11-seg es el paquete de modelos de segmentación de instancias de la familia YOLO11 publicado por EdgeFirst dentro de su Model Zoo, orientado a despliegue en hardware de borde (NXP i.MX, Hailo, NVIDIA Jetson y otras plataformas con NPU). Incluye variantes Nano, Small, Medium, Large y XLarge entrenadas sobre COCO 2017 con 80 clases, con pesos derivados directamente de los checkpoints oficiales de Ultralytics y exportados a formatos de despliegue como ONNX, TFLite INT8 y HEF.

El valor diferencial no está en un entrenamiento propio, sino en la validación reproducible en dispositivo: cada cifra de precisión va acompañada de una sesión de EdgeFirst Studio con el artefacto exacto, la versión del dataset, trazas Perfetto por etapa y la descripción del host (SoC, NPU, versión del perfilador). El repositorio ocupa 2,3 GB y agrupa los artefactos de todas las tallas y formatos.

Es relevante ahora porque cubre el hueco entre los pesos de investigación y el despliegue real en NPU: cuantización INT8, compilación para aceleradores concretos y métricas medidas en el dispositivo, no solo en FP32 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 con bloques de atención C3k2, cabeza de segmentación de instancias (cajas y máscaras) |
| Parametros totales | 2,6 M (Nano), 9,4 M (Small), 20,1 M (Medium), 25,3 M (Large), 56,9 M (XLarge) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen con letterbox cuadrado) |
| Tipos de cuantizacion | FP32 (ONNX de referencia), INT8 (TFLite y artefactos compilados para NPU) |
| Idiomas soportados | No disponible (modelo de visión; clases de COCO en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite, HEF y otros artefactos compilados para NPU |

## Arquitectura y entrenamiento

YOLO11-seg emplea la arquitectura YOLO11 con bloques C3k2 y atención, y una cabeza dual que produce cajas delimitadoras y máscaras de instancia por objeto. El modelo opera sobre imágenes redimensionadas con letterbox cuadrado (`rect=False`), lo que fija la forma de entrada del grafo ONNX para facilitar el despliegue en aceleradores.

No hay reentrenamiento por parte de EdgeFirst: los pesos son los preentrenados oficiales de Ultralytics, byte a byte. El trabajo añadido consiste en la exportación a ONNX, la cuantización a INT8 para TFLite y la compilación a formatos de NPU (HEF para Hailo, entre otros), además de la validación en dispositivo. El entrenamiento original de Ultralytics se realizó sobre COCO 2017 (80 clases, 5.000 imágenes de validación en `val2017`); no se dispone de detalles sobre composición del dataset, número de tokens ni uso de RLHF/DPO, que no aplican a un detector de este tipo. La innovación destacable del paquete es la trazabilidad: cada medición en hardware enlaza con una sesión de validación concreta.

## Capacidades

- Segmentación de instancias: genera máscaras por objeto además de cajas delimitadoras, sobre las 80 clases de COCO.
- Detección de objetos: la cabeza compartida produce cajas con mAP medido en COCO val2017.
- Inferencia en borde: artefactos listos para NPU (NXP, Hailo, Jetson) y para CPU con TFLite INT8.
- Ejecución en FP32 y en INT8: el ONNX FP32 sirve de referencia y los artefactos cuantizados se comparan contra ella.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente perceptivo.
- No dispone de modo de razonamiento ni de entrada de audio o texto.

## Casos de uso

- Segmentación de objetos en cámaras de vigilancia industrial: el modelo Nano o Small en INT8 corre en NPU de bajo consumo y separa piezas o defectos del fondo en la propia cámara, sin enviar vídeo a la nube.
- Control de calidad en línea de producción: la variante Medium (20,1 M de parámetros, 68,0 GFLOPs) ofrece 63,88 % de Mask mAP@0.5 y puede inspeccionar contornos y áreas de piezas en cadenas de fabricación.
- Robótica móvil y AGV: la segmentación de instancias permite distinguir obstáculos y superficies transitables en tiempo real sobre Jetson, con el artefacto ONNX o compilado para la NPU integrada.
- Agricultura de precisión: detección y máscara de cultivos, malas hierbas o frutos en dron o tractor, usando TFLite INT8 sobre SoC NXP con presupuesto térmico limitado.
- Análisis de imagen médica o científica como etapa de preprocesado: las máscaras de instancia sirven para recortar regiones de interés antes de un modelo posterior más pesado.
- Automatización de conteo y aforo: la cabeza de detección y segmentación permite contar personas o vehículos en cámaras fijas, con la ventaja de que la validación en dispositivo está documentada y es reproducible.
- Evaluación de plataformas NPU: el zoo publica sesiones de validación con trazas Perfetto, útil para comparar el rendimiento real de un SoC antes de comprometerse con un diseño hardware.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre COCO val2017 (5.000 imágenes), medidos con `pycocotools` sobre ONNX FP32 con letterbox cuadrado (`rect=False`), `AP@[maxDets=100]` y regiones crowd puntuadas como detecciones normales. Las cifras de máscara y caja son de los pesos oficiales de Ultralytics; el autor advierte de un desplazamiento de 1-2 puntos porcentuales respecto a la metodología interna de Ultralytics (inferencia rectangular, crowd ignorado, `maxDets=300`).

| Talla | Parametros | GFLOPs | Box mAP@0.5 | Box mAP@0.5-0.95 | Mask mAP@0.5 | Mask mAP@0.5-0.95 | Fuente |
|---|---|---|---|---|---|---|---|
| Nano | 2,6 M | 6,5 | 53,72 % | 38,48 % | 50,50 % | 31,03 % | v-1955 |
| Small | 9,4 M | 21,5 | 62,27 % | 45,86 % | 58,63 % | 36,17 % | v-1956 |
| Medium | 20,1 M | 68,0 | 67,41 % | 50,80 % | 63,88 % | 39,73 % | v-1959 |
| Large | 25,3 M | 87,6 | No disponible | No disponible | No disponible | No disponible | No evaluado |
| XLarge | 56,9 M | 195,0 | No disponible | No disponible | No disponible | No disponible | No evaluado |

EdgeFirst valida actualmente solo Nano, Small y Medium; Large y XLarge figuran con parámetros y GFLOPs pero sin precisión medida. Las filas de validación en dispositivo con INT8 o formatos compilados pueden presentar desviaciones superiores a 10 puntos porcentuales respecto a la referencia FP32 en algunas plataformas, marcadas con aviso en la model card.

## Requisitos de hardware

- VRAM/RAM de inferencia: no se publican cifras de memoria por artefacto; como referencia, el ONNX FP32 de Nano ocupa unos pocos MB de pesos (2,6 M de parámetros) y el de XLarge ronda los 114 MB en FP32 (56,9 M de parámetros), antes de cuantizar a INT8.
- GPU recomendadas: no aplica para el objetivo principal; el paquete está pensado para NPU (NXP, Hailo, Jetson) y CPU con TFLite. En GPU de escritorio se usaría el grafo ONNX con TensorRT o similar, sin cifras publicadas.
- GPU de consumo: Nano y Small caben con holgura en cualquier GPU de consumo y también en CPU; Medium es viable en CPU con TFLite INT8; Large y XLarge no están validadas.
- Opciones de despliegue: ONNX Runtime y TensorRT para el grafo ONNX; TFLite (INT8) para CPU y aceleradores con delegado; HEF para Hailo; artefactos específicos para NXP y Jetson dentro del Model Zoo; librería `edgefirst` como punto de entrada del repositorio.
- Latencia y throughput: no disponible en la información proporcionada. La model card indica que las sesiones de validación enlazadas contienen trazas Perfetto por etapa, pero no se incluyen los valores en esta información.

## Comparativa con modelos similares

Datos de la misma familia y del paquete YOLO11-seg de Ultralytics; no se dispone de mediciones de otras alternativas en la información proporcionada.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EdgeFirst yolo11-seg Nano | 2,6 M | Imagen, letterbox cuadrado | Mask mAP@0.5-0.95 31,03 | AGPL-3.0 | ONNX, TFLite INT8, artefactos NPU |
| EdgeFirst yolo11-seg Small | 9,4 M | Imagen, letterbox cuadrado | Mask mAP@0.5-0.95 36,17 | AGPL-3.0 | ONNX, TFLite INT8, artefactos NPU |
| EdgeFirst yolo11-seg Medium | 20,1 M | Imagen, letterbox cuadrado | Mask mAP@0.5-0.95 39,73 | AGPL-3.0 | ONNX, TFLite INT8, artefactos NPU |
| YOLO11-seg oficial de Ultralytics | Mismos pesos | Imagen, inferencia rectangular | Cifras similares con desplazamiento de metodología de 1-2 pp | AGPL-3.0 / Enterprise | PyTorch, ONNX, TensorRT |

Nano, Small y Medium comparten pesos con los modelos oficiales de Ultralytics; la diferencia está en los formatos exportados y en la validación en hardware.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos cerrados exige cumplir con los términos de copyleft; Ultralytics ofrece una licencia Enterprise para casos que no encajen.
- Solo se han validado Nano, Small y Medium; Large y XLarge se publican sin precisión medida.
- La cuantización a INT8 o la compilación para NPU puede degradar la precisión más de 10 puntos porcentuales frente a FP32 en algunas plataformas; estos casos están señalados en la model card y siguen en investigación.
- La metodología de evaluación difiere de la de Ultralytics (letterbox cuadrado, crowd como detecciones, `maxDets=100`), lo que produce una diferencia de 1-2 puntos porcentuales en idénticos pesos; no debe leerse como pérdida de precisión del modelo.
- Sesgos: al estar entrenado sobre COCO 2017 con 80 clases, hereda los sesgos y desequilibrios de ese dataset; no se detalla una evaluación de sesgos.
- Riesgo de falsos positivos o máscaras imprecisas en objetos ocluidos, pequeños o fuera de las clases de COCO; las regiones crowd se puntúan como detecciones normales, lo que puede inflar o penalizar métricas según el escenario.
- No soporta texto, audio ni capacidades conversacionales; las etiquetas de salida son las clases de COCO.
- No se dispone de información sobre latencia y throughput por plataforma en esta ficha; las cifras deben consultarse en las sesiones de validación enlazadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EdgeFirst/yolo11-seg
- EdgeFirst Model Zoo (Space): https://huggingface.co/spaces/EdgeFirst/Models
- Blog de presentación del Model Zoo: https://huggingface.co/blog/EdgeFirst/model-zoo-intro
- Proyecto y dataset del experimento de entrenamiento: https://edgefirst.studio/public/projects/p-695/home
- Sesiones de validación: https://edgefirst.studio/public/validation/v-1955/details?mode=charts , https://edgefirst.studio/public/validation/v-1956/details?mode=charts , https://edgefirst.studio/public/validation/v-1959/details?mode=charts
- Experimentos de entrenamiento: https://edgefirst.studio/public/p-695/exp-c20/trainings y https://edgefirst.studio/public/p-695/exp-886/trainings
- Encuestas de la comunidad sobre qué medir a continuación: https://github.com/orgs/EdgeFirstAI/discussions/categories/polls
