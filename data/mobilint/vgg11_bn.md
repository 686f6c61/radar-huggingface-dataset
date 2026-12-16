# mobilint/VGG11_BN

## Resumen

VGG11_BN es una versión cuantizada del clásico VGG11 con normalización por lotes (Batch Normalization), originalmente implementado en `torchvision` y disponible en `timm` como `vgg11_bn.tv_in1k`. El modelo lo publica **mobilint** como artefacto compilado en formato **MXQv7** para su plataforma de aceleración **Aries-RB**, orientado a clasificación de imágenes sobre ImageNet-1K.

A diferencia de los repositorios habituales de modelos en PyTorch o safetensors, este repositorio contiene un binario optimizado para el runtime de mobilint, con modos de ejecución `single`, `multi`, `global4` y `global8`. La relevancia práctica es limitada fuera del ecosistema Aries-RB: sirve como referencia de despliegue de una CNN clásica (VGG11-BN, ~133 M de parámetros) en hardware de inferencia dedicado, con una precisión top-1 de 0,70242 sobre las 50 000 imágenes de validación de ImageNet.

El modelo no es un modelo de lenguaje ni multimodal generativo: es un clasificador de imágenes puro, sin capacidades de texto, tool calling ni agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN VGG11 con Batch Normalization (VGG11-BN) |
| Parámetros totales | ~132,9 millones (VGG11-BN estándar de torchvision/timm; el dato exacto no figura en la model card) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | Cuantización asimétrica variante `c0923-asym-qronos` en formato MXQv7; modos de núcleo `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (clasificación de imágenes, sin etiquetas de idioma) |
| Licencia | BSD-3-Clause |
| Formato de pesos | MXQv7 (binario compilado para runtime mobilint); el modelo base está en timm/torchvision |
| Tamaño del artefacto | 133 356 270 bytes (~127 MiB) para el MXQ; 2,0 GB de tamaño total del repositorio |
| Pipeline | image-classification |
| Modelo base | timm/vgg11_bn.tv_in1k |
| SHA-256 del MXQ | 8212d5b5d79930db6834bb8243a0bbc03455d7e8e180cb82ec2dd7fcbd7a5a38 |

## Arquitectura y entrenamiento

La arquitectura subyacente es VGG11-BN, una red convolucional profunda de 11 capas con pesos (8 convolucionales y 3 totalmente conectadas) más normalización por lotes tras cada convolución, introducida en el trabajo *Very Deep Convolutional Networks for Large-Scale Image Recognition* (Simonyan y Zisserman, 2014). El modelo base `timm/vgg11_bn.tv_in1k` se entrenó sobre ImageNet-1K (1 000 clases) con el pipeline estándar de `timm`/`torchvision`; no se detallan en la información disponible el número exacto de épocas, aumentos de datos ni receta de optimización.

La innovación de esta publicación no está en el entrenamiento, sino en la **compilación y cuantización** para el runtime Aries-RB de mobilint. El artefacto se generó con la release check 1.5.1 (run `20261205T091501Z-32a0cc52`, toolchain `2ce0bc8a4676`) y emplea una cuantización asimétrica (`c0923-asym-qronos`) con cuatro modos de ejecución de núcleo. La retención de precisión top-1 respecto al modelo de referencia es del 99,81 %, lo que indica una degradación mínima por la cuantización.

## Capacidades

- Clasificación de imágenes en 1 000 clases de ImageNet-1K.
- Inferencia optimizada para el acelerador Aries-RB de mobilint en cuatro modos de núcleo (`single`, `multi`, `global4`, `global8`).
- Ejecución de un único pase forward por imagen; no hay generación autoregresiva.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de procesamiento de texto.
- No dispone de modo de razonamiento (*thinking*), visión generativa, audio ni otras modalidades más allá de la clasificación de imagen.

## Casos de uso

- **Clasificación de imágenes en el borde con hardware mobilint**: el MXQ está compilado específicamente para Aries-RB, por lo que se usaría en dispositivos con ese acelerador para etiquetar imágenes en tiempo real con un coste energético bajo y latencia determinista.
- **Etiquetado automático de catálogos de producto**: VGG11-BN con top-1 del 70,2 % en ImageNet es suficiente para preclasificar imágenes de productos en categorías amplias antes de un paso de verificación humana o de un modelo más grande.
- **Filtrado y moderación de contenido visual**: como primera etapa de un pipeline, se puede usar para descartar o enrutar imágenes por clase antes de modelos más costosos.
- **Prototipado de pipelines de visión en producción**: al venir de `timm/vgg11_bn.tv_in1k`, permite comparar la precisión del modelo flotante original con la versión cuantizada MXQ (retención del 99,81 %) para validar el impacto de la cuantización.
- **Benchmark de referencia para el runtime Aries-RB**: el repositorio incluye métricas reproducibles (release check, SHA-256, hashes de anotaciones y listas de muestras) que sirven para verificar la corrección del toolchain de compilación en nuevas versiones.
- **Sistemas de visión embebidos con requisitos de licencia permisiva**: la licencia BSD-3-Clause permite uso comercial sin obligaciones copyleft, adecuada para productos cerrados.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Notas |
|---|---|---|---|
| ImageNet-1K (val, 50 000 muestras) | Top-1 accuracy | 0,70242 | Release check 1.5.1, run `20261205T091501Z-32a0cc52`, toolchain `2ce0bc8a4676` |
| Retención frente al modelo de referencia | Top-1 accuracy | 99,8068 % | Respecto a `timm/vgg11_bn.tv_in1k` |

No se han publicado en la información disponible resultados adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información proporcionada. El artefacto MXQ ocupa ~127 MiB, pero el modelo se ejecuta sobre el acelerador Aries-RB de mobilint, no sobre GPU convencional.
- **GPU recomendadas**: no aplica; el formato MXQv7 está pensado para el runtime y hardware de mobilint (Aries-RB).
- **Compatibilidad con GPU de consumo**: no disponible; no se indica soporte en RTX 4090, A100, H100 ni similares.
- **Opciones de despliegue**: runtime `mobilint` con el artefacto MXQ; para el modelo base en flotante se puede usar `timm` o `torchvision` en PyTorch.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/VGG11_BN (MXQ) | ~132,9 M | no aplica | 0,70242 (cuantizado) | BSD-3-Clause | Hugging Face, runtime mobilint |
| timm/vgg11_bn.tv_in1k | ~132,9 M | no aplica | no disponible en la información | BSD-3-Clause (según timm) | Hugging Face / timm |
| VGG16-BN (referencia clásica) | ~138 M | no aplica | no disponible en la información | BSD-3-Clause (torchvision) | torchvision / timm |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas como ResNet-50 o MobileNet; se indica "no disponible".

## Limitaciones y advertencias

- **Alcance muy restringido**: es un clasificador de 1 000 clases de ImageNet; no generaliza a tareas abiertas ni a vocabularios personalizados sin reentrenamiento.
- **Dependencia del runtime mobilint**: el MXQv7 solo es utilizable con el toolchain y el acelerador Aries-RB; fuera de ese ecosistema no es portable a PyTorch, ONNX Runtime, vLLM ni llama.cpp.
- **Precisión moderada**: top-1 del 70,2 % está por debajo de arquitecturas modernas (ResNet-50 ronda el 76 % en ImageNet), por lo que puede no ser adecuado para aplicaciones sensibles a la precisión.
- **Sesgos de ImageNet**: hereda los sesgos de clase y de representación del dataset ImageNet-1K original.
- **Riesgo de alucinación**: no aplica en el sentido de modelos generativos, pero sí existe riesgo de clasificaciones erróneas confiadas en clases ambiguas o fuera de distribución.
- **Licencia**: BSD-3-Clause permite uso comercial con atribución; conviene revisar las obligaciones de la licencia del modelo base (`timm/vgg11_bn.tv_in1k`) y de `torchvision`.
- **Metadatos incompletos**: no se documentan requisitos de hardware, latencia, throughput ni detalles del dataset de entrenamiento más allá de ImageNet-1K.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/VGG11_BN
- Repositorio de artefactos mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/VGG11_BN_IMAGENET1K_V1
- Modelo base en timm: https://huggingface.co/timm/vgg11_bn.tv_in1k
- Origen en torchvision: https://github.com/pytorch/vision
