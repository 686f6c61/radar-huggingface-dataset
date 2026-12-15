# mobilint/efficientnetv2_rw_t_ra2_in1k

## Resumen

`mobilint/efficientnetv2_rw_t_ra2_in1k` es una conversión y validación del conocido clasificador de imágenes EfficientNetV2 (variante `rw_t`, es decir, EfficientNetV2-S con arquitectura de repetición ponderada) originalmente publicado por `timm` (Ross Wightman) bajo el identificador `timm/efficientnetv2_rw_t.ra2_in1k`. El modelo se ha entrenado sobre ImageNet-1k con la receta de aumento de datos `ra2` (RandAugment 2) y procede de la familia de modelos de visión de `pytorch-image-models`.

El repositorio lo publica la empresa surcoreana Mobilint como parte de su archivo de modelos validados (`mblt-model-arxiv`) para su cadena de herramientas de compilación, que produce artefactos en formato MXQ (versión 7) orientados a aceleradores de inferencia. No se trata de un modelo nuevo: es un checkpoint de clasificación de imágenes reempaquetado para su uso en el stack de Mobilint, con verificación de licencia y una evaluación reproducible sobre las 50.000 muestras de validación de ImageNet.

Su relevancia práctica radica en que ofrece una alternativa de clasificación de imágenes de bajo coste computacional (unos 19,5 MB de artefacto MXQ, aproximadamente 9,1 millones de parámetros en el modelo original) con una precisión top-1 verificada del 82,098 % en ImageNet, y con licencia Apache-2.0 que permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2 (variante `rw_t`, convolucional con bloques Fused-MBConv y MBConv, atención SE) |
| Parametros totales | 9,1 millones (modelo base `timm/efficientnetv2_rw_t.ra2_in1k`); no disponible en la ficha de Mobilint |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen típica 288×288 en la receta de entrenamiento) |
| Tipos de cuantizacion | no disponible explícitamente; el artefacto MXQ puede compilarse en modos `single`, `multi`, `global4` y `global8` (esquemas de cuantización/ejecución del toolchain) |
| Idiomas soportados | no disponible (no aplica; clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQ (versión 7), 19.539.255 bytes; SHA-256 `cd4fdd77c4194f0d5e68273e75c48f38727558b43f65663a5c0430d3e9c49fb1` |

## Arquitectura y entrenamiento

EfficientNetV2 `rw_t` es una red convolucional de la familia EfficientNetV2 que combina bloques Fused-MBConv (convolución 3×3 fusionada con la proyección de expansión) en las etapas iniciales y bloques MBConv con atención de excitación por canal (squeeze-and-excitation) en las etapas más profundas. La variante `rw_t` (repeated weighted) es una reformulación de EfficientNetV2-S con un número reducido de parámetros (aproximadamente 9,1 M) y un coste de inferencia bajo, pensada para dispositivos con recursos limitados. La entrada estándar en la receta `ra2_in1k` es de 288×288 píxeles con normalización ImageNet.

El entrenamiento se realizó sobre ImageNet-1k (1.000 clases, ~1,28 millones de imágenes de entrenamiento) aplicando la receta `ra2` (RandAugment con dos transformaciones por imagen), típica de los modelos de `timm`. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo esperable en un clasificador de imágenes. La innovación destacable de esta publicación concreta no es arquitectónica, sino de despliegue: Mobilint ha compilado el checkpoint a su formato MXQv7 y ha verificado la retención de precisión tras la compilación (99,70 % de retención de top-1 frente al modelo de referencia).

## Capacidades

- Clasificación de imágenes en 1.000 categorías de ImageNet-1k (single-label).
- Extracción de características visuales intermedias (las capas convolucionales pueden usarse como backbone para tareas downstream como detección, segmentación o clasificación fine-tuned).
- Inferencia de baja latencia sobre hardware compatible con el toolchain de Mobilint (`aries-rb`), con modos de ejecución `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo "thinking", visión generativa, audio ni otras capacidades multimodales más allá de la clasificación de imágenes.

## Casos de uso

- Moderación de contenido visual en plataformas: clasificación rápida de imágenes subidas por usuarios en categorías predefinidas (por ejemplo, detección de contenido no apto si se reentrena la última capa sobre un dataset propio), aprovechando el bajo coste (9,1 M de parámetros) para filtrar en el borde.
- Etiquetado automático de catálogos de producto: asignación de categorías ImageNet a fotografías de inventario en pipelines de e-commerce, con inferencia en CPU o acelerador de bajo consumo.
- Clasificación en dispositivos de borde (edge): el tamaño del artefacto MXQ (19,5 MB) y la arquitectura EfficientNetV2 permiten ejecutar el modelo en hardware embebido de Mobilint (`aries-rb`) para tareas de visión en cámara, con modos `global4`/`global8` para ajustar precisión y rendimiento.
- Backbone para transfer learning: congelar las capas convolucionales y reentrenar la cabeza de clasificación sobre un dataset específico (por ejemplo, defectos de fabricación o especies de plantas), partiendo de un modelo preentrenado en ImageNet con precisión verificada del 82,1 % top-1.
- Filtrado previo en pipelines de visión por computador: usar el modelo como primera etapa para descartar imágenes irrelevantes antes de pasar a modelos más pesados (detección, segmentación o VLM), reduciendo el coste computacional total.
- Verificación de pipelines de compilación: sirve como caso de referencia para validar la cadena de herramientas de Mobilint (release check 1.5.1, toolchain `2ce0bc8a4676`), comparando la precisión del modelo compilado con la del checkpoint original de `timm`.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,82098 (82,10 %) | Evaluación del release check 1.5.1, run `20261205T111608Z-1a189cfc` |
| Retención tras compilación MXQ | Top-1 retention | 99,70 % | Frente al modelo de referencia `timm` |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible. Los datos de precisión corresponden al artefacto compilado en formato MXQv7, no necesariamente al checkpoint original de `timm`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Por el tamaño del modelo (9,1 M de parámetros, artefacto MXQ de 19,5 MB), la huella de memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican en la ficha. El modelo está orientado al acelerador `aries-rb` de Mobilint; en GPUs convencionales puede ejecutarse a través del checkpoint original de `timm` (PyTorch) o mediante exportación a ONNX.
- Compatibilidad con GPU consumer: sí, por tamaño (9,1 M de parámetros) es apto para cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso CPU.
- Opciones de despliegue: toolchain de Mobilint con formato MXQv7 (modos `single`, `multi`, `global4`, `global8`); para el checkpoint original, PyTorch/`timm`, exportación a ONNX y, previsiblemente, ONNX Runtime. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/efficientnetv2_rw_t_ra2_in1k` (este) | ~9,1 M (base `timm`) | 288×288 | 82,10 % (verificado en MXQ) | Apache-2.0 | Hugging Face (Mobilint) y `timm` |
| `timm/efficientnetv2_rw_t.ra2_in1k` | ~9,1 M | 288×288 | no disponible en la ficha (referencia del anterior) | Apache-2.0 | Hugging Face (`timm`) |
| EfficientNetV2-S (`timm`) | ~21,5 M | 384×384 | no disponible en la ficha | Apache-2.0 | Hugging Face (`timm`) |
| EfficientNet-B0 (`timm`) | ~5,3 M | 224×224 | no disponible en la ficha | Apache-2.0 | Hugging Face (`timm`) |

La comparativa se limita a modelos de la misma familia y categoría (clasificadores convolucionales ligeros para ImageNet-1k). No se dispone de cifras de precisión verificadas de los modelos alternativos en la información proporcionada, por lo que no se incluyen valores que no estén respaldados por la ficha.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado únicamente sobre ImageNet-1k, hereda los sesgos de ese dataset (predominio de categorías de objetos occidentales, representación desigual de clases y posibles sesgos demográficos en categorías de personas). No se documenta ningún análisis de sesgo en la ficha.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en imágenes fuera de distribución o con clases no representadas en ImageNet-1k (el modelo forzará una de las 1.000 clases).
- Limitaciones de contexto o idioma: no aplica idioma; la entrada es una imagen de tamaño fijo (288×288 en la receta `ra2_in1k`). Imágenes con resoluciones muy distintas requerirán redimensionado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y sin garantías. La ficha advierte de que la licencia del código de `timm` (Apache-2.0) sigue siendo aplicable y que la publicación no concede derechos adicionales. No se registraron términos específicos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene verificar antes de un uso comercial a gran escala.
- Caveats para producción: el artefacto está en formato MXQv7 y depende del toolchain de Mobilint; para otros entornos hay que usar el checkpoint original de `timm`. La precisión reportada (82,10 %) corresponde al modelo compilado, con una retención del 99,70 % frente a la referencia. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mobilint/efficientnetv2_rw_t_ra2_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/efficientnetv2_rw_t.ra2_in1k/tree/da18289a19c30d0a63910aefbdbc4569e2988221
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm` (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/efficientnetv2_rw_t_ra2_in1k
