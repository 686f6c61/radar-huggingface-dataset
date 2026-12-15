# mobilint/resnet200d_ra2_in1k

## Resumen

`mobilint/resnet200d_ra2_in1k` es una conversión y empaquetado del conocido modelo de clasificación de imágenes `resnet200d.ra2_in1k`, originalmente publicado por el proyecto `timm` (PyTorch Image Models) de Hugging Face. El modelo base es una ResNet-200D entrenada sobre ImageNet-1k con el esquema de aumento de datos RandAugment (`ra2`) y receta de entrenamiento de `timm`. Mobilint lo redistribuye en su formato propietario MXQv7, orientado a su toolchain de compilación y a su hardware de aceleración (referido en los tags como `aries-rb`).

El interés de esta ficha es doble: por un lado, ofrece una alternativa de backbone convolucional clásico con una precisión top-1 verificada de 0,83904 sobre las 50 000 imágenes de validación de ImageNet; por otro, documenta un ejemplo de empaquetado para despliegue en NPU/acelerador con modos de ejecución configurables (`single`, `multi`, `global4`, `global8`) y una retención de precisión del 99,92 % respecto al modelo original. No es un modelo de lenguaje ni multimodal: es un clasificador de imágenes de 200 capas con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-200D (CNN residual con deep stem y bloque D), variante `ra2_in1k` de timm |
| Parametros totales | no disponible (el repo pesa 0,1 GB en formato MXQv7, 68 794 638 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible (formato MXQv7 compilado; modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente textual) |
| Licencia | Apache-2.0 (código timm Apache-2.0; model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (empaquetado propietario de Mobilint); el modelo upstream de timm está en safetensors/PyTorch |

## Arquitectura y entrenamiento

El modelo es una ResNet-200D, una variante profunda de la familia ResNet que introduce el "deep stem" (tres capas convolucionales 3x3 en lugar de una 7x7 seguida de max-pool) y el bloque D de ResNet-D, con atajos que incluyen average pooling y convoluciones 1x1. La variante `ra2_in1k` de `timm` se entrenó sobre ImageNet-1k (1000 clases) empleando RandAugment con parámetros `ra2`, junto con la receta estándar de entrenamiento de `timm` (optimizador, schedule y regularización propios del proyecto). No se dispone de detalles adicionales sobre número de épocas, tamaño de lote o técnicas de regularización específicas en la información proporcionada.

La contribución de Mobilint no es el entrenamiento, sino la compilación y el empaquetado del checkpoint en MXQv7 mediante su toolchain (hash `2ce0bc8a4676`, release 1.5.1). El paquete admite cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) que probablemente corresponden a distintas estrategias de paralelización o reparto de cómputo en el acelerador, aunque la documentación disponible no detalla su semántica exacta. La retención de precisión reportada es del 99,919 % en top-1 respecto al modelo de referencia, lo que indica que la conversión introduce una degradación mínima.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k (top-1 de 0,83904 sobre 50 000 muestras de validación).
- Extracción de características visuales mediante el backbone convolucional (útil para transfer learning o como encoder en pipelines de visión).
- Inferencia en el formato compilado MXQv7 con cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni modos de "thinking".
- No es un modelo multimodal: no procesa texto ni audio, solo imágenes.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Mobilint: el modelo está compilado en MXQv7 para el acelerador `aries-rb`, por lo que se usaría como clasificador de 1000 clases en dispositivos con ese acelerador, aprovechando los modos `global4`/`global8` para repartir el cómputo.
- Etiquetado automático de catálogos de producto: con una precisión top-1 del 83,9 % en ImageNet, es adecuado para preetiquetar imágenes de inventario y reducir la revisión manual, combinándolo con un umbral de confianza.
- Filtrado y moderación de contenido visual: como clasificador genérico de ImageNet puede servir de primera etapa para detectar categorías sensibles antes de un modelo más específico.
- Backbone para transfer learning: el checkpoint original de `timm` (`resnet200d.ra2_in1k`) se puede reentrenar con cabezas personalizadas para tareas de dominio específico (detección de defectos, clasificación médica, etc.), aprovechando que la licencia Apache-2.0 permite uso comercial.
- Benchmarking de toolchains de compilación: la retención del 99,92 % y el SHA-256 documentado lo convierten en una referencia para validar que una nueva versión del compilador de Mobilint no degrada la precisión.
- Sistemas de búsqueda visual por similitud: las características del penúltimo bloque pueden usarse como embeddings para recuperación de imágenes, aunque requeriría exportar el modelo a un formato que exponga esas activaciones.
- Evaluación comparativa de arquitecturas CNN: útil como baseline fuerte de la familia ResNet frente a ConvNeXt, EfficientNet o ViT en experimentos de clasificación.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50 000 muestras) | Top-1 accuracy | 0,83904 | Release check 1.5.1, run `20261205T111608Z-aca08e37` |
| Retencion respecto al modelo original | Top-1 accuracy | 99,919 % | Calculado sobre el top-1 del checkpoint de referencia |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El paquete MXQv7 ocupa 68 794 638 bytes (aproximadamente 65,6 MiB), lo que sugiere un modelo muy ligero en memoria; el checkpoint original de ResNet-200D en precisión completa ronda los 250 MB de pesos.
- GPU recomendadas: no disponible. El modelo está compilado para el acelerador `aries-rb` de Mobilint, no para GPU convencionales.
- Cabe en GPU consumer: el checkpoint original de `timm` sí cabe en cualquier GPU consumer (por debajo de 1 GB de VRAM en FP16), pero la versión MXQv7 está orientada a NPU/acelerador propietario.
- Opciones de despliegue: toolchain de Mobilint (formato MXQv7, modos `single`, `multi`, `global4`, `global8`); para el modelo upstream, `timm` sobre PyTorch, exportación a ONNX o TorchScript, y despliegue con ONNX Runtime o TensorRT.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/resnet200d_ra2_in1k | no disponible (repo 0,1 GB) | imagen 224x224 (estándar ResNet) | 0,83904 (verificado) | Apache-2.0 | Hugging Face (formato MXQv7) |
| timm/resnet200d.ra2_in1k | ~64,7 M (estimado, no confirmado en la info) | imagen 224x224 | no disponible en la info | Apache-2.0 | Hugging Face (safetensors/PyTorch) |
| ResNet-152 (torchvision) | no disponible en la info | imagen 224x224 | no disponible en la info | BSD-3-Clause | torchvision |
| ConvNeXt-Large (timm) | no disponible en la info | imagen 224x224 | no disponible en la info | Apache-2.0 | Hugging Face |

La comparativa numérica con alternativas no está disponible en la información proporcionada; solo se confirma el top-1 del modelo empaquetado por Mobilint.

## Limitaciones y advertencias

- Es un clasificador de imágenes de 1000 clases de ImageNet; no generaliza a categorías fuera de ese conjunto sin reentrenamiento o fine-tuning.
- Riesgo de sesgo heredado del dataset ImageNet-1k (desequilibrios de clase, sesgos geográficos y culturales en las anotaciones).
- No es un modelo de lenguaje: no procesa texto, no tiene ventana de contexto y no soporta instrucciones en lenguaje natural.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la publicación no otorga derechos adicionales sobre el código de `timm` ni sobre los términos del dataset de entrenamiento (no se registró un hallazgo de términos de dataset en el onboarding).
- El formato MXQv7 es propietario de Mobilint y requiere su toolchain; no es portable a frameworks estándar sin reconversión.
- La documentación de los modos `single`, `multi`, `global4` y `global8` no está disponible en la información proporcionada, por lo que su comportamiento y requisitos de hardware exactos no se pueden verificar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria.
- No hay información sobre latencia, throughput ni consumo energético en el acelerador `aries-rb`.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnet200d_ra2_in1k
- Modelo upstream en timm: https://huggingface.co/timm/resnet200d.ra2_in1k/blob/1c92d12387fd99d4985a457a55d68f05e9d1bc53/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnet200d_ra2_in1k
