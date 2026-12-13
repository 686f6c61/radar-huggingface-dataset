# LundAISociety/hot-models

## Resumen

`LundAISociety/hot-models` es un repositorio de modelos de segmentación de instancias de edificios a partir de imágenes aéreas. Lo desarrolla Lund AI Society y se distribuye bajo licencia Apache 2.0. No es un modelo de lenguaje: es un conjunto de segmentadores compuestos por un codificador DINOv3 congelado y un decodificador pequeño entrenado específicamente para la tarea. La salida del decodificador (interiores y contornos de edificios) se convierte en instancias mediante un algoritmo de watershed.

El repositorio agrupa más de veinte variantes organizadas por versión del dataset `LundAISociety/hot-building-segmentation` (de v0.0 a v1.1) y por receta de entrenamiento. Cada variante vive en su propia carpeta con los pesos, un `config.json` (cómo se entrenó) y un `metrics.json`. La versión más reciente destacada es v1.0, validada sobre las teselas reservadas HOT Verified, con un PQ (Panoptic Quality) de 0,558 aplicando su postprocesado publicado, y 0,551 con un simple umbral de área mínima de 25 píxeles.

El modelo es relevante para tareas de teledetección y cartografía automatizada: permite extraer huellas de edificios individuales de ortofotos aéreas con un coste de entrenamiento bajo, ya que el codificador permanece congelado y solo se entrena el decodificador. El repositorio ocupa 9,5 GB e incluye pesos en formato PyTorch y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador DINOv3 congelado (ViT-S/16, ViT-B/16, ViT-L/16 o ConvNeXt-L) + decodificador pequeño entrenado; postprocesado watershed para instancias |
| Parametros totales | no disponible (varía por variante; el codificador DINOv3 domina el cómputo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada por teselas de 256 px o 320 px según variante) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y ONNX (tags del repo) |

## Arquitectura y entrenamiento

La arquitectura es un esquema de dos etapas: un codificador de visión DINOv3 congelado que extrae características de la imagen aérea, y un decodificador ligero entrenado para predecir mapas de interior y contorno de edificios. Las instancias finales se obtienen aplicando un watershed sobre esas predicciones. El repositorio incluye variantes con distintos codificadores: ViT-S/16 destilado de 6 bloques (v0.4.1-distilled, v0.4.1-fast-distilled), ViT-B/16 (v0.3-vitb16), ViT-L/16 con preentrenamiento web o satelital (v0.3-vitl16, v0.3-vitl16-sat) y ConvNeXt-L (v1.0-c).

El entrenamiento se realiza sobre versiones sucesivas del dataset `LundAISociety/hot-building-segmentation`. Las recetas evolucionan a lo largo de las versiones: v0.2 introduce mecanismos para separar edificios en contacto (contact dams, mapas de profundidad o vectores hacia el centro del edificio); v0.3 añade aumento por ventanas, pesos de proyecto, uso de todos los splits e imágenes más nítidas; v0.4 incorpora áreas de ignorancia donde las etiquetas pueden faltar; v0.4.1 limpia el split de validación; v1.0-b introduce una pérdida de borde que tolera desplazamientos de 4 píxeles y reduce el peso de ocho proyectos mal etiquetados. Algunas variantes usan teselas nativas de 256 px sin reescalado (v1.0-a, v1.0-c, v1.1) y otras emplean el ViT a 320 px con decodificador ligero (v0.4.1-vit320-lite). No se especifican en la información disponible el número de tokens de entrenamiento ni si hubo RLHF/DPO (no aplica a esta tarea).

## Capacidades

- Segmentación de instancias de edificios en imágenes aéreas: produce interiores y contornos que un watershed convierte en instancias individuales.
- Separación de edificios en contacto mediante mecanismos específicos (contact dams, mapas de profundidad, vectores al centro) en las variantes v0.2.
- Tolerancia a etiquetas imperfectas: pérdida de borde con margen de 4 px y ponderación reducida de proyectos mal etiquetados (v1.0-b).
- Manejo de áreas sin etiqueta mediante áreas de ignorancia (v0.4 en adelante).
- Variantes de distinta capacidad y velocidad: desde ViT-S destilado de 6 bloques hasta ViT-L/16 y ConvNeXt-L.
- Inferencia sobre teselas de 256 px o 320 px según la variante.
- Exportación a ONNX además de PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Cartografía automatizada de huellas de edificios: procesar ortofotos aéreas por teselas de 256 px y obtener polígonos de edificios individuales para actualizar bases de datos catastrales o de urbanismo.
- Monitorización de crecimiento urbano: comparar segmentaciones entre fechas sobre la misma zona para detectar nuevas construcciones, aprovechando la separación de instancias del watershed.
- Planificación de respuesta ante emergencias: generar mapas de edificios en zonas afectadas por desastres a partir de imágenes aéreas recientes, con variantes rápidas (ViT-S destilado) para despliegue en campo.
- Análisis de densidad urbana: contar y medir edificios por hectárea en imágenes de satélite, usando la variante v0.3-vitl16-sat con codificador preentrenado en satélite.
- Integración en pipelines SIG: exportar los pesos ONNX y ejecutar la inferencia dentro de flujos de procesamiento geoespacial existentes, sin depender de GPU de altas prestaciones.
- Investigación en teledetección: usar las variantes con áreas de ignorancia (v0.4) y pérdida de borde tolerante (v1.0-b) como línea base para estudiar robustez frente a etiquetas ruidosas.
- Despliegue en dispositivos con recursos limitados: las variantes destiladas (v0.4.1-distilled, v0.4.1-fast-distilled) reducen el codificador a 6 bloques ViT-S para inferencia más ligera.

## Benchmarks y rendimiento

La única métrica publicada en la información disponible es el PQ de la variante v1.0 sobre las teselas reservadas HOT Verified:

| Modelo | Postprocesado | PQ |
|---|---|---|
| v1.0 | Área mínima 25 + regla de conservación ajustada en teselas de entrenamiento | 0,558 |
| v1.0 | Área mínima 25 simple | 0,551 |

No se han publicado en la información disponible resultados de otros benchmarks (mIoU, AP, etc.) ni métricas de las demás variantes.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Depende de la variante: las destiladas con ViT-S de 6 bloques son las más ligeras; ViT-L/16 y ConvNeXt-L son las más pesadas.
- GPU recomendadas: no disponible. Por el tamaño del codificador, las variantes ViT-L/16 y ConvNeXt-L requieren GPU de gama alta (A100, H100 o RTX 4090); las variantes ViT-S destiladas pueden caber en GPU de consumo.
- Cabe en GPU de consumo: probablemente las variantes destiladas y ViT-B/16; no confirmado en la información disponible.
- Opciones de despliegue: PyTorch y ONNX (según los tags del repositorio). La model card menciona el comando `generate-predictions` del código de entrenamiento. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos con otros segmentadores de edificios (por ejemplo, variantes de SAM, Mask2Former o modelos específicos de teledetección). No disponible.

## Limitaciones y advertencias

- Es un modelo de segmentación de edificios, no un modelo de lenguaje: no genera texto, no razona y no soporta instrucciones.
- El rendimiento depende de la versión del dataset y de la receta; las variantes no son intercambiables sin reevaluar.
- La métrica publicada (PQ 0,558) corresponde solo a v1.0 sobre HOT Verified; el resto de variantes no tienen métricas publicadas en la información disponible.
- Riesgo de falsos positivos y negativos en zonas con etiquetas incompletas; las variantes v0.4 en adelante incorporan áreas de ignorancia para mitigarlo, pero no lo eliminan.
- La separación de edificios en contacto depende del mecanismo específico de cada variante (contact dams, profundidad o vectores); puede fallar en edificios muy próximos o adosados.
- El postprocesado (área mínima 25 y regla de conservación) está ajustado sobre teselas de entrenamiento y puede no generalizar a otras regiones.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset `LundAISociety/hot-building-segmentation` para el entrenamiento y la redistribución.
- No hay información sobre sesgos geográficos del dataset; el rendimiento puede degradarse fuera de las regiones representadas en los datos de entrenamiento.
- El repositorio ocupa 9,5 GB e incluye más de veinte variantes; es necesario seleccionar la carpeta concreta antes de descargar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LundAISociety/hot-models
- Dataset: https://huggingface.co/datasets/LundAISociety/hot-building-segmentation
- Variante v1.0: https://huggingface.co/LundAISociety/hot-models/tree/main/v1.0
- Variante v1.0-a: https://huggingface.co/LundAISociety/hot-models/tree/main/v1.0-a
- Variante v1.0-b: https://huggingface.co/LundAISociety/hot-models/tree/main/v1.0-b
- Variante v1.0-c: https://huggingface.co/LundAISociety/hot-models/tree/main/v1.0-c
- Variante v1.1: https://huggingface.co/LundAISociety/hot-models/tree/main/v1.1
- Variante v0.4.1-distilled: https://huggingface.co/LundAISociety/hot-models/tree/main/v0.4.1-distilled
- Variante v0.4.1-fast-distilled: https://huggingface.co/LundAISociety/hot-models/tree/main/v0.4.1-fast-distilled
- Variante v0.3-vitl16-sat: https://huggingface.co/LundAISociety/hot-models/tree/main/v0.3-vitl16-sat
