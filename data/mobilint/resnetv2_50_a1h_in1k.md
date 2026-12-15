# mobilint/resnetv2_50_a1h_in1k

## Resumen

`mobilint/resnetv2_50_a1h_in1k` es una conversión y empaquetado del checkpoint ResNetV2-50 con el esquema de entrenamiento A1H de la librería `timm` (PyTorch Image Models), preparado por Mobilint para su ejecución en sus aceleradores Aries-RB. No es un modelo entrenado desde cero por Mobilint: se trata de un artefacto derivado del original `timm/resnetv2_50.a1h_in1k`, con pesos convertidos a formato MXQv7 y compilados para los modos de inferencia `single`, `multi`, `global4` y `global8`.

Su relevancia es práctica: proporciona una referencia de clasificación de imágenes en ImageNet-1k con una precisión top-1 verificada de 0,81316 sobre las 50.000 muestras de validación, y un tamaño de artefacto de 26.923.726 bytes (unos 25,7 MiB). Está pensado para despliegues en hardware de borde o aceleradores específicos donde el formato de pesos y el esquema de compilación importan más que la portabilidad genérica.

La ficha se centra en el artefacto tal como se publica: un clasificador de imágenes ResNetV2-50 de 50 capas con licencia Apache-2.0, sin capacidades de generación de texto, razonamiento ni tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNetV2-50 (red residual convolucional de 50 capas con preactivación, variante A1H de `timm`) |
| Parametros totales | no disponible (no se declara el recuento exacto en la información proporcionada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (formato MXQv7; modos de ejecución `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin interfaz lingüística) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado para Aries-RB); origen ONNX según las etiquetas del repositorio |
| Tamaño del artefacto | 26.923.726 bytes (aproximadamente 25,7 MiB) |
| SHA-256 | `3cdb1cb8ca8e8d9a83cc62e51f2f4fbbae1d312b5fd428c300ecd58feb607ac2` |
| Pipeline | image-classification |
| Librería | mobilint |
| Dataset de entrenamiento | ImageNet-1k (según la model card) |

## Arquitectura y entrenamiento

La arquitectura subyacente es ResNetV2-50, una red convolucional residual de 50 capas que emplea preactivación (batch normalization y ReLU antes de cada convolución) y conexiones de identidad. La variante A1H de `timm` se refiere a un esquema de aumento de datos, regularización y receta de entrenamiento concretos definidos en la librería PyTorch Image Models; el modelo original fue entrenado sobre ImageNet-1k, con 1.000 clases.

No se documenta en la información disponible el número de épocas, el presupuesto de tokens o muestras vistas, ni si hubo fases de ajuste adicionales. Tampoco se describe ninguna innovación técnica propia de Mobilint más allá de la conversión al formato MXQv7 y la compilación con el esquema de inferencia `all` para los modos `single`, `multi`, `global4` y `global8`. La verificación de release se realizó con la versión 1.5.1 de la herramienta, run `20261205T111608Z-ce279d55`, toolchain `2ce0bc8a4676`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de características visuales mediante las activaciones intermedias de la red (uso típico de un backbone convolucional, aunque no se documenta explícitamente en la ficha del repositorio).
- Inferencia compilada para los modos `single`, `multi`, `global4` y `global8` del acelerador Aries-RB.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, audio ni capacidades multilingües.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción sobre aceleradores Aries-RB: el artefacto MXQv7 está compilado para los modos `single`, `multi`, `global4` y `global8`, por lo que puede desplegarse directamente en ese hardware sin reconvertir pesos, con una precisión top-1 verificada de 0,81316 sobre ImageNet val.
- Etiquetado automático de catálogos de producto: clasificar fotografías en las 1.000 categorías de ImageNet como paso previo a un filtrado o enrutado por categoría en un pipeline de comercio electrónico.
- Moderación y triaje visual de bajo coste: usar el modelo como primera etapa para descartar o clasificar lotes de imágenes antes de enviar casos dudosos a un modelo mayor, aprovechando su tamaño reducido (unos 25,7 MiB).
- Extracción de características para búsqueda visual: emplear las activaciones del backbone ResNetV2-50 como embeddings para indexar imágenes y recuperar vecinos cercanos en un motor de búsqueda interno.
- Clasificación en dispositivos de borde: el tamaño del artefacto y la naturaleza convolucional del modelo permiten ejecutarlo en equipos con recursos limitados cuando el objetivo es clasificación cerrada en 1.000 clases.
- Validación de pipelines de conversión y compilación: servir como referencia reproducible (SHA-256 y run de release documentados) para comprobar que una toolchain de Mobilint produce resultados equivalentes tras la conversión a MXQv7.
- Detección de regresiones en modelos de visión: usar la precisión top-1 de 0,81316 y la retención del 99,91 % como línea base al evaluar cuantizaciones o cambios de toolchain.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,81316 | imagenet/val/all-50000 | 50.000 |
| ImageNet-1k | retención de top-1 accuracy | 99,91399012115106 % | imagenet/val/all-50000 | 50.000 |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible. No se proporcionan comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto ocupa 26.923.726 bytes (unos 25,7 MiB), por lo que el peso en memoria es reducido.
- GPU recomendadas: no disponible. El artefacto está compilado para el acelerador Aries-RB de Mobilint en formato MXQv7, no para GPU genéricas.
- Compatibilidad con GPU de consumo: no disponible. Al no publicarse pesos en safetensors ni GGUF, no se documenta su ejecución en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: librería `mobilint` con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/resnetv2_50_a1h_in1k | no disponible | no aplica (visión) | top-1 0,81316 en ImageNet-1k (50.000 muestras) | Apache-2.0 | Hugging Face, formato MXQv7 |
| timm/resnetv2_50.a1h_in1k | no disponible | no aplica (visión) | no disponible en la información proporcionada | Apache-2.0 (checkpoint) | Hugging Face, pesos PyTorch |
| Otras variantes ResNetV2-50 de timm | no disponible | no aplica (visión) | no disponible en la información proporcionada | Apache-2.0 | Hugging Face |

La comparación se limita al modelo original de `timm` del que deriva este artefacto; no se han proporcionado datos de rendimiento de alternativas concretas, por lo que no se incluyen cifras comparativas.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1.000 clases de ImageNet-1k: no reconoce categorías fuera de ese conjunto y no genera descripciones ni texto.
- Riesgo de alucinación en el sentido de clasificaciones erróneas: como todo clasificador, asignará una de las 1.000 clases incluso ante imágenes ambiguas, fuera de dominio o de baja calidad.
- Sesgos conocidos: no se documentan en la información disponible; los sesgos heredados de ImageNet-1k (desequilibrio de clases, sesgos demográficos y culturales del dataset) son aplicables al modelo original.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia upstream sigue siendo aplicable y que la publicación no concede derechos adicionales. No se registró un hallazgo sobre los términos del dataset de entrenamiento (ImageNet-1k).
- El artefacto está compilado para el acelerador Aries-RB en formato MXQv7; no se documenta portabilidad a GPU genéricas ni a otros runtimes.
- No se declaran idiomas soportados ni capacidades multilingües, al no ser un modelo lingüístico.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo se reporta como 0.0 GB pese a que el artefacto declarado ocupa unos 25,7 MiB; conviene verificar la integridad con el SHA-256 publicado.
- La fecha de creación y actualización del repositorio (2026-12-15) es posterior a la fecha del run de release (2026-12-05); no se explica en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/resnetv2_50_a1h_in1k
- Modelo original en Hugging Face: https://huggingface.co/timm/resnetv2_50.a1h_in1k
- Model card original (commit): https://huggingface.co/timm/resnetv2_50.a1h_in1k/blob/a9035ec8691ab8c6eb6035aa3930c37583bcee5b/README.md
- Repositorio PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnetv2_50_a1h_in1k
