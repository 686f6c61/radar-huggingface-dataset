# mobilint/FlexiViT_Small

## Resumen

FlexiViT_Small es una versión cuantizada y empaquetada en formato MXQ del modelo de clasificación de imágenes FlexiViT-Small, originalmente publicado en la librería `timm` con el identificador `timm/flexivit_small.1200ep_in1k`. Lo distribuye mobilint, empresa especializada en aceleradores de inferencia, como parte de su catálogo de modelos optimizados para su toolchain y sus aceleradores Aries-RB.

El modelo resuelve el problema de clasificación de imágenes en 1.000 clases de ImageNet, pero su interés principal no está en la precisión sino en el formato de despliegue: un artefacto MXQv7 de 27,2 MB (27.247.499 bytes) listo para ejecutarse en el hardware de mobilint con cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`). Frente al checkpoint original de `timm`, que se distribuye en PyTorch, esta variante está cuantizada de forma asimétrica (variante `c0923-asym-qronos`) y orientada a producción en dispositivos.

La relevancia es acotada: es un modelo de nicho, con 9 descargas y 0 likes en el momento de la consulta, pensado para quien ya opera el stack de mobilint. La precisión reportada en la release check 1.5.1 es de 0,82302 de top-1 en las 50.000 muestras de validación de ImageNet, con una retención del 99,74 % respecto al modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con patch size flexible (FlexiViT), según el modelo base `timm/flexivit_small.1200ep_in1k` |
| Parametros totales | No disponible de forma explícita en la información proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación de imágenes; resolución de entrada no especificada) |
| Tipos de cuantizacion | Cuantización asimétrica (variante `c0923-asym-qronos`), formato MXQv7 |
| Idiomas soportados | No disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`), tamaño 27.247.499 bytes; SHA-256 `0fdb8d1c0b3e81cccb990a7410faa527b6126ecf042431ceb28e1e9d14c0eb48` |

## Arquitectura y entrenamiento

El modelo base es FlexiViT-Small, un Vision Transformer de la familia FlexiViT que permite variar el tamaño de parche en tiempo de inferencia, lo que habilita un compromiso flexible entre coste computacional y precisión. El checkpoint de origen en `timm` corresponde a un entrenamiento de 1.200 épocas sobre ImageNet-1k (`flexivit_small.1200ep_in1k`), con resolución de entrada estándar de 224×224 en el pipeline de `timm`.

La versión distribuida por mobilint no reentrena el modelo: aplica cuantización asimétrica y lo compila para su toolchain (hash `2ce0bc8a4676`, release 1.5.1, run `20261205T102506Z-4f11ab0a`). El artefacto soporta cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) y un esquema de inferencia `all`. La retención de precisión tras la cuantización es del 99,7407 % en top-1, lo que indica una degradación mínima respecto al modelo en punto flotante. No se documentan detalles sobre el proceso de calibración, el número de bits de la cuantización ni la composición exacta del dataset de calibración.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia cuantizada en formato MXQv7 con cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`.
- Ejecución en el acelerador Aries-RB de mobilint mediante la librería `mobilint`.
- Sin soporte de generación de texto, razonamiento, código, matemáticas ni visión generativa.
- Sin soporte de tool calling, function calling ni agentes.
- Sin capacidades multilingües (no hay componente de lenguaje).
- Sin modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con acelerador Aries-RB: el artefacto MXQv7 de 27,2 MB se carga directamente en el hardware de mobilint sin conversión adicional, lo que simplifica el despliegue en cámaras inteligentes o equipos industriales.
- Filtrado previo en pipelines de visión: usar el modelo como primera etapa para descartar o etiquetar imágenes antes de pasar a un modelo mayor, aprovechando su bajo coste de inferencia.
- Control de calidad en líneas de producción: clasificación de piezas o productos en categorías predefinidas mapeadas a las clases de ImageNet, con latencia baja gracias a la cuantización.
- Moderación de contenido basada en categorías visuales: detección de clases sensibles de ImageNet como paso previo a revisión humana.
- Benchmarking de la toolchain de mobilint: el modelo sirve como referencia reproducible (release check 1.5.1, 50.000 muestras) para validar versiones del compilador y del runtime.
- Investigación sobre cuantización: comparar la precisión del checkpoint original de `timm` (0,8259 aproximado en top-1 según la retención reportada) frente a la variante asimétrica MXQ para estudiar el impacto de la cuantización en ViT pequeños.
- Clasificación embebida en robots o drones: el tamaño reducido del artefacto y los modos `global4`/`global8` permiten ajustar el consumo según las restricciones de energía del dispositivo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,82302 | Release check 1.5.1, run `20261205T102506Z-4f11ab0a` |
| ImageNet-1k (val, 50.000 muestras) | Retención top-1 | 99,7407 % | Respecto al modelo base en punto flotante |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto MXQv7 ocupa 27,2 MB en disco, pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: no aplica; el modelo está compilado para el acelerador Aries-RB de mobilint, no para GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible. No se documenta ejecución en RTX 4090, RTX 3090 ni similares.
- Opciones de despliegue: librería `mobilint` con el runtime de Aries-RB. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (son stacks de lenguaje, no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/FlexiViT_Small | No disponible | No aplica | 0,82302 | Apache 2.0 | MXQv7 | Hugging Face (9 descargas) |
| timm/flexivit_small.1200ep_in1k | No disponible | No aplica | No disponible en la información | Apache 2.0 | PyTorch (safetensors) | Hugging Face vía `timm` |
| ViT-Small/16 (timm) | No disponible | No aplica | No disponible en la información | Apache 2.0 | PyTorch | Hugging Face vía `timm` |

La comparación directa más relevante es con el checkpoint original de `timm`, del que esta versión deriva. No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El modelo está compilado exclusivamente para el acelerador Aries-RB de mobilint; no es ejecutable en GPU convencionales ni en CPU sin el runtime propietario.
- La cuantización asimétrica introduce una pérdida de precisión del 0,26 % en top-1 respecto al modelo base; en dominios distintos de ImageNet el impacto podría ser mayor y no está medido.
- Al ser un clasificador de ImageNet-1k, hereda los sesgos de ese dataset: clases desbalanceadas, etiquetas culturalmente sesgadas y ausencia de categorías fuera de las 1.000 clases.
- No hay información sobre el dataset de calibración de la cuantización, lo que impide evaluar su representatividad.
- La licencia Apache 2.0 permite uso comercial, pero el uso del artefacto MXQ puede estar sujeto a los términos del runtime de mobilint, no detallados en la model card.
- El modelo no genera texto ni razona; cualquier uso que requiera comprensión semántica o interacción conversacional queda fuera de su alcance.
- El número de descargas (9) y likes (0) indica una adopción muy limitada, con escasa validación comunitaria.
- No se especifica la resolución de entrada soportada ni si los modos `global4`/`global8` alteran la precisión reportada.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/FlexiViT_Small
- Repositorio de modelos de mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/FlexiVit_Small
- Modelo base en `timm`: https://github.com/huggingface/pytorch-image-models
- Checkpoint base en Hugging Face: https://huggingface.co/timm/flexivit_small.1200ep_in1k
