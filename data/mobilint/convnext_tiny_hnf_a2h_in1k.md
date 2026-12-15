# mobilint/convnext_tiny_hnf_a2h_in1k

## Resumen

`convnext_tiny_hnf_a2h_in1k` es una versión compilada y empaquetada del conocido modelo de clasificación de imágenes ConvNeXt-Tiny de la familia `timm` (PyTorch Image Models), publicada por Mobilint. El modelo original se entrenó sobre ImageNet-1k y corresponde a la variante `hnf.a2h_in1k`, que emplea el diseño ConvNeXt con normalización por canales y la receta de aumento de datos "a2h" (augment-and-handle). Mobilint redistribuye el checkpoint en su formato propietario MXQ (versión 7) orientado a su acelerador Aries-RB, con el objetivo de ejecutar inferencia de clasificación de imágenes de forma optimizada sobre su hardware.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una reempaquetadura de un backbone ConvNeXt-Tiny ya establecido, con una precisión top-1 verificada de 0,82456 sobre los 50.000 ejemplos de validación de ImageNet. La retención de precisión respecto al modelo original es del 99,84 %, lo que indica que la compilación a MXQ introduce una degradación mínima. El modelo está pensado para despliegues de visión por computador en el acelerador Aries-RB, no para uso general en GPU.

ConvNeXt-Tiny es una red convolucional pura de aproximadamente 28 millones de parámetros, sin mecanismos de atención, lo que la hace especialmente adecuada para inferencia de baja latencia en clasificación de imágenes. Esta publicación concreta no incluye pesos en safetensors ni GGUF, sino únicamente el artefacto MXQ para el runtime de Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (red convolucional pura, sin atención) |
| Parametros totales | no disponible en la informacion proporcionada (ConvNeXt-Tiny estandar: ~28 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es MXQv7 compilado |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (runtime Mobilint); no se publican safetensors ni GGUF |
| Tamano del artefacto | 30.871.231 bytes (~30,9 MB) |
| SHA-256 | 7806aec5de5429c72b96712a33f7caf141eec2aa0d86f7b5c92e61e455d30f22 |
| Modos soportados | single, multi, global4, global8 |
| Dataset de entrenamiento | ImageNet-1k |
| Release check | 1.5.1, run 20261205T111608Z-dcfd4048, toolchain 2ce0bc8a4676 |

## Arquitectura y entrenamiento

La arquitectura subyacente es ConvNeXt-Tiny, un diseño puramente convolucional que moderniza ResNet incorporando kernels grandes (7x7), normalización LayerNorm en lugar de BatchNorm, activaciones GELU y una proporción invertida de bloques (más profundidad en las etapas iniciales). La variante `hnf` aplica normalización por canales y la receta `a2h_in1k` corresponde a un esquema de aumento de datos agresivo entrenado sobre ImageNet-1k. No se dispone de información detallada sobre el número exacto de tokens/épocas, composición del dataset ni si hubo fases de ajuste fino adicionales en la información proporcionada.

La innovación principal de esta publicación no está en el modelo en sí, sino en su proceso de compilación: Mobilint convierte el checkpoint de `timm` a su formato MXQv7 mediante su toolchain (hash `2ce0bc8a4676`) y verifica la precisión resultante sobre el conjunto de validación completo de ImageNet. El informe de release check documenta una retención de precisión top-1 del 99,84 % respecto al modelo de referencia, lo que valida que la compilación preserva el comportamiento del original. Se soportan cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), que probablemente corresponden a distintas estrategias de paralelización o batching en el acelerador Aries-RB.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia optimizada sobre el acelerador Aries-RB de Mobilint mediante el runtime `mobilint`.
- Ejecución en cuatro modos de compilación (`single`, `multi`, `global4`, `global8`) para adaptarse a distintos perfiles de despliegue.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Aries-RB: el modelo se despliega con el runtime de Mobilint para etiquetar imágenes en 1.000 categorías con una precisión top-1 de 0,82456, adecuado para pipelines de visión en el borde con aceleración dedicada.
- Moderación de contenido visual: clasificación rápida de imágenes entrantes en categorías predefinidas para filtrar contenido antes de su publicación, aprovechando la baja latencia de una red convolucional pura.
- Organización automática de bibliotecas de imágenes: etiquetado de fotos en un repositorio para habilitar búsqueda por categoría, usando el modelo como extractor de clase sobre lotes de imágenes.
- Control de calidad industrial: inspección visual de productos en línea de producción donde se requiere clasificación binaria o multiclase rápida y determinista, sin dependencia de GPU de propósito general.
- Preprocesado para sistemas de recuperación visual: uso del modelo como clasificador previo para enrutar imágenes a modelos más específicos según su categoría ImageNet.
- Evaluación comparativa de compiladores: el artefacto sirve como referencia para validar que el toolchain MXQ de Mobilint mantiene la precisión del checkpoint original (retención del 99,84 %), útil en procesos de verificación de releases.
- Prototipado en investigación de visión: punto de partida reproducible con precisión documentada sobre ImageNet-1k para experimentos que requieran un backbone ConvNeXt-Tiny ya validado.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,82456 |
| Retencion respecto al modelo original | Top-1 accuracy | 99,84 % |
| Protocolo | imagenet/imagenet-top1@1 | — |
| Conjunto de evaluacion | imagenet/val/all-50000 | — |

No se han publicado resultados de benchmarks adicionales (por ejemplo, throughput, latencia o comparativas con otros modelos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el artefacto MXQv7 está compilado específicamente para el acelerador Aries-RB de Mobilint.
- GPU recomendadas: no aplica; el modelo está orientado al acelerador Aries-RB, no a GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; no se publican pesos en formatos estándar (safetensors, GGUF) que permitan ejecución directa en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: runtime `mobilint` con el artefacto MXQv7; no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de clasificación de imágenes).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| convnext_tiny_hnf_a2h_in1k (Mobilint) | ~28 M (no confirmado en la ficha) | no aplica | 0,82456 | Apache-2.0 | MXQv7, runtime Mobilint |
| timm/convnext_tiny_hnf.a2h_in1k (original) | ~28 M | no aplica | no disponible en la informacion | Apache-2.0 | safetensors / PyTorch (timm) |
| Otras variantes ConvNeXt-Tiny de timm | ~28 M | no aplica | no disponible en la informacion | Apache-2.0 | safetensors / PyTorch (timm) |

La comparativa se limita al modelo original de `timm` del que deriva esta publicación. No se dispone de datos de benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo clasifica en las 1.000 clases de ImageNet-1k; no es un modelo generativo ni de lenguaje.
- No se publican pesos en safetensors ni GGUF, por lo que no puede ejecutarse fuera del runtime `mobilint` ni en GPU convencionales sin reconversión.
- La precisión top-1 de 0,82456 corresponde a la validación de ImageNet-1k; el rendimiento en dominios fuera de distribución (imágenes médicas, satelitales, etc.) no está documentado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en clases ambiguas o imágenes atípicas.
- Sesgos conocidos: no se documentan en la información proporcionada; hereda los sesgos del dataset ImageNet-1k.
- La licencia Apache-2.0 permite uso comercial, pero el modelo original de `timm` mantiene su licencia y la publicación no otorga derechos adicionales.
- No se registraron términos de uso del dataset de entrenamiento (ImageNet-1k) en el proceso de onboarding; conviene verificar las condiciones de ImageNet para uso comercial.
- El tamaño del repositorio se reporta como 0.0 GB en los metadatos de Hugging Face, aunque el artefacto MXQ tiene ~30,9 MB; posible inconsistencia en los metadatos.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta, lo que indica una disponibilidad muy reciente o poco difundida.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/convnext_tiny_hnf_a2h_in1k
- Modelo original en timm (Hugging Face): https://huggingface.co/timm/convnext_tiny_hnf.a2h_in1k/blob/6d8edbd272575af5fce38195b01cfd544f7bb3f6/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/convnext_tiny_hnf_a2h_in1k
