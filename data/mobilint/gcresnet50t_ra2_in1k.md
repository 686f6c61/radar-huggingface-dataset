# mobilint/gcresnet50t_ra2_in1k

## Resumen

`gcresnet50t_ra2_in1k` es una conversión y empaquetado del checkpoint de clasificación de imágenes `gcresnet50t.ra2_in1k` de la librería `timm` (PyTorch Image Models), publicado por Mobilint en formato MXQv7 (denominado `aries-rb`) para su uso con su toolchain de compilación e inferencia. El modelo original es una ResNet-50 con bloques de convolución agrupada (grouped convolution), entrenada sobre ImageNet-1k con el esquema de aumento de datos RandAugment 2 (`ra2`).

El interés de esta publicación no reside en una arquitectura nueva, sino en la disponibilidad de un artefacto precompilado y verificado para el runtime de Mobilint, con métricas reproducibles de una release check: 0,81404 de top-1 sobre las 50.000 imágenes de validación de ImageNet, con una retención del 99,948 % respecto al modelo de referencia. El repositorio ocupa 0,0 GB y el artefacto MXQ pesa 31.904.921 bytes (unos 30,4 MiB), lo que lo hace adecuado para despliegues de clasificación de imágenes de baja latencia en hardware de borde o aceleradores dedicados.

Al tratarse de un modelo de visión puro, no dispone de ventana de contexto, no procesa lenguaje natural y no soporta tool calling ni razonamiento multi-paso. Su utilidad es la de un clasificador de 1.000 clases de ImageNet listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 con convolución agrupada (`gc_resnet`, `gcresnet50t`) |
| Parametros totales | no disponible (el checkpoint original de timm ronda los 25-30 M, no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 con modos `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | apache-2.0 (checkpoint); código timm Apache-2.0 |
| Formato de pesos | MXQv7 (`aries-rb`), 31.904.921 bytes; SHA-256 `3a7d3ee473989b23392115d87327c8a989f384078d2815a2a43a20a257336ec0` |

## Arquitectura y entrenamiento

La arquitectura corresponde a una ResNet-50 modificada con convoluciones agrupadas, la variante `gcresnet50t` de `timm`. Las convoluciones agrupadas reducen el coste computacional de las capas de 3x3 a cambio de una ligera pérdida de capacidad de mezcla de canales, lo que permite mantener una profundidad de 50 capas con un presupuesto de cómputo menor que una ResNet-50 estándar. El sufijo `t` indica la variante de entrenamiento con ajuste fino o configuración específica de timm, y `ra2_in1k` indica entrenamiento sobre ImageNet-1k con RandAugment 2.

No se dispone en la información proporcionada de datos sobre el número de tokens o épocas, la composición exacta del dataset (más allá de ImageNet-1k), ni sobre si se aplicó alguna fase de ajuste adicional. El modelo se publica como artefacto compilado para el toolchain de Mobilint (release check 1.5.1, run `20261205T111608Z-e72ffbec`, toolchain hash `2ce0bc8a4676`), con esquema de inferencia `all` y soporte para los modos `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia en cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) según el esquema de paralelismo o agrupación del runtime de Mobilint.
- Ejecución compilada mediante el toolchain de Mobilint sobre el formato MXQv7.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling, function calling ni agentes multi-paso.
- No tiene capacidades multilingües ni de procesamiento de lenguaje natural.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción con aceleradores Mobilint: el artefacto MXQv7 está compilado y verificado para el runtime de Mobilint, por lo que puede desplegarse directamente sin conversión adicional y con una precisión top-1 de 0,81404 sobre ImageNet.
- Filtrado y moderación de contenido visual: como clasificador de 1.000 clases, puede emplearse como primera etapa para etiquetar imágenes entrantes y derivar a revisión humana las categorías sensibles.
- Etiquetado automático de catálogos de producto: clasificación de imágenes de inventario en categorías predefinidas para poblar metadatos en comercio electrónico.
- Preprocesado en pipelines de visión por computador: uso como extractor de etiquetas previo a un modelo de detección o segmentación, aprovechando su bajo coste (30,4 MiB) y su ejecución en modos `global4`/`global8` para paralelizar.
- Clasificación en dispositivos de borde: el tamaño reducido del artefacto y la naturaleza CNN de la arquitectura permiten ejecución en hardware con recursos limitados cuando el runtime de Mobilint está disponible.
- Validación de calidad de datasets: clasificación masiva de imágenes para detectar etiquetas incorrectas o muestras fuera de distribución antes de entrenar otros modelos.
- Benchmark de referencia en evaluación de hardware: el resultado top-1 de 0,81404 sobre las 50.000 muestras de validación de ImageNet sirve como prueba de regresión para verificar la fidelidad numérica del toolchain de compilación.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Muestras | Protocolo |
|---|---|---|---|---|
| ImageNet-1k (validación) | Top-1 accuracy | 0,81404 | 50.000 | `imagenet/imagenet-top1@1` |
| ImageNet-1k (validación) | Retención top-1 | 99,948 % | 50.000 | respecto al modelo de referencia |

Los datos provienen de la release check 1.5.1 (run `20261205T111608Z-e72ffbec`, toolchain `2ce0bc8a4676`). No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQ pesa 31.904.921 bytes (unos 30,4 MiB), por lo que el requisito de memoria es reducido y depende del runtime de Mobilint.
- GPU recomendadas: no disponible; el modelo está empaquetado para el toolchain de Mobilint y no se especifican GPU de NVIDIA, AMD o aceleradores concretos en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí por tamaño del artefacto, pero no se confirma en la información disponible qué GPU concretas son compatibles con el runtime `aries-rb`.
- Opciones de despliegue: runtime y toolchain de Mobilint con formato MXQv7; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de imágenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| `mobilint/gcresnet50t_ra2_in1k` | no disponible | no aplica | 0,81404 | apache-2.0 | MXQv7 |
| `timm/gcresnet50t.ra2_in1k` (origen) | no disponible | no aplica | no disponible en la ficha | apache-2.0 | safetensors / PyTorch (timm) |
| ResNet-50 estándar (timm) | no disponible | no aplica | no disponible en la ficha | apache-2.0 | safetensors / PyTorch |

La comparación se limita al modelo de origen en `timm` y a la familia ResNet-50 de la misma librería, ya que la información proporcionada no incluye resultados de terceros. El artefacto de Mobilint se distingue por estar precompilado y verificado para su runtime, mientras que el checkpoint de `timm` requiere conversión y compilación con el toolchain.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no procesa texto, no genera contenido y no soporta instrucciones en lenguaje natural.
- Sesgos conocidos: al entrenarse sobre ImageNet-1k hereda los sesgos de ese dataset en cuanto a representación de clases, geografía y demografía; no se documentan análisis de sesgo en la información disponible.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en clases ambiguas o poco representadas, con una tasa de acierto top-1 del 81,4 %.
- Limitaciones de contexto o idioma: no aplica; el modelo no tiene ventana de contexto ni capacidades lingüísticas.
- Restricciones de licencia: el checkpoint declara `apache-2.0` y el código de `timm` es Apache-2.0; la publicación de Mobilint no otorga derechos adicionales. No se registró un análisis de términos del dataset ImageNet-1k en el onboarding, por lo que conviene revisar las condiciones de uso del dataset para aplicaciones comerciales.
- Dependencia del runtime: el artefacto está en formato MXQv7 y requiere el toolchain y runtime de Mobilint (modos `single`, `multi`, `global4`, `global8`); no es directamente cargable en PyTorch, ONNX Runtime estándar ni otras librerías sin conversión.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación indicada es 2026-12-15; se recomienda validar el artefacto con el SHA-256 publicado antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/gcresnet50t_ra2_in1k
- Checkpoint de origen en timm: https://huggingface.co/timm/gcresnet50t.ra2_in1k/tree/3a3174c6ed09834f7957c1650aa441741bcc845a
- Model card de origen: https://huggingface.co/timm/gcresnet50t.ra2_in1k/blob/3a3174c6ed09834f7957c1650aa441741bcc845a/README.md
- Repositorio PyTorch Image Models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/gcresnet50t_ra2_in1k
