# mobilint/seresnext101d_32x8d_ah_in1k

## Resumen

`seresnext101d_32x8d_ah_in1k` es una conversión para el runtime de Mobilint (formato MXQv7, extensión `.onnx` en el tag) del checkpoint `timm/seresnext101d_32x8d.ah_in1k`, una red convolucional SE-ResNeXt-101 con grupos de cardinalidad 32 y ancho 8d, entrenada sobre ImageNet-1k. El modelo original procede de la librería `pytorch-image-models` (timm) de Hugging Face y este repositorio lo publica empaquetado y verificado para su despliegue en aceleradores Mobilint (etiqueta `aries-rb`).

No es un modelo de lenguaje ni un modelo fundacional generativo: es un clasificador de imágenes de propósito general con 101 capas residuales, bloques de atención de canal (Squeeze-and-Excitation) y convoluciones agrupadas. Su interés radica en que ofrece un backbone de referencia con precisión top-1 de 0,84266 sobre las 50.000 imágenes de validación de ImageNet, con retención del 99,898 % respecto al checkpoint original tras la compilación.

El repositorio ocupa 0,4 GB (429.277.861 bytes) y se distribuye bajo licencia Apache-2.0. La información disponible no incluye detalles sobre el proceso de compilación interno del runtime MXQ ni sobre requisitos de hardware del acelerador, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN SE-ResNeXt-101 (32x8d), bloques residuales con Squeeze-and-Excitation |
| Parametros totales | no disponible (el repo pesa 429.277.861 bytes en formato MXQv7) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario de Mobilint) |
| Idiomas soportados | no disponible (clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (runtime Mobilint); el checkpoint original de timm está en formato PyTorch/safetensors |
| Entrada | Imagen (clasificación ImageNet-1k, 1.000 clases) |
| Modos soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 | `3209f3f0eeccffd43f9cba7d68fd07686e19147a98700a895742f138684e072f` |

## Arquitectura y entrenamiento

Se trata de una red neuronal convolucional de la familia ResNeXt con módulos Squeeze-and-Excitation (SE), conocida como SE-ResNeXt. La variante `101d_32x8d` indica 101 capas de profundidad, cardinalidad 32 (32 grupos de convolución) y ancho de 8d por grupo, lo que da un bloque residual de tipo bottleneck con agregación de transformaciones. Los bloques SE añaden una recalibración de canales mediante pooling global y dos capas densas, lo que mejora la representación de características sin aumentar significativamente el coste computacional.

El entrenamiento se realizó sobre ImageNet-1k según la model card del checkpoint original de timm. No se dispone de información sobre el número de épocas, la composición exacta del dataset, técnicas de aumento de datos ni si se aplicó destilación o ajuste fino adicional. El proceso de publicación en este repositorio consiste en la compilación del checkpoint original al formato MXQv7 mediante la toolchain de Mobilint (hash `2ce0bc8a4676`, release 1.5.1), con verificación de precisión sobre el conjunto de validación completo de ImageNet.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características visuales (backbone convolucional) para tareas downstream.
- Inferencia en cuatro modos de ejecución del runtime Mobilint: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No dispone de tool calling, function calling ni capacidades de agente.
- No es multilingüe ni procesa lenguaje natural.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción sobre aceleradores Mobilint: el modelo se despliega en el runtime `aries-rb` con los modos `single`/`multi`/`global4`/`global8` para servir peticiones de clasificación ImageNet con una precisión top-1 de 0,84266.
- Backbone para transfer learning en visión por computador: al ser una SE-ResNeXt-101 preentrenada en ImageNet-1k, se puede reutilizar como extractor de características congelado o ajustado para detección, segmentación o clasificación de dominios específicos.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes entrantes en pipelines de subida de contenido para detectar categorías no permitidas antes de su publicación.
- Etiquetado automático de catálogos de producto: asignación de categorías ImageNet a imágenes de inventario como paso previo a un etiquetado más fino o a la revisión humana.
- Búsqueda visual por similitud: uso de los embeddings intermedios del backbone para indexar imágenes y recuperar vecinos cercanos en motores de búsqueda visual.
- Validación de pipelines de compilación: el repositorio incluye un release check reproducible (run `20261205T111608Z-bd023fd3`, 50.000 muestras) que sirve como referencia para verificar que una nueva versión de la toolchain no degrada la precisión del modelo.
- Benchmark de aceleradores: comparación de throughput y latencia entre los modos `single`, `multi`, `global4` y `global8` sobre el mismo modelo y conjunto de validación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Dataset | ImageNet (validación, 50.000 muestras) |
| Top-1 accuracy | 0,84266 |
| Retención top-1 vs. checkpoint original | 99,898 % |
| Protocolo | `imagenet/imagenet-top1@1` |
| Release check | 1.5.1, run `20261205T111608Z-bd023fd3` |
| Toolchain | `2ce0bc8a4676` |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el artefacto MXQv7 pesa 429.277.861 bytes (≈0,4 GB), lo que da una cota inferior del espacio de pesos en memoria.
- GPU recomendadas: no disponible; el modelo está empaquetado para el runtime Mobilint (`aries-rb`), no para GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime Mobilint con soporte de MXQv7 (modos `single`, `multi`, `global4`, `global8`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `seresnext101d_32x8d_ah_in1k` (este) | SE-ResNeXt-101 32x8d | no disponible | no aplica | 0,84266 | Apache-2.0 | Hugging Face (formato MXQv7) |
| `timm/seresnext101d_32x8d.ah_in1k` | SE-ResNeXt-101 32x8d | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (checkpoint original) |
| Otras variantes SE-ResNeXt de timm | SE-ResNeXt | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa se limita al top-1 del modelo publicado.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no procesa texto, audio ni vídeo, y no genera contenido.
- El rendimiento está medido únicamente sobre ImageNet-1k; el comportamiento en dominios fuera de distribución (imágenes médicas, satelitales, industriales) no está documentado.
- Riesgo de sesgo heredado del dataset ImageNet-1k: las 1.000 clases y la distribución de las imágenes de entrenamiento pueden infrarepresentar determinadas categorías o contextos culturales.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en imágenes ambiguas o fuera de las 1.000 clases; se recomienda umbral de confianza y revisión humana en aplicaciones sensibles.
- La licencia Apache-2.0 del checkpoint de timm permite uso comercial, pero la model card advierte de que la publicación no otorga derechos adicionales y que los términos del dataset de entrenamiento (ImageNet-1k) no se registraron en el onboarding; conviene verificar las condiciones de uso de ImageNet para el caso concreto.
- El formato MXQv7 es específico del runtime Mobilint: no es portable a PyTorch, ONNX Runtime ni TensorRT sin reconversión desde el checkpoint original de timm.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se documentan requisitos de hardware ni latencias, lo que impide estimar costes de despliegue sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/seresnext101d_32x8d_ah_in1k
- Checkpoint original de timm: https://huggingface.co/timm/seresnext101d_32x8d.ah_in1k
- README del checkpoint original: https://huggingface.co/timm/seresnext101d_32x8d.ah_in1k/blob/f3a2b0118f124c8c603191326c17f5198b06319a/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/seresnext101d_32x8d_ah_in1k
