# mobilint/edgenext_base_usi_in1k

## Resumen

`mobilint/edgenext_base_usi_in1k` es una adaptación del modelo de clasificación de imágenes EdgeNeXt-Base (variante `usi_in1k`, entrenada sobre ImageNet-1k) publicada por Mobilint en formato MXQv7, listo para ejecutarse sobre su acelerador ARIES-RB. El modelo original proviene del repositorio `timm` de Hugging Face (`timm/edgenext_base.usi_in1k`) y está orientado a clasificación de imágenes en 1.000 clases de ImageNet.

La publicación no contiene pesos en formato estándar (safetensors, GGUF, ONNX pese a la etiqueta), sino un artefacto binario MXQv7 de 26.417.027 bytes con SHA-256 `e3457182983a00de1efdb586e36d38a6c748e40e5eba2dd6d5ff909a46cc7c07`. La evaluación de release check 1.5.1 reporta una top-1 accuracy de 0,8378 sobre las 50.000 muestras del conjunto de validación de ImageNet, con una retención de precisión del 99,79 % respecto al modelo de referencia. Es relevante para desarrolladores que despliegan clasificación de imágenes en hardware edge de Mobilint y necesitan una variante cuantizada y verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EdgeNeXt-Base (CNN híbrida con atención lineal por transposición de canales), según modelo upstream `timm/edgenext_base.usi_in1k` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); modos de ejecución soportados: `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (clasificación de imágenes; etiquetas en inglés de ImageNet-1k) |
| Licencia | MIT (declarada en la model card del checkpoint); el código de `timm` es Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto único de 26.417.027 bytes); no se publican safetensors, GGUF ni ONNX |

## Arquitectura y entrenamiento

La arquitectura corresponde a EdgeNeXt-Base, una red neuronal convolucional híbrida diseñada para clasificación de imágenes eficiente en dispositivos edge. Combina bloques de convolución por separado en profundidad con un mecanismo de atención lineal basado en transposición de canales (SDTA, *separated depth-wise transposed attention*), lo que reduce el coste cuadrático de la auto-atención clásica y permite procesar resoluciones de imagen con menor consumo de memoria. No se dispone de detalles adicionales del entrenamiento en la información proporcionada.

El checkpoint upstream fue entrenado sobre ImageNet-1k (`usi_in1k` en la nomenclatura de `timm`). La versión publicada por Mobilint es una conversión y cuantización a MXQv7 evaluada con el toolchain `2ce0bc8a4676` en el release check 1.5.1 (run `20261206T043833Z-d27b859b`). No se documenta en la información disponible si hubo destilación, recorte de canales o técnicas adicionales de compresión más allá del formato MXQv7.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia en hardware ARIES-RB de Mobilint mediante el formato MXQv7.
- Modos de ejecución configurables: `single`, `multi`, `global4` y `global8` (esquemas de compilación/paralelismo del runtime de Mobilint).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imágenes.
- No incluye modo de visión generativo ni capacidades de audio.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con acelerador ARIES-RB: el modelo se despliega en formato MXQv7 y se ejecuta con el runtime de Mobilint en modo `single` o `multi` según el número de núcleos disponibles, ofreciendo una top-1 de 0,8378 en ImageNet con un artefacto de apenas 26 MB.
- Filtrado previo en pipelines de visión industrial: usar la clasificación en 1.000 clases como etapa de triaje para descartar o etiquetar imágenes antes de un modelo más costoso.
- Moderación de contenido basada en categorías visuales: aprovechar las clases de ImageNet (objetos, animales, escenas) para señalizar contenido antes de revisión humana.
- Sistemas de recuperación y etiquetado automático de imágenes: generar etiquetas top-k por imagen para indexar catálogos o archivos fotográficos.
- Prototipado de modelos de visión en hardware Mobilint: servir como referencia verificada (release check 1.5.1) para validar el toolchain y comparar retención de precisión tras la cuantización.
- Clasificación embebida de bajo consumo en cámaras o sensores: el tamaño reducido del artefacto (26,4 MB) y la arquitectura EdgeNeXt permiten integrarlo en dispositivos con recursos limitados de memoria y cómputo.
- Benchmark interno de cuantización: usar la métrica de retención (99,79 %) como línea base al evaluar otras variantes MXQ en el mismo hardware.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,8378 | 50.000 muestras de validación | Release check 1.5.1, run `20261206T043833Z-d27b859b` |
| ImageNet-1k | Retención de top-1 | 99,79 % | 50.000 muestras | Respecto al modelo de referencia |
| ImageNet-1k | Top-5 accuracy | no disponible | — | — |

No se han publicado resultados de benchmarks adicionales (por ejemplo, throughput o latencia) en la información disponible. El protocolo de evaluación es `imagenet/imagenet-top1@1` sobre `imagenet/val/all-50000`.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible en la información proporcionada; el artefacto MXQv7 ocupa 26,4 MB, pero el runtime de Mobilint y los buffers de activación no se documentan.
- GPU recomendadas: no aplica; el modelo está empaquetado para el acelerador ARIES-RB de Mobilint, no para GPU convencionales.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; no se publican pesos en formatos estándar (safetensors, ONNX, GGUF) que permitan ejecutarlo directamente en GPUs.
- Opciones de despliegue: runtime de Mobilint con soporte MXQv7 y los modos `single`, `multi`, `global4`, `global8`; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/edgenext_base_usi_in1k` | no disponible | no aplica | Top-1 ImageNet 0,8378 (MXQv7, 50k muestras) | MIT (checkpoint); Apache-2.0 (código timm) | MXQv7 para ARIES-RB |
| `timm/edgenext_base.usi_in1k` | no disponible en la información | no aplica | no disponible en la información | MIT (checkpoint) | Pesos PyTorch/safetensors en Hugging Face |
| Otras variantes EdgeNeXt en `timm` | no disponible | no aplica | no disponible | Apache-2.0 / MIT según checkpoint | Pesos estándar en Hugging Face |

La única comparación directa documentada es con el checkpoint upstream `timm/edgenext_base.usi_in1k`, del que esta publicación es una conversión cuantizada a MXQv7 con una retención del 99,79 % en top-1. No se dispone de datos de otros clasificadores comparables (por ejemplo, MobileNetV3 o EfficientNet) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está restringido a clasificación de imágenes en las 1.000 clases de ImageNet-1k; no generaliza a categorías fuera de ese conjunto.
- El formato MXQv7 es propietario de Mobilint y solo se ejecuta en su runtime y hardware ARIES-RB; no es portable a GPUs estándar ni a frameworks como PyTorch o ONNX Runtime sin conversión adicional.
- La licencia del checkpoint es MIT según la model card, pero el código de `timm` es Apache-2.0; conviene revisar ambas antes de uso comercial.
- No se documentan términos de uso del dataset ImageNet-1k en el onboarding ("No dataset terms finding was recorded"), lo que puede afectar al uso comercial según la jurisdicción.
- No se dispone de datos de sesgos, robustez ante dominios fuera de distribución, ni comportamiento con imágenes corruptas o de baja resolución.
- La etiqueta `onnx` aparece en los tags del repositorio, pero el artefacto publicado es MXQv7; no se ofrece un ONNX exportado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por parte de la comunidad.
- No se publican métricas de latencia, throughput ni consumo energético, por lo que no se puede garantizar un rendimiento concreto en despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/edgenext_base_usi_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/edgenext_base.usi_in1k/blob/ce0946556d0ed93eaa61c686955e3118814573bb/README.md
- Repositorio `timm`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm` (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/edgenext_base_usi_in1k
