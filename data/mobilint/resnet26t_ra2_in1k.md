# mobilint/resnet26t_ra2_in1k

## Resumen

`mobilint/resnet26t_ra2_in1k` es una conversión y empaquetado del checkpoint `timm/resnet26t.ra2_in1k`, una red convolucional ResNet de 26 bloques con atención de canal ("ResNet-T" o ResNet con bottleneck de tipo "T") entrenada con el esquema de aumentación de datos y regularización "ResNet Strikes Back" (RA2) sobre ImageNet-1k. El modelo original procede de la librería `pytorch-image-models` (timm) de Hugging Face, y esta versión la publica Mobilint en formato MXQv7 para su toolchain de compilación y despliegue en hardware propio (etiqueta `aries-rb`).

El modelo resuelve el problema clásico de clasificación de imágenes en 1.000 clases de ImageNet con un coste computacional moderado, pensado para inferencia en el borde o en aceleradores dedicados. La relevancia de esta ficha concreta no está en la arquitectura (que es un backbone bien conocido) sino en que Mobilint publica un artefacto compilado y verificado con métricas reproducibles: top-1 de 0,77992 sobre las 50.000 imágenes de validación de ImageNet, con una retención del 99,56 % respecto al modelo de referencia.

Al tratarse de un modelo de visión puro, no tiene contexto de texto, no soporta tool calling ni razonamiento multi-paso, y su "tamaño" debe entenderse en parámetros de red convolucional, no en miles de millones de parámetros de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-T (ResNet con atención de canal, 26 bloques), variante `ra2_in1k` de timm |
| Parametros totales | no disponible (no se indica el recuento en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagenes; entrada tipica 224x224 RGB) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 compilado; modos soportados: `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas de ImageNet-1k en ingles) |
| Licencia | Apache-2.0 (checkpoint y codigo timm) |
| Formato de pesos | MXQv7 (artefacto compilado de Mobilint); checkpoint original en safetensors/pytorch via timm |

## Arquitectura y entrenamiento

La red es una ResNet de 26 bloques en la que los bloques bottleneck incorporan atención de canal (mecanismo "T" de ResNet-T), una variante que mejora la agregación de características frente a la ResNet estándar sin aumentar de forma significativa el coste. El entrenamiento sigue la receta RA2 ("ResNet Strikes Back"): un esquema de aumentación de datos y regularización (mixup, cutmix, RandAugment, label smoothing, etc.) que permite a ResNet competir con transformers de visión en ImageNet-1k.

El conjunto de entrenamiento declarado en la model card es ImageNet-1k. No se documenta en la información disponible el número exacto de épocas, el optimizador, ni si hubo fases adicionales de destilación o fine-tuning. El artefacto publicado por Mobilint es un paquete MXQv7 de 16.821.225 bytes (SHA-256 `b214c1347c57dc7ee384900b88e846474866e949398d27bbf9f7c73c011b2f90`), generado con la toolchain `2ce0bc8a4676` en la release check 1.5.1, con esquema de inferencia `all` y modos de ejecución `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (top-1 de 0,77992 sobre 50.000 muestras de validación).
- Extracción de características visuales intermedias (backbone convolucional) si se usa el checkpoint original de timm.
- Inferencia en los modos `single`, `multi`, `global4` y `global8` del runtime de Mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas, visión-lenguaje, tool calling, agentes ni capacidades multilingües: es un clasificador de imagen puro.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en el borde: el modelo se despliega en aceleradores Mobilint (familia `aries-rb`) para etiquetar imágenes en dispositivos con recursos limitados, aprovechando su tamaño reducido y sus modos de ejecución `single`/`multi`/`global4`/`global8`.
- Filtrado y moderación de contenido visual: como clasificador previo en pipelines de subida de imágenes, para descartar o etiquetar categorías antes de un modelo más pesado.
- Etiquetado automático de catálogos: asignación de categorías ImageNet a productos o assets en bases de datos internas, con revisión humana posterior.
- Preprocesado para búsqueda visual: usar el backbone como extractor de embeddings y alimentar un índice vectorial para recuperación por similitud.
- Validación de pipelines de compilación: el artefacto incluye métricas de release check reproducibles (top-1, retención del 99,56 %), por lo que sirve como caso de prueba de regresión al actualizar la toolchain de Mobilint.
- Prototipado de modelos de visión en investigación: punto de partida ligero y con licencia Apache-2.0 para experimentos de fine-tuning sobre dominios específicos.
- Benchmark de hardware: comparar latencia y throughput de los modos `single`, `multi`, `global4` y `global8` en el acelerador objetivo.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,77992 (77,99 %) | ImageNet-1k, 50.000 muestras de validación | Release check 1.5.1, run `20261205T111608Z-24832382` |
| Retencion top-1 | 99,5634 % | ImageNet-1k | Respecto al modelo de referencia |
| Protocolo | `imagenet/imagenet-top1@1` | `imagenet/val/all-50000` | — |

No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El artefacto MXQv7 ocupa 16.821.225 bytes (aproximadamente 16 MB), por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no se especifican. El artefacto está orientado al runtime y aceleradores de Mobilint (etiqueta `aries-rb`), no a GPU de propósito general.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, pero no hay datos de compatibilidad con CUDA, ROCm ni con llama.cpp/Ollama, que no aplican a este formato.
- Opciones de despliegue: toolchain de Mobilint con soporte de MXQv7 y modos `single`, `multi`, `global4`, `global8`. Para el checkpoint original de timm, despliegue estándar con PyTorch o exportación a ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/resnet26t_ra2_in1k | no disponible | 224x224 RGB | 0,77992 (release check Mobilint) | Apache-2.0 | Hugging Face, formato MXQv7 |
| timm/resnet26t.ra2_in1k | no disponible | 224x224 RGB | no disponible en esta ficha | Apache-2.0 | Hugging Face, checkpoint PyTorch |
| Otras ResNet de timm (p. ej. resnet50) | no disponible | 224x224 RGB | no disponible en esta ficha | Apache-2.0 | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para una comparativa numérica rigurosa con alternativas concretas.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1.000 clases de ImageNet: no reconoce categorías fuera de ese vocabulario ni genera descripciones.
- Riesgo de sesgo heredado de ImageNet-1k (sesgos de representación, etiquetas ruidosas, sesgos geográficos y culturales).
- No hay datos sobre robustez ante dominios desplazados, imágenes médicas, baja iluminación o ataques adversariales.
- El formato MXQv7 es específico de la toolchain de Mobilint; no es portable directamente a PyTorch, ONNX Runtime o llama.cpp sin reconversión.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la publicación no concede derechos adicionales sobre el modelo original de timm; conviene revisar la licencia del checkpoint upstream y los términos del dataset ImageNet-1k.
- No se documentan términos de uso del dataset de entrenamiento ("No dataset terms finding was recorded at onboarding").
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de repo de 0.0 GB, lo que sugiere un artefacto recién publicado y poco validado por la comunidad.
- No hay información sobre latencia, throughput ni requisitos de memoria en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnet26t_ra2_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/resnet26t.ra2_in1k/tree/3dbfc891fe1d40740d8d5586227bd64c3664383c
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Repositorio de artefactos Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnet26t_ra2_in1k
