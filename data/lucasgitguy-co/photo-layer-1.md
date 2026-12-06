# Lucasgitguy-co/Photo-Layer-1

## Resumen

Photo-Layer-1 es un modelo de segmentación de imágenes especializado en *matting* y descomposición de fotografías en capas editables. Lo desarrolla el usuario Lucasgitguy-co y se distribuye bajo licencia Apache 2.0. Su función concreta es tomar una imagen RGB y producir, en una sola pasada, un canal alfa suave (*soft matte*), el color del primer plano y un fondo completado; el mismo checkpoint puede procesar después el fondo expuesto para extraer una segunda capa de primer plano.

El modelo parte del encoder de Depth Anything DA3-SMALL (revisión `e08cab65ca0ec38e7826075418411ab90cab4da3`), cuyos primeros bloques transformer y el *patch embedding* se congelan durante el entrenamiento. Sobre esa base se añade un decoder aprendido que combina características del transformer con una pirámide convolucional de imagen y tres cabezas separadas: opacidad, descontaminación del primer plano y corrección de color del fondo.

Es relevante porque aborda un problema práctico —separar sujetos de una foto en capas tipo PSD/ORA— con una red muy pequeña (8 millones de parámetros, repo de 0,1 GB) y un flujo de entrenamiento reproducible sobre COCO 2017. No es un modelo de lenguaje ni un modelo multimodal general: es un modelo de visión puro orientado a *image segmentation*.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: encoder transformer (DA3-SMALL, parcialmente congelado) + decoder convolucional con pirámide de imagen y cabezas de predicción |
| Parámetros totales | 8,0 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; analiza el lado largo a 168 píxeles por defecto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La red reutiliza el *patch embedding* y los cuatro primeros bloques transformer de DA3-SMALL, que permanecen congelados. Un decoder aprendido fusiona esas características con una pirámide convolucional de la imagen de entrada. Tres cabezas independientes estiman la opacidad (alfa), la descontaminación del color del primer plano y una corrección de los colores de fondo propagados desde píxeles visibles circundantes. La inferencia usa únicamente `weights/model.safetensors`.

El entrenamiento se realizó en dos frentes. El experimento local usó fotos de macOS con siluetas aproximadas y oclusiones sintéticas (15 sujetos y 12 texturas de entrenamiento, con conjuntos de validación y desarrollo separados), en cuatro etapas: inicial, frontera, apilado y enmarcado, seleccionando por IoU de primer plano y por media de IoU de capas frontal e inferior. El *fine-tune* en Modal (`photo-layer-coco-v1`) usó COCO 2017 con 1.100 imágenes de entrenamiento y 200 de validación, 1.800 pasos, batch 12, tamaño 224 y una GPU L4. El checkpoint seleccionado (paso 1.700) mejoró el IoU de máscara frontal de 0,443 a 0,674 en 40 escenas de validación, y obtuvo 0,658 en 128 escenas adicionales del mismo pool.

## Capacidades

- Predicción de *soft alpha matte* por pasada, con color de primer plano descontaminado.
- Completado de fondo: estima colores ausentes detrás del sujeto.
- Extracción iterativa de capas: por defecto dos primeros planos, con parada temprana si la máscara es vacía o repetida.
- Exportación a documento OpenRaster (`layers.ora`) y PNG con alfa recto a tamaño completo.
- Control de número de capas mediante `--max-foregrounds`.
- Preservación de las dimensiones originales de la fuente en la exportación.
- No soporta *tool calling*, agentes, texto ni audio: es exclusivamente visión.

## Casos de uso

- Edición fotográfica por capas: separar sujeto y fondo para retocar en Krita o GIMP, aprovechando la exportación ORA y PNG con alfa.
- Sustitución de fondos en flujos de diseño: el fondo completado permite recolocar al sujeto sin halos, útil en composición publicitaria.
- Automatización de *cutouts* en catálogos de producto: procesar lotes de imágenes con `separate.py` y obtener capas listas para maquetación.
- Preprocesado para *pipelines* de visión: generar máscaras alfa y capas como entrada de otros modelos de segmentación o edición.
- Prototipado rápido en local: al ser una red de 8 M de parámetros y 0,1 GB, cabe en equipos modestos y permite iterar sin infraestructura grande.
- Investigación reproducible: el flujo de entrenamiento sobre COCO con Modal y los scripts de evaluación permiten replicar y comparar variantes.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| IoU máscara frontal (validación, 40 escenas) | 0,443 → 0,674 (antes/después del fine-tune) |
| IoU máscara frontal (128 escenas adicionales) | 0,658 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; los datos anteriores son métricas internas del experimento del autor.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; por el tamaño (8 M de parámetros, repo de 0,1 GB) es muy reducida y cabe en GPU de consumo.
- GPU recomendadas: cualquier GPU con suficiente memoria para el tamaño de imagen; el entrenamiento documentado usó una NVIDIA L4.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores.
- Despliegue: scripts PyTorch propios (`separate.py`, `train.py`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Photo-Layer-1 | 8 M | Matting y capas | Apache 2.0 | Hugging Face |
| DA3-SMALL (base) | no disponible | Profundidad/visión | no disponible | Hugging Face |
| Otros modelos de matting | no disponible | Matting | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Cabello fino, texto, sujetos solapados y texturas ocultas tras primeros planos siguen siendo difíciles.
- Una recomposición intacta puede ocultar una máscara deficiente; hay que inspeccionar las capas individuales.
- Los scores son métricas internas del experimento, no comparables con benchmarks públicos.
- El modelo analiza el lado largo a 168 píxeles por defecto; detalles finos pueden perderse.
- No procesa texto ni mantiene conversación; no es adecuado para tareas de lenguaje.
- Licencia Apache 2.0 permite uso comercial, pero el encoder derivado de DA3-SMALL tiene su propia documentación en NOTICE y en la model card upstream, que conviene revisar.
- Riesgo de alucinación de color en zonas de fondo ocluidas, ya que el completado se estima.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/Photo-Layer-1
- Modelo base DA3-SMALL: https://huggingface.co/depth-anything/DA3-SMALL
- Repositorio del proyecto: no disponible en la información proporcionada
