# mobilint/swinv2_cr_small_224_sw_in1k

## Resumen

`swinv2_cr_small_224_sw_in1k` es un modelo de clasificación de imágenes basado en la arquitectura Swin Transformer V2 con bloques de convolución reducida (CR, de *Convolutional Reduction*), publicado por Mobilint como artefacto compilado en formato MXQv7 para su plataforma Aries-RB. El modelo original procede del repositorio `pytorch-image-models` (timm) de Hugging Face y fue entrenado con el conjunto ImageNet-1k. Su cometido es la clasificación de imágenes de 224x224 píxeles en las 1.000 clases de ImageNet.

La relevancia de esta publicación no reside en una innovación algorítmica propia, sino en su empaquetado: Mobilint distribuye el checkpoint ya compilado y verificado para su hardware Aries-RB, con modos de ejecución predefinidos (single, multi, global4, global8) y una evaluación reproducible sobre las 50.000 muestras de validación de ImageNet. El modelo reporta una precisión top-1 de 0,83042, con una retención de precisión del 99,92 % respecto al checkpoint original.

La ficha describe una variante de SwinV2-Small con aproximadamente 50 millones de parámetros, ventana de atención de 224x224 y licencia Apache-2.0 tanto para el código de timm como para el checkpoint declarado. Es un modelo de visión clásico, no generativo, orientado a inferencia de clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer V2 con bloques de convolución reducida (swinv2_cr) |
| Parametros totales | no disponible (la variante SwinV2-Small de timm ronda los 50 M, dato no explicitado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen 224x224 píxeles |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario de Mobilint; no se documentan niveles de cuantización) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado de Mobilint); origen timm en safetensors/PyTorch |
| Tamano del repo | 0,1 GB (69.109.471 bytes, SHA-256 `08b6516a3518fc5dd72539a458a959f7cbbf2242d4a1a4874f6744cf7a542622`) |
| Modos de ejecucion soportados | single, multi, global4, global8 |
| Pipeline | image-classification |
| Dataset de entrenamiento | ImageNet-1k |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Swin Transformer V2 en su variante `cr` (convolución reducida), que sustituye la reducción de parches mediante *patch merging* por capas convolucionales en los bloques de reducción de resolución. Swin V2 introduce mejoras sobre Swin V1 como el *residual post-normalization*, atención con escala coseno y ventanas desplazadas con mayor estabilidad en el entrenamiento a resoluciones crecientes. La entrada es de 224x224 píxeles, con ventanas de atención locales y desplazamiento entre capas.

El entrenamiento se realizó sobre ImageNet-1k según la model card, siguiendo el recetario estándar de timm (`sw_in1k`). No se documentan en la información disponible detalles sobre número de tokens, composición del dataset, uso de RLHF/DPO (no aplica a un clasificador) ni técnicas de aumento de datos específicas. La innovación destacable de esta publicación es la compilación a MXQv7 con modos de ejecución `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelismo o agregación en el hardware Aries-RB, y la verificación de retención de precisión (99,92 %) frente al checkpoint original.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia sobre entradas de 224x224 píxeles.
- Ejecución compilada en hardware Aries-RB de Mobilint mediante el formato MXQv7.
- Cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador de visión puro).
- No dispone de modo de razonamiento (*thinking*) ni de procesamiento de audio o vídeo.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Aries-RB: el modelo ya está compilado en MXQv7 y verificado con una retención del 99,92 %, lo que permite desplegarlo directamente en la plataforma de Mobilint sin recompilación adicional.
- Filtrado y moderación de contenido visual: clasificar imágenes entrantes en categorías ImageNet para triaje automático en pipelines de subida de contenido, aprovechando la inferencia de bajo coste de un modelo de ~50 M de parámetros.
- Etiquetado automático de datasets: pre-anotar grandes volúmenes de imágenes con las 1.000 clases de ImageNet antes de una revisión humana, reduciendo el coste de anotación manual.
- Sistemas de búsqueda visual por categoría: indexar imágenes por su clase predicha para habilitar búsquedas filtradas por categoría en catálogos o archivos fotográficos.
- Clasificación en el borde (edge) con hardware dedicado: al ser un modelo pequeño (~0,1 GB en MXQv7) y con modos `global4`/`global8` para agregación, es adecuado para despliegues en dispositivos con acelerador Aries-RB donde no cabe un modelo de visión de mayor tamaño.
- Benchmark de referencia para validación de toolchains: el JSON de release check (run `20261205T111608Z-6dea35d3`, toolchain `2ce0bc8a4676`) sirve como caso de prueba reproducible para verificar la corrección de compiladores y cuantizadores en la plataforma Mobilint.
- Prototipado de pipelines de visión: usar el checkpoint timm original para experimentar y luego desplegar la versión MXQv7 compilada, manteniendo coherencia de precisión gracias a la retención documentada.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,83042 | ImageNet-1k (val) | 50.000 |
| Retencion top-1 vs. original | 99,92 % | ImageNet-1k (val) | 50.000 |

Datos de la release check 1.5.1 (run `20261205T111608Z-6dea35d3`, toolchain `2ce0bc8a4676`). No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa 69.109.471 bytes (~66 MB), por lo que la huella en memoria es reducida y compatible con aceleradores de gama baja.
- GPU recomendadas: no disponible; el modelo está orientado a la plataforma Aries-RB de Mobilint, no a GPU convencionales.
- Cabe en GPU consumer: previsiblemente sí por tamaño (~50 M de parámetros), pero no se documenta soporte de ejecución en CUDA ni en GPUs consumer en la información disponible.
- Opciones de despliegue: runtime de Mobilint para Aries-RB (formato MXQv7); para el checkpoint original de timm, PyTorch/timm. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| swinv2_cr_small_224_sw_in1k (este) | ~50 M (no explicitado) | 224x224 | 0,83042 (verificado) | Apache-2.0 | MXQv7 (Mobilint) y timm |
| swinv2_cr_small_224 (timm, original) | ~50 M | 224x224 | no disponible en la informacion | Apache-2.0 | timm / Hugging Face |
| Otras variantes SwinV2 de timm | no disponible | 224x224 | no disponible | Apache-2.0 | timm |

No se dispone en la información proporcionada de resultados de benchmarks de modelos alternativos para una comparativa cuantitativa rigurosa; la comparativa se limita a señalar que este artefacto es una recompilación verificada del checkpoint `swinv2_cr_small_224.sw_in1k` de timm con retención del 99,92 % de precisión.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1.000 clases de ImageNet; no generaliza a categorías fuera de ese vocabulario sin reentrenamiento.
- Riesgo de sesgo heredado de ImageNet-1k: desequilibrios de clase y sesgos demográficos y geográficos del dataset original.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en imágenes fuera de distribución; no hay mecanismo de abstención documentado.
- El formato MXQv7 es propietario de Mobilint y está ligado a la plataforma Aries-RB; la portabilidad a otros runtimes no está garantizada.
- La model card no documenta los términos del dataset de entrenamiento (ImageNet-1k) más allá de la licencia del checkpoint; conviene revisar las condiciones de uso de ImageNet para aplicaciones comerciales.
- No se documentan niveles de cuantización ni su impacto en precisión más allá del dato global de retención.
- Las fechas de creación y actualización del repositorio (2026) y el número de descargas (0) indican una publicación reciente y sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/swinv2_cr_small_224_sw_in1k
- Checkpoint original en timm: https://huggingface.co/timm/swinv2_cr_small_224.sw_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/swinv2_cr_small_224_sw_in1k
