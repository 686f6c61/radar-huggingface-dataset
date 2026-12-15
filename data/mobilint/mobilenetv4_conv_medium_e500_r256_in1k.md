# mobilint/mobilenetv4_conv_medium_e500_r256_in1k

## Resumen

`mobilint/mobilenetv4_conv_medium_e500_r256_in1k` es una conversión y verificación del clasificador de imágenes MobileNetV4 en su variante `conv_medium`, originalmente publicado por el equipo de `pytorch-image-models` (timm) de Hugging Face. Mobilint lo redistribuye en formato MXQv7, un formato propietario orientado a la ejecución en sus aceleradores Aries-RB, manteniendo la licencia Apache-2.0 del checkpoint original.

El modelo resuelve el problema de clasificación de imágenes en 1.000 clases (ImageNet-1k) con un presupuesto computacional reducido, lo que lo hace adecuado para despliegue en dispositivos de borde. La relevancia de esta ficha concreta radica en que no es un checkpoint genérico de PyTorch, sino un artefacto compilado y validado para el stack de Mobilint (`mobilint` library, modos `single`, `multi`, `global4` y `global8`), con métricas de retención de precisión respecto al modelo de referencia.

La evaluación publicada en la model card reporta una precisión top-1 de 0,80222 sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,21 % respecto al checkpoint original, lo que indica una pérdida de precisión mínima tras la conversión. El tamaño del artefacto es de 11.035.465 bytes (aproximadamente 11 MB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV4, variante convolutional medium (`conv_medium`) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible explícitamente; el artefacto se distribuye en formato MXQv7 con modos `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`), derivado de un checkpoint original de timm |

## Arquitectura y entrenamiento

MobileNetV4 es una familia de redes convolucionales diseñadas para dispositivos móviles, presentada por Google Research en 2024. La variante `conv_medium` emplea bloques convolucionales con operadores UIB (Universal Inverted Bottleneck), que unifican convoluciones invertidas y depthwise con distintos tamaños de kernel, y una arquitectura de búsqueda automatizada que equilibra precisión y coste computacional. El sufijo `e500` indica un entrenamiento de 500 épocas, y `r256` hace referencia a la resolución de entrada de 256×256 píxeles durante el entrenamiento.

El entrenamiento original se realizó sobre ImageNet-1k, según indica la model card. No se documentan en la información disponible detalles sobre el dataset de destilación, técnicas de aumento de datos, uso de etiquetas suavizadas, ni si hubo fases de ajuste adicionales. Mobilint no entrena el modelo: toma el checkpoint de timm y lo convierte a MXQv7 mediante su toolchain (hash `2ce0bc8a4676`, release check 1.5.1), verificando la retención de precisión top-1 tras la compilación.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia optimizada para el acelerador Aries-RB de Mobilint mediante el formato MXQv7.
- Soporte de cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`, que permiten ajustar el reparto de cómputo entre núcleos o dispositivos.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling ni agentes.
- No dispone de capacidades multilingües ni de procesamiento de lenguaje natural.
- No dispone de modo de razonamiento (etiquetas think) ni de entrada multimodal más allá de la imagen.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo está compilado para Aries-RB y cabe en 11 MB, por lo que puede ejecutarse en hardware embebido con presupuesto de memoria reducido para tareas de reconocimiento de objetos en tiempo real.
- Filtrado previo en pipelines de visión: usar la clasificación top-1 como etapa de descarte rápido antes de invocar modelos más costosos (detección, segmentación) en sistemas de videovigilancia o control de calidad industrial.
- Moderación de contenido en aplicaciones móviles: clasificar imágenes subidas por usuarios en categorías amplias antes de aplicar políticas específicas, aprovechando la baja latencia esperada de una red convolucional de 11 MB.
- Clasificación de productos en comercio electrónico: etiquetado automático de fotografías de catálogo en las 1.000 clases de ImageNet como paso inicial de taxonomías más finas.
- Prototipado de sistemas de visión en investigación: punto de partida reproducible con precisión top-1 conocida (0,80222) para comparar contra otras variantes de MobileNetV4 o arquitecturas similares.
- Benchmarking de aceleradores: el artefacto incluye métricas de retención y modos de ejecución (`single`, `multi`, `global4`, `global8`) que permiten medir el impacto del reparto de cómputo en el hardware Aries-RB.
- Clasificación de imágenes satelitales o agrícolas de baja resolución: la entrada de 256×256 y el bajo coste computacional encajan con escenarios de teledetección donde se procesan grandes volúmenes de recortes.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,80222 | 50.000 muestras de validación | Release check 1.5.1, run `20261206T043833Z-8b1b39c0`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | Retención top-1 | 99,2085 % | 50.000 muestras | Respecto al checkpoint original de timm |

No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas con otras variantes de MobileNetV4.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el artefacto MXQv7 ocupa 11.035.465 bytes (aproximadamente 11 MB), por lo que el peso en memoria es muy reducido.
- GPU recomendadas: el artefacto está orientado al acelerador Aries-RB de Mobilint; no se documenta compatibilidad con GPU convencionales (A100, H100, RTX 4090) en la información proporcionada.
- Cabe en GPU de consumo: no disponible; el formato MXQv7 es específico del stack de Mobilint y no se indica que pueda ejecutarse en GPUs estándar sin conversión previa.
- Opciones de despliegue: librería `mobilint` (library_name declarado), con modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/mobilenetv4_conv_medium_e500_r256_in1k | no disponible | 256×256 | 0,80222 (verificado) | Apache-2.0 | Hugging Face (formato MXQv7) |
| timm/mobilenetv4_conv_medium.e500_r256_in1k | no disponible | 256×256 | no disponible en la información | Apache-2.0 | Hugging Face (checkpoint original) |
| Otras variantes MobileNetV4 (small, large) | no disponible | no disponible | no disponible | Apache-2.0 (timm) | Hugging Face |

La comparativa se limita al checkpoint original de timm del que deriva este artefacto; no se dispone de datos de benchmarks de otras variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está restringido a clasificación de imágenes en las 1.000 clases de ImageNet-1k; no generaliza a categorías fuera de ese vocabulario sin reentrenamiento o ajuste fino.
- El formato MXQv7 y la librería `mobilint` son específicos del ecosistema de Mobilint; la portabilidad a otros runtimes (ONNX Runtime, TensorRT, PyTorch) no está documentada en la información disponible, aunque la etiqueta `onnx` aparece en los tags del repositorio.
- La licencia Apache-2.0 del checkpoint original se mantiene, pero la model card advierte de que la publicación no otorga derechos adicionales y que los términos del dataset de entrenamiento (ImageNet-1k) no se registraron en el onboarding; conviene revisar los términos de ImageNet para uso comercial.
- No se documentan sesgos conocidos, tasas de alucinación (no aplica a un clasificador) ni limitaciones de idioma (no aplica).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un artefacto recién publicado y sin validación comunitaria independiente.
- La fecha de creación (2026-12-15) y el release check asociado indican que el artefacto es reciente; no hay historial de mantenimiento ni issues públicos documentados.
- No se especifican requisitos de versión de la librería `mobilint` ni del firmware del acelerador Aries-RB, lo que puede complicar la reproducibilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/mobilenetv4_conv_medium_e500_r256_in1k
- Checkpoint original en timm: https://huggingface.co/timm/mobilenetv4_conv_medium.e500_r256_in1k/blob/ad66898c045c1b5223ea3f2c0830b74cf2e75bac/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mobilenetv4_conv_medium_e500_r256_in1k
