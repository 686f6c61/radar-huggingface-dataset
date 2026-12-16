# mobilint/tf_efficientnet_b5_ns_jft_in1k

## Resumen

`mobilint/tf_efficientnet_b5_ns_jft_in1k` es una conversión al formato MXQv7 del modelo de clasificación de imágenes `tf_efficientnet_b5.ns_jft_in1k` de la librería timm (PyTorch Image Models), publicada por Mobilint para su despliegue en aceleradores propietarios de la familia Aries-RB. Se trata de un EfficientNet-B5 preentrenado con normalización de canales ("NS", Normalized Stem) y ajuste fino conjunto sobre ImageNet-1k y datos JFT ("jft_in1k"), orientado a clasificación de imágenes en 1.000 clases.

El modelo no es un modelo de lenguaje ni un modelo generativo: es un clasificador convolucional puro, por lo que su interés para desarrolladores e investigadores se limita a pipelines de visión por computador. Su relevancia radica en que Mobilint publica los artefactos compilados y los resultados de verificación de release (precisión top-1 de 0,85782 sobre las 50.000 imágenes de validación de ImageNet), lo que permite evaluar la fidelidad de la conversión frente al checkpoint original de timm.

La ficha se basa exclusivamente en la información de la model card y los metadatos de Hugging Face; cualquier dato no presente en esas fuentes se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B5 (CNN con compound scaling, normalización de canales en el stem) |
| Parametros totales | no disponible (el checkpoint convertido ocupa 38.730.438 bytes en MXQv7) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto publicado está en formato MXQv7 con modos `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto principal en `aries-rb/`); el checkpoint original de timm está en formato PyTorch |

## Arquitectura y entrenamiento

EfficientNet-B5 es una red convolucional que escala de forma compuesta profundidad, anchura y resolución de entrada a partir de la arquitectura base EfficientNet. La variante `ns` incorpora normalización de canales en el stem (una capa de normalización aplicada sobre los canales de la primera convolución), una modificación introducida en timm que mejora la estabilidad y la transferencia del entrenamiento. El sufijo `jft_in1k` indica que el checkpoint se ha ajustado fino sobre ImageNet-1k partiendo de un preentrenamiento en JFT-300M, lo que suele aportar ganancias de precisión frente al entrenamiento solo en ImageNet.

La model card no detalla el número de tokens, épocas, composición del dataset ni si hubo técnicas de regularización específicas más allá de la referencia a `imagenet-1k` como dato de entrenamiento declarado. Tampoco se documenta el proceso de conversión a MXQv7 ni las transformaciones de calibración aplicadas por Mobilint. El resultado de la verificación de release 1.5.1 (ejecución `20261205T111608Z-7bd7dd4e`, toolchain `2ce0bc8a4676`) reporta una precisión top-1 de 0,85782 sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,66 % respecto al modelo de referencia.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características visuales (representaciones intermedias) para tareas downstream como detección, segmentación o recuperación, aunque no se documenta explícitamente en la model card.
- Inferencia en los modos `single`, `multi`, `global4` y `global8` del runtime de Mobilint para el acelerador Aries-RB.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo "thinking", visión generativa ni audio.

## Casos de uso

- Clasificación automática de imágenes en producción: el modelo puede etiquetar imágenes en 1.000 categorías con una precisión top-1 de 0,85782 en ImageNet, adecuado para filtrado de contenido, moderación o etiquetado masivo en pipelines batch.
- Búsqueda visual y recuperación por similitud: las características extraídas de las capas intermedias pueden indexarse para motores de búsqueda de imágenes o sistemas de recomendación visual.
- Control de calidad industrial: clasificación de defectos o categorías de producto en líneas de fabricación, aprovechando el despliegue en aceleradores Aries-RB para inferencia de baja latencia en el borde.
- Preprocesado para sistemas de visión más complejos: uso como backbone congelado o fine-tuneado en tareas de detección o segmentación donde se necesite un extractor de características robusto y ligero.
- Monitorización de flotas o infraestructuras: clasificación de imágenes de cámaras en escenarios de tráfico, obras o vigilancia, con despliegue en dispositivos con acelerador dedicado.
- Investigación en eficiencia de modelos: comparación de la fidelidad de la conversión MXQv7 frente al checkpoint original de timm, útil para estudiar el impacto de la cuantización en modelos convolucionales.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Conjunto |
|---|---|---|---|
| ImageNet-1k (validación) | Top-1 accuracy | 0,85782 | 50.000 muestras |
| Retención frente a referencia | Top-1 retention | 99,66 % | 50.000 muestras |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el artefacto MXQv7 ocupa aproximadamente 38,7 MB, por lo que la huella en memoria es reducida.
- GPU recomendadas: el despliegue está orientado al acelerador Aries-RB de Mobilint; no se documentan requisitos para GPU convencionales (A100, H100, RTX 4090).
- Compatibilidad con GPU de consumo: no disponible; al tratarse de un formato MXQv7 propietario, no es directamente ejecutable en CUDA sin conversión.
- Opciones de despliegue: runtime de Mobilint con soporte para los modos `single`, `multi`, `global4` y `global8`; para el checkpoint original de timm puede usarse PyTorch o exportarse a ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/tf_efficientnet_b5_ns_jft_in1k | no disponible (38,7 MB en MXQv7) | no aplica | Top-1 0,85782 en ImageNet-1k | Apache-2.0 | Hugging Face (Mobilint) |
| timm/tf_efficientnet_b5.ns_jft_in1k | no disponible en la información | no aplica | no disponible en la información | Apache-2.0 | Hugging Face (timm) |
| EfficientNet-B5 estándar (sin NS ni JFT) | no disponible en la información | no aplica | no disponible en la información | Apache-2.0 | timm / TensorFlow Hub |

La comparativa se limita a las variantes de la misma familia; no se dispone de datos de rendimiento de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no admite entradas de texto, audio ni vídeo, ni tareas generativas.
- El artefacto publicado está en formato MXQv7, propietario de Mobilint, y requiere el runtime y el acelerador Aries-RB para su ejecución; no es portable a otros backends sin conversión.
- Los sesgos del modelo heredan los del dataset ImageNet-1k y del preentrenamiento JFT-300M, con posibles desequilibrios por clase y sesgos demográficos no cuantificados en la model card.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en clases visualmente similares; no se documentan umbrales de confianza ni calibración.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la publicación no otorga derechos adicionales sobre el checkpoint original de timm y que los términos del dataset de entrenamiento (ImageNet-1k) no quedaron registrados en el onboarding.
- No se documentan limitaciones de resolución de entrada, preprocesado requerido ni normalización esperada; el desarrollador debe consultar la configuración de timm para el modelo original.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientnet_b5_ns_jft_in1k
- Checkpoint original en timm: https://huggingface.co/timm/tf_efficientnet_b5.ns_jft_in1k/tree/8c0c5004702fa3dca6eeea777700cecef4fb66be
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el repositorio de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_efficientnet_b5_ns_jft_in1k
