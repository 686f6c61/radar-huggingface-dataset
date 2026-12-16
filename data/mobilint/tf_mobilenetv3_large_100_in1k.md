# mobilint/tf_mobilenetv3_large_100_in1k

## Resumen

`tf_mobilenetv3_large_100_in1k` es una conversión y empaquetado del conocido clasificador de imágenes MobileNetV3-Large (variante `tf_mobilenetv3_large_100`) procedente del repositorio `timm` (PyTorch Image Models) de Hugging Face, publicado por el usuario `mobilint`. No es un modelo de lenguaje: es una red convolucional ligera para clasificación de imágenes en ImageNet-1k, compilada al formato propietario MXQv7 para su despliegue en el acelerador hardware Aries-RB de Mobilint.

El interés de esta ficha radica en que no se distribuye como checkpoint PyTorch estándar, sino como artefacto compilado de 6,95 MB con soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) y métricas verificadas en un release check formal: 74,44 % de top-1 accuracy sobre las 50 000 muestras de validación de ImageNet, con una retención del 98,58 % respecto al modelo de referencia.

Es relevante para desarrolladores que integren clasificación de imágenes en dispositivos edge con el SDK de Mobilint, o que necesiten una referencia reproducible de rendimiento de MobileNetV3-Large en hardware específico. Para uso general en CPU/GPU convencional, conviene acudir al checkpoint original de `timm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV3-Large (variante `tf_mobilenetv3_large_100`, familia MobileNet) |
| Parametros totales | no disponible (el artefacto compilado pesa 6 950 889 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato compilado MXQv7; modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (no aplica; salida son clases de ImageNet-1k) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado para Aries-RB); el upstream en `timm` usa safetensors/PyTorch |

## Arquitectura y entrenamiento

MobileNetV3-Large es una red convolucional diseñada para eficiencia en dispositivos móviles. Combina convoluciones separables en profundidad, bloques con atención squeeze-and-excitation (SE), activaciones h-swish y una búsqueda de arquitectura asistida por plataforma (NAS) para optimizar el coste computacional. La variante `tf_mobilenetv3_large_100` de `timm` corresponde a la implementación con factor de ancho 1,00 y pesos portados desde TensorFlow/Keras.

El entrenamiento upstream se realizó sobre ImageNet-1k (1 000 clases, ~1,28 M de imágenes de entrenamiento). La model card no detalla recetas de aumento de datos, número de épocas ni uso de destilación, aunque la familia MobileNetV3 original emplea habitualmente destilación desde un modelo profesor y regularización con h-swish. En esta publicación de Mobilint no hay información sobre fine-tuning adicional: el artefacto es una compilación del checkpoint de `timm` con verificación de release.

La innovación técnica de esta publicación no está en la arquitectura, sino en el pipeline de compilación: el modelo se exporta a MXQv7 y se valida en el acelerador Aries-RB con cuatro modos de ejecución (esquema de inferencia `all`), registrando hashes SHA-256 del artefacto y de las anotaciones del conjunto de evaluación para trazabilidad.

## Capacidades

- Clasificación de imágenes en las 1 000 clases de ImageNet-1k (top-1 de 74,44 % en validación).
- Inferencia de baja latencia orientada a edge mediante el acelerador Aries-RB de Mobilint.
- Cuatro modos de ejecución configurables (`single`, `multi`, `global4`, `global8`) que permiten ajustar el compromiso entre rendimiento y uso de recursos.
- Extracción de características intermedias (posible en la arquitectura MobileNetV3, aunque no documentada en esta model card).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo de razonamiento (thinking) ni de entrada multimodal más allá de la imagen RGB estándar.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con acelerador Aries-RB: el artefacto MXQv7 está compilado específicamente para este hardware, con modos `single`/`multi`/`global4`/`global8` para adaptar el consumo a la plataforma. Es el escenario principal de esta publicación.
- Filtrado previo en pipelines de visión: usar la salida top-k de ImageNet como etapa de descarte rápido antes de un modelo más pesado (detección, segmentación o un VLM), aprovechando los ~7 MB del artefacto.
- Clasificación de productos en retail o inventario: las clases de ImageNet cubren categorías genéricas de objetos; con un fine-tuning posterior sobre el backbone de MobileNetV3 se puede adaptar a catálogos específicos.
- Moderación de contenido visual básica: clasificación rápida de imágenes en servidores de bajo coste para marcar categorías sensibles antes de revisión humana.
- Benchmarking y validación de toolchains: el release check documentado (run `20261205T111608Z-e9937625`, toolchain `2ce0bc8a4676`) sirve como referencia reproducible para comparar versiones del compilador MXQv7.
- Prototipado de aplicaciones de visión en entornos con restricciones de memoria: el tamaño reducido del artefacto (6,95 MB) permite incluirlo en imágenes de contenedor pequeñas o firmware.
- Investigación en eficiencia de modelos: como punto de comparación cuantitativo (74,44 % top-1 con retención del 98,58 %) frente a otras variantes de MobileNet compiladas con el mismo pipeline.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy | 0,74438 (74,44 %) | ImageNet val, 50 000 muestras |
| Retención top-1 | 98,58 % | Respecto al checkpoint de referencia |
| Release check | 1.5.1 | Run `20261205T111608Z-e9937625` |
| Toolchain | `2ce0bc8a4676` | Compilación MXQv7 |
| SHA-256 del artefacto | `1e2966d3b04207b8d9a8018fb8de71bee547423ab63cd199e62d7f02c839b272` | 6 950 889 bytes |

No se han publicado resultados de benchmarks adicionales (top-5, latencia, throughput) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto está pensado para el acelerador Aries-RB de Mobilint, no para GPU convencional.
- GPU recomendadas: no aplica para el formato MXQv7; para el checkpoint original de `timm` (MobileNetV3-Large, ~5,4 M de parámetros) basta cualquier GPU consumer, incluso integrada.
- Cabe en GPU consumer: sí, en el caso del checkpoint upstream en PyTorch (peso en fp32 de ~22 MB; en fp16 ~11 MB). El artefacto MXQv7 requiere el runtime de Mobilint.
- Opciones de despliegue: SDK/runtime de Mobilint para Aries-RB (formato MXQv7); para el modelo upstream, PyTorch, ONNX Runtime, TensorFlow Lite y `timm` con exportación a TorchScript/ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tf_mobilenetv3_large_100_in1k` (esta ficha) | no disponible (~5,4 M en upstream) | no aplica | 74,44 % (release check MXQv7) | Apache-2.0 | Hugging Face, formato MXQv7 |
| `timm/tf_mobilenetv3_large_100.in1k` | ~5,4 M | no aplica | ~75,5 % (referencia upstream) | Apache-2.0 | Hugging Face, safetensors/PyTorch |
| MobileNetV3-Large (PyTorch Hub, `mobilenet_v3_large`) | ~5,5 M | no aplica | ~74,0 % | BSD-3-Clause | PyTorch Hub |
| EfficientNet-B0 | ~5,3 M | no aplica | ~77,1 % | Apache-2.0 | `timm`, PyTorch Hub |

La comparativa se basa en datos públicos de la familia MobileNetV3 y EfficientNet; los valores exactos del upstream pueden variar según la receta de evaluación. El artefacto de esta ficha pierde ~1 punto porcentual de top-1 respecto al checkpoint original, coherente con la retención del 98,58 % declarada.

## Limitaciones y advertencias

- El artefacto está compilado en formato propietario MXQv7 y depende del runtime de Mobilint; no es directamente cargable en PyTorch, ONNX Runtime ni llama.cpp.
- La evaluación se limita a ImageNet-1k; no hay datos sobre robustez ante dominios distintos (imágenes médicas, satelitales, baja iluminación, etc.).
- Riesgo de sesgo heredado del dataset ImageNet-1k: clases desequilibradas y sesgos de representación conocidos en la literatura.
- Riesgo de alucinación de clase: como todo clasificador, puede asignar etiquetas con alta confianza a imágenes fuera de distribución; se recomienda umbral de confianza y validación en el dominio de aplicación.
- Licencia Apache-2.0 declarada en la model card, pero la model card advierte de que los términos del dataset de entrenamiento (ImageNet-1k) no se registraron en el onboarding; conviene revisar los términos de ImageNet para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el artefacto no incluye información sobre cuantización, latencia ni throughput; la madurez de producción no está demostrada.
- No se especifican requisitos de versión del SDK de Mobilint ni compatibilidad con versiones futuras del acelerador Aries-RB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/tf_mobilenetv3_large_100_in1k
- Checkpoint upstream en `timm`: https://huggingface.co/timm/tf_mobilenetv3_large_100.in1k
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm` (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_mobilenetv3_large_100_in1k
- Paper de MobileNetV3 (referencia de la arquitectura): no disponible en la información proporcionada.
