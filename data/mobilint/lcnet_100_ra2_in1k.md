# mobilint/lcnet_100_ra2_in1k

## Resumen

lcnet_100_ra2_in1k es un modelo de clasificación de imágenes de tipo CNN ligera (familia LCNet, derivada de MobileNetV3) publicado por mobilint como conversión del checkpoint original de `timm` (`lcnet_100.ra2_in1k`). El modelo está entrenado sobre ImageNet-1k y se distribuye en formato MXQv7, el formato propietario de mobilint para su toolchain de compilación y despliegue en hardware propio (mencionado como "aries-rb" en los tags).

El objetivo de esta publicación no es ofrecer un modelo nuevo, sino un artefacto verificado y compilado para el stack de mobilint: incluye metadatos de release check (versión 1.5.1, run `20261205T111608Z-5eca4adc`), hash SHA-256 y métricas de evaluación reproducibles sobre el conjunto de validación de ImageNet (50.000 muestras). El resultado reportado es una top-1 accuracy de 0,70748, con una retención del 98,11 % respecto al modelo de referencia.

Es relevante para desarrolladores que integren clasificación de imágenes de bajo coste computacional en pipelines de edge o en aceleradores de mobilint, ya que el paquete incluye modos de ejecución (`single`, `multi`, `global4`, `global8`) y un formato listo para compilar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ligera de la familia LCNet (derivada de MobileNetV3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato MXQv7; modos de ejecución `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (3.412.406 bytes; SHA-256 `8390e8c94576437bd98142bc206d4f57282164a89366166e34b091e5c99197ca`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a LCNet, una red convolucional compacta diseñada para clasificación de imágenes con un coste computacional reducido. El sufijo `ra2` indica que el checkpoint utiliza la receta de aumento de datos RandAugment con magnitud 2, y `in1k` indica entrenamiento sobre ImageNet-1k (1.000 clases). No se dispone en la información proporcionada de detalles sobre el número de parámetros, el número de tokens o épocas de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste adicionales.

El artefacto publicado por mobilint no contiene el checkpoint original de PyTorch, sino una compilación en formato MXQv7 generada por su toolchain (hash `2ce0bc8a4676`) con esquema de inferencia `all`. El release check reporta la evaluación sobre el conjunto de validación completo de ImageNet (50.000 muestras) con una retención del 98,11 % en top-1 respecto al modelo de referencia, lo que sugiere una pérdida mínima por la conversión y compilación.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia en modo `single` (una imagen por ejecución) y modos por lotes `multi`, `global4` y `global8`.
- Ejecución compilada para el stack de mobilint (formato MXQv7), orientada a hardware acelerador.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en edge: el modelo puede ejecutarse en dispositivos con recursos limitados gracias a su arquitectura LCNet y a su formato compilado, clasificando imágenes en las 1.000 categorías de ImageNet con una top-1 del 70,7 %.
- Filtrado previo en pipelines de visión: usar el modelo como primera etapa para descartar o etiquetar imágenes antes de pasar a modelos más pesados, reduciendo el coste computacional total.
- Moderación de contenido por categoría: clasificar imágenes entrantes en categorías amplias (animales, objetos, escenas) para aplicar reglas de moderación o enrutamiento.
- Indexación y etiquetado automático de catálogos: generar etiquetas de clase para imágenes de producto o archivos multimedia en procesos de ingesta masiva.
- Validación de pipelines de despliegue: el paquete incluye métricas reproducibles y hash de verificación, por lo que sirve como referencia para comprobar que el toolchain de mobilint compila y ejecuta correctamente.
- Benchmarking de aceleradores: con modos `single`, `multi`, `global4` y `global8`, permite medir throughput y latencia en distintos esquemas de ejecución sobre el hardware objetivo.
- Prototipado de clasificación en investigación: como checkpoint Apache-2.0 de `timm`, puede usarse como línea base ligera en experimentos de clasificación de imágenes.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,70748 | imagenet/val/all-50000 | 50.000 |
| ImageNet-1k | Retencion top-1 vs. referencia | 98,11 % | imagenet/val/all-50000 | 50.000 |

Datos correspondientes al release check 1.5.1, run `20261205T111608Z-5eca4adc`, toolchain `2ce0bc8a4676`. No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 3.412.406 bytes (aproximadamente 3,4 MB), lo que indica un modelo muy pequeño, pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: no disponible. El modelo está orientado al hardware de mobilint (tag `aries-rb`), no a GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible. Al distribuirse en formato MXQv7 propietario, no se indica soporte para CUDA ni para GPUs estándar.
- Opciones de despliegue: toolchain de mobilint (formato MXQv7, modos `single`, `multi`, `global4`, `global8`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificación de imágenes de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lcnet_100_ra2_in1k (mobilint, MXQv7) | no disponible | no disponible | Top-1 ImageNet 0,70748 | Apache-2.0 | Hugging Face (mobilint) |
| lcnet_100.ra2_in1k (timm, PyTorch) | no disponible | no disponible | No disponible en la información proporcionada | Apache-2.0 | Hugging Face (timm) |
| Otras variantes LCNet de timm | no disponible | no disponible | No disponible en la información proporcionada | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita al checkpoint upstream de `timm` del que deriva este artefacto y a otras variantes de la misma familia; no se dispone de datos de rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes en 1.000 clases de ImageNet-1k; no admite prompts, texto ni tareas generativas.
- La precisión top-1 del 70,7 % implica un margen de error considerable en producción; conviene validar sobre datos propios antes de desplegar.
- El formato MXQv7 es propietario de mobilint y requiere su toolchain; no es directamente cargable en PyTorch, ONNX Runtime ni otros runtimes estándar sin conversión.
- La licencia Apache-2.0 del checkpoint de `timm` se mantiene; la publicación de mobilint no concede derechos adicionales. No se registraron términos específicos del dataset ImageNet-1k en el onboarding, por lo que conviene revisar las condiciones de uso de ImageNet para aplicaciones comerciales.
- No se dispone de información sobre sesgos del modelo, robustez ante dominios desplazados ni comportamiento fuera de la distribución de ImageNet.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se especifican requisitos de hardware ni latencias, lo que dificulta estimar el coste de despliegue sin consultar la documentación de mobilint.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/lcnet_100_ra2_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/lcnet_100.ra2_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/lcnet_100_ra2_in1k
