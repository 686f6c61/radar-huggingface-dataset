# mobilint/inception_next_small_sail_in1k

## Resumen

InceptionNeXt Small (variante SAIL, entrenada en ImageNet-1k) es un modelo de clasificación de imágenes de tipo red neuronal convolucional moderna, originalmente publicado en la librería `timm` (PyTorch Image Models) de Hugging Face. Esta ficha concreta corresponde a la conversión y empaquetado realizado por Mobilint para su runtime `aries-rb`, en formato MXQ (MXQv7), orientado a despliegue en hardware de aceleración propietario.

El modelo resuelve la tarea de clasificación de imágenes en 1.000 clases (ImageNet-1k) con un equilibrio entre precisión y coste computacional: la arquitectura InceptionNeXt sustituye las convoluciones grandes por convoluciones separables en profundidad con estructura Inception (bloques Inception Depthwise Convolution), lo que reduce el coste de acceso a memoria respecto a ConvNeXt manteniendo precisión competitiva. La versión `sail_in1k` corresponde al entrenamiento con receta SAIL (procedimiento de aumento de datos y regularización de timm) sobre ImageNet-1k.

Es relevante para desarrolladores que necesiten un clasificador de imágenes ligero, con licencia Apache-2.0 y ya compilado para el runtime de Mobilint (con modos de ejecución `single`, `multi`, `global4` y `global8`), con una precisión top-1 verificada de 0,83292 sobre las 50.000 imágenes de validación de ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | InceptionNeXt (CNN con Inception Depthwise Convolution), variante Small |
| Parametros totales | no disponible (peso MXQ de 56.681.082 bytes, ~56,7 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imagen) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario de Mobilint) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQ (MXQv7); origen timm en PyTorch |
| Entrada | Imagen (clasificación ImageNet-1k, 1.000 clases) |
| Dataset de entrenamiento | ImageNet-1k |
| Modos soportados en runtime | single, multi, global4, global8 |
| SHA-256 del artefacto | 9492dbc432cd6fea2cfbe2bea0160abed40855f36b6b9107624003f5b364c52a |

## Arquitectura y entrenamiento

InceptionNeXt es una familia de redes convolucionales propuesta como alternativa a ConvNeXt. Su bloque principal, Inception Depthwise Convolution, descompone una convolución depthwise de kernel grande (por ejemplo 7×7) en un conjunto de convoluciones depthwise paralelas de kernels más pequeños en forma de cruz (1×7, 7×1 y 1×1), inspiradas en Inception. Esto reduce el coste de acceso a memoria y mantiene el campo receptivo efectivo, lo que se traduce en mejor rendimiento por FLOP que ConvNeXt en varios tamaños. La variante Small es la de menor tamaño de la familia.

El entrenamiento se realizó sobre ImageNet-1k (1.000 clases) siguiendo la receta SAIL de `timm`, que combina aumentos de datos (RandAugment, Mixup/CutMix, Random Erasing) con regularización (label smoothing, stochastic depth, weight decay) y optimizador AdamW con schedule coseno. No se dispone de información sobre número exacto de épocas, tokens de entrenamiento (no aplica) ni sobre fases de ajuste adicionales en la información proporcionada.

La conversión a MXQv7 la realiza el toolchain de Mobilint (release check 1.5.1, toolchain hash `2ce0bc8a4676`, run `20261205T111608Z-79466156`), con esquema de inferencia `all` y soporte de los modos `single`, `multi`, `global4` y `global8` en el runtime `aries-rb`.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características visuales (representaciones intermedias) para tareas downstream como detección, segmentación o recuperación, si se accede a las capas internas.
- Inferencia en runtime propietario de Mobilint (`aries-rb`) con cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente de visión).
- No dispone de modo "thinking", visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en producción con hardware de aceleración Mobilint: el modelo se carga en el runtime `aries-rb` y devuelve la etiqueta ImageNet más probable; es adecuado por su tamaño reducido (~56,7 MB en MXQ) y su precisión top-1 de 0,83292.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes entrantes en pipelines de subida para detectar categorías sensibles antes de un análisis más profundo.
- Etiquetado automático de catálogos de producto: asignación de categorías ImageNet a imágenes de inventario en procesos de onboarding de e-commerce, con revisión humana en los casos de baja confianza.
- Extracción de características para búsqueda visual: usar las representaciones intermedias del backbone como embedding para recuperación de imágenes similares en un índice vectorial.
- Backbone para fine-tuning en tareas específicas de dominio: al ser Apache-2.0 y estar disponible en `timm`, se puede reentrenar la cabeza de clasificación sobre un dataset propio y volver a compilar a MXQ con el toolchain de Mobilint.
- Clasificación en el borde (edge) con aceleradores Mobilint: el tamaño del artefacto y los modos `global4`/`global8` permiten ejecutar el modelo en dispositivos con memoria limitada, por ejemplo cámaras industriales o sistemas de inspección.
- Benchmarking y validación de toolchain: el modelo sirve como referencia reproducible (SHA-256 y run ID documentados) para verificar la corrección de compilaciones MXQ en nuevas versiones del toolchain.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,83292 | Release check 1.5.1, run 20261205T111608Z-79466156 |
| ImageNet-1k | Retención top-1 tras compilación | 99,6459 % | Respecto al modelo de referencia |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El artefacto MXQ ocupa 56.681.082 bytes (~56,7 MB), por lo que el peso en memoria es reducido; el consumo adicional depende del tamaño de lote y de las activaciones.
- GPU recomendadas: el modelo está empaquetado para el runtime `aries-rb` de Mobilint, orientado a aceleradores Mobilint; no se especifican GPU de propósito general (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU consumer: no disponible (depende del soporte del runtime `aries-rb` en hardware consumer, no documentado).
- Opciones de despliegue: runtime `aries-rb` de Mobilint con modos `single`, `multi`, `global4` y `global8`. El modelo original de `timm` puede ejecutarse en PyTorch, pero esta ficha describe el artefacto MXQ.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InceptionNeXt Small SAIL (esta ficha, MXQ) | no disponible (~56,7 MB en MXQ) | Imagen 224×224 (estándar ImageNet) | 0,83292 | Apache-2.0 | Hugging Face (mobilint) |
| InceptionNeXt Small (timm, PyTorch) | no disponible en la información | Imagen 224×224 | no disponible en la información | Apache-2.0 | Hugging Face (timm) |
| ConvNeXt-Tiny | no disponible en la información | Imagen 224×224 | no disponible en la información | Apache-2.0 | Hugging Face (timm) |
| ResNet-50 | no disponible en la información | Imagen 224×224 | no disponible en la información | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos comparativos de rendimiento de los modelos alternativos en la información proporcionada; la comparativa se limita a la disponibilidad y licencia.

## Limitaciones y advertencias

- Modelo de clasificación cerrado a las 1.000 clases de ImageNet-1k: no reconoce categorías fuera de ese conjunto sin fine-tuning.
- Riesgo de error en imágenes fuera de dominio (ilustraciones, imágenes médicas, satélite, dominios muy distintos a ImageNet): la precisión de 0,83292 es sobre ImageNet val y no garantiza un rendimiento equivalente en otros dominios.
- Sesgos heredados de ImageNet-1k: el dataset tiene sesgos conocidos de representación geográfica y cultural, y el modelo puede fallar de forma sistemática en clases subrepresentadas.
- El artefacto está en formato MXQv7 propietario y depende del runtime `aries-rb` de Mobilint; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- La licencia Apache-2.0 permite uso comercial, pero el modelo card advierte de que la publicación no otorga derechos adicionales sobre el código de `timm` ni sobre los términos del dataset de entrenamiento (ImageNet-1k), cuyos términos no se registraron en el onboarding.
- No hay información sobre cuantización, latencia ni consumo energético en el artefacto publicado; conviene medirlos en el hardware objetivo antes de llevarlo a producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto recién publicado y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/inception_next_small_sail_in1k
- Modelo original en timm: https://huggingface.co/timm/inception_next_small.sail_in1k
- Repositorio PyTorch Image Models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/inception_next_small_sail_in1k
- README upstream del checkpoint: https://huggingface.co/timm/inception_next_small.sail_in1k/blob/2a817c46d6aab41ffbeae4002e2828787d8c40da/README.md
