# mobilint/seresnet152d_ra2_in1k

## Resumen

`mobilint/seresnet152d_ra2_in1k` es un checkpoint de clasificación de imágenes derivado de `timm/seresnet152d.ra2_in1k`, una red convolucional SE-ResNet-152d entrenada sobre ImageNet-1k y redistribuida por Mobilint en formato MXQv7 para su toolchain de compilación e inferencia. No es un modelo de lenguaje: no genera texto ni razona, sino que asigna una de las 1000 clases de ImageNet a una imagen de entrada.

El interés de esta publicación no está en la arquitectura (un backbone convolucional clásico con atención por canales Squeeze-and-Excitation y entrenamiento con recorte aleatorio RA2) sino en el empaquetado: el repositorio incluye el artefacto MXQ compilado, con modos de ejecución `single`, `multi`, `global4` y `global8`, y un informe de release check que documenta una precisión top-1 de 0,84156 sobre las 50 000 imágenes de validación de ImageNet.

El modelo ocupa unos 73 MB (0,1 GB de repositorio), se distribuye bajo licencia Apache-2.0 y está pensado para despliegue en el hardware y el runtime de Mobilint, no para inferencia genérica con PyTorch o transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SE-ResNet-152d (CNN con Squeeze-and-Excitation), variante `ra2_in1k` de timm |
| Parametros totales | no disponible (el tamaño del artefacto MXQ es de 73 163 102 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 con modos `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 (código timm Apache-2.0; la model card del checkpoint declara Apache-2.0) |
| Formato de pesos | MXQv7 (artefacto compilado de Mobilint); el checkpoint original de timm está en safetensors |
| Tarea | image-classification (ImageNet-1k, 1000 clases) |
| Entrada | imagen RGB |
| SHA-256 del artefacto | `80beb4d63d0ce342ce5ba20a1de1aea7c59ed3330c78739045df69bac87b8915` |
| Toolchain de compilación | hash `2ce0bc8a4676`, release check 1.5.1 |

## Arquitectura y entrenamiento

La arquitectura subyacente es SE-ResNet-152d, una ResNet profunda con bloques de atención por canales (Squeeze-and-Excitation) y un diseño de bloque tipo "d" de timm, que reparte los canales de forma más equilibrada entre las tres convoluciones de cada bloque residual. El sufijo `ra2` indica que el entrenamiento utilizó recorte aleatorio RA2 (Random Erasing + RandAugment en la receta de timm), y `in1k` que el conjunto de entrenamiento es ImageNet-1k.

No se dispone de datos sobre el número exacto de épocas, el optimizador, el esquema de aumento de datos completo ni si hubo destilación o ajuste fino posterior. La información publicada se limita a la procedencia (repositorio `huggingface/pytorch-image-models`, commit `21b10468a7b8f5d8d5cce9e507bf039da5018f8c`), la licencia y el resultado de la verificación de release. La innovación relevante de esta publicación es de empaquetado: el checkpoint se compila a MXQv7 y se valida con el toolchain de Mobilint en cuatro modos de ejecución, con una retención de precisión top-1 del 99,75 % respecto al modelo de referencia.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Extracción de características visuales mediante el backbone convolucional (útil para transferencia a otras tareas).
- Inferencia compilada en el runtime de Mobilint con cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de visión generativo ni de salida en lenguaje natural: la salida es una distribución de probabilidad sobre clases.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Mobilint: el artefacto MXQv7 está compilado y verificado con el toolchain del fabricante, por lo que se puede desplegar directamente en sus aceleradores sin reconvertir el checkpoint.
- Etiquetado automático de catálogos de producto: con 1000 clases de ImageNet y una top-1 de 0,84, sirve para preclasificar imágenes en categorías genéricas antes de un paso de revisión humana o de un modelo más específico.
- Filtrado y moderación de contenido a gran escala: como clasificador rápido de bajo coste, permite descartar o enrutar imágenes antes de aplicar modelos más caros.
- Extracción de embeddings para búsqueda visual: el backbone SE-ResNet-152d se puede usar como extractor de características y alimentar un índice vectorial para recuperación por similitud.
- Base para ajuste fino en dominios específicos: al ser un checkpoint timm estándar con licencia Apache-2.0, se puede reentrenar la cabeza de clasificación en un dataset propio (por ejemplo, defectos de fabricación o especies de fauna).
- Validación de pipelines de compilación: el repositorio incluye el informe de release check con hashes de anotaciones y de la lista de muestras, lo que permite reproducir la evaluación y verificar que una nueva compilación no degrada la precisión.
- Benchmark de referencia en dispositivos edge: la retención del 99,75 % de la precisión top-1 tras la compilación sirve como criterio de aceptación al portar otros modelos de la misma familia.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy | 0,84156 | ImageNet val, 50 000 muestras (`imagenet/imagenet-top1@1`) |
| Retención de top-1 tras compilación | 99,751 % | Relativo al modelo de referencia |
| Release check | 1.5.1 | Run `20261205T111608Z-3531df9e` |
| Toolchain | `2ce0bc8a4676` | — |

No se han publicado en la información disponible resultados de top-5, latencia, throughput ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto MXQv7 ocupa 73 163 102 bytes (unos 70 MiB), por lo que el peso en memoria es reducido, pero no se documenta el consumo real del runtime.
- GPU recomendadas: no disponible. El modelo está compilado para el runtime de Mobilint y sus aceleradores; no se indica compatibilidad con GPU NVIDIA genéricas.
- Cabe en GPU de consumo: no disponible. Al tratarse de un artefacto MXQv7 y no de un checkpoint PyTorch estándar, la ejecución en GPU de consumo requeriría usar el checkpoint original de timm en lugar de este repositorio.
- Opciones de despliegue: runtime y toolchain de Mobilint (modos `single`, `multi`, `global4`, `global8`). Para el checkpoint original de timm se puede usar PyTorch o exportar a ONNX, pero esa ruta no está documentada en esta model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/seresnet152d_ra2_in1k` | no disponible (artefacto de 73 MB) | no aplica | 0,84156 | Apache-2.0 | Hugging Face, formato MXQv7 |
| `timm/seresnet152d.ra2_in1k` | no disponible en la información | no aplica | no disponible en la información | Apache-2.0 | Hugging Face, checkpoint original |
| Otras variantes SE-ResNet de timm | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El modelo solo clasifica en las 1000 clases de ImageNet-1k; cualquier categoría fuera de ese conjunto se mapeará a la clase más parecida y puede producir etiquetas engañosas.
- Riesgo de sesgo heredado del dataset de entrenamiento (ImageNet-1k): desequilibrios de representación por clase, sesgos geográficos y culturales en las anotaciones.
- La precisión top-1 de 0,84 implica un 16 % de errores en validación; en dominios distintos al de ImageNet el rendimiento puede degradarse de forma notable.
- El artefacto distribuido es MXQv7, específico del toolchain de Mobilint; no es directamente cargable con PyTorch, transformers, llama.cpp ni vLLM.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que los términos del dataset de entrenamiento (ImageNet-1k) no fueron verificados en el onboarding; conviene revisar las condiciones de uso de ImageNet antes de un despliegue comercial.
- No hay información sobre cuantización, latencia ni consumo energético, por lo que no se pueden hacer estimaciones fiables de coste en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/seresnet152d_ra2_in1k
- Checkpoint original de timm: https://huggingface.co/timm/seresnet152d.ra2_in1k/blob/21b10468a7b8f5d8d5cce9e507bf039da5018f8c/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/seresnet152d_ra2_in1k
