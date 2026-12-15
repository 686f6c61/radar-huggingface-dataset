# mobilint/repghostnet_100_in1k

## Resumen

`mobilint/repghostnet_100_in1k` es una conversión y publicación del modelo de clasificación de imágenes RepGhostNet-100 entrenado sobre ImageNet-1k, originalmente distribuido por el proyecto `timm` (PyTorch Image Models) de Hugging Face. El repositorio lo publica Mobilint como artefacto en formato MXQv7, orientado a su cadena de herramientas de compilación e inferencia (toolchain `2ce0bc8a4676`, release check 1.5.1), con soporte para los modos de ejecución `single`, `multi`, `global4` y `global8`.

RepGhostNet es una familia de redes convolucionales ligeras que reformula los bloques GhostNet para reutilizar características mediante operaciones de re-parametrización, reduciendo el coste computacional y el número de parámetros frente a CNN convencionales de precisión comparable. El modelo está pensado para tareas de clasificación de imagen a 224x224 con 1.000 clases de ImageNet, y su interés práctico reside en que ofrece un checkpoint compacto (5.755.807 bytes, unos 5,5 MB) con una precisión top-1 declarada de 0,7347 sobre las 50.000 imágenes de validación de ImageNet.

La ficha se centra en el artefacto publicado por Mobilint, no en una versión de pesos en safetensors o GGUF: el repositorio no contiene pesos en esos formatos y el tamaño del repo figura como 0.0 GB, por lo que la distribución se realiza a través de la carpeta `aries-rb/` del repositorio de arXiv de Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN RepGhostNet (familia RepGhost, bloques con re-parametrización de características) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (artefacto en formato MXQv7; se desconoce si aplica cuantización interna) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas de ImageNet-1k en inglés) |
| Licencia | MIT (según la model card del checkpoint); el código de `timm` es Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); no se publican safetensors ni GGUF |

Otros datos del artefacto: SHA-256 `c1a3dcdaf637aff3556717f9143164c195f1c3dd4aa051d939562c1b95cf34d1`, tamaño 5.755.807 bytes, modos soportados `single`, `multi`, `global4` y `global8`, release check 1.5.1 con run `20261205T111608Z-baa87919`.

## Arquitectura y entrenamiento

RepGhostNet es una red neuronal convolucional diseñada para clasificación de imágenes. Su rasgo distintivo es el bloque RepGhost, que sustituye las operaciones de concatenación de características del bloque GhostNet original por sumas con re-parametrización, de modo que en inferencia las ramas paralelas se fusionan en una única convolución equivalente. Esto reduce el coste de memoria y de cómputo sin renunciar a la capacidad representativa de las características "fantasma" generadas a bajo coste. La variante `100` corresponde a la configuración de escalado de canal y profundidad más pequeña de la familia publicada en `timm`.

El entrenamiento se realizó sobre ImageNet-1k (1.000 clases), según indica la model card del checkpoint original. No se dispone en la información proporcionada del número exacto de épocas, del pipeline de aumento de datos, de si hubo destilación, ni de detalles sobre el optimizador o la receta de entrenamiento. Tampoco se documenta el proceso de conversión a MXQv7 ni si el artefacto incorpora calibración de cuantización. La model card de Mobilint declara únicamente la procedencia (`timm`), la licencia y los resultados del release check.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (top-1 de 0,7347 sobre 50.000 muestras de validación).
- Extracción de características visuales intermedias, siempre que la toolchain de Mobilint exponga las capas internas (no documentado en la información disponible).
- Ejecución en los modos `single`, `multi`, `global4` y `global8` del runtime de Mobilint, orientados a distintos esquemas de paralelismo o reparto de cómputo.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente discriminativo de visión.
- No dispone de modo "thinking", visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el artefacto ocupa unos 5,5 MB y está empaquetado para la toolchain de Mobilint, lo que lo hace adecuado para inferencia en hardware con recursos limitados donde no cabe un modelo de visión de mayor tamaño.
- Etiquetado automático de conjuntos de imágenes: puede usarse para pre-anotar datos de entrenamiento con las 1.000 clases de ImageNet antes de una revisión humana, aprovechando su top-1 de 0,7347 como filtro de primera pasada.
- Moderación y filtrado de contenido visual por categorías: al clasificar en clases como armas, animales o vehículos, sirve como primer nivel de triaje en pipelines de moderación, con revisión posterior de los casos de baja confianza.
- Indexación y búsqueda visual: las etiquetas de ImageNet y, si el runtime lo permite, los embeddings intermedios pueden alimentar un índice de búsqueda por similitud en catálogos de producto o archivos fotográficos.
- Clasificación en cámaras de vigilancia o sistemas de conteo: su reducido tamaño permite desplegarlo en nodos con CPU o aceleradores de bajo consumo para tareas de detección de presencia de categorías concretas.
- Prototipado y validación de pipelines de compilación: al ser un artefacto con release check documentado (run `20261205T111608Z-baa87919`), sirve como caso de prueba reproducible para verificar la toolchain de Mobilint en los cuatro modos de ejecución soportados.
- Benchmarking de hardware: el top-1 declarado y el tamaño del artefacto permiten usarlo como referencia rápida para medir latencia y throughput de un acelerador concreto frente a los valores publicados.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,7347 | 50.000 muestras de validación | Release check 1.5.1, run `20261205T111608Z-baa87919` |
| ImageNet-1k | Retención de top-1 | 98,99 % | 50.000 muestras | `retention_percent.top1_accuracy` = 98,98949070331447 |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas oficiales frente a otros modelos. La retención del 98,99 % sugiere una pérdida mínima de precisión respecto al checkpoint de referencia durante la conversión, aunque la información no explicita contra qué valor exacto se calcula.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con un artefacto de 5,5 MB, la huella de memoria del modelo es muy reducida; el consumo real dependerá del runtime de Mobilint y del tamaño de lote.
- GPU recomendadas: no disponibles. El artefacto está empaquetado para la toolchain de Mobilint (modos `single`, `multi`, `global4`, `global8`), por lo que el hardware objetivo son los aceleradores soportados por esa plataforma, no documentados en la ficha.
- GPU de consumo: no se confirma compatibilidad con RTX 4090, A100, H100 ni con GPUs de consumo. El formato MXQv7 no es un formato estándar de PyTorch ni de llama.cpp, por lo que no se puede asumir ejecución directa en CUDA genérica.
- Opciones de despliegue: runtime de Mobilint con los cuatro modos soportados. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje y no aplican a este artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/repghostnet_100_in1k | no disponible | Imagen 224x224 (asumido por la familia) | 0,7347 | MIT (checkpoint) | Formato MXQv7 vía Mobilint |
| timm/repghostnet_100.in1k | no disponible | Imagen 224x224 | no disponible en esta ficha | MIT (checkpoint) | Pesos PyTorch en Hugging Face |
| Otras CNN ligeras tipo GhostNet / MobileNetV3 | no disponible | Imagen 224x224 | no disponible | Apache-2.0 / MIT según variante | Pesos PyTorch en Hugging Face |

La comparativa se limita al modelo original de `timm` y a CNN ligeras de la misma categoría. No se dispone de datos de parámetros, contexto ni precisión de los modelos alternativos en la información proporcionada, por lo que no se incluyen cifras que no estén respaldadas.

## Limitaciones y advertencias

- El artefacto está en formato MXQv7 y depende de la toolchain de Mobilint; no es directamente cargable con PyTorch, ONNX Runtime estándar ni llama.cpp, lo que restringe su portabilidad.
- El repositorio de Hugging Face figura con 0.0 GB de tamaño y 0 descargas; los pesos residen en la carpeta `aries-rb/` del repositorio de arXiv de Mobilint, por lo que la disponibilidad depende de ese repositorio externo.
- La licencia del checkpoint es MIT según la model card, pero el código de `timm` es Apache-2.0; conviene revisar ambas condiciones antes de un uso comercial.
- Los términos del dataset de entrenamiento (ImageNet-1k) no quedaron registrados en el onboarding, según la propia model card; el uso comercial debe evaluarse frente a las condiciones de ImageNet.
- Riesgo de sesgo heredado de ImageNet-1k: las 1.000 clases no cubren todas las categorías visuales relevantes y el modelo puede fallar en dominios alejados de la distribución de entrenamiento.
- Riesgo de alucinación de etiquetas: al ser un clasificador cerrado, siempre asigna una de las 1.000 clases aunque la imagen no pertenezca a ninguna; se recomienda umbral de confianza y, si el runtime lo permite, usar la distribución completa de probabilidades.
- No hay información sobre calibración, cuantización interna ni degradación de precisión en los distintos modos (`single`, `multi`, `global4`, `global8`); la retención del 98,99 % se declara sin detallar el protocolo.
- No se documentan requisitos de hardware, latencia ni throughput, por lo que no se puede garantizar un rendimiento concreto en producción sin medirlo en la plataforma objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/repghostnet_100_in1k
- Modelo original en `timm`: https://huggingface.co/timm/repghostnet_100.in1k
- README del checkpoint original: https://huggingface.co/timm/repghostnet_100.in1k/blob/3c79eee5f138318c2cb58957105b91bb50259b29/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en el repositorio de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/repghostnet_100_in1k
