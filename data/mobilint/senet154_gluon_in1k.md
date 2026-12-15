# mobilint/senet154_gluon_in1k

## Resumen

`mobilint/senet154_gluon_in1k` es una exportación del modelo de clasificación de imágenes SENet-154 (Squeeze-and-Excitation Network) originalmente publicado por el proyecto `timm` (PyTorch Image Models) bajo el identificador `timm/senet154.gluon_in1k`. Lo que aporta este repositorio no es un modelo nuevo, sino una conversión del checkpoint a un formato propietario de Mobilint denominado MXQv7, orientado a la inferencia en el acelerador de hardware Aries-RB de dicha compañía.

El modelo resuelve la tarea clásica de clasificación de imágenes en 1.000 clases de ImageNet-1k. Su relevancia radica en que permite ejecutar una red convolucional de 154 capas con bloques de atención de canal (Squeeze-and-Excitation) sobre el hardware de Mobilint, con una precisión top-1 verificada de 0,811 sobre las 50.000 imágenes de validación de ImageNet.

El repositorio ocupa aproximadamente 0,4 GB (el fichero MXQ pesa 355.005.513 bytes) y se distribuye bajo licencia Apache-2.0, heredada del checkpoint original de `timm`. No dispone de descargas ni valoraciones en el momento de la consulta, lo que indica una publicación reciente y de nicho.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SENet-154 (CNN con bloques Squeeze-and-Excitation, familia ResNet extendida) |
| Parámetros totales | no disponible (el checkpoint original de SENet-154 ronda los 145 M, dato no confirmado en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible; el formato MXQv7 de Mobilint incluye modos de ejecución `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no disponible (clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (código de `timm` y checkpoint) |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); origen en `timm` como checkpoint PyTorch |

## Arquitectura y entrenamiento

SENet-154 es una red neuronal convolucional de tipo ResNet profunda (154 capas) que incorpora bloques Squeeze-and-Excitation. Cada bloque SE aplica un mecanismo de atención sobre los canales: una operación de *squeeze* (pooling global) seguida de dos capas totalmente conectadas con activación sigmoide que recalibran la importancia de cada canal antes de la convolución siguiente. Esta recalibración mejora la representación de características sin aumentar significativamente el coste computacional.

El entrenamiento original se realizó sobre ImageNet-1k (1.000 clases) en el marco de `timm`, con la configuración `gluon_in1k` (derivada de los modelos Gluon de MXNet). No se dispone en la información proporcionada de detalles sobre el número de épocas, composición exacta del dataset, técnicas de aumento de datos ni si se empleó regularización adicional. La conversión a MXQv7 es una etapa de compilación posterior que no modifica los pesos entrenados; la evaluación de release check 1.5.1 reporta una retención del 99,85 % de la precisión top-1 respecto al modelo original.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k con una precisión top-1 de 0,811.
- Extracción de características visuales mediante la representación interna de la red (útil para *transfer learning* o *feature extraction*, aunque no se documenta explícitamente en la ficha).
- Ejecución en el acelerador Aries-RB de Mobilint en cuatro modos de núcleo: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües, al ser un modelo exclusivamente de visión por computador.
- No dispone de modo de pensamiento (*thinking*) ni de etiquetas think.

## Casos de uso

- Clasificación automática de imágenes en producción: el modelo puede etiquetar imágenes entrantes en 1.000 categorías con una precisión top-1 del 81,1 %, adecuado para pipelines de moderación de contenido o catalogación visual.
- Sistemas de búsqueda visual: usar la red como extractor de características para indexar imágenes y recuperar similares por distancia en el espacio de embeddings.
- Control de calidad industrial: clasificación de defectos o categorías de producto en líneas de fabricación donde se requiera inferencia en hardware dedicado Aries-RB.
- Análisis de imágenes médicas o científicas como *baseline* preentrenado, aplicando *fine-tuning* sobre las capas superiores para tareas específicas de dominio.
- Filtrado de imágenes en plataformas de contenidos: detección rápida de categorías prohibidas o no deseadas antes de un análisis más profundo.
- Investigación en visión por computador: reproducción de resultados de SENet-154 en ImageNet-1k usando el formato MXQv7 como referencia de despliegue en hardware Mobilint.
- Despliegue en dispositivos *edge* con acelerador Aries-RB: el formato MXQv7 y los modos de ejecución permiten ejecutar la red en entornos con recursos limitados sin necesidad de GPU convencional.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,811 |
| ImageNet-1k (val, 50.000 muestras) | Retención top-1 respecto al original | 99,85 % |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible. Los datos proceden del release check 1.5.1 (run `20261205T111608Z-31c467dc`, toolchain `2ce0bc8a4676`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el fichero MXQ ocupa 355 MB, lo que sugiere un requisito de memoria en torno a ese orden de magnitud, pero no se confirma.
- GPU recomendadas: el modelo está compilado para el acelerador Aries-RB de Mobilint; no se documenta compatibilidad con GPU convencionales (A100, H100, RTX 4090) en el formato MXQv7.
- Cabe en GPU de consumo: no disponible; el formato propietario MXQv7 no es ejecutable directamente en CUDA sin conversión.
- Opciones de despliegue: el repositorio usa la librería `mobilint` y el runtime de Aries-RB. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/senet154_gluon_in1k | no disponible (SENet-154, ~145 M según arquitectura) | no aplica | 0,811 | Apache-2.0 | Hugging Face (formato MXQv7) |
| timm/senet154.gluon_in1k | ~145 M (arquitectura SENet-154) | no aplica | ~0,812 (referencia upstream) | Apache-2.0 | Hugging Face (PyTorch) |
| ResNet-152 (timm) | ~60 M | no aplica | ~0,78 | Apache-2.0 | Hugging Face (PyTorch) |
| EfficientNet-B4 (timm) | ~19 M | no aplica | ~0,82 | Apache-2.0 | Hugging Face (PyTorch) |

Los valores de parámetros y precisión de los modelos comparables son aproximados y no proceden de la información proporcionada; se incluyen como referencia de categoría. La ventaja diferencial de esta ficha es la disponibilidad en formato MXQv7 para hardware Aries-RB, no una mejora en precisión frente al checkpoint original de `timm`.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en ImageNet-1k; su precisión fuera de ese dominio (imágenes médicas, satelitales, etc.) no está garantizada sin *fine-tuning*.
- No se documentan sesgos específicos, pero al ser un modelo de visión entrenado con datos de internet, es probable que herede sesgos de representación de ImageNet-1k (no confirmado en la información).
- Riesgo de alucinación: no aplica en el sentido de generación de texto; sí existe riesgo de clasificación errónea en imágenes ambiguas o fuera de distribución.
- La licencia Apache-2.0 permite uso comercial, pero el formato MXQv7 y el runtime `mobilint` pueden estar sujetos a términos adicionales de Mobilint no detallados en la ficha.
- El modelo solo es ejecutable en hardware Aries-RB de Mobilint; para uso en GPU convencional habría que recurrir al checkpoint original de `timm`.
- No se documentan limitaciones de idioma porque el modelo no procesa lenguaje.
- El repositorio tiene 0 descargas y 0 likes, lo que indica una publicación muy reciente y sin validación comunitaria amplia.
- La retención del 99,85 % respecto al original implica una pérdida mínima pero no nula de precisión tras la conversión a MXQv7.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/senet154_gluon_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/senet154.gluon_in1k
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en Mobilint Model arXiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/senet154_gluon_in1k
