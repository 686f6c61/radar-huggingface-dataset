# Lucasgitguy-co/Photo-Layer-1

## Resumen

Photo-Layer-1 es un modelo de segmentación de imágenes y matting desarrollado por Lucasgitguy-co, un usuario independiente, que convierte una fotografía RGB en capas editables: un matte alfa suave, un color de primer plano decontaminado y un fondo completado. Se presenta como un fine-tune de depth-anything/DA3-SMALL orientado a la tarea de descomposición en capas (image-layers), con un pipeline de image-segmentation y pesos en formato safetensors de aproximadamente 0,1 GB.

El modelo emplea una red PyTorch de 8,0 millones de parámetros que predice, en cada pasada, un matte alfa suave, el color de primer plano y el fondo completado; el mismo checkpoint procesa en una segunda pasada el fondo expuesto, permitiendo hasta dos primeros planos por defecto con parada temprana si la máscara es vacía o repetida. La salida se exporta como documento OpenRaster (`layers.ora`), PNGs con alfa recto numerados de atrás hacia delante y una previsualización recompuesta.

Es relevante para desarrolladores que necesitan separar sujetos de un fondo de forma editable sin infraestructura pesada: el checkpoint ocupa unos 0,1 GB, la inferencia analiza el lado largo a 168 píxeles y el modelo cabe en hardware muy modesto. La versión más reciente del proyecto es Lucasgitguy-co/Photo-Layer-3-TileRefine.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red PyTorch con patch embedding y cuatro bloques transformer congelados de DA3 Small, combinados con una pirámide de imagen convolucional y cabezas de predicción separadas (opacidad, decontaminación de primer plano y corrección de fondo) |
| Parametros totales | 8,0 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; analiza el lado largo a 168 píxeles en inferencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (etiquetado como no disponibles en la ficha de Hugging Face) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`weights/model.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte del encoder de depth-anything/DA3-SMALL (revisión `e08cab65ca0ec38e7826075418411ab90cab4da3`): el patch embedding y los cuatro primeros bloques transformer se mantienen congelados durante el entrenamiento. Un decodificador aprendido combina esas características con una pirámide de imagen convolucional, y cabezas separadas estiman la opacidad (matte alfa), la decontaminación del color de primer plano y una corrección a los colores de fondo propagados desde píxeles visibles circundantes. La inferencia utiliza únicamente `weights/model.safetensors`.

El entrenamiento local empleó fotografías originales de macOS con siluetas aproximadas y oclusiones sintéticas con primer plano y fondo conocidos (15 sujetos y 12 texturas de entrenamiento, con conjuntos de selección y desarrollo separados). El proceso consta de cuatro etapas: inicial (600 pasos, tamaño 112), contorno (900 pasos, tamaño 168), apilado (700 pasos, tamaño 168, entrenando la segunda pasada sobre el propio fondo predicho) y encuadre (800 pasos, aprendiendo una corrección de alfa a partir de color, contraste de borde, posición de píxel y la predicción principal del decodificador). La selección de las dos primeras etapas se hace por IoU de intersección de primer plano; la tercera por la media de IoU de validación del frente y de la capa inferior; la cuarta por una media ponderada de IoU de foto fuente, primera pasada y segunda pasada.

Además, se ejecutó un fine-tune en Modal denominado `photo-layer-coco-v1` con 1.800 pasos completos, batch de 12, tamaño de entrenamiento de 224 píxeles y una GPU L4, seleccionando el checkpoint del paso 1.700. Sobre COCO 2017 se seleccionaron 1.100 imágenes de entrenamiento y 200 de validación, con partición interna de scenes para el experimento. El IoU de máscara frontal en las 40 escenas de validación mejoró de 0,443 a 0,674, y el checkpoint seleccionado obtuvo 0,658 en 128 escenas adicionales muestreadas del mismo conjunto de validación.

## Capacidades

- Descomposición de una fotografía RGB en capas: matte alfa suave, primer plano decontaminado y fondo completado.
- Segmentación de instancias con agrupación de sujetos visibles de forma automática (el matte predicho se aplica por pasada; por defecto hasta dos primeros planos, configurable con `--max-foregrounds`).
- Procesado iterativo: el mismo checkpoint procesa el fondo expuesto en la siguiente pasada y detiene la iteración si la máscara es vacía o repetida.
- Estimación de colores faltantes en regiones ocultas detrás del primer plano.
- Exportación a formato editable: documento OpenRaster (`layers.ora`), PNGs con alfa recto numerados de atrás hacia delante y previsualización recompuesta.
- Edición manual posterior de capas en Krita o GIMP (mover, ocultar o reordenar cada capa).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Separación de sujetos para edición gráfica profesional: el modelo produce un matte alfa y un primer plano decontaminado que se exportan como capas PNG con alfa recto y documento ORA; al abrirse en Krita o GIMP, el editor puede mover, ocultar o reordenar los sujetos sin rehacer la máscara.
- Composición publicitaria y diseño editorial: con hasta dos primeros planos por defecto y fondo completado en cada pasada, se pueden sustituir fondos o componer escenas con sujetos extraídos de fotografías originales.
- Automatización de catálogos de producto: para imágenes con fondo relativamente uniforme, el checkpoint ocupa unos 0,1 GB y analiza el lado largo a 168 píxeles, lo que permite procesar lotes grandes en una máquina sin GPU dedicada.
- Sustitución de fondo en flujos de vídeo fotograma a fotograma (si se dispone de tracking de sujetos, no incluido en el modelo): la salida de capas por pasada permite recomponer el fondo nuevo sin alterar la silueta del sujeto.
- Investigación en matting y segmentación con supervisión débil: el pipeline de entrenamiento con siluetas aproximadas y oclusiones sintéticas sirve como referencia para entrenar variantes con presupuestos de datos muy reducidos.
- Prototipado rápido de editores de imágenes con capas: la salida ORA y los PNGs numerados equivalen a un formato editorial estándar, por lo que el resultado puede integrarse en herramientas tipo Krita o GIMP sin conversión adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta métricas internas del experimento en Modal:

| Metrica | Valor |
|---|---|
| IoU de máscara frontal (40 escenas de validación COCO, mejora) | 0,443 → 0,674 |
| IoU de máscara frontal (128 escenas extra del mismo pool) | 0,658 |
| Pasos de entrenamiento en Modal | 1.800 (checkpoint seleccionado en el paso 1.700) |
| Batch / tamaño de entrenamiento en Modal | 12 / 224 px |
| GPU utilizada | 1 × L4 |

Estas cifras son puntuaciones internas del experimento, no comparables directamente con benchmarks públicos de la literatura.

## Requisitos de hardware

- Tamaño del repositorio en Hugging Face: 0,1 GB, lo que indica que el checkpoint cabe holgadamente en memoria de cualquier GPU consumer.
- Parámetros: 8,0 millones, por debajo de 32 MB en precisión FP16 por pesos; la memoria en inferencia la dominan las activaciones y el pipeline completo (encoder DA3 Small congelado + decodificador + pirámide convolucional).
- Análisis de inferencia: lado largo a 168 píxeles, muy por debajo de las resoluciones que saturan GPUs de consumo.
- Entrenamiento en Modal: 1 × L4, 1.800 pasos, batch 12, tamaño 224 px, timeout de una hora por invocación de la función GPU.
- Despliegue local: scripts Python (`separate.py`) con Python 3.12 y las dependencias de `requirements.txt`; entrenamiento local en cuatro etapas mediante `train.py` y `framing.py`; no se documenta soporte para vLLM, llama.cpp ni Ollama (no es un LLM, sino un modelo de visión).
- Almacenamiento de checkpoints: volumen Modal `photo-layer-training-v1`, con commits cada 100 pasos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de rendimiento de modelos comparables en la información disponible. Como referencia de base arquitectónica:

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Photo-Layer-1 | 8,0 M | lado largo 168 px en inferencia | Apache 2.0 | Hugging Face (Lucasgitguy-co) |
| depth-anything/DA3-SMALL (base) | No disponible | No disponible | No disponible (revisión `e08cab65...`) | Hugging Face |
| Photo-Layer-3-TileRefine (nueva versión del proyecto) | No disponible | No disponible | No disponible | Hugging Face (Lucasgitguy-co) |

No se especifican en la ficha otros modelos de matting con licencia y parámetros comparables.

## Limitaciones y advertencias

- Pelos finos, texto, sujetos solapados y texturas ocultas detrás de primeros planos siguen siendo difíciles de segmentar correctamente.
- El modelo agrupa sujetos visibles; no separa instancias solapadas de manera fiable.
- La calidad de los bordes depende del análisis a 168 píxeles de lado largo, lo que limita la precisión en detalles finos o composiciones complejas.
- Las métricas reportadas son internas del experimento y no han sido validadas externamente ni comparadas con benchmarks públicos.
- No se documentan sesgos demográficos, lingüísticos ni de dominio; la ausencia de evaluación de sesgos es en sí un riesgo para uso en producción con datos sensibles.
- Riesgo de alucinación de colores de fondo: el fondo completado se estima a partir de píxeles visibles circundantes, por lo que el contenido detrás del sujeto es plausible pero inventado.
- La recompresión correcta de las capas puede encubrir un matte deficiente (así lo advierte el autor), por lo que conviene inspeccionar la máscara antes de confiar en la composición.
- Licencia Apache 2.0 permite uso comercial, pero la ficha no incluye términos específicos de responsabilidad ni garantías del autor.
- Cualquier uso de los scripts de entrenamiento en Modal implica costes facturables según el consumo del workspace, y requiere autenticación previa con el CLI de Modal.
- El entrenamiento local requiere una instalación de ImageMagick para decodificar HEIC y apuntar a la variable `BASE` al archivo safetensors de DA3 Small; no se documenta un empaquetado que evite esta dependencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Photo-Layer-1
- Modelo base: https://huggingface.co/depth-anything/DA3-SMALL
- Nueva versión del proyecto: Lucasgitguy-co/Photo-Layer-3-TileRefine (referenciada en el frontmatter de la model card)
- Archivo NOTICE del proyecto (documentación del encoder transferido): referenciado en la model card, sin URL directa en la información disponible
- Paper, blog, repositorio y demo: no disponibles en la información proporcionada
