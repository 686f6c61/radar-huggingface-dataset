# mobilint/VGG11

## Resumen

VGG11 es un modelo de clasificación de imágenes basado en la arquitectura VGG-11 original, publicado por Mobilint como artefacto cuantizado y compilado para su acelerador NPU ARIES-RB. El modelo parte de los pesos de `timm/vgg11.tv_in1k` (entrenados sobre ImageNet-1k con 1000 clases) y se distribuye en formato MXQv7, un formato propietario de Mobilint orientado a la ejecución en hardware propio, no como pesos estándar de PyTorch o safetensors.

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje ni de un modelo generativo, sino de una compilación de inferencia para un backend hardware concreto. Incluye una evaluación reproducible sobre las 50 000 muestras de validación de ImageNet con una precisión top-1 de 0,68942 y una retención del 99,86 % respecto al modelo de referencia, lo que permite verificar la fidelidad de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN VGG-11 (basada en `timm/vgg11.tv_in1k`) |
| Parametros totales | no disponible (VGG-11 estándar: ~132,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imagen) |
| Tipos de cuantizacion | variante `c0923-asym-qronos` (cuantización asimétrica, esquema Qronos); modos de ejecución `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); tag `onnx` en el repo |
| Tamaño del artefacto | 133 356 265 bytes (~127 MiB) para el MXQ; repo total 2,0 GB |
| Pipeline | image-classification |
| Hardware objetivo | Acelerador NPU ARIES-RB (Mobilint) |
| Entrada / salida | Imagen RGB → vector de 1000 clases (ImageNet-1k) |

## Arquitectura y entrenamiento

La arquitectura subyacente es VGG-11, una red convolucional profunda con 8 capas convolucionales y 3 capas totalmente conectadas, con bloques de convoluciones 3×3 seguidos de max-pooling y activaciones ReLU. El modelo base `timm/vgg11.tv_in1k` fue entrenado sobre ImageNet-1k (1,28 M de imágenes de entrenamiento, 1000 clases) siguiendo la receta estándar de `timm`.

Sobre ese modelo base, Mobilint aplica un proceso de cuantización y compilación para su NPU ARIES-RB. La variante publicada es `c0923-asym-qronos`, con cuantización asimétrica y un esquema denominado Qronos. El artefacto resultante se almacena en MXQv7 y soporta cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), que corresponden a distintas configuraciones de paralelismo o reparto de cómputo en el acelerador. La retención de precisión top-1 del 99,855 % indica que la cuantización introduce una degradación mínima respecto al modelo original.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Inferencia optimizada para el acelerador NPU ARIES-RB de Mobilint.
- Ejecución en cuatro modos de núcleo: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües (no procesa texto).
- No dispone de modo thinking, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Mobilint: el modelo se despliega en el NPU ARIES-RB para etiquetar imágenes en 1000 categorías con una precisión top-1 de 0,68942, adecuado para pipelines de visión embebidos donde se requiere baja latencia y consumo reducido.
- Verificación de fidelidad de cuantización: el artefacto incluye hashes SHA-256, run_id y toolchain_hash, lo que permite reproducir la evaluación sobre las 50 000 muestras de ImageNet y auditar que la retención del 99,86 % se mantiene en una integración concreta.
- Prototipado de pipelines de clasificación con `timm`: al derivar de `timm/vgg11.tv_in1k`, el modelo sirve como referencia para comparar el rendimiento del backend NPU frente a la ejecución en CPU/GPU con los mismos pesos base.
- Selección de modo de ejecución según carga: los modos `single`, `multi`, `global4` y `global8` permiten ajustar el reparto de cómputo en el acelerador según el throughput y la latencia requeridos por la aplicación.
- Benchmarking de toolchains de compilación: el campo `toolchain_hash` y el `run_id` permiten comparar versiones de la cadena de compilación de Mobilint sobre un modelo de referencia estable.
- Filtrado y organización de catálogos de imágenes: la clasificación en 1000 clases de ImageNet cubre categorías de objetos, animales y escenas útiles para etiquetado automático en sistemas de gestión de activos digitales.

## Benchmarks y rendimiento

Evaluación publicada en la model card (release check 1.5.1, run `20261205T091501Z-b2547ead`, toolchain `2ce0bc8a4676`):

| Metrica | Valor |
|---|---|
| Dataset | ImageNet (val, 50 000 muestras) |
| Top-1 accuracy | 0,68942 |
| Retención top-1 respecto al modelo base | 99,855 % |
| Protocolo | `imagenet/imagenet-top1@1` |
| Conjunto de evaluación | `imagenet/val/all-50000` |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: acelerador NPU ARIES-RB de Mobilint; el artefacto MXQv7 está compilado para ese backend y no es ejecutable directamente en GPU o CPU convencionales.
- VRAM estimada: no disponible; el modelo se ejecuta en el NPU ARIES-RB, no en GPU.
- GPU recomendadas: no aplica; no se proporcionan pesos en safetensors ni GGUF para ejecución en GPU.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 es propietario y requiere el runtime de Mobilint.
- Opciones de despliegue: runtime de Mobilint para ARIES-RB con los modos `single`, `multi`, `global4` y `global8`; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de clasificación de imagen).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| mobilint/VGG11 (este) | ~132,9 M (VGG-11 estándar) | Imagen 224×224 (estándar VGG) | 0,68942 (cuantizado, ARIES-RB) | BSD-3-Clause | MXQv7, solo NPU ARIES-RB |
| timm/vgg11.tv_in1k | ~132,9 M | Imagen 224×224 | no disponible en la información | BSD-3-Clause (timm) | safetensors / PyTorch, CPU y GPU |
| VGG-16 (timm) | ~138,4 M | Imagen 224×224 | no disponible en la información | BSD-3-Clause (timm) | safetensors / PyTorch |
| ResNet-50 (timm) | ~25,6 M | Imagen 224×224 | no disponible en la información | BSD-3-Clause (timm) | safetensors / PyTorch |

La comparativa se limita a arquitecturas de la misma familia y categoría; no se dispone de cifras de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está compilado exclusivamente para el NPU ARIES-RB de Mobilint; no es portable a GPU, CPU u otros aceleradores sin volver a compilar desde el modelo base.
- El formato MXQv7 es propietario y requiere el runtime de Mobilint; no se distribuyen pesos en safetensors, GGUF ni ONNX estándar listos para uso general, pese al tag `onnx` del repositorio.
- La precisión top-1 de 0,68942 corresponde a la variante cuantizada `c0923-asym-qronos`; otras variantes de cuantización o modos de ejecución pueden presentar cifras distintas.
- El modelo base VGG-11 tiene una precisión top-1 inferior a arquitecturas más modernas (ResNet, EfficientNet, ViT) con menos parámetros, por lo que su uso en producción debe justificarse por el hardware objetivo, no por rendimiento absoluto.
- No se documentan sesgos específicos del modelo en la información disponible; al estar entrenado sobre ImageNet-1k, hereda los sesgos de etiquetado y distribución de ese dataset.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí existe riesgo de clasificación errónea en clases poco representadas o imágenes fuera de distribución.
- La licencia BSD-3-Clause permite uso comercial con atribución y sin endoso; debe conservarse el aviso de copyright y la cláusula de no endoso.
- El repositorio tiene un tamaño de 2,0 GB frente a los ~127 MiB del MXQ, lo que sugiere artefactos adicionales no descritos en la model card; conviene revisar el contenido antes de integrarlo.
- No se especifican requisitos de versión del runtime de Mobilint ni del toolchain (`2ce0bc8a4676`); la reproducibilidad depende de esas versiones.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/VGG11
- Repositorio de artefactos de Mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/VGG11_IMAGENET1K_V1
- Modelo base en torchvision: https://github.com/pytorch/vision
- Modelo base en timm: `timm/vgg11.tv_in1k` (no se proporciona URL directa en la información disponible)
