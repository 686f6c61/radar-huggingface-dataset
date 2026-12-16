# mobilint/YOLOv8l-cls

## Resumen

YOLOv8l-cls es la variante de clasificación de imágenes del modelo YOLOv8 en su tamaño "large" (l), publicada por mobilint como un artefacto cuantizado y compilado para su hardware de aceleración ARIES-RB. A diferencia del repositorio original de Ultralytics, que distribuye pesos en PyTorch, este paquete ofrece el modelo en formato MXQv7 (un formato propietario de mobilint) junto con una tarjeta que documenta el proceso de verificación de release y las métricas obtenidas.

El modelo resuelve la tarea de clasificación de imágenes a nivel de imagen completa (image-classification), no la detección de objetos que suele asociarse a YOLOv8. Está pensado para ejecutarse en el acelerador ARIES-RB de mobilint, con modos de ejecución single, multi, global4 y global8, y se distribuye con cuantización asimétrica GPTQ (variante c0923-asym-gptq).

Su relevancia es acotada: se trata de un artefacto de despliegue para un hardware concreto, con 6 descargas y sin likes, orientado a integradores del ecosistema mobilint más que a la comunidad general de visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8l (variante de clasificación de imágenes, CNN) |
| Parametros totales | no disponible (el repositorio ocupa 0,5 GB; el artefacto MXQ compilado pesa 38.757.729 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | Cuantización asimétrica GPTQ (variante c0923-asym-gptq), formato MXQv7 |
| Idiomas soportados | no disponible (no aplica a clasificación de imágenes) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de mobilint); el modelo base Ultralytics/YOLOv8 se distribuye en PyTorch |

## Arquitectura y entrenamiento

La arquitectura corresponde a YOLOv8l en su cabecera de clasificación: una red convolucional de la familia YOLOv8 de Ultralytics, adaptada para predecir una clase por imagen en lugar de cajas delimitadoras. El modelo base es Ultralytics/YOLOv8, y esta publicación es una versión cuantizada del mismo (base_model_relation: quantized).

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes, ni sobre si hubo ajuste fino posterior. La cuantización se realizó con GPTQ asimétrico y el artefacto se compiló para el acelerador ARIES-RB con toolchain hash 2ce0bc8a4676. El modo de inferencia compilado es "all" y soporta los modos single, multi, global4 y global8.

## Capacidades

- Clasificación de imágenes a nivel de imagen completa (pipeline image-classification).
- Inferencia en el acelerador ARIES-RB de mobilint, con modos de ejecución single, multi, global4 y global8.
- Ejecución cuantizada en formato MXQv7, optimizada para el hardware objetivo.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni multilingüismo.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware ARIES-RB: el modelo está compilado específicamente para ese acelerador, por lo que su uso principal es el despliegue en dispositivos con esa plataforma.
- Filtrado previo en pipelines de visión: usar la clasificación de imagen completa para descartar o etiquetar imágenes antes de etapas más costosas (detección, segmentación).
- Control de calidad industrial: clasificar imágenes de producto o defectos en líneas de inspección donde el hardware objetivo sea ARIES-RB.
- Moderación de contenido a nivel de imagen: clasificación rápida de categorías en flujos de subida de contenido, siempre que el despliegue sea sobre el hardware soportado.
- Etiquetado automático de datasets: generar etiquetas de clase para grandes volúmenes de imágenes en entornos con aceleradores mobilint.
- Evaluación comparativa de cuantización: el artefacto incluye métricas de retención (99,77 % de top-1 respecto al modelo sin cuantizar), útil para validar el impacto de la cuantización GPTQ en un pipeline propio.
- Integración en sistemas embebidos de visión: al estar compilado y cuantizado, encaja en despliegues con restricciones de memoria y cómputo sobre ARIES-RB.

## Benchmarks y rendimiento

Datos publicados en la model card (release check 1.5.1, run 20261205T102744Z-f335d55b, toolchain 2ce0bc8a4676, ImageNet, 50.000 muestras):

| Metrica | Valor |
|---|---|
| Top-1 accuracy (ImageNet, 50.000 muestras) | 0,78166 |
| Retención de top-1 respecto al modelo base | 99,7728 % |
| Protocolo de evaluación | imagenet/imagenet-top1@1 |
| Conjunto de evaluación | imagenet/val/all-50000 |

No se han publicado resultados de benchmarks adicionales (top-5, latencia, throughput) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: acelerador ARIES-RB de mobilint, con modos single, multi, global4 y global8.
- VRAM estimada: no disponible; el artefacto MXQ compilado ocupa 38.757.729 bytes (aproximadamente 37 MB), pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: no disponible; el modelo está compilado para ARIES-RB, no para GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecución en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: librería `mobilint` (library_name: mobilint); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv8l-cls | no disponible (artefacto 37 MB) | no aplica | Top-1 ImageNet 0,78166 | AGPL-3.0 | Hugging Face (6 descargas) |
| Ultralytics/YOLOv8 (base) | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 | Ultralytics / Hugging Face |
| Otras variantes YOLOv8-cls (n/s/m/x) | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |

No se dispone de datos comparativos de rendimiento frente a otros modelos de clasificación de imágenes en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft; el uso comercial en productos propietarios requiere evaluación legal o licencia comercial alternativa de Ultralytics.
- El artefacto está compilado para el acelerador ARIES-RB; no es portable a GPU convencionales sin recompilación.
- Formato propietario MXQv7: requiere la librería `mobilint` y el toolchain correspondiente.
- La cuantización GPTQ asimétrica introduce una pérdida de precisión (retención del 99,77 % en top-1), que puede ser mayor en dominios distintos de ImageNet.
- Riesgo de sesgo heredado del modelo base y del dataset de entrenamiento original de Ultralytics, no documentado en esta ficha.
- No se documentan idiomas ni capacidades fuera de la clasificación de imágenes.
- El modelo tiene un uso muy limitado en la comunidad (6 descargas, 0 likes) y no se ha validado de forma independiente.
- La model card no detalla el dataset de entrenamiento ni el proceso de cuantización más allá de la variante c0923-asym-gptq.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv8l-cls
- Repositorio de artefactos mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/YOLOv8l_cls
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
