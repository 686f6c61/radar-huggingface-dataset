# frameleaf/ViT-L-16-SigLIP2-384__webli

## Resumen

ViT-L-16-SigLIP2-384__webli es una exportación a formato ONNX del modelo SigLIP 2 ViT-L/16-384 entrenado sobre el conjunto WebLI, publicada por frameleaf dentro de los ficheros que utiliza su aplicación Frameleaf. SigLIP 2 es la segunda generación de la familia de modelos de visión-lenguaje de Google basados en la función de pérdida sigmoidea, que sustituye el softmax del contraste CLIP por una pérdida sigmoidea por pares y mejora el rendimiento en tareas de recuperación imagen-texto, clasificación zero-shot y localización.

El modelo emplea un codificador de visión ViT-Large con parches de 16x16 y resolución de entrada de 384 píxeles, acompañado de un codificador de texto, ambos proyectados a un espacio común de embeddings. Esta ficha describe únicamente los artefactos publicados en el repositorio (10,9 GB, formato ONNX); la model card original del autor no incluye detalles adicionales sobre entrenamiento, benchmarks ni configuración de inferencia.

Su relevancia práctica radica en que permite desplegar SigLIP 2 ViT-L/16-384 en entornos de producción sin depender de PyTorch, integrándolo en pipelines de búsqueda semántica de imágenes, etiquetado automático o filtrado de contenido mediante ONNX Runtime.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-L/16 (vision transformer) con codificador de texto emparejado, familia SigLIP 2 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la longitud máxima de tokens de texto del codificador) |
| Tipos de cuantización | no disponible (el repo contiene pesos ONNX; no se especifican variantes cuantizadas) |
| Idiomas soportados | no disponibles (el codificador de texto de SigLIP 2 se entrena con datos multilingües, pero la model card no lo detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SigLIP 2: un codificador de visión ViT-Large con tamaño de parche 16 y resolución de entrada 384x384, y un codificador de texto transformer, entrenados de forma conjunta con una pérdida sigmoidea sobre pares imagen-texto en lugar del contraste softmax clásico de CLIP. Según la model card, los pesos proceden de SigLIP 2 ViT-L/16-384 (WebLI) de Google, distribuidos bajo Apache-2.0, accedidos a través de OpenCLIP y exportados a ONNX por el proyecto Immich.

No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset WebLI, ni sobre si se aplicaron fases de ajuste con datos adicionales o técnicas de destilación. La innovación principal respecto a CLIP es la función de pérdida sigmoidea, que permite escalar el entrenamiento con pares no curados y mejora las capacidades de localización y recuperación multilingüe.

## Capacidades

- Generación de embeddings de imagen y de texto en un espacio vectorial compartido.
- Recuperación imagen-texto y texto-imagen (búsqueda semántica).
- Clasificación zero-shot de imágenes mediante prompts de texto.
- Localización de objetos y regiones a partir de descripciones textuales (capacidad heredada de SigLIP 2).
- Procesamiento de imágenes a resolución 384x384 con parches de 16x16.
- Inferencia mediante ONNX Runtime, sin dependencia de PyTorch.
- No dispone de generación de texto libre, tool calling, capacidades de agente ni modo de razonamiento explícito.

## Casos de uso

- Búsqueda semántica de imágenes en una biblioteca fotográfica: indexar los embeddings de imagen generados por el codificador de visión y consultar con texto codificado por el codificador de texto para recuperar las imágenes más afines.
- Etiquetado automático de contenido: calcular similitudes entre la imagen y un conjunto de etiquetas textuales para asignar categorías zero-shot sin entrenamiento adicional.
- Filtrado y moderación de contenido visual: comparar los embeddings de imagen con prompts de texto que describan categorías sensibles para marcar candidatos a revisión.
- Organización de catálogos de producto en comercio electrónico: agrupar imágenes por similitud vectorial y enlazarlas con descripciones textuales de producto.
- Deduplicación y clustering de imágenes: usar los embeddings de visión para detectar imágenes casi idénticas o agrupar visualmente contenidos similares.
- Integración en aplicaciones de gestión de fotos autoalojadas: el formato ONNX y la exportación realizada por el proyecto Immich facilitan el despliegue en servidores sin GPU dedicada o con ONNX Runtime en CPU.
- Búsqueda multimodal en bases de datos documentales: almacenar embeddings de figuras e ilustraciones junto a su texto asociado para consultas cruzadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 10,9 GB en disco, lo que da una cota superior del peso de los artefactos ONNX.
- GPU recomendadas: no disponibles; al ser un modelo ViT-L de 384 píxeles, se espera que requiera una GPU con al menos 8-16 GB de VRAM para inferencia en precisión completa, aunque no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio sugiere que puede ejecutarse en GPUs de gama alta de consumo (por ejemplo, RTX 3090/4090) si se dispone de suficiente VRAM.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), con integración directa en aplicaciones que ya usan el formato ONNX; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de embeddings de visión-lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViT-L-16-SigLIP2-384__webli | no disponible | no disponible | no disponible | Apache-2.0 | ONNX en Hugging Face (frameleaf) |
| SigLIP 2 ViT-L/16-384 (WebLI) original | no disponible | no disponible | no disponible | Apache-2.0 | Pesos originales de Google vía OpenCLIP |
| CLIP ViT-L/14 | no disponible | 77 tokens de texto (estándar CLIP) | no disponible | MIT (según versión) | Disponible en Hugging Face |
| SigLIP v1 ViT-L/16-384 | no disponible | no disponible | no disponible | Apache-2.0 | Disponible en Hugging Face |

No se dispone de cifras de rendimiento para establecer una comparación cuantitativa; la comparativa se limita a aspectos de licencia, formato y disponibilidad.

## Limitaciones y advertencias

- La model card es mínima: no documenta sesgos, datos de entrenamiento, idiomas ni métricas.
- Riesgo de alucinación en tareas de recuperación: los embeddings pueden devolver resultados semánticamente próximos pero incorrectos, especialmente con prompts ambiguos.
- Limitaciones de idioma: aunque SigLIP 2 se entrena con datos multilingües, no se especifica la cobertura real de idiomas en esta ficha.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; debe conservarse la atribución a SigLIP 2 ViT-L/16-384 (WebLI) de Google y al proyecto Immich por la exportación ONNX.
- El repositorio no incluye documentación sobre la configuración de preprocesado (normalización, redimensionado) necesaria para reproducir los resultados; debe obtenerse de la implementación original de SigLIP 2 u OpenCLIP.
- Al tratarse de una exportación de terceros (frameleaf), no hay garantía de que los pesos ONNX coincidan exactamente con los originales de Google.
- No es un modelo generativo: no debe utilizarse para tareas de generación de texto, razonamiento o agentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/frameleaf/ViT-L-16-SigLIP2-384__webli
- Aplicación Frameleaf: https://frameleaf.app
- Proyecto Immich (exportación ONNX): https://github.com/immich-app/immich
- OpenCLIP: https://github.com/mlfoundations/open_clip
- SigLIP 2 (Google): no se proporciona enlace en la información disponible.
