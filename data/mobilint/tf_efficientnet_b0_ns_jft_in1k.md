# mobilint/tf_efficientnet_b0_ns_jft_in1k

## Resumen

`mobilint/tf_efficientnet_b0_ns_jft_in1k` es una conversión al formato MXQv7 del conocido clasificador de imágenes EfficientNet-B0 con pesos Noisy Student (NS) preentrenados en ImageNet-1k y JFT-300M, originalmente publicado por el equipo de `timm` (Hugging Face) y redistribuido por Mobilint para su toolchain de compilación e inferencia en aceleradores propios (referencia `aries-rb`). El modelo resuelve el problema de clasificación de imágenes en 1.000 clases de ImageNet con un coste computacional muy bajo, lo que lo convierte en una opción adecuada para despliegues en el borde.

La relevancia de esta ficha concreta reside en que no es el checkpoint original de PyTorch, sino un artefacto empaquetado en MXQv7 (7.272.093 bytes, SHA-256 `ac98bb38...`) validado con la release check 1.5.1 del toolchain de Mobilint, que reporta una precisión top-1 de 0,77838 sobre las 50.000 imágenes de validación de ImageNet y una retención del 98,96 % respecto al modelo de referencia. La arquitectura es una CNN EfficientNet-B0 estándar (bloques MBConv con Squeeze-and-Excitation), con aproximadamente 5,3 millones de parámetros y una entrada de 224×224 píxeles.

El modelo se publica bajo licencia Apache-2.0 declarada en la model card, con la salvedad de que los datos de entrenamiento incluyen JFT-300M, un dataset interno de Google no público cuyos términos no constan registrados en el onboarding.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN con bloques MBConv y Squeeze-and-Excitation) |
| Parametros totales | Aproximadamente 5,3 M (EfficientNet-B0 estándar; no se indica cifra exacta en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 224×224) |
| Tipos de cuantizacion | No disponible (artefacto MXQv7 precompilado; modos soportados: `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | No disponible (clasificación de imágenes; etiquetas de ImageNet en inglés) |
| Licencia | Apache-2.0 (declarada en la model card; código timm Apache-2.0) |
| Formato de pesos | MXQv7 (7.272.093 bytes); checkpoint original en PyTorch/timm |

## Arquitectura y entrenamiento

EfficientNet-B0 es una red convolucional diseñada mediante búsqueda de arquitectura con escalado compuesto, que equilibra profundidad, anchura y resolución de entrada. Utiliza bloques MBConv con conexiones residuales, convoluciones separables en profundidad y módulos de Squeeze-and-Excitation. La variante `ns_jft_in1k` corresponde al procedimiento Noisy Student: primero se entrena en ImageNet-1k, después se genera un conjunto de pseudoetiquetas sobre JFT-300M (300 millones de imágenes sin etiquetar, internas de Google) y se reentrena el modelo con esas etiquetas añadiendo ruido (dropout, data augmentation) como regularización.

El artefacto publicado por Mobilint no incluye el checkpoint de entrenamiento en PyTorch, sino el grafo compilado en MXQv7 para su toolchain (release 1.5.1, run `20261205T111608Z-87bac3fc`, toolchain hash `2ce0bc8a4676`). El proceso de compilación admite los modos `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de ejecución en el acelerador. No se documentan en la información disponible detalles adicionales sobre el pipeline de cuantización, calibración o precisión numérica empleada en la conversión.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de características visuales de bajo nivel y alto nivel (útil como backbone congelado o fine-tuning).
- Inferencia de baja latencia y bajo consumo en aceleradores compatibles con el toolchain de Mobilint.
- Ejecución en varios modos de compilación (`single`, `multi`, `global4`, `global8`) según el esquema de paralelismo o batch del acelerador.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un clasificador de imágenes.
- No dispone de modo de visión generativo ni de salida en lenguaje natural; la salida es un vector de probabilidades sobre clases.

## Casos de uso

- Moderación de contenido visual en pipelines de subida: el modelo clasifica cada imagen en una de las 1.000 categorías de ImageNet con una top-1 de 0,778, lo que permite filtrar categorías sensibles antes de almacenar o publicar.
- Etiquetado automático de catálogos de producto: para inventarios de comercio electrónico, el clasificador asigna categorías gruesas (animales, vehículos, muebles, alimentos) y sirve como primera pasada antes de un etiquetado humano.
- Detección de escenas en sistemas de videovigilancia: al ejecutarse en hardware de borde con el toolchain de Mobilint, permite clasificar fotogramas a bajo coste y disparar alertas por categoría.
- Backbone para fine-tuning en tareas verticales: con 5,3 M de parámetros, se puede reentrenar sobre datasets propios (defectos industriales, especies de plantas, tipos de documento) con requisitos de GPU muy modestos.
- Clasificación en dispositivos empotrados: el tamaño del artefacto MXQv7 (7,27 MB) y el perfil de EfficientNet-B0 lo hacen apto para NPU/SoC con memoria limitada.
- Filtrado previo en pipelines de visión más complejos: como etapa de enrutamiento, decide qué imágenes requieren un modelo mayor (detección, segmentación, VLM) y cuáles se resuelven con la etiqueta gruesa.
- Indexación y búsqueda visual: las características extraídas por el backbone sirven para construir índices vectoriales y recuperar imágenes similares por vecindad.

## Benchmarks y rendimiento

El único dato de benchmark publicado en la información disponible es la evaluación de la release check 1.5.1 sobre el conjunto de validación de ImageNet (50.000 muestras):

| Metrica | Valor |
|---|---|
| Top-1 accuracy (ImageNet, 50.000 muestras) | 0,77838 |
| Retencion respecto al modelo de referencia | 98,96 % |
| Protocolo | imagenet/imagenet-top1@1 |
| Release check | 1.5.1 (run 20261205T111608Z-87bac3fc) |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas oficiales con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del artefacto (7,27 MB) y los 5,3 M de parámetros, el modelo cabe holgadamente en cualquier GPU consumer, con huella de memoria del orden de decenas de MB incluyendo buffers de activación.
- GPU recomendadas: no se especifican en la información disponible. El artefacto está orientado al acelerador `aries-rb` de Mobilint; para ejecución en GPU estándar sería necesario usar el checkpoint original de `timm` en PyTorch.
- Cabe en GPU consumer: sí, cualquier GPU con al menos 1-2 GB de VRAM es suficiente para el checkpoint original; para el artefacto MXQv7 se requiere hardware compatible con el toolchain de Mobilint.
- Opciones de despliegue: toolchain de Mobilint (formato MXQv7, modos `single`, `multi`, `global4`, `global8`); para el checkpoint original, `timm` en PyTorch, exportación a ONNX o TorchScript, y ejecución en ONNX Runtime, TensorRT o similares.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/tf_efficientnet_b0_ns_jft_in1k` (MXQv7) | ~5,3 M | Imagen 224×224 | 0,77838 (medido en release check) | Apache-2.0 | Hugging Face (Mobilint) |
| `timm/tf_efficientnet_b0.ns_jft_in1k` (original) | ~5,3 M | Imagen 224×224 | No disponible en la información | Apache-2.0 (declarada) | Hugging Face (timm) |
| EfficientNet-B0 (ImageNet-1k, sin Noisy Student) | ~5,3 M | Imagen 224×224 | No disponible en la información | Apache-2.0 | timm / torchvision |
| ResNet-50 | ~25,6 M | Imagen 224×224 | No disponible en la información | BSD-3 / Apache-2.0 según distribución | torchvision, timm |

La comparativa se limita a la arquitectura y al dato medido de este artefacto; no se dispone de cifras verificadas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está compilado en MXQv7 para el toolchain de Mobilint y el acelerador `aries-rb`; no es directamente ejecutable en PyTorch, ONNX Runtime o llama.cpp sin pasar por dicho toolchain o por el checkpoint original.
- La model card no documenta el proceso de cuantización ni la precisión numérica del artefacto MXQv7; la retención del 98,96 % sugiere una degradación pequeña, pero no se detalla por capa.
- Los datos de entrenamiento incluyen JFT-300M, un dataset interno de Google no público; los términos de uso de ese dataset no constan registrados, lo que puede afectar a la trazabilidad legal en despliegues comerciales.
- Sesgos conocidos: los heredados de ImageNet-1k y JFT-300M (sesgo de representación geográfica, de género en categorías de personas y de objetos culturalmente específicos); no se documentan análisis de sesgo en la información disponible.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en clases visualmente próximas y de confianza mal calibrada.
- Limitaciones de idioma: las etiquetas de salida son las 1.000 clases de ImageNet en inglés; no hay soporte multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la procedencia de JFT-300M introduce una caveat que conviene revisar antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es 0.0 GB, lo que sugiere que el artefacto puede no estar subido o que los metadatos no reflejan el contenido real.
- No se documentan métricas de robustez ante corrupción, adversariales ni dominio fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientnet_b0_ns_jft_in1k
- Checkpoint original (timm): https://huggingface.co/timm/tf_efficientnet_b0.ns_jft_in1k/blob/625afb926af7ee851c12bdfef4520d7b2ba679d5/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_efficientnet_b0_ns_jft_in1k
