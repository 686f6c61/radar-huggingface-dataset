# naxa-developers/open-ground-unet-resnet34

## Resumen

Open Ground U-Net ResNet34 (Nepal v0.1.0) es un modelo de segmentación semántica de imágenes aéreas RGB desarrollado por naxa-developers, una cuenta de carácter investigador. Su propósito es identificar suelo abierto candidato y suelo desarrollado en imágenes aéreas de Nepal, clasificando cada píxel en cinco categorías de cobertura del terreno. Se publica como un lanzamiento preliminar de investigación y no establece si una ubicación es segura, accesible o legalmente disponible.

El modelo emplea una arquitectura U-Net con codificador ResNet34, implementada con la librería segmentation-models-pytorch y exportada a ONNX para inferencia. El repositorio ocupa 0,2 GB e incluye un checkpoint de PyTorch restringido, el grafo ONNX, un esquema de anotación y ficheros de verificación de la exportación. Las etiquetas de entrenamiento son provisionales y el checkpoint distribuido corresponde al ajuste fino sobre imágenes privadas de Nepal en la época 6.

Su relevancia actual es limitada pero concreta: sirve como línea base reproducible para segmentación de cobertura del terreno en contexto humanitario y como ejemplo de flujo completo (entrenamiento, exportación ONNX, verificación numérica y contrato de anotación) publicado de forma abierta bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net con codificador ResNet34 (segmentation-models-pytorch) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 256 × 256 píxeles RGB |
| Tipos de cuantización | no disponible; exportación en float32 (ONNX y checkpoint PyTorch) |
| Idiomas soportados | no disponible (modelo de visión; la model card declara `en` en metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | checkpoint.pt (diccionario de estado PyTorch) y model.onnx |

Clases de salida (5 canales):

| ID | Nombre almacenado | Significado |
|---|---|---|
| 0 | candidate_open_ground | Suelo natural expuesto candidato o vegetación baja abierta |
| 1 | agriculture | Terreno agrícola, incluidos túneles agrícolas identificados |
| 2 | tree | Cubierta arbórea |
| 3 | pavement | Suelo desarrollado, separado para revisión |
| 4 | other | Edificios, carreteras para vehículos, agua y otra cobertura excluida |

## Arquitectura y entrenamiento

La red es una U-Net estándar (paper arXiv:1505.04597) con codificador ResNet34 (arXiv:1512.03385). Se preentrenó en regiones seleccionadas de OpenEarthMap y después se ajustó fino sobre imágenes privadas de Nepal con anotaciones de referencia provisionales. El checkpoint liberado corresponde a la época 6, seleccionada por IoU macro de sitio en la clase candidata sobre validación. No se distribuyen las imágenes privadas, las etiquetas, los manifiestos de entrenamiento ni el estado del optimizador.

El valor de ignorado 255 queda excluido de la pérdida de entrenamiento y de las métricas de referencia; no existe un sexto canal de salida. La configuración de entrenamiento registra 0,08 metros por píxel de resolución nativa. La política de inferencia registrada consiste en ventanas alineadas de 256 píxeles, sin solapamiento, sin redimensionado de imagen y sin TTA con volteos. El grafo ONNX no incluye normalización, gestión de nodata ni poligonización: esas etapas deben implementarse fuera del modelo.

## Capacidades

- Segmentación semántica densa de imágenes aéreas RGB en cinco clases de cobertura del terreno.
- Detección de suelo abierto candidato (suelo expuesto natural o vegetación baja abierta) frente a suelo desarrollado, mantenidos como clases separadas para revisión.
- Distinción de cubierta arbórea, terreno agrícola (incluidos túneles agrícolas según la convención de anotación de Nepal) y cobertura excluida.
- Exportación a ONNX con entrada `image` float32 de forma [batch, 3, 256, 256] y salida `logits` float32 de forma [batch, 5, 256, 256].
- Inferencia en CPU mediante onnxruntime con `CPUExecutionProvider`.
- Integración con torch mediante reconstrucción de la U-Net (`encoder_name="resnet34"`, `encoder_weights=None`, `in_channels=3`, `classes=5`) y carga estricta del `state_dict`.
- No soporta tool calling, agentes, razonamiento multimodal ni capacidades de lenguaje natural: es exclusivamente un modelo de visión.

## Casos de uso

- Mapeo preliminar de suelo abierto candidato en imágenes aéreas de Nepal: el modelo clasifica píxeles en las cinco clases y permite generar máscaras de candidatos para revisión humana posterior con herramientas GIS.
- Identificación de suelo desarrollado separable de suelo abierto: la clase `pavement` (suelo desarrollado) se mantiene separada de la clase candidata para que un analista decida su tratamiento, sin uniones automáticas entre ambas salidas.
- Cartografía de cubierta arbórea y agrícola a escala de chip: la segmentación por ventanas de 256 píxeles permite construir mapas temáticos por bloques a partir de ortoimágenes georreferenciadas.
- Línea base reproducible para investigación en teledetección: al publicarse checkpoint, ONNX, esquema de anotación y ficheros de verificación, sirve como referencia para comparar modelos de segmentación en el mismo dominio.
- Integración en pipelines de análisis con GDAL o QGIS: las máscaras de clase pueden convertirse a polígonos conservando el transform afín y el CRS de cada chip, según indica la model card.
- Prototipado de flujos de detección de túneles agrícolas: la convención de anotación de Nepal incorpora los túneles agrícolas dentro de la clase `agriculture`, lo que permite evaluar detectores específicos en ese subdominio.
- Evaluación de despliegue en CPU: la exportación ONNX con onnxruntime permite ejecutar inferencia sin GPU en entornos de validación o preprocesado por lotes.

## Benchmarks y rendimiento

Resultados de validación publicados en la model card (etiquetas provisionales; el checkpoint de Nepal se seleccionó usando el IoU macro de sitio de la clase candidata, por lo que no constituyen una estimación independiente de test):

| Métrica | Línea base original OEM | Ajuste fino Nepal seleccionado |
|---|---:|---:|
| IoU macro de sitio, clase candidata | 0,1568 | 0,4396 |
| Mean IoU | 0,2359 | 0,5788 |

No se han publicado resultados de benchmarks adicionales en la información disponible. La model card indica que el modelo produjo predicciones preliminares sobre imágenes adicionales de Nepal sin etiquetas de referencia ni exactitud cuantitativa, y que una imagen se marcó por solapamiento con datos de entrenamiento o validación previos. Las puntuaciones sobre polígonos en conjuntos retenidos y la evidencia de transferencia geográfica independiente quedan pendientes para esta versión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con entrada fija de 256 × 256 y backbone ResNet34, el modelo es pequeño (repositorio de 0,2 GB incluyendo checkpoint y ONNX) y cabe con holgura en cualquier GPU de consumo; la estimación exacta de parámetros no se publica.
- GPU recomendadas: cualquiera con soporte ONNX Runtime o PyTorch CUDA; no se especifican modelos concretos (A100, H100, RTX 4090 u otros) en la información disponible.
- Cabe en GPU de consumo: sí, con toda probabilidad, dado el tamaño de la arquitectura; no hay datos verificados de consumo de memoria en la model card.
- Opciones de despliegue: onnxruntime (la model card muestra `CPUExecutionProvider` como ejemplo), PyTorch con `torch.load(..., map_location="cpu", weights_only=True)` y reconstrucción de la U-Net. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La política de inferencia registrada es de ventanas alineadas de 256 píxeles sin solapamiento, sin redimensionado y sin TTA, lo que minimiza el coste por chip.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|
| Open Ground U-Net ResNet34 (Nepal v0.1.0) | Segmentación semántica de cobertura del terreno en imágenes aéreas RGB, 5 clases | U-Net + ResNet34 | Apache-2.0 | Hugging Face, ONNX y checkpoint PyTorch |
| Línea base original OpenEarthMap (proxy OEM) | Segmentación semántica multirregión | no disponible en detalle | términos regionales de OEM para imágenes | requiere acceso a OpenEarthMap; el modelo base no se distribuye en este repositorio |
| Alternativas específicas de segmentación de Nepal | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables publicados con el mismo esquema de cinco clases y el mismo dominio geográfico; la comparativa cuantitativa se limita a la línea base OEM incluida en la model card (Mean IoU 0,2359 frente a 0,5788 del ajuste fino de Nepal).

## Limitaciones y advertencias

- Anotaciones provisionales: las etiquetas de referencia no están revisadas ni estaban actualizadas respecto a revisiones posteriores en el momento del lanzamiento; el modelo no debe describirse como entrenado sobre esas revisiones.
- Confusión entre clases visualmente similares: campos, matorral, roca desnuda, suelo compactado, tejados y otras cubiertas parecidas pueden confundirse, según la propia model card.
- Transferencia geográfica limitada: las clases de OpenEarthMap son aproximaciones de las categorías superficiales objetivo; la geografía, la resolución, las sombras y las condiciones de adquisición de las imágenes afectan al rendimiento.
- Validación no independiente: las métricas publicadas proceden de etiquetas provisionales y de la selección de checkpoint por el IoU macro de sitio de la clase candidata; no hay estimación de test independiente, ni puntuaciones de polígonos en conjuntos retenidos, ni evidencia de transferencia geográfica independiente.
- Predicciones preliminares sin cuantificación: las predicciones sobre imágenes adicionales de Nepal no tienen etiquetas de referencia ni exactitud reportada, y una imagen se marcó por solapamiento con datos previos.
- Riesgo de alucinación de material operativo: el modelo no evalúa idoneidad humanitaria, riesgos, pendientes, drenaje, accesos ni titularidad; se requiere revisión humana y evaluaciones separadas.
- Restricción operativa: las salidas de suelo candidato y suelo desarrollado no deben unirse automáticamente, y los umbrales de confianza o área mínima para poligonización no están calibrados en esta versión.
- Licencia: el código y el modelo se publican bajo Apache-2.0, pero las imágenes y etiquetas de origen no se relicencian; las imágenes de OpenEarthMap tienen términos específicos por región (open-earth-map.org/attribution.html).
- Entrada restringida: entrada fija de 256 × 256 píxeles RGB normalizados con media y desviación de ImageNet; el grafo ONNX no realiza normalización, gestión de nodata ni poligonización, y las máscaras alfa o píxeles inválidos deben excluirse explícitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naxa-developers/open-ground-unet-resnet34
- Paper U-Net: https://arxiv.org/abs/1505.04597
- Paper ResNet: https://arxiv.org/abs/1512.03385
- OpenEarthMap: https://open-earth-map.org/
- Términos de atribución de OpenEarthMap: https://open-earth-map.org/attribution.html
