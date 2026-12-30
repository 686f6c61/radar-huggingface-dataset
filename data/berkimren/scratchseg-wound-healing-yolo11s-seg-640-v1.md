# berkimren/scratchseg-wound-healing-yolo11s-seg-640-v1

## Resumen

`scratchseg-wound-healing-yolo11s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO11S-SEG, publicado por el usuario `berkimren`, especializado en la detección y delimitación de heridas (zonas sin cubrir) en ensayos de cicatrización por scratch assay. El modelo segmenta una única clase, `wound`, sobre imágenes de microscopía de campo brillante procedentes de cuatro líneas celulares diferentes.

La relevancia de este modelo radica en que sirve como línea base reproducible para un problema de bioimagen concreto: cuantificar la migración celular midiendo el área de la herida a lo largo del tiempo. Se entrena a partir de pesos preentrenados en COCO, con resolución de entrada de 640 px y hasta 100 épocas en una sola GPU, sobre un dataset público de 445 imágenes de 2048x2048 px y 528 polígonos.

Su disponibilidad es inmediata (pesos `best.pt` en Hugging Face), pero su uso comercial queda condicionado por la licencia AGPL-3.0 derivada de Ultralytics. La model card declara métricas altas de validación (mAP@50 de caja 98,0% y de máscara 98,0%; mAP@50-95 de caja 87,0% y de máscara 84,1%), aunque el propio autor no las marca como verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics), red de segmentación de instancias de una etapa con cabeza de máscaras |
| Parametros totales | no disponible |
| Parametros activos | no aplica (arquitectura densa, no MoE) |
| Longitud de contexto | no disponible (visión por computador; la resolución de trabajo declarada es 640 px) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen como `best.pt` sin variantes GGUF/INT8 publicadas; la cuantización sería manual) |
| Idiomas soportados | no aplica (modelo de visión, sin salida de texto) |
| Licencia | AGPL-3.0 en los pesos; el dataset de entrenamiento es CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics), archivo `best.pt` |

## Arquitectura y entrenamiento

El modelo es un detector-segmentador YOLO11S-SEG de una etapa, con backbone, cuello de agregación multiescala y cabeza dual (cajas y máscaras), tal y como lo implementa la librería Ultralytics. Se inicializa desde pesos preentrenados en COCO y se ajusta durante un máximo de 100 épocas en una sola GPU, a una resolución de entrada de 640 px. No se documentan innovaciones técnicas adicionales (por ejemplo, decodificación especulativa o mecanismos de atención lineal): se trata de un ajuste fino estándar.

Los datos de entrenamiento provienen del dataset ScratchSeg, con 445 imágenes de campo brillante de 2048x2048 px y 528 polígonos anotados. Las máscaras binarias se separan en regiones conectadas y se convierten a polígonos; 24 imágenes con herida cerrada quedan sin etiqueta. Se respeta la partición original del artículo: 401 imágenes de entrenamiento y 44 de validación (que corresponden al conjunto de test del artículo fuente). La partición es a nivel de fotograma, de modo que fotogramas de un mismo experimento pueden aparecer en ambos conjuntos, lo que conviene tener en cuenta al interpretar las métricas. El dataset cubre heridas en cuatro líneas celulares y se distribuye bajo CC BY 4.0 con DOI propio en Zenodo. El entrenamiento se realizó en la plataforma EVREN.

## Capacidades

- Segmentación de instancias de la clase `wound` sobre imágenes de microscopía de campo brillante.
- Detección simultánea de cajas delimitadoras y máscaras por píxel (salida dual: box y mask).
- Funciona con imágenes de ensayos de scratch assay de cuatro líneas celulares distintas.
- Inferencia directa con la API de Ultralytics (`YOLO(...).predict(...)`), sin necesidad de preprocesado específico más allá del redimensionado a 640 px.
- No dispone de salida de texto, tool calling, agentes, razonamiento multietapa, capacidades multilingües ni modos de visión general: es un modelo puramente de visión, orientado a una única tarea de segmentación.
- No se declara soporte de vídeo ni de seguimiento temporal de objetos en la información disponible.

## Casos de uso

- Cuantificación automatizada de la tasa de cierre de heridas: el modelo segmenta el área de la herida en cada fotograma de un experimento, permitiendo calcular el porcentaje de cierre frente al instante inicial y derivar curvas de migración celular.
- Cribado de fármacos en ensayos de cicatrización: al integrar el modelo en un pipeline de análisis por lotes, se puede medir el efecto de distintos compuestos sobre la velocidad de cierre comparando áreas segmentadas entre condiciones.
- Análisis de alto rendimiento en microscopía: con 640 px de entrada, la inferencia es lo bastante ligera para procesar cientos de imágenes de 2048x2048 px por GPU en minutos, lo que permite reanálisis retrospectivos de datasets de scratch assay.
- Asistencia a la anotación: las máscaras predichas pueden servir como propuesta inicial para revisión experta, reduciendo el coste de etiquetado de nuevos experimentos (el dataset de origen se construyó a partir de máscaras corregidas por expertos).
- Reproducibilidad y línea base de investigación: al ser un modelo pequeño con partición pública fijada, resulta útil como referencia contra la que comparar arquitecturas de segmentación más pesadas o específicas de bioimagen.
- Integración en herramientas de laboratorio: el formato `.pt` de Ultralytics permite invocarlo desde scripts de Python o servicios internos para generar informes automáticos de área de herida por placa y condición experimental.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados). El dataset de evaluación es ScratchSeg (1 clase, `wound`), con partición de validación de 44 imágenes.

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 98,0% (0,97969) | 98,0% |
| mAP@50-95 | 87,0% (0,87034) | 84,1% |
| Precision | 94,0% | 94,0% |
| Recall | 91,5% | 91,5% |

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| wound | 97,5% | 92,9% | 93,6% |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Por el tamaño de la arquitectura (YOLO11S-SEG con entrada de 640 px), el consumo esperado es bajo, del orden de unos pocos GB en FP32/FP16, pero no se aporta una cifra medida.
- GPU recomendadas: no especificadas. El entrenamiento se realizó en una única GPU sin modelo indicado; para inferencia, cualquier GPU moderna con soporte CUDA es válida.
- Cabida en GPU de consumo: no confirmada con datos, pero por la escala de la arquitectura (variante "S") es esperable que quepa en GPUs de consumo tipo RTX 3060, 4070 o 4090; la información disponible no incluye mediciones.
- Opciones de despliegue: Ultralytics (inferencia nativa con `model.predict`); la exportación a ONNX, TensorRT, OpenVINO o TFLite no está documentada en la model card, aunque es una vía habitual de esta librería.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Este modelo se presenta, de hecho, como línea base frente a otras variantes YOLO11-SEG u otras arquitecturas de segmentación de bioimagen, pero sin resultados comparativos publicados, por lo que no se puede construir una tabla con números contrastados.

## Limitaciones y advertencias

- **Licencia AGPL-3.0 en los pesos**: al derivarse de Ultralytics YOLO, el uso comercial requiere una licencia Enterprise de Ultralytics. En producción cerrada o SaaS esto supone una obligación legal relevante.
- **Licencia del dataset CC BY 4.0**: obliga a citar a los autores del dataset ScratchSeg (Veškrna et al., 2026) si se usa el modelo. La cita completa figura en la model card.
- **Fuga potencial en la partición**: la división es a nivel de fotograma, de modo que fotogramas de un mismo experimento pueden estar simultáneamente en entrenamiento y validación, lo que puede inflar las métricas declaradas.
- **Conjunto de validación muy pequeño**: 44 imágenes; las métricas tienen por tanto una incertidumbre considerable y no se han verificado de forma independiente.
- **Alcance limitado a una clase y a cuatro líneas celulares**: no está garantizado el rendimiento sobre otras líneas celulares, otras modalidades de microscopía o condiciones de iluminación distintas.
- **24 imágenes sin etiquetar**: las imágenes con herida cerrada quedan fuera de la supervisión, por lo que el comportamiento ante heridas cerradas no está evaluado.
- **Resolución de entrenamiento de 640 px sobre imágenes de 2048 px**: la reducción de escala puede penalizar heridas muy pequeñas o de bordes irregulares.
- **Riesgo de alucinación de máscaras**: como todo segmentador, puede generar regiones falsas en artefactos, burbujas o iluminación no uniforme; se recomienda validación humana en aplicaciones críticas.
- **Sin información de sesgos ni de robustez**: no se documentan estudios de sesgo ni evaluaciones fuera de dominio.
- **Tamaño de repositorio declarado 0.0 GB**: no se especifica la ruta exacta ni el tamaño del archivo `best.pt`; el ejemplo de uso asume que existe un `best.pt` descargable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/scratchseg-wound-healing-yolo11s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/scratchseg-wound-healing-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.24416065
- Ficha del entrenamiento en EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/cizik-testinde-yara-bolutleme-scratchseg-4-hu-yolo11s-seg
