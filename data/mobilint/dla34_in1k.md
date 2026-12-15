# mobilint/dla34_in1k

## Resumen

`mobilint/dla34_in1k` es una exportación del modelo de clasificación de imágenes DLA-34 entrenado sobre ImageNet-1k, originalmente publicado en la librería `timm` (PyTorch Image Models) de Hugging Face. El repositorio lo redistribuye Mobilint en formato MXQv7, un formato de pesos compilado para su toolchain y sus aceleradores, con el objetivo de ejecutar inferencia de clasificación de imágenes en hardware de Mobilint.

La arquitectura DLA-34 (Deep Layer Aggregation) es una red convolucional con agregación jerárquica de características, pensada para tareas densas de visión por computador. Esta variante concreta está entrenada y evaluada para clasificación a nivel de imagen sobre las 1.000 clases de ImageNet, con una precisión top-1 declarada de 0,74628 sobre las 50.000 muestras de validación.

El interés de esta ficha es doble: por un lado, documenta un checkpoint de visión clásico y ligero (16,6 MB en MXQv7) útil como línea base de clasificación; por otro lado, muestra el patrón de publicación de Mobilint, que empaqueta modelos de terceros con metadatos de verificación de release y modos de ejecución específicos del acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DLA-34 (Deep Layer Aggregation), red convolucional |
| Parametros totales | no disponible (el tamaño del artefacto MXQv7 es de 16.660.896 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | BSD-3-Clause (checkpoint); el código de timm es Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); el tag del repo indica ONNX |

## Arquitectura y entrenamiento

DLA-34 es una red neuronal convolucional que combina bloques residuales con módulos de agregación profunda (IDA, Iterative Deep Aggregation, y HDA, Hierarchical Deep Aggregation), que fusionan características de varias escalas de la jerarquía. En la versión de `timm`, el backbone DLA-34 se utiliza como extractor de características y, en este caso, se acompaña de una cabeza de clasificación para ImageNet-1k.

El modelo se entrenó sobre ImageNet-1k, según la model card del checkpoint original de timm. No se dispone de detalles sobre el número exacto de épocas, recetas de aumento de datos, optimizador o si hubo fases de fine-tuning adicionales. El artefacto publicado por Mobilint corresponde a una compilación del checkpoint para su toolchain (release check 1.5.1, run `20261205T111608Z-c15c6656`), con esquema de inferencia `all` y modos de ejecución soportados `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de características visuales mediante el backbone DLA-34, reutilizable para tareas downstream (detección, segmentación, clasificación de dominio específico).
- Inferencia en modo `single`, `multi`, `global4` y `global8` según el esquema de compilación de Mobilint.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de pensamiento (thinking), visión generativa, audio ni otras modalidades más allá de la entrada de imagen.

## Casos de uso

- Clasificación de imágenes en producción: el modelo puede etiquetar imágenes en 1.000 categorías de ImageNet con una precisión top-1 de 0,74628, adecuado para filtrado rápido de contenido o etiquetado automático en pipelines de visión.
- Línea base de evaluación de aceleradores: al estar compilado para el toolchain de Mobilint con modos `single`, `multi`, `global4` y `global8`, sirve para validar el rendimiento y la fidelidad numérica de los aceleradores frente al checkpoint original de timm.
- Extracción de características para transferencia: el backbone DLA-34 puede congelarse y usarse como extractor en tareas de clasificación con dominios específicos (por ejemplo, inspección industrial o imágenes médicas) cuando no se dispone de datos suficientes para entrenar desde cero.
- Preprocesado en pipelines de visión: como filtro previo en sistemas de detección o segmentación, para descartar imágenes que no pertenecen a las clases de interés antes de ejecutar modelos más costosos.
- Prototipado en hardware de borde: con un artefacto de 16,6 MB en MXQv7, el modelo es candidato para despliegues en dispositivos con recursos limitados, sujeto a la disponibilidad del runtime de Mobilint.
- Validación de integración de release: los metadatos de release check (toolchain hash, SHA-256, retention percent de 99,98 % respecto al checkpoint original) permiten verificar que la compilación no degrada la precisión del modelo de referencia en entornos de CI.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto |
|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,74628 | 50.000 muestras de validación |
| ImageNet-1k | Retencion top-1 vs. checkpoint original | 99,9839 % | — |

No se han publicado resultados adicionales de benchmarks (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 16.660.896 bytes (aproximadamente 16,6 MB), pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: no disponible. El modelo está compilado para el toolchain de Mobilint y los modos `single`, `multi`, `global4` y `global8`, orientados a aceleradores de Mobilint; no se documenta compatibilidad con GPU convencionales.
- Cabe en GPU de consumo: no disponible. No se indica soporte para CUDA ni para GPUs consumer.
- Opciones de despliegue: runtime de Mobilint (librería `mobilint`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificación de imágenes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/dla34_in1k | no disponible | imagen (clasificación) | top-1 0,74628 en ImageNet-1k | BSD-3-Clause (checkpoint), Apache-2.0 (código timm) | Hugging Face (formato MXQv7) |
| timm/dla34.in1k | no disponible | imagen (clasificación) | checkpoint de referencia del que deriva este artefacto | BSD-3-Clause (checkpoint) | Hugging Face (formato PyTorch) |
| Otras variantes DLA de timm (p. ej. dla46, dla60, dla102) | no disponible | imagen (clasificación) | no disponible en la información proporcionada | BSD-3-Clause (checkpoint) | Hugging Face |

No se dispone de datos comparativos de rendimiento con alternativas como ResNet-34 o EfficientNet-B0 en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado sobre ImageNet-1k, hereda los sesgos de etiquetado y de distribución de ese dataset.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de la distribución de ImageNet.
- Limitaciones de contexto o idioma: no aplica; el modelo solo procesa imágenes y no tiene capacidades lingüísticas.
- Restricciones de licencia: el checkpoint declara BSD-3-Clause y el código de timm es Apache-2.0. La model card indica que "la licencia upstream sigue siendo aplicable; la publicación no concede derechos adicionales". No se registró un análisis de términos del dataset de entrenamiento (ImageNet-1k) en el onboarding.
- Caveats para producción: el artefacto se distribuye en formato MXQv7 y depende del runtime de Mobilint; no es directamente cargable en PyTorch, ONNX Runtime o TensorFlow. El tag del repositorio indica ONNX, pero la carpeta publicada (`aries-rb/`) contiene el artefacto MXQv7. La precisión declarada (0,74628) corresponde al protocolo de evaluación de Mobilint y debe contrastarse con la del checkpoint original si se requiere paridad exacta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso muy limitado y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/dla34_in1k
- Checkpoint original en timm: https://huggingface.co/timm/dla34.in1k
- Repositorio de código timm: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/dla34_in1k
