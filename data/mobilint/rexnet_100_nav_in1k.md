# mobilint/rexnet_100_nav_in1k

## Resumen

`mobilint/rexnet_100_nav_in1k` es un modelo de clasificación de imágenes derivado del checkpoint `timm/rexnet_100.nav_in1k`, publicado por Mobilint como artefacto compilado en formato MXQv7 para su toolchain (NPU Aries-RB). No es un modelo entrenado desde cero por Mobilint: se trata de una conversión y validación del RexNet-100 de la librería `timm`, entrenado sobre ImageNet-1k y con la etiqueta de licencia MIT declarada en la model card del checkpoint.

El interés práctico está en que el repositorio incluye el artefacto compilado (8.372.554 bytes, SHA-256 `359045386b22905bd14dc9a6057d4f47be494166d565cc42128d266d5619cc56`) y una verificación de release reproducible: sobre las 50.000 muestras de validación de ImageNet obtiene un top-1 de 0,77334, con una retención del 99,319 % respecto al modelo de referencia. Es relevante por tanto para quien necesite desplegar un clasificador de imagen ligero en hardware de Mobilint y quiera comprobar la fidelidad de la cuantización/compilación.

La ficha refleja una limitación importante: la información disponible cubre el artefacto compilado y su evaluación, pero no detalla la arquitectura interna, parámetros, cuantización ni datos de entrenamiento más allá de lo que declara el modelo original de `timm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la información proporcionada (familia RexNet, según el nombre y el campo `category: rexnet`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye compilado en formato MXQv7 y admite los modos `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT declarada en la model card del checkpoint; el código de `timm` es Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado para la toolchain de Mobilint); el origen declarado es ONNX |

## Arquitectura y entrenamiento

El modelo pertenece a la familia RexNet-100, implementada en `huggingface/pytorch-image-models` (`timm`). La información disponible no describe la arquitectura interna (bloques, canales, funciones de activación) ni el número de parámetros; solo identifica el origen en `timm` y el checkpoint upstream `timm/rexnet_100.nav_in1k` fijado en el commit `36dd8f43d1589a7c6c138625f3fde6abde2a61dd`.

El entrenamiento corresponde al checkpoint original sobre ImageNet-1k (50.000 muestras de validación). Mobilint no aporta datos de entrenamiento propios: su contribución es la compilación con la toolchain `2ce0bc8a4676` (release check 1.5.1, run `20261205T111608Z-6ac9bdfd`) y la evaluación del artefacto resultante. El campo `compile.inference_scheme` es `all`, y el artefacto admite los modos de ejecución `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificación de imágenes en 1.000 clases (ImageNet-1k), con salida top-1.
- Inferencia sobre artefacto compilado en formato MXQv7 para la toolchain de Mobilint y el acelerador Aries-RB.
- Ejecución en varios modos de agregación (`single`, `multi`, `global4`, `global8`), lo que permite ajustar el esquema de inferencia según el dispositivo.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling ni agentes: es exclusivamente un clasificador de imagen.
- No hay capacidades multilingües ni de audio.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde con NPU Aries-RB: el artefacto MXQv7 está compilado para esa toolchain, por lo que se despliega directamente sin conversión adicional.
- Etiquetado automático de catálogos de producto: las 1.000 clases de ImageNet-1k cubren categorías de objetos, animales y escenas suficientes para un triaje inicial de imágenes en un pipeline de datos.
- Filtrado y moderación previa de contenido visual: un clasificador rápido y ligero permite descartar imágenes irrelevantes antes de enviarlas a modelos más costosos.
- Control de calidad en líneas de producción: clasificación de piezas o defectos visuales reentrenando o adaptando la cabeza sobre las clases propias del dominio.
- Verificación de pipelines de compilación y cuantización: el repositorio incluye evaluación reproducible (top-1 0,77334 sobre 50.000 muestras y retención del 99,319 %), útil como test de regresión al actualizar la toolchain.
- Selección de modo de inferencia: comparar `single`, `multi`, `global4` y `global8` sobre el mismo conjunto de validación para elegir el compromiso entre latencia y precisión en el hardware objetivo.
- Búsqueda y recuperación visual por similitud: usar las representaciones internas del modelo como extractor de características para indexar imágenes, siempre que se acceda a las activaciones intermedias.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,77334 | ImageNet (val) | 50.000 |
| Retención de top-1 | 99,319 % | ImageNet (val) | 50.000 |

Protocolo declarado: `imagenet/imagenet-top1@1`, conjunto `imagenet/val/all-50000`, con hashes de anotaciones y de lista de muestras registrados en el manifiesto de release. No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto pesa 8.372.554 bytes (aproximadamente 8 MB), lo que sugiere un modelo muy pequeño, pero no se especifica el consumo de memoria de ejecución.
- GPU recomendadas: no disponible. El destino declarado es el acelerador Aries-RB de Mobilint mediante su toolchain, no GPU de propósito general.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecución en CUDA, llama.cpp ni Ollama.
- Opciones de despliegue: toolchain de Mobilint con artefacto MXQv7; el modelo original puede obtenerse desde `timm` en PyTorch, aunque esta ficha no documenta ese camino de despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/rexnet_100_nav_in1k | no disponible | no aplica | top-1 0,77334 en ImageNet val | MIT (checkpoint), Apache-2.0 (código timm) | Hugging Face, formato MXQv7 |
| timm/rexnet_100.nav_in1k | no disponible | no aplica | no disponible en esta ficha | MIT (checkpoint) | Hugging Face, pesos PyTorch |
| Otras variantes RexNet de timm | no disponible | no aplica | no disponible en esta ficha | MIT/Apache-2.0 según checkpoint | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otros fabricantes (por ejemplo, MobileNet o EfficientNet) en parámetros, latencia o precisión.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no genera texto ni mantiene conversaciones; no debe evaluarse con criterios de LLM.
- Solo cubre las 1.000 clases de ImageNet-1k; cualquier dominio fuera de ese vocabulario requerirá reentrenamiento o adaptación.
- La información sobre arquitectura, parámetros y cuantización no está disponible en el repositorio; quien necesite esos datos debe consultar la ficha del checkpoint original en `timm`.
- Riesgo de sesgo heredado del conjunto ImageNet-1k y de la selección de clases: pueden aparecer errores sistemáticos en categorías poco representadas.
- La licencia MIT corresponde a la declaración del checkpoint; el código de `timm` es Apache-2.0. La publicación de Mobilint no concede derechos adicionales sobre el modelo upstream.
- El artefacto está compilado en MXQv7 para la toolchain de Mobilint; no es portable a otros runtimes sin reconversión.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es 0,0 GB, lo que indica una publicación reciente y sin validación comunitaria.
- No hay términos de uso del dataset de entrenamiento registrados en el onboarding, lo que supone una incertidumbre legal para usos comerciales que dependan de las condiciones de ImageNet-1k.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/rexnet_100_nav_in1k
- Checkpoint upstream en Hugging Face: https://huggingface.co/timm/rexnet_100.nav_in1k
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm` (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/rexnet_100_nav_in1k
