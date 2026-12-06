# FishingROV/yolov5s_scallop_mosaic_640

## Resumen

YOLOv5s_scallop_mosaic_640 es un detector de objetos YOLOv5s preentrenado por FishingROV, un proyecto independiente de robótica marina, para la detección de vieiras (*Pecten maximus*) en imágenes de fondos marinos. El modelo parte de la arquitectura YOLOv5s de Ultralytics, en su variante "small", y se ha entrenado sobre un dataset de una única clase con imágenes de 640 píxeles organizadas en mosaicos 3x3. Su propósito es servir como componente de visión en sistemas de despliegue en el borde (edge), en particular para el vehículo submarino operado por control remoto (ROV) que da nombre al proyecto.

El modelo deriva del dataset abierto del estudio de UHI Shetland y la Universidad de St Andrews sobre identificación de vieiras en hábitats marinos naturales (Harlow et al., 2023 y 2025), cuyas imágenes provienen de campañas de vídeo de arrastre de NatureScot y Marine Scotland. FishingROV ha retilado los fotogramas en mosaicos 3x3 a 640 px y ha convertido las etiquetas a una única clase en formato YOLO.

Se trata de un artefacto de investigación provisional, no de una herramienta validada de evaluación de poblaciones. La model card actualizada en diciembre de 2026 retira las puntuaciones que se citaban anteriormente y remite a fishingrov.com para el resumen actual del proyecto. Es relevante como ejemplo de reutilización de datos marinos abiertos y de despliegue de detección en hardware embebido (formato RKNN), aunque su licencia AGPL-3.0 impuesta por Ultralytics limita el uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5s (detector de objetos de una etapa, familia YOLOv5 de Ultralytics) |
| Parametros totales | no disponible (YOLOv5s tiene del orden de 7 millones, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640 px) |
| Tipos de cuantizacion | no disponible; se menciona exportación a RKNN para despliegue en el borde |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 para pesos y código; datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt`, TorchScript y RKNN; la model card advierte que `.pt` y TorchScript usan pickle |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv5s, un detector de objetos de una sola etapa basado en una red troncal CSPDarknet con cuello PANet y cabezas de detección multi-escala. La variante "s" es la más ligera de la familia, pensada para inferencia rápida en hardware limitado. La entrada es de 640 píxeles y la salida es una única clase (vieira), con cajas delimitadoras y puntuaciones de confianza.

El entrenamiento se realizó sobre un dataset derivado del estudio de Harlow, Ovchinnikova y James, con imágenes de vídeo de arrastre de NatureScot y Marine Scotland. Las modificaciones introducidas por FishingROV consisten en retilar los fotogramas en mosaicos 3x3 a 640 px y convertir las etiquetas a una sola clase en formato YOLO. La model card no detalla el número de imágenes, la composición exacta del dataset, ni si se aplicaron aumentos de datos adicionales, técnicas de destilación o ajuste fino más allá del entrenamiento estándar de YOLOv5. Tampoco se documenta el proceso de validación ni la partición train/val/test.

## Capacidades

- Detección de objetos de una sola clase: identificación de vieiras (*Pecten maximus*) en imágenes de fondos marinos.
- Salida de cajas delimitadoras con puntuaciones de confianza, apta para conteo y localización aproximada.
- Inferencia en el borde: la exportación a RKNN sugiere despliegue en aceleradores NPU de bajo consumo, típicos de placas tipo Rockchip.
- Procesamiento de imágenes de 640 px en mosaicos 3x3, lo que permite cubrir un área mayor por inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo "thinking", visión multimodal, audio ni generación de texto.

## Casos de uso

- Conteo automatizado de vieiras en transectos de vídeo submarino: el modelo puede procesar fotogramas individuales o mosaicos y producir detecciones que, agregadas, permiten estimar densidades relativas en una campaña de muestreo.
- Prefiltrado de imágenes en ROV: integrado en el pipeline de captura, el detector puede marcar fotogramas con presencia de vieiras para revisión humana posterior, reduciendo el volumen de material a examinar.
- Anotación asistida: las detecciones del modelo pueden servir como propuestas iniciales para que un biólogo marino corrija y valide, acelerando la creación de nuevos datasets etiquetados.
- Monitorización de hábitats en tiempo real: sobre hardware embebido con NPU (formato RKNN), el modelo puede ejecutarse a bordo de un ROV y emitir alertas cuando detecta concentraciones de vieiras.
- Investigación en ecología marina: como línea base reproducible para comparar con detectores más recientes o con variantes de mayor tamaño dentro de la misma familia YOLO.
- Docencia y prototipado: por su tamaño reducido y su licencia abierta, sirve para demostrar pipelines completos de detección de objetos en dominios científicos con datos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card actualizada en diciembre de 2026 retira explícitamente las puntuaciones que se citaban en versiones anteriores y remite a fishingrov.com para el resumen actual del proyecto. No se deben citar métricas de versiones previas de la card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Por el tamaño de la variante YOLOv5s, la inferencia en FP32 requiere del orden de 1-2 GB de memoria, pero este dato no está confirmado por el autor.
- GPU recomendadas: no especificadas. La orientación del proyecto es el despliegue en el borde mediante RKNN, no en GPU de servidor.
- Cabe en GPU de consumo: previsiblemente sí, en cualquier GPU con al menos 2-4 GB de memoria, aunque no hay confirmación del autor.
- Opciones de despliegue: exportación a RKNN para NPU; también es posible usar el `.pt` o TorchScript con PyTorch, o convertir a ONNX, aunque la model card no documenta estos flujos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FishingROV/yolov5s_scallop_mosaic_640 | no disponible (YOLOv5s) | imagen 640 px | Detección de vieiras (1 clase) | AGPL-3.0 | Hugging Face |
| YOLOv5s (Ultralytics, base) | ~7 M (dato de referencia, no confirmado en la card) | imagen 640 px | Detección genérica (80 clases COCO) | AGPL-3.0 | GitHub / Ultralytics |
| YOLOv8s (Ultralytics) | no disponible en la información | imagen 640 px | Detección genérica | AGPL-3.0 | Ultralytics |
| Modelo del estudio original (Harlow et al.) | no disponible en la información | no disponible | Identificación de vieiras | según publicación | Zenodo / PLOS ONE |

La comparativa con alternativas específicas para detección de vieiras no está disponible en la información proporcionada. Los modelos YOLO de Ultralytics se incluyen como referencia de familia y licencia, no como sustitutos directos validados.

## Limitaciones y advertencias

- Artefacto de investigación provisional: la propia model card lo describe como salida de investigación no validada para evaluación de poblaciones o stocks.
- Puntuaciones retiradas: no se deben citar métricas de versiones anteriores de la card; el autor las ha eliminado.
- Riesgo de seguridad al cargar pesos: los archivos `.pt` y TorchScript usan pickle y pueden ejecutar código al cargarse; deben cargarse únicamente desde el repositorio oficial.
- Licencia AGPL-3.0: el uso en productos de código cerrado o propietarios requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen mantener la atribución indicada en la card.
- Una sola clase y dominio muy específico: el modelo no detecta otras especies ni objetos, y su rendimiento fuera de imágenes de fondos marinos similares al dataset de entrenamiento no está documentado.
- Sin colaboración ni aval: FishingROV es un proyecto independiente y no cuenta con el respaldo de los autores del dataset, UHI Shetland, la Universidad de St Andrews, NatureScot ni Marine Scotland.
- Sin información sobre sesgos, composición del dataset ni partición de validación, lo que impide evaluar su robustez y generalización.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier uso conversacional o agéntico queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FishingROV/yolov5s_scallop_mosaic_640
- Sitio del proyecto: https://fishingrov.com
- Dataset original (Harlow et al., 2023): https://doi.org/10.5281/zenodo.10156830
- Artículo PLOS ONE (Harlow et al., 2025): https://doi.org/10.1371/journal.pone.0327824
- Informe Scottish Marine and Freshwater Science (Pasco et al., 2021): https://doi.org/10.7489/12365-1
- Licencia Ultralytics: https://www.ultralytics.com/license
