# mobilint/skresnet18_ra_in1k

## Resumen

`mobilint/skresnet18_ra_in1k` es una conversión y empaquetado del modelo de clasificación de imágenes `skresnet18.ra_in1k` de la librería `timm` (pytorch-image-models), publicada por Mobilint en formato MXQv7 para su toolchain de compilación e inferencia (familia Aries-RB). No es un modelo de lenguaje ni un transformer generativo: es una red convolucional de tipo ResNet con atención selectiva (Selective Kernel ResNet) y pesos ajustados con Recursive Adaption (RA), entrenada sobre ImageNet-1k para clasificación de imágenes en 1.000 clases.

El interés de esta ficha es distinto al de un LLM: se trata de un artefacto de despliegue optimizado para hardware de Mobilint, con métricas verificadas en un release check reproducible (top-1 de 0,72882 sobre las 50.000 imágenes de validación de ImageNet, con una retención del 99,79 % respecto al modelo de referencia). Su relevancia práctica está en pipelines de visión por computador con requisitos de latencia y huella de memoria bajos, no en tareas de razonamiento o generación.

El checkpoint ocupa 17.587.662 bytes (unos 17,6 MB) y se distribuye bajo licencia Apache-2.0 declarada en la model card del checkpoint original. El repositorio de Hugging Face no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo ResNet con Selective Kernel (skresnet), variante 18 capas con pesos RA |
| Parametros totales | no disponible (el tamaño del artefacto MXQ es de 17.587.662 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 con modos `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no disponible (etiquetas de clase de ImageNet-1k en inglés) |
| Licencia | Apache-2.0 (declarada en la model card del checkpoint; código timm Apache-2.0) |
| Formato de pesos | MXQv7 (artefacto compilado); el upstream en timm usa safetensors |
| Tarea | Clasificación de imágenes (image-classification) |
| Datos de entrenamiento | ImageNet-1k |
| SHA-256 | `c85cdaeceebe26b80b998ff25be309399adfd28b7ed6967ec86f35b34f119a49` |
| Librería | `mobilint` |

## Arquitectura y entrenamiento

La arquitectura subyacente es `skresnet18`, una ResNet-18 en la que los bloques residuales incorporan módulos de atención selectiva (Selective Kernel): dos o más ramas convolucionales con distintos tamaños de kernel se fusionan mediante pesos generados dinámicamente por una compuerta de atención, lo que permite adaptar el campo receptivo efectivo por muestra. La variante `ra_in1k` añade Recursive Adaption, un procedimiento de ajuste de pesos por bloques que mejora la convergencia en el entrenamiento con el recetario de `timm` sobre ImageNet-1k (1.000 clases, 1,28 millones de imágenes de entrenamiento).

El artefacto publicado no es el checkpoint original de PyTorch, sino una compilación al formato MXQv7 de Mobilint, generada con su toolchain (hash `2ce0bc8a4676`, release 1.5.1, run `20261205T111608Z-7d11dd7f`). El esquema de inferencia compilado es `all` y se soportan cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`. La model card no documenta detalles de aumentación de datos, optimizador, número de épocas ni si hubo destilación o ajuste fino adicional más allá de lo que reporta el README de `timm`. Tampoco se documenta ninguna innovación técnica propia de Mobilint aparte del formato de compilación y los modos de ejecución.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k, con salida de probabilidades por clase.
- Extracción de características visuales intermedias (el backbone ResNet puede reutilizarse como extractor para tareas downstream, aunque la model card no lo documenta explícitamente).
- Inferencia en cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) seleccionables según el compromiso entre latencia y uso de recursos.
- Ejecución mediante la librería `mobilint` y el runtime asociado a la familia Aries-RB.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni visión generativa. No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción con requisitos de baja latencia: el modelo ocupa unos 17,6 MB y está compilado para el runtime de Mobilint, por lo que es adecuado para inferencia en el borde o en dispositivos con memoria limitada donde no cabe un backbone ViT grande.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes entrantes en categorías de ImageNet para descartar o enrutar contenido antes de etapas más costosas.
- Etiquetado automático de datasets: generación de etiquetas preliminares de 1.000 clases sobre grandes volúmenes de imágenes para preanotar y acelerar la revisión humana.
- Búsqueda visual por similitud: uso del backbone como extractor de embeddings para indexar imágenes y recuperar vecinos cercanos en un motor de búsqueda interno.
- Control de calidad en líneas de fabricación: clasificación de piezas o defectos visibles cuando las clases de interés se mapean a las categorías de ImageNet o tras un ajuste fino posterior.
- Clasificación de escenas en sistemas de vigilancia o robótica móvil: reconocimiento de categorías de entorno (interior, exterior, vehículos, animales, objetos) con un modelo pequeño y determinista.
- Benchmark de referencia para validar el toolchain de Mobilint: el release check con top-1 de 0,72882 sobre 50.000 muestras sirve como prueba de regresión al actualizar compilador o runtime.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy | 0,72882 (72,882 %) | ImageNet val, 50.000 muestras, `imagenet/imagenet-top1@1` |
| Retención de top-1 | 99,7918777555659 % | Respecto al modelo de referencia del release check |
| Release check | 1.5.1, run `20261205T111608Z-7d11dd7f` | Toolchain `2ce0bc8a4676` |

No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas con otros modelos del mismo release check.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 pesa 17.587.662 bytes (aproximadamente 17,6 MB), por lo que la huella de pesos es inferior a 20 MB y el consumo adicional depende de los buffers de activación y del runtime.
- GPU recomendadas: no disponible. El modelo está compilado para la familia Aries-RB de Mobilint y se ejecuta mediante la librería `mobilint`; no se documenta compatibilidad con GPU convencionales (A100, H100, RTX 4090) ni con CUDA.
- Cabe en GPU de consumo: no disponible; al tratarse de un artefacto MXQ para un runtime específico, la ejecución en GPUs de consumo no está garantizada por la documentación.
- Opciones de despliegue: runtime de Mobilint (`mobilint`, familia Aries-RB) con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de clasificación de imágenes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/skresnet18_ra_in1k | no disponible (artefacto de 17,6 MB) | no aplica | 0,72882 (release check propio) | Apache-2.0 | Hugging Face, formato MXQv7 |
| timm/skresnet18.ra_in1k | no disponible en la información | no aplica | no disponible en la información | Apache-2.0 | Hugging Face, pesos timm |
| Otras variantes skresnet de timm | no disponible en la información | no aplica | no disponible en la información | Apache-2.0 | Hugging Face |

La única comparación directa documentada es con el checkpoint upstream `timm/skresnet18.ra_in1k`, del que este artefacto deriva; la retención del 99,79 % indica una pérdida mínima de precisión tras la compilación a MXQv7. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de clasificación cerrada: solo predice las 1.000 clases de ImageNet-1k; cualquier categoría fuera de ese conjunto requerirá ajuste fino o un modelo distinto.
- Riesgo de alucinación en el sentido de falsos positivos: como todo clasificador, asignará una de las 1.000 clases con alta confianza incluso ante imágenes fuera de distribución; se recomienda umbral de confianza y detección de OOD.
- Sesgos conocidos: hereda los sesgos de ImageNet-1k en la distribución de clases y en la representación de personas, objetos y escenas; la model card no documenta análisis de sesgo.
- Limitaciones de idioma: las etiquetas de clase están en inglés y no se documenta soporte multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación de avisos; la model card advierte de que la publicación no concede derechos adicionales y que los términos del dataset de entrenamiento (ImageNet-1k) no se registraron en el onboarding, por lo que conviene revisar las condiciones de uso de ImageNet para despliegues comerciales.
- Dependencia de runtime: el artefacto MXQv7 está compilado para el toolchain de Mobilint (release 1.5.1) y la familia Aries-RB; no es un checkpoint portable a PyTorch, ONNX Runtime o TensorRT sin reconversión.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria y soporte limitado.
- Sin datos de latencia, throughput ni consumo energético publicados, lo que impide dimensionar despliegues en producción sin medir en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/skresnet18_ra_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/skresnet18.ra_in1k/blob/556ba2012f3470fd43feba5a4841a49827ae3998/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/skresnet18_ra_in1k
