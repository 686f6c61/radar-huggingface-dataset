# mobilint/gcresnext50ts_ch_in1k

## Resumen

`gcresnext50ts_ch_in1k` es un clasificador de imágenes publicado por Mobilint en formato MXQv7 (derivado de ONNX), que empaqueta el checkpoint de timm `gcresnext50ts.ch_in1k`. Se trata de una red convolucional de la familia ResNeXt con convoluciones agrupadas y canalización por etapas (variante `ch`), entrenada sobre ImageNet-1k. El modelo no es un LLM: es un backbone de visión destinado a tareas de clasificación de imagen a 1.000 clases.

La relevancia de esta publicación es de despliegue, no de investigación: Mobilint redistribuye el checkpoint original de timm compilado para su toolchain (`release_check` 1.5.1), con modos de ejecución `single`, `multi`, `global4` y `global8`. El artefacto pesa 31.994.174 bytes (unos 32 MB) y reporta una precisión top-1 de 0,80984 sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,68 % respecto al modelo de referencia.

Para desarrolladores, es una opción ligera y con licencia Apache-2.0 para clasificación de imágenes en producción, siempre que el runtime de Mobilint esté disponible; el checkpoint original de timm sigue siendo la vía más portable si se necesita PyTorch o exportación a otros formatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNeXt con convoluciones agrupadas (familia `gc_resnet`, variante `ch`), derivada de timm |
| Parametros totales | no disponible (el artefacto MXQ pesa 31.994.174 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente de texto) |
| Licencia | Apache-2.0 (código de timm y model card del checkpoint) |
| Formato de pesos | MXQv7 (artefacto de Mobilint); origen ONNX / checkpoint timm |
| Tarea | image-classification (ImageNet-1k, 1.000 clases) |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 del artefacto | `5d5151a49ee20c58d295127a69dd8db62055449278c59b55d95680e2bd5d1298` |

## Arquitectura y entrenamiento

La arquitectura corresponde a `gcresnext50ts.ch_in1k` de timm: una ResNeXt de 50 capas con convoluciones agrupadas (grouped convolutions) y la variante de canalización `ch`, que reduce el coste computacional respecto a una ResNet estándar manteniendo capacidad representativa. El modelo original está implementado en PyTorch dentro del repositorio `huggingface/pytorch-image-models` y se publica aquí recompilado por Mobilint para su toolchain de inferencia.

El entrenamiento se realizó sobre ImageNet-1k, según indica la model card del checkpoint upstream. No se documentan en la información disponible detalles sobre número de épocas, composición exacta del dataset, aumentos de datos ni técnicas de regularización. Tampoco consta uso de RLHF, DPO ni ajuste por preferencias, algo esperable en un clasificador de imágenes. La innovación destacable de esta publicación concreta es el empaquetado en MXQv7 con modos de ejecución configurables (`single`, `multi`, `global4`, `global8`) y una verificación de release reproducible identificada por `run_id` y hash de toolchain.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características visuales como backbone convolucional (comportamiento estándar de la familia ResNeXt de timm).
- Ejecución en cuatro modos de compilación (`single`, `multi`, `global4`, `global8`) orientados a distintos esquemas de paralelismo o agregación en el runtime de Mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No dispone de tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Sin capacidades multilingües: no hay componente lingüístico.
- Sin modo de pensamiento (thinking), audio ni vídeo.

## Casos de uso

- Moderación de contenido visual: clasificar imágenes subidas por usuarios en las 1.000 categorías de ImageNet para filtrar contenido no permitido antes de almacenarlo, aprovechando el tamaño reducido del artefacto (32 MB) y su baja latencia esperada en CPU o acelerador.
- Etiquetado automático de catálogos de e-commerce: asignar categorías gruesas a fotografías de producto como paso previo a un clasificador específico de dominio, usando el modelo como extractor de características congelado.
- Indexación y búsqueda visual: generar embeddings del backbone para construir un índice vectorial y recuperar imágenes similares en una base de datos interna.
- Control de calidad en líneas de producción: inspección de piezas o productos en entornos industriales donde se requiere un clasificador ligero y determinista, con los modos `global4`/`global8` para repartir la carga entre varios dispositivos.
- Filtrado previo en pipelines de visión por computador: descartar imágenes irrelevantes (por ejemplo, fotos corruptas o fuera de dominio) antes de enviarlas a modelos más costosos, reduciendo el coste computacional global.
- Prototipado rápido en dispositivos edge: validar una idea de clasificación de imágenes con un modelo de 32 MB y licencia Apache-2.0 antes de invertir en un modelo propio entrenado con datos del dominio.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras | Protocolo |
|---|---|---|---|---|
| Top-1 accuracy | 0,80984 | ImageNet (validación) | 50.000 | `imagenet/imagenet-top1@1` |
| Retención top-1 | 99,6849 % | ImageNet (validación) | 50.000 | Respecto al modelo de referencia |
| Release check | 1.5.1 | — | — | Run `20261205T111608Z-619a8ca8`, toolchain `2ce0bc8a4676` |

No se han publicado en la información disponible resultados adicionales (top-5, throughput, latencia) ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQ ocupa unos 32 MB, por lo que la huella en memoria es del orden de decenas de MB más las activaciones de una imagen de entrada.
- GPU recomendadas: no disponible; el modelo está compilado para el runtime de Mobilint, por lo que la compatibilidad depende de los aceleradores soportados por dicho runtime (no se detallan en la información proporcionada).
- Cabe en GPU de consumo: previsiblemente sí por tamaño, pero la compatibilidad efectiva depende del soporte del runtime de Mobilint, no confirmado.
- Opciones de despliegue: runtime de Mobilint con formato MXQv7; para el checkpoint original de timm, PyTorch o exportación a ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gcresnext50ts_ch_in1k` (esta ficha) | no disponible (MXQ de 32 MB) | Imagen (ImageNet-1k) | Top-1 0,80984 en ImageNet val | Apache-2.0 | Hugging Face (repo `mobilint/gcresnext50ts_ch_in1k`) |
| `timm/gcresnext50ts.ch_in1k` | no disponible en la información | Imagen (ImageNet-1k) | No reportado en la información | Apache-2.0 | Hugging Face (checkpoint original) |
| Otras variantes ResNeXt de timm | no disponible en la información | Imagen (ImageNet-1k) | No disponible | Apache-2.0 | Hugging Face / GitHub timm |

La comparativa se limita al checkpoint original de timm, del que esta publicación es una recompilación; no hay datos suficientes para comparar con arquitecturas alternativas como EfficientNet o ConvNeXt.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre ImageNet-1k hereda los sesgos de etiquetado y de representación de ese dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en clases ambiguas o imágenes fuera de dominio.
- Limitaciones de contexto o idioma: no hay componente de texto; el modelo solo procesa imágenes y devuelve etiquetas de las 1.000 clases de ImageNet.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; la model card indica que la licencia del checkpoint upstream es Apache-2.0 y que el código de timm también lo es. No se registraron términos específicos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene verificar si el uso es comercial.
- Caveat de producción: el artefacto está en formato MXQv7 y depende del runtime de Mobilint; no es portable directamente a PyTorch, ONNX Runtime, TensorRT o llama.cpp sin reconversión. Para despliegues fuera de ese ecosistema, usar el checkpoint original de timm.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica una publicación reciente y sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/gcresnext50ts_ch_in1k
- Checkpoint original de timm: https://huggingface.co/timm/gcresnext50ts.ch_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/gcresnext50ts_ch_in1k
