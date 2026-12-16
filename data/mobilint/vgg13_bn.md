# mobilint/VGG13_BN

## Resumen

VGG13_BN_IMAGENET1K_V1 es una version cuantizada y compilada del clasico VGG-13 con Batch Normalization de `timm/vgg13_bn.tv_in1k`, publicada por Mobilint para su acelerador NPU Aries-RB. El modelo realiza clasificacion de imagenes en ImageNet-1k (1000 clases) y se distribuye en formato propietario MXQv7, junto con el flujo de compilacion de la libreria `mobilint` y el repositorio `mblt-model-arxiv`.

No es un modelo de lenguaje ni un modelo fundacional: es un checkpoint de vision clasico (13 capas convolucionales con normalizacion por lotes) reempaquetado para inferencia en hardware especifico. Su interes practico esta en servir como referencia de despliegue y validacion de la toolchain de Mobilint: la model card documenta una verificacion de release con 0,71492 de top-1 sobre las 50.000 imagenes de validacion de ImageNet, lo que equivale a una retencion del 99,899 % respecto al modelo base.

El repositorio ocupa 2,0 GB e incluye el artefacto MXQ (133.570.875 bytes, SHA-256 `17e1f859...5211473`), con soporte para los modos de nucleo `single`, `multi`, `global4` y `global8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN VGG-13 con Batch Normalization (13 capas convolucionales, 5 etapas de max pooling) |
| Parametros totales | no disponible (el modelo base `timm/vgg13_bn.tv_in1k` ronda los 133 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen fija; resolucion no disponible) |
| Tipos de cuantizacion | cuantizacion integrada en el formato MXQv7 de Mobilint; esquemas exactos no disponibles |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente textual) |
| Licencia | BSD-3-Clause |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); modelo base en formato `timm`/PyTorch; el tag `onnx` aparece en los metadatos |

## Arquitectura y entrenamiento

La red es una VGG-13 estandar con Batch Normalization, la variante de `torchvision`/`timm` entrenada sobre ImageNet-1k (`tv_in1k`). La arquitectura es un transformer no aplicable: se trata de una CNN secuencial de bloques `conv3x3 + BN + ReLU` seguidos de max pooling, con tres capas fully connected al final para las 1000 clases. El entrenamiento original corresponde al checkpoint de `timm`, no a un reentrenamiento de Mobilint; aqui el modelo se ha cuantizado y compilado para el acelerador Aries-RB.

La innovacion relevante no esta en la arquitectura sino en el pipeline de despliegue: el artefacto MXQv7 se compila con la toolchain de Mobilint (hash `2ce0bc8a4676`, release check 1.5.1, run `20261205T091501Z-65a88bb5`) y admite cuatro modos de ejecucion de nucleos (`single`, `multi`, `global4`, `global8`), lo que permite ajustar el reparto de trabajo entre los nucleos del NPU. No se documenta en la informacion disponible ningun proceso de RLHF, DPO ni ajuste fino posterior.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k (top-1 de 0,71492 sobre el conjunto de validacion completo).
- Inferencia cuantizada sobre el NPU Aries-RB de Mobilint en cuatro modos de nucleo (`single`, `multi`, `global4`, `global8`).
- Extraccion de caracteristicas visuales intermedias si se usa el backbone antes de la cabeza clasificadora (no documentado explicitamente en la model card).
- Sin soporte de texto, tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo exclusivamente de vision.
- Sin modo de vision-lenguaje, audio ni thinking mode.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware Aries-RB: el modelo se ejecuta como artefacto MXQ compilado, con top-1 de 0,71492 en ImageNet, adecuado para tareas de etiquetado de 1000 categorias genericas.
- Validacion de la toolchain de Mobilint: sirve como caso de referencia (release check 1.5.1) para comprobar que una version de compilador o de runtime reproduce la precision esperada antes de desplegar modelos propios.
- Filtrado y moderacion de contenido visual en pipelines internos: la red clasifica imagenes en categorias de ImageNet que pueden mapearse a clases sensibles, con coste de computo bajo al estar cuantizada.
- Preprocesado en sistemas de vision industrial: clasificacion rapida de piezas o escenas en categorias predefinidas antes de etapas mas costosas de deteccion o segmentacion.
- Benchmark de latencia y throughput en NPU: los cuatro modos de nucleo permiten medir el compromiso entre paralelismo y latencia en el acelerador Aries-RB.
- Base para ajuste fino o destilacion: al derivar de `timm/vgg13_bn.tv_in1k` con licencia BSD-3-Clause, puede usarse como punto de partida para clasificadores de dominio especifico.
- Demostracion de cuantizacion: comparar la precision del modelo cuantizado (retencion del 99,899 % en top-1) frente al checkpoint original para evaluar el impacto de la cuantizacion.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,71492 | ImageNet val, 50.000 muestras | Release check 1.5.1, run `20261205T091501Z-65a88bb5` |
| Retencion top-1 | 99,899 % | Respecto al modelo base | Calculada por el autor |
| Top-5 accuracy | no disponible | — | No publicada en la informacion disponible |

No se han publicado resultados de benchmarks adicionales (top-5, latencia, throughput) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQ ocupa 133.570.875 bytes (unos 127 MiB), muy por debajo del tamano del repositorio (2,0 GB), que incluye otros ficheros.
- GPU recomendadas: no aplica; el modelo esta compilado para el NPU Aries-RB de Mobilint, no para GPU generica.
- Compatibilidad con GPU de consumo: no documentada. El formato MXQv7 es propietario y no se indica conversion a GGUF, ONNX Runtime ni TensorRT en la informacion disponible.
- Opciones de despliegue: runtime de la libreria `mobilint` sobre Aries-RB, con modos de nucleo `single`, `multi`, `global4` y `global8`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| mobilint/VGG13_BN (este) | no disponible (~133 M en el base) | imagen | 0,71492 | BSD-3-Clause | MXQv7 para NPU Aries-RB |
| timm/vgg13_bn.tv_in1k (base) | ~133 M (dato no confirmado aqui) | imagen | no disponible en esta ficha | BSD-3-Clause (heredada) | PyTorch / timm |
| Otras CNN de la familia VGG (vgg16_bn, vgg19_bn) | no disponible | imagen | no disponible | BSD-3-Clause en torchvision | PyTorch / timm |
| ResNet-50 (referencia habitual) | no disponible | imagen | no disponible | BSD-3-Clause en torchvision | PyTorch / ONNX |

La comparacion cuantitativa con alternativas no puede completarse con la informacion proporcionada: solo se dispone del top-1 del modelo cuantizado. La diferencia clave frente al checkpoint base es el formato (MXQv7 propietario frente a PyTorch) y el hardware objetivo (NPU Aries-RB frente a GPU/CPU).

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes: no genera texto, no soporta tool calling ni razonamiento, y no debe evaluarse como modelo de lenguaje.
- Precision moderada: 0,71492 de top-1 en ImageNet es inferior a arquitecturas modernas (ConvNeXt, ViT, Swin), por lo que no es adecuado para tareas que exijan alta exactitud.
- Dependencia de hardware propietario: el formato MXQv7 solo se ejecuta con la toolchain y el runtime de Mobilint sobre Aries-RB; no hay ruta de despliegue documentada en GPU de consumo.
- Sesgos del dataset: al estar entrenado solo con ImageNet-1k, hereda los sesgos de clases y la distribucion de ese conjunto; el rendimiento fuera de dominio no esta documentado.
- Riesgo de alucinacion en el sentido de falsos positivos: la red siempre asigna una de las 1000 clases, sin opcion de "desconocido", lo que puede producir etiquetas erroneas con alta confianza en imagenes fuera de distribucion.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribucion y sin endoso; deben conservarse los avisos de copyright. No se documentan restricciones adicionales por parte de Mobilint, pero tampoco se detallan terminos de uso del runtime.
- Caveat de produccion: el modelo se publica como resultado de un release check; el mantenimiento y la compatibilidad con versiones futuras de la toolchain no estan garantizados en la informacion disponible.
- Repositorio de 2,0 GB frente a un artefacto MXQ de 127 MiB: conviene revisar que ficheros adicionales se descargan antes de integrarlo en pipelines automatizados.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/VGG13_BN
- Repositorio de artefactos (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/VGG13_BN_IMAGENET1K_V1
- Modelo base: https://huggingface.co/timm/vgg13_bn.tv_in1k
- Origen del checkpoint: https://github.com/pytorch/vision
