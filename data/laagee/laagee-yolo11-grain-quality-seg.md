# LaaGee/laagee-yolo11-grain-quality-seg

## Resumen

LaaGee Farmers YOLO11s-seg es un modelo de segmentación de instancias basado en la arquitectura YOLO11s-seg de Ultralytics, desarrollado por LaaGee para la evaluación de calidad de granos en el contexto agrícola nigeriano. El modelo detecta y segmenta tres clases de interés: granos intactos, granos rotos o dañados y materias extrañas (impurezas), sobre cultivos como soja, arroz blanco, parboiled y rojo nigeriano, y legumbres mixtas. Está diseñado tanto para imágenes estáticas como para vídeo en directo con seguimiento ByteTrack.

Se trata de un modelo de visión por computador especializado (no un modelo de lenguaje), con un tamaño de repositorio de 0,1 GB y pesos exportables a ONNX además del formato nativo de Ultralytics. Su relevancia radica en que aborda un problema concreto de la cadena de valor agrícola: la clasificación automática de calidad del grano y la detección de materias extrañas, tareas tradicionalmente manuales y subjetivas.

La información disponible sobre el modelo es limitada: no se especifican parámetros totales, composición del dataset de entrenamiento ni detalles del proceso de entrenamiento más allá de las métricas de test publicadas. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11s-seg (Ultralytics), segmentación de instancias |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible (exportación ONNX disponible) |
| Idiomas soportados | no aplica (modelo de visión; etiquetas en inglés) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Ultralytics nativo y ONNX |

## Arquitectura y entrenamiento

El modelo se basa en YOLO11s-seg, la variante "small" de la familia YOLO11 de Ultralytics para segmentación de instancias. Esta arquitectura produce simultáneamente cajas delimitadoras y máscaras de segmentación por instancia, lo que permite no solo localizar cada grano o impureza sino también delimitar su contorno. La integración con ByteTrack indica que el modelo está pensado para operar sobre secuencias de vídeo, asignando identificadores persistentes a cada instancia a lo largo de los fotogramas.

No se dispone de información sobre el número de tokens de entrenamiento (no aplica), la composición exacta del dataset, el número de imágenes, las técnicas de aumento de datos ni si se aplicaron procesos de ajuste fino específicos. Las métricas publicadas corresponden a un conjunto de test held-out a 640 px de resolución, lo que sugiere un entrenamiento y evaluación a esa resolución estándar de Ultralytics. No se documentan innovaciones técnicas adicionales más allá del uso de segmentación de instancias combinada con seguimiento multiobjeto.

## Capacidades

- Segmentación de instancias de granos: distingue granos intactos, granos rotos o dañados y materias extrañas.
- Detección de materias extrañas (foreign impurity) en lotes de grano.
- Clasificación de calidad del grano en tres clases con máscaras y cajas por instancia.
- Procesamiento de imágenes estáticas para inspección por lotes.
- Procesamiento de vídeo en directo con seguimiento ByteTrack para conteo y seguimiento de instancias.
- Aplicable a soja, arroz blanco nigeriano, arroz parboiled, arroz rojo y legumbres mixtas.
- Exportación a ONNX para despliegue en entornos sin dependencia de PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Control de calidad en planta de procesado de arroz: el modelo inspecciona imágenes de lotes y cuantifica el porcentaje de granos rotos frente a intactos, permitiendo clasificar el lote por grado de calidad de forma automática y objetiva.
- Detección de materias extrañas en líneas de envasado: mediante cámara fija sobre la cinta transportadora, el modelo segmenta impurezas (piedras, restos vegetales) y activa alertas o mecanismos de rechazo.
- Seguimiento en vídeo de granos en movimiento con ByteTrack: en una línea de selección, el modelo asigna identificadores persistentes a cada grano para conteo y análisis de trayectoria en tiempo real.
- Evaluación de calidad en campo para cooperativas agrícolas: con imágenes tomadas por móvil, los técnicos pueden obtener una estimación automática de la proporción de grano dañado antes de la venta.
- Auditoría de proveedores y recepción de mercancía: comparación objetiva de lotes entrantes frente a estándares de calidad mediante métricas de segmentación por clase.
- Investigación agronómica: análisis cuantitativo de daño mecánico en distintas variedades de arroz y soja tras procesos de trilla o transporte, con datos de máscara por instancia.
- Integración en aplicaciones móviles o de borde: gracias a la exportación ONNX y al tamaño reducido de la variante "s", puede desplegarse en dispositivos con recursos limitados para inspección en campo.

## Benchmarks y rendimiento

Métricas de test held-out a 640 px publicadas por el autor:

| Métrica | Valor |
|---|---|
| Box mAP@50 | 92,09 % |
| Box mAP@50-95 | 82,83 % |
| Mask mAP@50 | 92,11 % |
| Mask mAP@50-95 | 74,75 % |

AP@50 por clase:

| Clase | Box AP@50 | Mask AP@50 |
|---|---|---|
| Grano intacto (intact_grain) | 97,02 % | 97,18 % |
| Grano roto/dañado (broken_damaged_grain) | 84,28 % | 84,29 % |
| Materia extraña (foreign_impurity) | 94,96 % | 94,87 % |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para una variante YOLO11s-seg el consumo típico es bajo (del orden de 1-2 GB en FP16), aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no especificadas por el autor. Por el tamaño de la variante "s", es apta para GPUs de consumo como RTX 3060, RTX 4060 o superiores; también para GPUs de datacenter (A100, H100) en despliegues de alto throughput.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM, aunque no se confirma en la documentación.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, y por extensión TensorRT u OpenVINO si se exporta; ByteTrack para seguimiento en vídeo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaaGee YOLO11s-seg | Segmentación de instancias de grano | no disponible | no aplica | CC-BY-4.0 | Hugging Face |
| YOLO11s-seg (Ultralytics base) | Segmentación de instancias genérica | no disponible en esta ficha | no aplica | AGPL-3.0 / comercial | Ultralytics |
| YOLOv8s-seg (Ultralytics) | Segmentación de instancias genérica | no disponible en esta ficha | no aplica | AGPL-3.0 / comercial | Ultralytics |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada para establecer una comparación cuantitativa. La ventaja diferencial de este modelo frente a los genéricos es su ajuste específico al dominio del grano y las impurezas.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero el modelo está entrenado específicamente con variedades nigerianas de arroz, soja y legumbres; su rendimiento puede degradarse con otras variedades o condiciones de iluminación no representadas.
- Riesgo de alucinación (falsos positivos) en la detección de impurezas ante texturas similares al grano o artefactos de imagen.
- La clase "grano roto/dañado" presenta el rendimiento más bajo (AP@50 ≈ 84 %), por lo que es la más propensa a errores en producción.
- No hay información sobre el dataset de entrenamiento, lo que dificulta evaluar la cobertura de condiciones reales (iluminación, fondo, resolución).
- La licencia CC-BY-4.0 permite uso comercial pero exige atribución; conviene revisar los términos exactos antes de integrarlo en un producto.
- Modelo puramente visual: no procesa texto ni lenguaje natural, y las etiquetas de clase están en inglés.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación por parte de la comunidad.
- No se especifican requisitos mínimos de resolución ni recomendaciones de preprocesado más allá de los 640 px de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LaaGee/laagee-yolo11-grain-quality-seg
- Ultralytics YOLO11 (documentación de la arquitectura base): https://docs.ultralytics.com/models/yolo11/
- ByteTrack (seguimiento multiobjeto): https://github.com/ifzhang/ByteTrack
