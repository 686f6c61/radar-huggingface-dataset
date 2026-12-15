# mobilint/dla60x_c_in1k

## Resumen

`dla60x_c_in1k` es una red neuronal convolucional de la familia DLA (Deep Layer Aggregation) publicada por Mobilint en formato ONNX/MXQ, derivada del checkpoint `timm/dla60x_c.in1k` de la librería PyTorch Image Models (timm). El modelo está entrenado sobre ImageNet-1k y resuelve la tarea de clasificación de imágenes en 1000 clases, con una precisión top-1 de 0,67728 medida sobre las 50 000 muestras de validación de ImageNet.

El interés de esta ficha no reside en la arquitectura en sí, sino en la naturaleza del artefacto: Mobilint redistribuye el checkpoint original de timm compilado para su toolchain de aceleración (marcado como `aries-rb`), con modos de ejecución `single`, `multi`, `global4` y `global8`. El resultado es un binario MXQv7 de apenas 4 646 616 bytes (unos 4,4 MiB) con un SHA-256 verificable, orientado a despliegue en hardware de borde o aceleradores específicos.

Es relevante como ejemplo de cadena de custodia de licencias en modelos redistribuidos: el código de timm es Apache-2.0 mientras que la model card del checkpoint declara BSD-3-Clause, y la publicación no concede derechos adicionales sobre el original. El repositorio en Hugging Face figura con 0 descargas y 0 likes, y el tamaño declarado del repo es 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DLA (Deep Layer Aggregation), variante `dla60x_c` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagen) |
| Tipos de cuantizacion | no disponible (artefacto compilado en formato MXQv7; no se detallan niveles de cuantizacion) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | BSD-3-Clause (model card del checkpoint); codigo timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 compilado (artefacto de 4 646 616 bytes, SHA-256 `65f172fa530e8bbda426cf2ead05d4ebde1d9d311c6d2738ea8b66ddc0683e16`); tag `onnx` |

## Arquitectura y entrenamiento

La arquitectura subyacente es DLA (Deep Layer Aggregation), una CNN que agrega jerárquicamente características de distintas profundidades mediante bloques de agregación iterativa y árbol, en lugar de la suma residual simple de ResNet. La variante `dla60x_c` corresponde a la configuración estrecha de 60 capas con bloques de agregación por árbol y profundidad, tal como se define en el código de timm.

El entrenamiento corresponde al del checkpoint original `timm/dla60x_c.in1k`, cuyo dataset declarado en la model card es ImageNet-1k. No se dispone de datos sobre el número de tokens o épocas, composición del dataset, técnicas de aumento de datos ni si hubo ajuste fino posterior. El artefacto publicado por Mobilint no es un entrenamiento nuevo: es una compilación del checkpoint original mediante su toolchain (release check 1.5.1, run `20261205T111608Z-4502821e`, hash de toolchain `2ce0bc8a4676`) con esquema de inferencia `all` y soporte para los modos `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Inferencia en modo `single` (una imagen) y modos multi/global4/global8, orientados a procesamiento por lotes o agregación de resultados.
- Ejecución compilada para el runtime `mobilint` sobre la plataforma `aries-rb`.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multimodales más allá de la clasificación de imagen.
- No dispone de capacidades multilingües ni de etiquetas de razonamiento.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el artefacto MXQv7 de 4,4 MiB está pensado para ejecutarse en el runtime de Mobilint sobre hardware `aries-rb`, lo que permite desplegar un clasificador ImageNet-1k en dispositivos con memoria muy limitada.
- Filtrado previo en pipelines de visión: usar la salida top-1/top-k como etapa de criba antes de un modelo mayor (detección, segmentación o un VLM), reduciendo el coste computacional en las muestras que no requieren análisis profundo.
- Etiquetado automático de datasets: generar etiquetas preliminares de 1000 clases sobre lotes de imágenes para acelerar la curación de datos, aprovechando los modos `multi` y `global4`/`global8` para procesar lotes.
- Control de calidad en líneas de producción: clasificación de producto o defecto en categorías cerradas, con inferencia local y sin dependencia de la nube.
- Verificación de integridad de despliegues: el artefacto incluye SHA-256 y metadatos de release check, lo que facilita auditar que el binario ejecutado en producción coincide con el publicado.
- Referencia para evaluación de toolchains: comparar la precisión top-1 del artefacto compilado (0,67728) frente al checkpoint original de timm permite medir la pérdida introducida por la compilación; el campo `retention_percent` reporta 99,7056 % de retención en top-1.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Protocolo |
|---|---|---|---|
| ImageNet (val, 50 000 muestras) | top-1 accuracy | 0,67728 | `imagenet/imagenet-top1@1` |
| Retencion frente al original | top-1 retention | 99,7056 % | release check 1.5.1 |

No se han publicado resultados adicionales de benchmarks (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada; el artefacto ocupa 4 646 616 bytes (aproximadamente 4,4 MiB), por lo que el peso en memoria es muy reducido, pero el consumo real depende del runtime y de los buffers de activación.
- GPU recomendadas: no disponible. El artefacto está compilado para la plataforma `aries-rb` de Mobilint, no para GPUs de propósito general; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; la ejecución está atada al runtime `mobilint` y a la plataforma `aries-rb`.
- Opciones de despliegue: runtime `mobilint` con el artefacto MXQv7; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje y no aplican). El tag `onnx` sugiere un origen ONNX, pero no se detalla un flujo de exportación alternativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/dla60x_c_in1k` | no disponible | no aplica | top-1 0,67728 en ImageNet val | BSD-3-Clause (checkpoint); Apache-2.0 (codigo timm) | Hugging Face, 0 descargas |
| `timm/dla60x_c.in1k` | no disponible | no aplica | no disponible en esta ficha | BSD-3-Clause segun model card | Hugging Face (checkpoint original) |
| Otras variantes DLA de timm (p. ej. `dla60x.in1k`, `dla102.in1k`) | no disponible | no aplica | no disponible en esta ficha | BSD-3-Clause segun model card | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto ni rendimiento frente a alternativas concretas.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes en 1000 clases de ImageNet-1k; no sirve para generación de texto, razonamiento, código ni tareas multimodales.
- La precisión top-1 de 0,67728 es la del artefacto compilado; no se publica top-5 ni comparación directa con el checkpoint original más allá del 99,7056 % de retención.
- Licencia: la model card declara BSD-3-Clause para el checkpoint y Apache-2.0 para el código de timm; la publicación de Mobilint "no concede derechos adicionales" sobre el original. Cualquier uso comercial debe verificar ambas licencias y los términos del dataset ImageNet-1k, para el que no se registró un hallazgo de términos en el onboarding.
- El artefacto está compilado para la plataforma `aries-rb` y el runtime `mobilint`; no hay evidencia de portabilidad a otros backends.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de clasificación errónea en clases fuera de la distribución de ImageNet-1k.
- Sesgos: no se documentan sesgos conocidos en la información disponible; los sesgos del checkpoint original de timm sobre ImageNet-1k no se detallan.
- Repositorio con 0 descargas y 0 likes; tamaño de repo declarado 0.0 GB, lo que sugiere que el artefacto puede no estar materializado en el repositorio de Hugging Face y residir en el repositorio `mblt-model-arxiv` de GitHub.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta planificar un despliegue en producción sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/dla60x_c_in1k
- Checkpoint original en timm: https://huggingface.co/timm/dla60x_c.in1k/blob/840a3e5eeb48c680dc820df0a40b08656d725b85/README.md
- Repositorio de código timm: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/dla60x_c_in1k
