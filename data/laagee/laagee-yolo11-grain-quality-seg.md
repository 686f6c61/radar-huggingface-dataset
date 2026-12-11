# LaaGee/laagee-yolo11-grain-quality-seg

## Resumen

LaaGee Farmers — Production Multi-Crop Grain Quality v2 es un modelo de segmentación de instancias basado en YOLO11s-seg (Ultralytics) y combinado con el tracker ByteTrack, desarrollado por LaaGee. Su propósito es la inspección automática de calidad de granos para seis cultivos (maíz, arroz blanco y parbolizado, soja, caupí de ojo negro, sorgo y trigo), detectando y segmentando granos intactos, granos rotos o dañados e impurezas extrañas, además de falsos positivos duros como bordes de sacos de yute y cestas.

El modelo aborda un problema concreto del sector agrícola, especialmente en el contexto nigeriano: la clasificación manual de calidad de granos es lenta, subjetiva y difícil de escalar. Al proporcionar máscaras de instancia por grano, permite cuantificar proporciones de grano roto e impurezas de forma automática. La integración con ByteTrack sugiere que está pensado para su uso en vídeo o en líneas de procesamiento continuas, donde el seguimiento de instancias entre fotogramas aporta estabilidad.

La relevancia actual del modelo reside en su enfoque de dominio específico (multicultivo, defectos reales de GrainSet, negativos duros) y en su formato de despliegue ligero (ONNX, YOLO11s-seg), que lo hace viable en hardware modesto para aplicaciones de inspección en campo o en planta. El repositorio ocupa 0,1 GB y la licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s-seg (segmentación de instancias) + ByteTrack (tracking) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (librería ultralytics; pesos originales probablemente .pt) |

## Arquitectura y entrenamiento

El modelo se basa en YOLO11s-seg, la variante "small" de la familia YOLO11 de Ultralytics para segmentación de instancias. Se trata de una arquitectura de detección y segmentación en una sola etapa, que predice simultáneamente cajas delimitadoras y máscaras por instancia. La variante "s" (small) reduce el coste computacional frente a las variantes m/l/x, lo que encaja con despliegues en dispositivos de borde o GPUs de gama media. La combinación con ByteTrack añade un módulo de seguimiento multiobjeto que asocia detecciones entre fotogramas consecutivos, útil para vídeo o cintas transportadoras.

Los datos de entrenamiento se describen en la model card como un conjunto multicultivo con defectos e impurezas reales del dataset GrainSet, e incluyen negativos duros (bordes de sacos de yute y cestas) para reducir falsos positivos en entornos reales. No se especifican el número de imágenes, la composición exacta del dataset ni si hubo aumentación o ajuste fino adicional. Tampoco se documentan detalles sobre el proceso de entrenamiento (épocas, resolución de entrada más allá de 640 px en evaluación, hiperparámetros o técnicas de regularización).

## Capacidades

- Segmentación de instancias de granos a nivel de píxel, con máscaras por objeto.
- Clasificación en tres categorías: grano intacto, grano roto/dañado e impureza extraña.
- Cobertura de seis cultivos: maíz, arroz blanco, arroz parbolizado, soja, caupí de ojo negro, sorgo y trigo.
- Detección y rechazo de negativos duros (bordes de sacos de yute y cestas) para reducir falsos positivos.
- Seguimiento multiobjeto con ByteTrack para vídeo o flujo continuo.
- Inferencia en formato ONNX, lo que permite despliegue con ONNX Runtime y otros motores compatibles.
- No dispone de capacidades de lenguaje, tool calling, agentes ni multilingüismo; es un modelo puramente visual.

## Casos de uso

- Inspección de calidad en línea de envasado: el modelo segmenta cada grano en una cinta transportadora y calcula la proporción de grano roto frente a intacto, permitiendo descartar lotes que superen un umbral de defectos.
- Control de impurezas en recepción de materia prima: al detectar y segmentar impurezas extrañas, se puede estimar el porcentaje de contaminación de un lote antes de aceptarlo en planta.
- Clasificación de variedades de grano: las tres clases y la cobertura multicultivo permiten distinguir maíz, arroz, soja, caupí, sorgo y trigo en una misma línea de inspección.
- Monitorización con vídeo y ByteTrack: en una cámara fija sobre una tolva o cinta, ByteTrack mantiene la identidad de cada grano entre fotogramas, lo que facilita el conteo y la trazabilidad de objetos en movimiento.
- Aplicación móvil o de campo para agricultores: al ser un modelo YOLO11s-seg exportado a ONNX, puede ejecutarse en dispositivos de borde o teléfonos con aceleración, ofreciendo una estimación rápida de calidad en el punto de venta.
- Investigación agronómica y auditoría de calidad: las máscaras por instancia permiten medir áreas y proporciones de grano dañado de forma objetiva, generando datos reproducibles para estudios de variedades o condiciones de almacenamiento.
- Integración en pipelines de visión existentes: al estar en ONNX y usar la librería Ultralytics, se puede incorporar en sistemas de inspección ya desplegados con YOLO, reutilizando la infraestructura de inferencia.

## Benchmarks y rendimiento

Métricas de test multi-cultivo retenido a 640 px, según la model card:

| Métrica | Valor |
|---|---|
| Box mAP@50 | 87,27 % |
| Box mAP@50-95 | 78,42 % |
| Mask mAP@50 | 87,34 % |
| Mask mAP@50-95 | 69,12 % |

AP@50 por clase:

| Clase | Box AP@50 | Mask AP@50 |
|---|---|---|
| intact_grain | 95,12 % | 95,34 % |
| broken_damaged_grain | 75,24 % | 75,37 % |
| foreign_impurity | 91,45 % | 91,32 % |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un YOLO11s-seg a 640 px se estima un consumo moderado (del orden de 1-3 GB en FP16/FP32), aunque no se confirma en la información proporcionada.
- GPU recomendadas: no especificadas. Por el tamaño "s" del modelo, es adecuado para GPUs de gama media (RTX 3060/4060 o superiores) y para GPUs de centro de datos (A100, H100) si se requiere alto throughput.
- Cabe en GPU de consumo: previsiblemente sí, en la mayoría de GPUs consumer con al menos 4 GB de VRAM, aunque no se confirma.
- Opciones de despliegue: ONNX Runtime (formato incluido), Ultralytics (Python), y potencialmente TensorRT o OpenVINO mediante conversión desde ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaaGee YOLO11s-seg grain quality | YOLO11s-seg + ByteTrack | Segmentación de instancias de granos | 640 px | CC-BY-4.0 | Hugging Face |
| YOLOv8-seg (Ultralytics) | YOLOv8-seg | Segmentación de instancias genérica | configurable | AGPL-3.0 (Ultralytics) | Ultralytics / Hugging Face |
| Mask R-CNN (Detectron2) | Two-stage | Segmentación de instancias genérica | configurable | Apache-2.0 (Detectron2) | GitHub |

No se dispone de comparativas de rendimiento específicas frente a estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado con datos de granos y contextos de Nigeria; su generalización a otras variedades, iluminaciones o fondos no está documentada.
- Riesgo de alucinación: como todo modelo de visión, puede producir detecciones o máscaras falsas en escenas fuera de distribución; los negativos duros mitigan pero no eliminan este riesgo.
- Limitaciones de contexto o idioma: no aplica componente lingüístico; no hay información sobre robustness ante oclusiones, granos apilados o imágenes de baja resolución.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; conviene revisar también las condiciones de la librería Ultralytics (AGPL-3.0 en algunos componentes) si se redistribuye el código.
- Caveats para producción: no se documentan umbrales de confianza recomendados, calibración, ni pruebas en dominios distintos al de entrenamiento; el rendimiento en grano roto (AP@50 ~75 %) es notablemente inferior al de grano intacto, lo que puede afectar a la estimación de defectos.
- El modelo no incluye información sobre versiones, fecha de entrenamiento ni tamaño del dataset, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/LaaGee/laagee-yolo11-grain-quality-seg
- Ultralytics YOLO11: https://docs.ultralytics.com/models/yolo11/
- ByteTrack: https://github.com/ifzhang/ByteTrack
- Dataset GrainSet: no disponible en la información proporcionada
