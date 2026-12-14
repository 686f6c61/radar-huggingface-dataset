# mobilint/ResNet50.tv2_in1k

## Resumen

ResNet50.tv2_in1k es una reproducción cuantizada del modelo de clasificación de imágenes ResNet-50 publicado originalmente en torchvision (pesos ImageNet-1K V2) y empaquetado en formato MXQ por Mobilint para su acelerador ARIES-RB. No se trata de un modelo de lenguaje ni de un transformer generativo: es una red convolucional residual de 50 capas orientada exclusivamente a clasificación de imágenes en 1.000 categorías de ImageNet, compilada para inferencia en hardware específico de Mobilint.

El repositorio contiene el artefacto compilado (`aries-rb/`) generado con qbcompiler 1.5.1 y evaluado con qbruntime 1.6.0, con una precisión top-1 de 0,80536 sobre las 50.000 muestras de validación de ImageNet. El formato de pesos es MXQv7, propietario de Mobilint, con un tamaño de 26.613.761 bytes (aproximadamente 26,6 MB), lo que refleja la cuantización agresiva aplicada respecto al modelo original en FP32.

Su relevancia es acotada: sirve como referencia de despliegue de un backbone CNN clásico en el acelerador ARIES-RB y como baseline reproducible (con hashes SHA-256 y metadatos de compilación documentados) para pipelines de visión por computador en el ecosistema Mobilint. No está pensado para uso general fuera de ese hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional residual, 50 capas) |
| Parámetros totales | no disponible (el modelo base ResNet-50 tiene ~25,6 M, no confirmado en la model card) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantización | cuantización integrada en el formato MXQv7; esquema exacto de bits no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | BSD-3-Clause |
| Formato de pesos | MXQv7 (propietario de Mobilint); modelo base en timm/resnet50.tv2_in1k |
| Tamaño del artefacto | 26.613.761 bytes (~26,6 MB) |
| Modos de inferencia soportados | single, multi, global4, global8 |
| Compilador / runtime | qbcompiler 1.5.1 / qbruntime 1.6.0 |
| SHA-256 | ba5143432a75f086ca121e26d89c0c6a97eda89bd7a698421e475b58ca4a4a82 |

## Arquitectura y entrenamiento

La arquitectura subyacente es ResNet-50, una CNN residual con bloques bottleneck ampliamente conocida, en su variante de pesos ImageNet-1K V2 de torchvision (receta de entrenamiento mejorada respecto a V1, con mayor resolución y augmentations más agresivas). Mobilint no reentrena el modelo: parte de los pesos publicados y los compila con qbcompiler 1.5.1 dentro de la imagen `mobilint/qbcompiler:1.5-cpu-ubuntu22.04`, usando `--inference-scheme all` para habilitar los modos single, multi, global4 y global8.

No se documentan en la model card detalles sobre el dataset de entrenamiento original más allá de ImageNet-1K, ni sobre técnicas de regularización o destilación. La innovación técnica del artefacto es la compilación cuantizada para el acelerador ARIES-RB con retención de precisión del 99,61 % respecto al modelo de referencia, junto con la trazabilidad completa (hashes de compilación, runtime, dataset de evaluación y commit de reproducción).

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K (top-1 de 0,80536 en validación).
- Extracción de características visuales de alto nivel (backbone CNN reutilizable en tareas downstream, aunque no se documenta explícitamente).
- Inferencia en cuatro modos de ejecución (single, multi, global4, global8) sobre el acelerador ARIES-RB.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión generativa ni audio.
- No es multilingüe: no procesa lenguaje.

## Casos de uso

- Clasificación de imágenes en producción sobre ARIES-RB: el modelo está compilado específicamente para ese acelerador, por lo que su uso natural es servir predicciones top-1/top-5 en un pipeline de visión embebido con latencia predecible.
- Moderación de contenido visual: clasificar imágenes en categorías ImageNet para filtrar contenido no deseado en plataformas, aprovechando el tamaño reducido (26,6 MB) y la licencia permisiva.
- Etiquetado automático de datasets: preanotar grandes colecciones de imágenes con las 1.000 clases de ImageNet antes de una revisión humana, usando el modo multi o global4 para procesar lotes.
- Backbone para transfer learning: congelar las capas convolucionales y entrenar una cabeza específica para una tarea de dominio (detección de defectos, clasificación médica), siempre que se disponga de los pesos en un formato entrenable; el artefacto MXQ no es directamente ajustable.
- Verificación de integridad en pipelines de despliegue: el SHA-256 y los metadatos de compilación permiten validar que el binario desplegado coincide con el evaluado, útil en entornos regulados.
- Benchmarking de hardware: comparar throughput y precisión del ARIES-RB frente a otras plataformas usando una referencia CNN estándar y reproducible.
- Prototipado rápido de visión en el ecosistema Mobilint: al estar integrado en mblt-model-zoo, sirve como ejemplo de referencia para compilar otros modelos con qbcompiler.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| ImageNet-1K (val, 50.000 muestras) | Top-1 accuracy | 0,80536 |
| ImageNet-1K (val) | Retención top-1 vs. referencia | 99,609 % |

No se han publicado resultados de latencia, throughput ni consumo energético en la información disponible.

## Requisitos de hardware

- El artefacto MXQ está compilado exclusivamente para el acelerador ARIES-RB de Mobilint; no se ejecuta en GPU convencionales ni en CPU estándar sin el runtime qbruntime 1.6.0.
- VRAM estimada: no aplica (hardware dedicado, no GPU); el artefacto ocupa ~26,6 MB.
- GPU recomendadas: no disponible; el modelo no está pensado para A100, H100 ni RTX 4090.
- No cabe ni está soportado en GPU de consumo.
- Opciones de despliegue: qbruntime 1.6.0 en modo sync sobre ARIES-RB; integración vía mblt-vision-python y mblt-model-zoo (versiones > 2.12 para esta revisión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/ResNet50.tv2_in1k (MXQ) | ~25,6 M (no confirmado) | no aplica | 0,80536 | BSD-3-Clause | Solo ARIES-RB |
| timm/resnet50.tv2_in1k (modelo base) | ~25,6 M | no aplica | ~0,814 (referencia, no confirmado en la card) | BSD-3-Clause | PyTorch, amplia |
| ResNet-50 ImageNet-1K V1 (torchvision) | ~25,6 M | no aplica | ~0,761 (referencia pública) | BSD-3-Clause | PyTorch, amplia |

La comparación con alternativas como ViT-B/16 o ConvNeXt-T queda fuera del alcance de la información proporcionada; no se dispone de datos de esos modelos en esta ficha.

## Limitaciones y advertencias

- El modelo solo clasifica en las 1.000 clases de ImageNet; no generaliza a categorías arbitrarias sin ajuste.
- El artefacto MXQ es propietario y está atado al acelerador ARIES-RB: no es portable a GPU, CPU ni otros formatos sin recompilación.
- No es un modelo generativo: no produce texto, código ni razonamiento; cualquier expectativa en ese sentido es errónea.
- Riesgo de sesgos heredados de ImageNet (desequilibrio de clases, sesgos geográficos y culturales en las anotaciones).
- Puede fallar en imágenes fuera de distribución o con dominios visuales alejados de ImageNet (imágenes médicas, satelitales, industriales).
- La licencia BSD-3-Clause permite uso comercial, pero el modelo base timm/resnet50.tv2_in1k conserva su propia licencia; verificar compatibilidad.
- El repositorio incluye `best_result.json` con valores legacy; no deben usarse como referencia de rendimiento actual.
- Versiones de mblt-model-zoo ≤ 2.12 deben fijar una revisión anterior, ya que el directorio `aries/` fue eliminado.
- No se documentan métricas de calibración, robustez ante perturbaciones ni rendimiento en dominios distintos de ImageNet.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/ResNet50.tv2_in1k
- Modelo base: https://huggingface.co/timm/resnet50.tv2_in1k
- Repositorio de reproducción (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/ResNet50_IMAGENET1K_V2
- torchvision: https://github.com/pytorch/vision
