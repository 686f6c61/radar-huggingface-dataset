# LundAISociety/dinov3-building-segmenter-by-dataset

## Resumen

El modelo `LundAISociety/dinov3-building-segmenter-by-dataset` es un sistema de segmentación de instancias de edificios a partir de imágenes aéreas, desarrollado por Lund AI Society. Combina un codificador DINOv3 congelado con un decodificador pequeño entrenado específicamente para la tarea, y utiliza un postprocesado basado en watershed para convertir las máscaras de interiores y contornos en instancias de edificios individuales.

El repositorio agrupa múltiples versiones del modelo, cada una entrenada sobre una versión distinta del conjunto de datos `LundAISociety/hot-building-segmentation`. La versión más reciente destacada es v1.0, validada sobre los tiles reservados HOT Verified con un PQ (Panoptic Quality) de 0,558 usando su postprocesado publicado (área mínima 25 más una regla de conservación ajustada sobre los tiles de entrenamiento), y 0,551 con área mínima 25 simple.

El modelo es relevante porque demuestra que un codificador de propósito general congelado (DINOv3) más un decodificador ligero entrenado puede alcanzar resultados competitivos en segmentación de edificios en teledetección, reduciendo el coste de entrenamiento y facilitando la experimentación sistemática por versiones de dataset.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador DINOv3 congelado (variantes ViT-S/16, ViT-B/16, ViT-L/16, ConvNeXt-L y ViT-S destilado de 6 bloques) más decodificador entrenado; postprocesado con watershed |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y ONNX (según tags del repositorio) |

## Arquitectura y entrenamiento

El sistema se compone de un codificador DINOv3 congelado y un decodificador pequeño entrenado para predecir interiores y contornos de edificios. El postprocesado aplica un algoritmo de watershed sobre esas predicciones para separar instancias individuales. El repositorio incluye variantes con distintos codificadores: ViT-S/16, ViT-B/16, ViT-L/16 (con pesos preentrenados en web y en satélite), ConvNeXt-L, y un estudiante ViT-S destilado de 6 bloques para versiones más rápidas.

El entrenamiento se realizó sobre distintas versiones del dataset `LundAISociety/hot-building-segmentation`. Las versiones más recientes incorporan mejoras como aumento por ventanas, pesos de proyecto, uso de todos los splits, imágenes más nítidas, áreas de ignorado donde pueden faltar etiquetas, schedules de learning rate, decodificadores más anchos, pérdidas de borde que toleran desplazamientos de 4 píxeles, y entrenamiento sin upscaling sobre tiles nativos de 256 píxeles. Las variantes v0.2 exploran mecanismos para separar edificios en contacto mediante presas de contacto, mapas de profundidad y vectores hacia el centro del edificio. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO (no aplicables a esta tarea).

## Capacidades

- Segmentación de instancias de edificios en imágenes aéreas, produciendo máscaras de interiores y contornos que el postprocesado watershed convierte en instancias individuales.
- Separación de edificios en contacto mediante distintas estrategias de decodificador (presas de contacto, mapas de profundidad, vectores al centro).
- Manejo de áreas de ignorado donde las etiquetas pueden faltar (a partir de la versión v0.4).
- Robustez a desplazamientos de etiquetas de hasta 4 píxeles mediante pérdidas de borde específicas (v1.0-b).
- Variantes con distintos compromisos de coste y precisión: codificadores ViT-S, ViT-B, ViT-L, ConvNeXt-L y estudiantes destilados de 6 bloques.
- Inferencia sobre tiles nativos de 256 píxeles sin upscaling en las versiones más recientes.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, tool calling ni agentes.

## Casos de uso

- Inventario de edificios a escala municipal: el modelo segmenta instancias individuales sobre ortofotos aéreas, permitiendo contar y medir edificios de forma automatizada para planificación urbanística y catastro.
- Actualización de cartografía: integrado en pipelines de teledetección, permite regenerar capas de huellas de edificios a partir de imágenes nuevas y comparar con versiones anteriores para detectar cambios.
- Análisis de densidad urbana: las máscaras de instancias permiten calcular métricas como número de edificios por hectárea, superficie construida y distribución espacial en estudios de urbanismo.
- Evaluación de daños tras desastres: la segmentación de edificios sobre imágenes post-evento, comparada con la segmentación pre-evento, ayuda a identificar estructuras afectadas.
- Estimación de exposición poblacional: combinando las huellas de edificios con datos de población, se pueden generar mapas de exposición para estudios de riesgo.
- Investigación en teledetección: el repositorio ofrece múltiples versiones con configuraciones y métricas documentadas, lo que facilita la reproducibilidad y la comparación de recetas de entrenamiento en experimentos académicos.
- Despliegue en entornos con recursos limitados: las variantes destiladas (v0.4.1-distilled, v0.4.1-fast-distilled) permiten inferencia más rápida en hardware modesto para aplicaciones de cribado a gran escala.

## Benchmarks y rendimiento

| Modelo | Dataset de validación | Métrica | Resultado |
|---|---|---|---|
| v1.0 | HOT Verified (held-out) | PQ con postprocesado publicado (área mínima 25 + regla de conservación) | 0,558 |
| v1.0 | HOT Verified (held-out) | PQ con área mínima 25 simple | 0,551 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 9,5 GB e incluye múltiples variantes; una sola variante con codificador ViT-L/16 o ConvNeXt-L requiere más memoria que las variantes ViT-S o destiladas.
- GPU recomendadas: no disponible. Por el tamaño de los codificadores (ViT-S, ViT-B, ViT-L, ConvNeXt-L), las variantes ViT-L y ConvNeXt-L son adecuadas para GPU de gama alta (A100, H100, RTX 4090); las variantes ViT-S y destiladas pueden ejecutarse en GPU consumer de gama media.
- Cabe en GPU consumer: previsiblemente las variantes ViT-S/16 y los estudiantes destilados de 6 bloques; no se dispone de cifras concretas de VRAM.
- Opciones de despliegue: PyTorch (librería declarada) y ONNX (según tags). El autor indica ejecutar con `generate-predictions` del código de entrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la categoría de segmentación de edificios en teledetección, pero no se han incluido datos de alternativas como SAM, Mask2Former o modelos específicos de teledetección para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al entrenarse sobre el dataset `LundAISociety/hot-building-segmentation`, el rendimiento puede degradarse en regiones, estilos arquitectónicos o resoluciones distintas de las representadas en ese dataset.
- Riesgo de alucinación: en segmentación, el equivalente es la predicción de edificios inexistentes o la omisión de edificios reales; el PQ de 0,558 en v1.0 indica que persisten errores significativos de detección y separación de instancias.
- Limitaciones de contexto o idioma: no aplica (modelo de visión sin capacidades lingüísticas). La resolución de entrada es de 256 píxeles por tile en las versiones más recientes, lo que limita el detalle de edificios pequeños o muy densos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia. No se indican restricciones adicionales.
- Caveats para producción: el rendimiento publicado (PQ 0,558) depende de un postprocesado específico (área mínima 25 más una regla de conservación ajustada sobre los tiles de entrenamiento); sin ese postprocesado el PQ baja a 0,551. La separación de edificios en contacto es un problema abierto que el repositorio aborda con varias estrategias sin una solución definitiva. Algunas versiones se detuvieron por límites de coste (v1.0-b, 14 de 15 épocas). El repositorio agrupa muchas variantes con configuraciones distintas, por lo que es necesario seleccionar cuidadosamente la versión y su `config.json` y `metrics.json` asociados.

## Enlaces

- Hugging Face: https://huggingface.co/LundAISociety/dinov3-building-segmenter-by-dataset
- Dataset: https://huggingface.co/datasets/LundAISociety/hot-building-segmentation
- Versión v1.0: https://huggingface.co/LundAISociety/dinov3-building-segmenter-by-dataset/tree/main/v1.0
- Repositorio de modelos hot-models: https://huggingface.co/LundAISociety/hot-models/tree/main
