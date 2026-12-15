# mobilint/convnext_pico_d1_in1k

## Resumen

`convnext_pico_d1_in1k` es un modelo de clasificación de imágenes basado en la arquitectura ConvNeXt en su variante "pico" (la más pequeña de la familia), publicado por Mobilint como artefacto compilado para su plataforma Aries-RB. No es un modelo entrenado por Mobilint: el checkpoint original procede de la librería `timm` (Hugging Face pytorch-image-models) y fue entrenado sobre ImageNet-1k con la receta estándar `d1_in1k`.

El modelo se distribuye en formato MXQv7, un formato de pesos compilado y cuantizado propio de la toolchain de Mobilint, junto con soporte para varios modos de ejecución (`single`, `multi`, `global4`, `global8`). El release check 1.5.1 reporta una precisión top-1 de 0,80288 sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,84 % respecto al modelo de referencia.

Es relevante para desarrolladores que despliegan clasificadores de imagen de baja latencia en hardware de borde o aceleradores dedicados de Mobilint, ya que ofrece un checkpoint compacto (10,2 MB) con licencia Apache-2.0 y métricas de evaluación trazables (hashes de anotaciones y listas de muestras).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (variante pico) |
| Parametros totales | no disponible (peso MXQ de 10.247.412 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imagen) |
| Tipos de cuantizacion | MXQv7 (formato compilado de Mobilint); no se detalla el esquema de cuantización |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado); checkpoint original en timm |

## Arquitectura y entrenamiento

ConvNeXt es una red convolucional pura (no transformer) que moderniza el diseño de ResNet incorporando decisiones inspiradas en transformers: kernels de convolución 7x7 con depthwise convolution, normalización LayerNorm en lugar de BatchNorm, activación GELU, menos capas de normalización y un esquema de aumento de canales por etapa. La variante `pico` es la de menor profundidad y anchura de la familia, pensada para dispositivos con presupuesto de cómputo reducido.

El entrenamiento del checkpoint original corresponde a la receta `d1_in1k` de `timm` sobre ImageNet-1k (1.000 clases). La model card no detalla el número de épocas, el optimizador, el esquema de data augmentation ni si hubo destilación. Mobilint no ha reentrenado el modelo: ha compilado el checkpoint a su formato MXQv7 y ha ejecutado una verificación de release (release check 1.5.1, run `20261205T111608Z-e0e9f5ff`, toolchain `2ce0bc8a4676`) sobre el conjunto de validación completo de ImageNet.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características visuales (el backbone ConvNeXt puede reutilizarse como extractor, aunque la model card solo documenta la tarea de clasificación).
- Ejecución en los modos `single`, `multi`, `global4` y `global8` de la plataforma Aries-RB de Mobilint.
- Inferencia compilada en formato MXQv7, orientada a despliegue en hardware de Mobilint.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen puro.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el checkpoint ocupa 10,2 MB en MXQv7 y está compilado para el acelerador Aries-RB, lo que permite ejecutar inferencia local en cámaras o sensores sin depender de la nube.
- Filtrado previo en pipelines de visión: usar el modelo como primera etapa para descartar o etiquetar imágenes antes de pasar a un modelo mayor (detección, segmentación o un VLM), reduciendo el coste computacional aguas abajo.
- Control de calidad en líneas de producción: clasificar imágenes de producto en categorías conocidas (si se reentrena la cabeza sobre las clases del dominio) con latencia baja gracias al tamaño reducido de la red.
- Moderación de contenido básica: clasificar imágenes entrantes en categorías amplias de ImageNet como paso preliminar de un sistema de moderación, combinado con reglas o un segundo clasificador específico.
- Prototipado y validación de hardware: servir como modelo de referencia para verificar el correcto funcionamiento de la toolchain de Mobilint y de los modos `single`/`multi`/`global4`/`global8` antes de desplegar modelos mayores.
- Benchmark de cuantización y compilación: comparar la precisión top-1 del artefacto MXQv7 (0,80288) frente al checkpoint original de timm para medir la pérdida introducida por la compilación y cuantización (retención del 99,84 %).
- Clasificación de imágenes satelitales o de teledetección tras fine-tuning: el backbone ConvNeXt pico es lo bastante pequeño para reentrenarse con presupuestos modestos y desplegarse en campo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,80288 | val, 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-e0e9f5ff` |
| ImageNet-1k | Retención top-1 | 99,838 % | val, 50.000 muestras | Respecto al modelo de referencia |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 pesa 10,2 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer moderna (menos de 1 GB de memoria en la práctica, incluyendo buffers de activación).
- GPU recomendadas: el artefacto está compilado para la plataforma Aries-RB de Mobilint; no se documenta soporte para GPU NVIDIA/AMD en esta model card.
- Cabe en GPU consumer: sí, por tamaño (10,2 MB de pesos), siempre que se use el checkpoint original de timm en PyTorch o una exportación ONNX; el formato MXQv7 requiere la toolchain de Mobilint.
- Opciones de despliegue: toolchain de Mobilint (formato MXQv7, modos `single`, `multi`, `global4`, `global8`); el checkpoint original de timm puede ejecutarse con PyTorch o exportarse a ONNX (la etiqueta `onnx` aparece en los tags del repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| convnext_pico_d1_in1k (este) | no disponible (10,2 MB en MXQv7) | no aplica | 0,80288 | Apache-2.0 | Hugging Face (mobilint) |
| ConvNeXt pico original (timm) | ~9 M (referencia de la familia) | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |
| Otros clasificadores compactos (p. ej. MobileNetV3, EfficientNet-B0) | no disponible | no aplica | no disponible | variable | Hugging Face / timm |

No se dispone de datos comparativos verificados en la información proporcionada para completar la comparativa con cifras de rendimiento de los modelos alternativos.

## Limitaciones y advertencias

- El modelo solo clasifica en las 1.000 clases de ImageNet-1k; no es un modelo generativo ni un VLM, y no admite prompts de texto.
- Riesgo de alucinación en el sentido de falsos positivos de clasificación: como todo clasificador cerrado, asignará una de las 1.000 clases aunque la imagen no pertenezca a ninguna, con confianza potencialmente alta.
- Sesgos heredados del conjunto de entrenamiento ImageNet-1k (sesgos de representación por clase, geográficos y culturales); la model card no documenta análisis de sesgo.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia del código de timm sigue siendo aplicable y que la publicación no concede derechos adicionales; no se registraron términos del dataset de entrenamiento en el onboarding.
- El formato MXQv7 está atado a la toolchain y al hardware de Mobilint; fuera de esa plataforma habrá que usar el checkpoint original de timm o una exportación ONNX.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta planificar despliegues en producción sin pruebas propias.
- La fecha de creación del repositorio (2026-12-15) y el número de descargas y likes (0) indican que es un artefacto recién publicado y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/convnext_pico_d1_in1k
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/convnext_pico_d1_in1k
- Checkpoint original en timm: https://huggingface.co/timm/convnext_pico.d1_in1k/blob/0d879cb0cfd9b851a13f007d3ed170dd049f1476/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
