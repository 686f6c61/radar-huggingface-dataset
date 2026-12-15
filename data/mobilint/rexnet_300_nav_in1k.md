# mobilint/rexnet_300_nav_in1k

## Resumen

`mobilint/rexnet_300_nav_in1k` es una conversión al formato MXQ de Mobilint del clasificador de imágenes RexNet-300 entrenado por timm sobre ImageNet-1k. RexNet (Replicated Cross Stage Partial Network) es una familia de redes convolucionales diseñadas para maximizar la precisión en clasificación de imágenes manteniendo un coste computacional moderado, y la variante `300` corresponde al mayor de los modelos de la familia, con una profundidad y un ancho escalados respecto a las versiones 1.0, 1.3 y 2.0.

El modelo se publica como artefacto compilado para el runtime Aries-RB de Mobilint, con modos de ejecución `single`, `multi`, `global4` y `global8`. No es un modelo generativo ni un modelo de lenguaje: es un backbone convolucional de visión para clasificación en 1.000 clases de ImageNet. Su relevancia práctica radica en que ofrece una alternativa de bajo coste para tareas de clasificación de imágenes en producción, con una precisión top-1 verificada de 0,82486 sobre las 50.000 imágenes de validación de ImageNet.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, lo que sugiere que los pesos no están alojados directamente en el repositorio de Hugging Face o que el contenido se distribuye a través del repositorio `mblt-model-arxiv` de Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RexNet (red convolucional, familia Replicated Cross Stage Partial Network) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 precompilado; no se detallan esquemas de cuantización) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes) |
| Licencia | MIT según la model card del checkpoint; el código de timm es Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint), 43.905.881 bytes |
| Entrada / resolución | no disponible (no se especifica en la información proporcionada) |
| Dataset de entrenamiento | ImageNet-1k |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 | `608ce0041a2d485707017d8f1ebfcb5e2515b4ab8f93094f7e575f0e6d3af065` |

## Arquitectura y entrenamiento

RexNet es una arquitectura convolucional que introduce el bloque Replicated Cross Stage Partial (ReX) como unidad básica, combinando conexiones residuales con una división del flujo de características en dos ramas que se concatenan antes de la convolución de proyección. Este diseño busca mejorar la reutilización de características y la eficiencia de parámetros frente a ResNet y otras familias convolucionales clásicas. La variante `300` escala la profundidad y el ancho de la red respecto a las versiones menores de la familia.

El entrenamiento se realizó sobre ImageNet-1k, según indica la model card. No se dispone de información sobre el número de épocas, el esquema de aumento de datos, el optimizador ni si se aplicaron técnicas de destilación o recorte de canales. El artefacto publicado no es el checkpoint original de PyTorch, sino una compilación al formato MXQv7 generada por el toolchain de Mobilint (release 1.5.1, run `20261205T111608Z-461b9a14`, hash de toolchain `2ce0bc8a4676`), con el esquema de inferencia `all`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de características visuales como backbone convolucional (uso típico de la familia RexNet en detección, segmentación y recuperación de imágenes, aunque no se documenta explícitamente en la model card).
- Ejecución en los modos `single`, `multi`, `global4` y `global8` del runtime Aries-RB, orientados a distintos niveles de paralelismo o agregación de dispositivos.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No es un modelo multimodal: la entrada es una imagen y la salida es una distribución sobre clases.

## Casos de uso

- Moderación de contenido visual: clasificar imágenes subidas por usuarios en categorías de ImageNet para filtrar contenido no deseado antes de su publicación, aprovechando la precisión top-1 de 0,82486 y el bajo coste de una red convolucional frente a un modelo multimodal.
- Etiquetado automático de catálogos: asignar categorías a productos o fotografías de inventario en pipelines de comercio electrónico, donde las clases de ImageNet cubren un subconjunto útil de objetos cotidianos.
- Preprocesado para búsqueda visual: usar el modelo como extractor de características para indexar imágenes y alimentar un sistema de recuperación por similitud, ejecutándolo en el runtime Aries-RB de Mobilint.
- Clasificación en el borde (edge): desplegar el modelo compilado en dispositivos compatibles con Aries-RB para tareas de reconocimiento en cámara, con modos `single` o `multi` según el número de aceleradores disponibles.
- Filtrado previo en pipelines de visión más complejos: descartar o priorizar imágenes antes de pasarlas a un modelo de detección o segmentación, reduciendo el coste computacional total.
- Benchmarking de hardware: utilizar el artefacto como prueba de referencia del toolchain de Mobilint y del runtime Aries-RB, dado que incluye métricas de retención de precisión tras la compilación (99,63 % de retención top-1).
- Investigación en eficiencia de modelos convolucionales: comparar el comportamiento de RexNet-300 compilado frente al checkpoint original de timm en términos de precisión y latencia.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| ImageNet (val, 50.000 muestras) | Top-1 accuracy | 0,82486 |
| ImageNet (val, 50.000 muestras) | Retención top-1 tras compilación | 99,62799236659662 % |

No se han publicado en la información disponible resultados comparativos con otros modelos (ResNet, EfficientNet, MobileNet, etc.) ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 43.905.881 bytes (aproximadamente 41,9 MiB), lo que sugiere un modelo pequeño, pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: no disponible. El modelo está compilado para el runtime Aries-RB de Mobilint, no para CUDA genérico.
- Compatibilidad con GPU de consumo: no disponible. No se indica si el runtime Aries-RB funciona sobre GPUs comerciales (RTX 4090, etc.) o solo sobre aceleradores propietarios de Mobilint.
- Opciones de despliegue: runtime Aries-RB de Mobilint con el formato MXQv7. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime, pese a que la etiqueta `onnx` aparece en los tags del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/rexnet_300_nav_in1k | no disponible | imagen (resolución no disponible) | 0,82486 | MIT (checkpoint) / Apache-2.0 (código timm) | Hugging Face (0 descargas) |
| timm/rexnet_300.nav_in1k | no disponible | imagen | no disponible en esta ficha | MIT según model card | Hugging Face (upstream) |
| Otras variantes RexNet (1.0, 1.3, 2.0) | no disponible | imagen | no disponible | MIT / Apache-2.0 | Hugging Face (timm) |

La comparativa con alternativas de otras familias (ResNet, EfficientNet, ConvNeXt) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo clasifica en las 1.000 clases de ImageNet; cualquier objeto fuera de ese vocabulario se asignará a la clase más cercana, con el riesgo de error que ello implica.
- No se han documentado sesgos específicos, pero al entrenarse sobre ImageNet-1k hereda los sesgos de etiquetado y de representación de ese conjunto.
- Riesgo de alucinación en el sentido de falsos positivos de clasificación: la precisión top-1 de 0,82486 implica que aproximadamente un 17,5 % de las imágenes se clasifican incorrectamente en top-1.
- Restricciones de licencia: la model card declara MIT para el checkpoint, pero el código de timm es Apache-2.0 y la publicación "no otorga derechos adicionales"; conviene revisar ambos textos antes de uso comercial.
- No se registraron términos de uso del dataset en el onboarding, lo que deja abierta la cuestión de las condiciones de ImageNet-1k para uso comercial.
- El formato MXQv7 es propietario y requiere el runtime Aries-RB; no es portable a otros frameworks sin reconversión.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0,0 GB, lo que indica que los pesos pueden no estar disponibles directamente en Hugging Face.
- No se especifica la resolución de entrada ni el preprocesado esperado, lo que puede provocar degradación de precisión si se usa con un pipeline distinto al de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/rexnet_300_nav_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/rexnet_300.nav_in1k/blob/cbb4094846829352a7071716c58903a3c6fe7dab/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/rexnet_300_nav_in1k
