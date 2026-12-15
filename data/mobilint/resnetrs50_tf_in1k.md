# mobilint/resnetrs50_tf_in1k

## Resumen

`mobilint/resnetrs50_tf_in1k` es una conversión y empaquetado del checkpoint ResNetRS-50 de la librería `timm` (originalmente entrenado con TensorFlow en ImageNet-1k) al formato propietario MXQv7 de Mobilint, orientado a su acelerador NPU Aries-RB. El modelo realiza clasificación de imágenes sobre 1.000 clases y se distribuye con artefactos de verificación de release (hash SHA-256, métricas de evaluación y modos de ejecución soportados), no como checkpoint de PyTorch.

Se trata de un modelo de visión por computador puramente convolucional (familia ResNet), sin componente de lenguaje ni capacidades generativas. Su relevancia radica en que permite desplegar una red de clasificación de imágenes ampliamente conocida sobre hardware NPU de Mobilint con un rendimiento verificado: 79,744 % de top-1 sobre las 50.000 imágenes de validación de ImageNet, con una retención del 99,82 % respecto al modelo de referencia.

El repositorio tiene un tamaño de 0,0 GB según Hugging Face, con un único artefacto MXQ de 37.591.867 bytes. La licencia declarada es Apache-2.0, heredada del código de `timm` y de la model card del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNetRS-50 (red neuronal convolucional residual, familia ResNet) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 precompilado; no se documentan niveles de cuantización) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin entrada de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint; el upstream de timm es safetensors) |

Datos adicionales del artefacto: SHA-256 `eea538fa7c65bbdd845a8af7d5e4bbbe8af255e8b5814f397ebfd5f0a097c2af`, tamaño 37.591.867 bytes, modos de ejecución soportados `single`, `multi`, `global4` y `global8`.

## Arquitectura y entrenamiento

La arquitectura es ResNetRS-50, una variante de ResNet-50 con ajustes de escala y regularización introducidos en el trabajo ResNet-RS. Es una red convolucional con bloques residuales, sin mecanismos de atención ni componentes transformer. El checkpoint procede de `timm` (`resnetrs50.tf_in1k`), es decir, una implementación en PyTorch de pesos originalmente entrenados en TensorFlow sobre ImageNet-1k.

No se documentan en la información disponible el número de épocas, el esquema de aumento de datos, el optimizador ni si hubo fases de ajuste fino adicionales. Tampoco se describe ningún proceso de RLHF o DPO, algo esperable en un modelo discriminativo de clasificación. La innovación técnica relevante no está en el entrenamiento, sino en el pipeline de conversión y compilación a MXQv7 para el acelerador Aries-RB, con verificación de release (release check 1.5.1, run `20261205T111608Z-a3c96ae9`, toolchain `2ce0bc8a4676`) y soporte de cuatro modos de ejecución.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia sobre acelerador NPU Aries-RB mediante el runtime `mobilint`.
- Ejecución en cuatro modos: `single`, `multi`, `global4` y `global8`.
- Extracción de características intermedias no documentada explícitamente en la información disponible.
- Sin soporte de texto, tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni modo de pensamiento.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Mobilint: el artefacto MXQv7 está precompilado para Aries-RB, por lo que puede desplegarse directamente en el runtime `mobilint` sin conversión adicional, con una precisión top-1 verificada del 79,744 % en ImageNet.
- Filtrado y moderación de contenido visual: al clasificar en 1.000 categorías de ImageNet, puede usarse como primera etapa para descartar o etiquetar imágenes en pipelines de subida de contenido, combinado con un modelo específico de moderación.
- Etiquetado automático de catálogos de imágenes: útil para preetiquetar grandes volúmenes de imágenes en tareas de organización, búsqueda o indexación, aprovechando los modos `global4` y `global8` para procesamiento por lotes.
- Validación de pipelines de conversión y despliegue: el repositorio incluye hashes, métricas y configuración de release check, lo que lo convierte en una referencia útil para verificar que una instalación de Aries-RB y del toolchain de Mobilint reproduce los resultados esperados.
- Benchmark de referencia en NPU: con 50.000 muestras de validación y una retención del 99,82 % frente al modelo original, sirve como prueba de regresión para medir el impacto de cambios en el compilador o en el runtime.
- Clasificación en dispositivos de borde: al ser una CNN de tamaño moderado (artefacto de ~37,6 MB) y ejecutarse en NPU de bajo consumo, encaja en escenarios de cámara o sensor con requisitos de latencia y potencia ajustados.
- Base para transfer learning no aplicable directamente: al distribuirse solo en MXQv7 y no en safetensors, no es adecuado para ajuste fino con PyTorch; para ello debe usarse el checkpoint original de `timm/resnetrs50.tf_in1k`.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Dataset | ImageNet (validación, 50.000 muestras) |
| Top-1 accuracy | 0,79744 (79,744 %) |
| Protocolo | `imagenet/imagenet-top1@1` |
| Conjunto de evaluación | `imagenet/val/all-50000` |
| Retención top-1 | 99,817 % |
| Release check | 1.5.1, run `20261205T111608Z-a3c96ae9` |
| Toolchain | `2ce0bc8a4676` |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: acelerador NPU Aries-RB de Mobilint; el artefacto MXQv7 está compilado específicamente para esta plataforma.
- VRAM estimada: no disponible. El artefacto ocupa 37.591.867 bytes en disco, pero no se documenta el consumo de memoria en ejecución.
- GPU recomendadas: no aplica; no se documenta soporte para GPU NVIDIA, AMD ni Apple Silicon.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 no es un formato estándar ejecutable en CUDA.
- Opciones de despliegue: runtime `mobilint` (librería declarada en la model card). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de clasificación de imágenes.
- Latencia y throughput: no disponibles.
- Modos de ejecución: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelismo o agrupación de inferencias.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|---|
| mobilint/resnetrs50_tf_in1k | ResNetRS-50 (CNN) | no disponible | no aplica | 79,744 % (verificado en MXQ) | Apache-2.0 | MXQv7 |
| timm/resnetrs50.tf_in1k | ResNetRS-50 (CNN) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | safetensors |
| ResNet-50 estándar (ImageNet-1k) | ResNet-50 (CNN) | ~25,6 M (referencia habitual) | no aplica | ~76 % (referencia habitual) | variable según implementación | safetensors / ONNX |

La comparación con ResNet-50 estándar se incluye como referencia de la familia; los valores de parámetros y precisión de esa fila no proceden de la información proporcionada para este repositorio y deben verificarse en la fuente correspondiente. Frente al checkpoint original de `timm`, la diferencia principal es el formato: MXQv7 para NPU Aries-RB frente a safetensors para PyTorch.

## Limitaciones y advertencias

- El artefacto solo es ejecutable en el runtime `mobilint` sobre hardware Aries-RB; no es un checkpoint de PyTorch ni un ONNX estándar, pese a la etiqueta `onnx` del repositorio.
- No se documenta el número de parámetros ni el consumo de memoria, lo que dificulta estimar requisitos de despliegue.
- La licencia Apache-2.0 cubre el código de `timm` y la model card del checkpoint; la model card advierte de que la publicación no concede derechos adicionales y que no se registraron términos específicos del dataset de entrenamiento (ImageNet-1k) durante el onboarding, por lo que el uso comercial de los pesos debe evaluarse con cautela.
- Al ser un modelo discriminativo de 1.000 clases, no admite prompts, texto ni instrucciones; cualquier caso de uso debe reformularse como clasificación de imágenes.
- Riesgo de sesgo heredado de ImageNet-1k en las categorías y en el rendimiento por clase; no se publican métricas desagregadas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en clases poco representadas o en dominios alejados de ImageNet.
- No se documentan métricas de calibración, robustez ante corrupción ni comportamiento fuera de distribución.
- El repositorio registra 0 descargas y 0 likes, y las fechas de creación y actualización son de diciembre de 2026; se trata de un artefacto reciente y sin validación comunitaria visible.
- No se documenta soporte multilingüe ni de texto, por lo que la ausencia del campo de idiomas no debe interpretarse como una limitación relevante para su tarea.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/resnetrs50_tf_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/resnetrs50.tf_in1k
- Model card upstream (commit referenciado): https://huggingface.co/timm/resnetrs50.tf_in1k/blob/1b66548e7ab48b61705c11b3df4968da59048b93/README.md
- Repositorio de pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnetrs50_tf_in1k
