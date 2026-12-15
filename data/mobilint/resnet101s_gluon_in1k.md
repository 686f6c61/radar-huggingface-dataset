# mobilint/resnet101s_gluon_in1k

## Resumen

`mobilint/resnet101s_gluon_in1k` es una conversión y empaquetado del modelo de clasificación de imágenes `resnet101s.gluon_in1k`, originalmente publicado por el proyecto `timm` (PyTorch Image Models) de Hugging Face, en el formato propietario MXQv7 de Mobilint para su despliegue sobre aceleradores de la familia Aries (`aries-rb`). Se trata de una red convolucional ResNet-101 con configuración "s" (variante estilizada de la familia ResNet-D de GluonCV), entrenada sobre ImageNet-1k y orientada a inferencia de clasificación de imágenes en producción.

El modelo no es un modelo generativo ni un LLM: es un clasificador de imágenes de 1.000 clases. Su relevancia radica en que Mobilint lo publica con un paquete de verificación de release reproducible (release check 1.5.1), con hash SHA-256, métricas de evaluación sobre las 50.000 imágenes de validación de ImageNet y modos de ejecución soportados (`single`, `multi`, `global4`, `global8`) para su runtime de inferencia.

El checkpoint se distribuye como un único fichero MXQv7 de 46.395.996 bytes (aproximadamente 46,4 MB), con licencia Apache-2.0 heredada del checkpoint original de `timm`. No se proporcionan datos de arquitectura detallados, número exacto de parámetros, ni información sobre cuantización más allá del formato propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-101 (variante "s" de la familia ResNet-D de GluonCV / timm) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imágenes) |
| Tipos de cuantizacion | no disponible (formato propietario MXQv7; no se detalla el esquema de cuantización) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (fichero de 46.395.996 bytes; SHA-256 `40bfae018937ab0dbc556416b46121254066f7e69307cf64f7b5ef06fcbb5d95`) |

Datos adicionales de la ficha del autor:

| Parametro | Valor |
|---|---|
| Dataset de entrenamiento | ImageNet-1k |
| Dataset de evaluacion | ImageNet val (50.000 muestras) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Release check | 1.5.1, run `20261205T111608Z-1a55b6cc`, toolchain `2ce0bc8a4676` |
| Variante | `baseline-setcal` |
| Esquema de compilacion | `inference_scheme: all` |

## Arquitectura y entrenamiento

La arquitectura subyacente es una ResNet-101 en la variante "s" de la familia ResNet-D de GluonCV, integrada en `timm` como `resnet101s.gluon_in1k`. Las ResNet-D introducen mejoras sobre la ResNet original: en el camino de downsampling se sustituye la convolución 1x1 con stride 2 por un bloque de average pooling seguido de convolución 1x1, y se reorganiza el bloque residual para mejorar el flujo de gradientes. El sufijo "s" indica una configuración específica de canales y profundidad dentro de la familia GluonCV.

El entrenamiento se realizó sobre ImageNet-1k (1.000 clases). No se dispone de información sobre el número exacto de tokens o épocas, composición del dataset, técnicas de aumento de datos, regularización, ni si se aplicaron métodos de destilación o ajuste fino adicional. Tampoco se documenta en la información proporcionada si el checkpoint fue cuantizado, podado o reentrenado durante la conversión a MXQv7; el fichero resultante (46,4 MB) es sustancialmente menor que un checkpoint ResNet-101 en FP32 típico (alrededor de 170 MB), lo que sugiere cuantización o compresión, pero el esquema exacto no está especificado.

La innovación técnica destacable de esta publicación no está en la arquitectura, sino en el pipeline de verificación reproducible de Mobilint: el modelo se acompaña de un JSON con hashes de anotaciones y listas de muestras del conjunto de evaluación, un `retention_percent` de 99,80% respecto al modelo de referencia y modos de ejecución configurables para el acelerador Aries.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia sobre imágenes individuales o lotes, según el modo de ejecución (`single`, `multi`, `global4`, `global8`).
- Ejecución sobre aceleradores Mobilint Aries (`aries-rb`) mediante el runtime `mobilint`.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa lenguaje).
- No dispone de modo "thinking", audio ni otras modalidades.

## Casos de uso

- Clasificación automática de imágenes en pipelines de visión por computador: el modelo asigna una de las 1.000 clases de ImageNet a cada imagen de entrada, adecuado para tareas de etiquetado genérico, filtrado de contenido o moderación preliminar en entornos con acelerador Aries.
- Extracción de características para modelos downstream: al ser una ResNet-101, las activaciones intermedias pueden emplearse como backbone congelado para tareas de detección, segmentación o clasificación fine-grained, aunque esta publicación solo expone la cabeza de clasificación.
- Control de calidad en líneas de producción industrial: con 80,13% de top-1 en ImageNet, el modelo puede usarse como clasificador base en inspección visual cuando las categorías de interés se mapean a clases de ImageNet, siempre que se valide el rendimiento en el dominio específico.
- Prototipado rápido en hardware Mobilint: los modos `single`, `multi`, `global4` y `global8` permiten ajustar el paralelismo de ejecución según el número de aceleradores Aries disponibles, útil para benchmarks de despliegue y validación de latencia.
- Evaluación comparativa de toolchains: el paquete incluye hashes de evaluación y `retention_percent` (99,80%), lo que permite verificar que la conversión a MXQv7 no degrada la precisión del checkpoint original de `timm`, útil en procesos de certificación de releases.
- Investigación en compresión y cuantización: el fichero MXQv7 de 46,4 MB frente al checkpoint original permite estudiar el impacto de la compresión en la precisión de clasificación, con métricas reproducibles sobre ImageNet val.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Top-1 accuracy (ImageNet val, 50.000 muestras) | 0,80126 (80,13%) |
| Retention percent (top-1 respecto al modelo de referencia) | 99,8007% |
| Release check | 1.5.1 |
| Run ID | `20261205T111608Z-1a55b6cc` |
| Toolchain hash | `2ce0bc8a4676` |
| Protocolo de evaluacion | `imagenet/imagenet-top1@1` |
| Conjunto de evaluacion | `imagenet/val/all-50000` |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El fichero MXQv7 ocupa 46,4 MB, pero el runtime `mobilint` está orientado a aceleradores Aries (`aries-rb`), no a GPU convencionales, por lo que la memoria necesaria depende del acelerador y del modo de ejecución.
- GPU recomendadas: no disponible. El modelo está empaquetado para el acelerador Mobilint Aries (`aries-rb`); no se documenta soporte para A100, H100, RTX 4090 u otras GPU.
- Compatibilidad con GPU de consumo: no disponible. Al no distribuirse en formatos estándar (ONNX, safetensors, GGUF), no es directamente ejecutable en GPUs de consumo sin conversión.
- Opciones de despliegue: runtime `mobilint` sobre aceleradores Aries; modos `single`, `multi`, `global4`, `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLMs, no aplicables a este clasificador).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/resnet101s_gluon_in1k | no disponible | no aplica | 80,13% | Apache-2.0 | MXQv7 | Hugging Face (0 descargas, 0 likes) |
| timm/resnet101s.gluon_in1k | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | PyTorch (safetensors) | Hugging Face (modelo upstream) |
| ResNet-101 estandar (torchvision) | ~44,5 M | no aplica | ~78,2% (top-1) | BSD-3-Clause | PyTorch | torchvision |

La comparativa con ResNet-101 estándar se incluye como referencia de categoría; los datos de `timm/resnet101s.gluon_in1k` no se detallan en la información proporcionada más allá de ser el origen del checkpoint. No se dispone de comparativas con otras variantes ResNet-D o modelos de clasificación equivalentes en los datos facilitados.

## Limitaciones y advertencias

- Modelo de clasificación de imágenes únicamente: no es un LLM ni un modelo multimodal; no procesa texto, audio ni vídeo.
- El formato MXQv7 es propietario de Mobilint y está ligado al acelerador Aries (`aries-rb`); no es portable a GPUs convencionales sin herramientas de conversión no documentadas en esta ficha.
- No se especifica el esquema de cuantización aplicado, por lo que no se puede evaluar el impacto de la compresión más allá del `retention_percent` reportado (99,80%).
- El modelo se entrenó sobre ImageNet-1k, con los sesgos de clase y de dominio de ese dataset; el rendimiento en dominios fuera de distribución (imágenes médicas, industriales, satelitales) no está validado.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe riesgo de clasificación errónea en clases ambiguas o poco representadas en ImageNet.
- La licencia Apache-2.0 del checkpoint original se mantiene, pero la publicación de Mobilint "no otorga derechos adicionales"; el uso comercial está permitido por Apache-2.0, aunque conviene revisar los términos del runtime `mobilint` y del acelerador Aries, que no se detallan.
- No se registraron términos de uso del dataset ImageNet-1k en el onboarding, lo que puede ser relevante para usos comerciales que requieran verificar la licencia de los datos de entrenamiento.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha, lo que indica una publicación reciente y sin validación comunitaria.
- No se documentan limitaciones de contexto ni de idioma porque no aplican (modelo de visión sin componente lingüístico).

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnet101s_gluon_in1k
- Modelo upstream (timm): https://huggingface.co/timm/resnet101s.gluon_in1k/blob/d22a5724a07d2e87b1491825c635150f993b9d97/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mobilint/mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnet101s_gluon_in1k
