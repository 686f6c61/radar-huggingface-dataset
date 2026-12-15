# mobilint/focalnet_tiny_lrf_ms_in1k

## Resumen

`mobilint/focalnet_tiny_lrf_ms_in1k` es una conversión y empaquetado del modelo de clasificación de imágenes FocalNet Tiny (variante LRF, multi-scale, entrenado en ImageNet-1k) original de la librería `timm` de Hugging Face. Lo publica el repositorio de Mobilint como un artefacto listo para su despliegue en su toolchain y hardware asociado, en formato MXQv7 (una cuantización propia orientada a aceleradores ARIES-RB), y no como un checkpoint de pesos estándar de PyTorch.

El modelo resuelve la tarea de clasificación de imágenes en 1.000 clases de ImageNet-1k con una arquitectura FocalNet, una variante de red convolucional/transformer jerárquica en la que los mecanismos de atención se sustituyen por modulación focal (focal modulation) que reduce el coste cuadrático de la self-attention. La relevancia de esta ficha es doble: por un lado, permite evaluar el rendimiento de una arquitectura ligera de visión en un formato de despliegue específico; por otro, documenta el linaje de licencias del checkpoint original (Apache-2.0 en el código de timm, MIT declarado en la model card del checkpoint).

Las métricas publicadas por el autor se limitan a una precisión top-1 de 0,82044 sobre las 50.000 imágenes de validación de ImageNet-1k, obtenida con la release check 1.5.1 del toolchain de Mobilint. No hay información sobre parámetros exactos, contexto (no aplica a un modelo de visión), idiomas ni benchmarks adicionales en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FocalNet (variante tiny, LRF, multi-scale, `ms_in1k`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imágenes) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); no se detallan niveles de bits |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT declarada en la model card del checkpoint; código de timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (no safetensors ni GGUF); tamaño 35.488.310 bytes |
| Modos soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 | `4bef354e0ef8496cfcdf2ed1b6bb7cffdec06964c77153d5eea7cb104b2aacd8` |

## Arquitectura y entrenamiento

FocalNet es una familia de redes de visión jerárquicas propuesta como alternativa a los Vision Transformers y a los Swin Transformers. En lugar de self-attention, utiliza "focal modulation": un mecanismo de agregación por niveles (local, regional y global) que modula las características de cada token o posición con información contextual agregada de forma lineal respecto al número de tokens. La variante `tiny_lrf` corresponde a un tamaño pequeño con configuración LRF (probablemente "low resolution features" o una variante específica de la familia; el detalle exacto no está documentado en la información disponible) y el sufijo `ms_in1k` indica entrenamiento multi-scale sobre ImageNet-1k.

El entrenamiento se realizó sobre ImageNet-1k según la model card del checkpoint original de `timm`. No se documentan en la información proporcionada el número de tokens, la composición exacta del dataset, ni si hubo etapas de ajuste fino, destilación o regularización específica. Tampoco se especifica el proceso de conversión a MXQv7 ni si la cuantización introduce pérdida de precisión (la retención de top-1 reportada es del 99,84 %, lo que sugiere que la cuantización es prácticamente sin pérdida respecto al modelo original).

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia en cuatro modos de ejecución: `single`, `multi`, `global4` y `global8` (modos de paralelización o agregación del toolchain de Mobilint; no se detalla su semántica).
- Ejecución sobre el ecosistema ARIES-RB de Mobilint mediante la librería `mobilint`.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni visión generativa: es un clasificador de imágenes puro.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción sobre aceleradores ARIES-RB: el modelo está empaquetado en MXQv7 y verificado con el toolchain 1.5.1, por lo que es directamente desplegable en el hardware de Mobilint sin conversión adicional.
- Filtrado y etiquetado automático de catálogos de imágenes: con una precisión top-1 del 82 % en ImageNet-1k, es adecuado para preetiquetar grandes volúmenes de imágenes antes de una revisión humana.
- Moderación de contenido visual en pipelines de bajo coste: al ser un modelo tiny, el coste de inferencia es reducido y permite procesar lotes grandes en entornos con restricciones de cómputo.
- Clasificación en dispositivos edge: la variante tiny y el formato cuantizado MXQv7 (35 MB) permiten ejecución en dispositivos con memoria limitada.
- Benchmarking de toolchains de cuantización: el modelo sirve como referencia para medir la retención de precisión de MXQv7 frente al checkpoint original de timm (retention_percent de 99,84 % en top-1).
- Evaluación comparativa de arquitecturas de visión: al ser una variante FocalNet, permite comparar su rendimiento (0,82044 top-1) con Swin, ConvNeXt o ViT de tamaño similar en tareas de clasificación.
- Base para fine-tuning en dominios específicos: aunque el artefacto publicado es MXQv7, el checkpoint original de timm puede reentrenarse para tareas de clasificación concretas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,82044 | Release check 1.5.1, run `20261205T111608Z-3db7ae1b` |
| ImageNet-1k (val) | Retención top-1 tras cuantización | 99,84 % | Respecto al checkpoint original |
| Otros benchmarks (top-5, throughput, latencia) | no disponible | no disponible | No publicados en la información disponible |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia, comparativas con otros modelos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa 35.488.310 bytes (aproximadamente 34 MB), por lo que la huella de memoria debería ser del orden de decenas de MB, pero no se confirma en la información.
- GPU recomendadas: el modelo está orientado al hardware ARIES-RB de Mobilint; no se documentan GPU NVIDIA (A100, H100, RTX 4090) compatibles.
- Cabe en GPU consumer: no disponible (no se especifica compatibilidad con CUDA ni con GPUs de consumo).
- Opciones de despliegue: librería `mobilint` con el toolchain 1.5.1; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/focalnet_tiny_lrf_ms_in1k | no disponible | no aplica | Top-1 ImageNet 0,82044 | MIT (checkpoint) / Apache-2.0 (código timm) | Hugging Face (formato MXQv7) |
| timm/focalnet_tiny_lrf.ms_in1k | no disponible | no aplica | no disponible en esta ficha | MIT declarada en model card | Hugging Face (formato timm/PyTorch) |
| Otras variantes FocalNet (small, base) | no disponible | no aplica | no disponible | MIT | Hugging Face (timm) |

La comparativa detallada con Swin, ConvNeXt o ViT de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador de imágenes de 1.000 clases de ImageNet-1k; no generaliza a tareas fuera de ese espacio de etiquetas sin fine-tuning.
- La precisión top-1 del 82 % implica un 18 % de errores en ImageNet-1k; no es adecuado para aplicaciones donde un error de clasificación tenga consecuencias críticas sin supervisión humana.
- La licencia del checkpoint es MIT según la model card, pero el código de timm es Apache-2.0; la publicación de Mobilint no concede derechos adicionales sobre el modelo original.
- No se documentan términos de uso del dataset de entrenamiento (ImageNet-1k) en el onboarding; conviene revisar las condiciones de ImageNet para uso comercial.
- El formato MXQv7 es propietario de Mobilint y requiere su toolchain y hardware ARIES-RB; no es portable a otros runtimes sin conversión.
- No se documentan sesgos conocidos, pero al estar entrenado en ImageNet-1k hereda los sesgos de ese dataset (representación desigual de clases y contextos culturales).
- No hay información sobre latencia, throughput ni requisitos de memoria verificados en producción.
- El modelo se publicó en 2026-12-15 con 0 descargas y 0 likes; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/focalnet_tiny_lrf_ms_in1k
- Checkpoint original en timm: https://huggingface.co/timm/focalnet_tiny_lrf.ms_in1k
- Repositorio de timm: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/focalnet_tiny_lrf_ms_in1k
