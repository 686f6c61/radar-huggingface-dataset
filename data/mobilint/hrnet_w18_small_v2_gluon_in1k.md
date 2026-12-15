# mobilint/hrnet_w18_small_v2_gluon_in1k

## Resumen

`mobilint/hrnet_w18_small_v2_gluon_in1k` es una exportación a formato MXQv7 del conocido clasificador de imágenes HRNet-W18 Small v2, originalmente entrenado en ImageNet-1k y distribuido en la colección `timm` (PyTorch Image Models). El modelo lo publica Mobilint, fabricante de aceleradores de inferencia (NPU Aries-RB), y está pensado para ejecutarse sobre su toolchain propietaria en lugar de en frameworks de propósito general como PyTorch o ONNX Runtime.

Se trata de un clasificador de imágenes de propósito general, no de un modelo generativo: recibe una imagen y devuelve una distribución de probabilidad sobre las 1.000 clases de ImageNet. Su relevancia radica en que Mobilint lo distribuye como artefacto verificado (release check 1.5.1) con métricas reproducibles (78,048 % de top-1 sobre las 50.000 imágenes de validación de ImageNet) y modos de ejecución precompilados (`single`, `multi`, `global4`, `global8`), lo que facilita el despliegue en hardware de borde con NPU.

La ficha describe el modelo tal como se distribuye en este repositorio: un checkpoint HRNet-W18 Small v2 en formato MXQv7, con licencia Apache-2.0 heredada de `timm`, sin datos adicionales de entrenamiento ni de arquitectura más allá de los que declara la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HRNet (High-Resolution Network), variante W18 Small v2 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible (formato MXQv7 propietario de Mobilint) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (tamaño 25.126.863 bytes; SHA-256 `690848ad0287f3074c5b5e2697bc6cfb07a2e69c9b72f356fa409a3ce2372536`) |

Otros datos declarados en la model card:

| Campo | Valor |
|---|---|
| Pipeline | `image-classification` |
| Librería | `mobilint` |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |
| Release check | 1.5.1, run `20261205T111608Z-6fed9535`, toolchain `2ce0bc8a4676` |
| Variante | `baseline-setcal` |
| Esquema de compilación | `inference_scheme: all` |
| Dataset de entrenamiento | ImageNet-1k |
| Dataset de evaluación | ImageNet val, 50.000 muestras |

## Arquitectura y entrenamiento

HRNet (High-Resolution Network) es una arquitectura de visión por computador diseñada para mantener representaciones de alta resolución a lo largo de toda la red. En lugar de aplicar una única reducción progresiva de resolución seguida de una recuperación mediante upsampling (como en las redes encoder-decoder clásicas), HRNet mantiene en paralelo varias ramas a distintas resoluciones y las fusiona repetidamente, de modo que la rama de mayor resolución nunca pierde información espacial. La variante W18 Small v2 reduce el número de bloques y canales respecto a HRNet-W18 estándar, lo que la hace adecuada para entornos con presupuesto de cómputo limitado.

El checkpoint original procede de `timm/hrnet_w18_small_v2.gluon_in1k`, entrenado sobre ImageNet-1k (1.000 clases). La model card no documenta el número de tokens, épocas, recetas de aumento de datos, ni si hubo destilación o ajuste fino posterior. Tampoco se describe el proceso de conversión a MXQv7 ni qué transformaciones (cuantización, plegado de operadores, fusión de capas) aplica Mobilint durante la compilación. Lo único verificable es que el artefacto final se ejecuta sobre la toolchain de Mobilint y que el resultado de la release check reporta una retención del 99,8056 % de la precisión top-1 respecto al modelo de referencia.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia sobre NPU Aries-RB de Mobilint mediante la librería `mobilint`.
- Cuatro modos de ejecución precompilados: `single`, `multi`, `global4` y `global8` (la model card no detalla qué implica cada uno; por el nombre, parecen corresponder a distintos grados de paralelismo o reparto de trabajo entre núcleos).
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en el borde sobre hardware Aries-RB: el modelo está compilado específicamente para la NPU de Mobilint, por lo que se usaría como bloque de inferencia en dispositivos con ese acelerador, con los modos `single` o `multi` según el número de núcleos disponibles.
- Filtrado previo en pipelines de visión: como clasificador rápido de 1.000 clases, puede actuar como primera etapa para descartar o etiquetar imágenes antes de pasar a un modelo más costoso (detección, segmentación o un VLM).
- Moderación y triaje de contenido visual: clasificar imágenes entrantes en categorías amplias de ImageNet para enrutar revisiones manuales o aplicar políticas por clase.
- Indexación y búsqueda de imágenes: generar etiquetas de clase para un catálogo y construir un índice por categoría sin necesidad de un modelo de embeddings.
- Clasificación en aplicaciones industriales de inspección: si las clases de interés están cubiertas por ImageNet, se puede reutilizar el modelo como base congelada y añadir una cabeza lineal entrenada con datos propios, siempre que el formato MXQv7 lo permita (no documentado).
- Benchmarking de la toolchain de Mobilint: el artefacto incluye métricas reproducibles (top-1 0,78048 sobre 50.000 muestras) y un run_id, por lo que sirve para validar el rendimiento de la NPU y de la versión 1.5.1 de la toolchain en entornos de integración continua.
- Evaluación comparativa de cuantización: al declarar una retención del 99,8056 % de top-1, el modelo permite medir la pérdida introducida por la compilación a MXQv7 frente al checkpoint original de `timm`.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet | top-1 accuracy | 0,78048 (78,048 %) | ImageNet val, 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-6fed9535` |
| ImageNet | retención de top-1 | 99,8056 % | — | Respecto al modelo de referencia |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 25.126.863 bytes (aproximadamente 24 MiB), pero la model card no indica el consumo de memoria en ejecución ni el formato interno de los pesos.
- GPU recomendadas: no aplica. El modelo está compilado para la NPU Aries-RB de Mobilint y la librería `mobilint`; no se documenta soporte para GPU NVIDIA, AMD ni Apple Silicon.
- Compatibilidad con GPU de consumo: no disponible. No hay evidencia en la model card de que el checkpoint MXQv7 pueda ejecutarse en una RTX 4090, RTX 3090 u otra GPU de consumo.
- Opciones de despliegue: toolchain de Mobilint (release 1.5.1) con los modos `single`, `multi`, `global4` y `global8`. No se mencionan vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime, aunque la etiqueta `onnx` aparece en los tags del repositorio; la model card no explica su relación con el formato MXQv7.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mobilint/hrnet_w18_small_v2_gluon_in1k` | HRNet-W18 Small v2 | no disponible | no aplica | 0,78048 (release check Mobilint) | Apache-2.0 | Hugging Face (formato MXQv7) |
| `timm/hrnet_w18_small_v2.gluon_in1k` | HRNet-W18 Small v2 | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (checkpoint original) |
| Otras variantes HRNet-W18 de `timm` | HRNet-W18 | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| ResNet-18 (referencia de tamaño similar) | ResNet | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 (timm) | Hugging Face |

La comparativa se limita a señalar la relación con el checkpoint original de `timm`, del que deriva, y con otras familias de clasificadores de tamaño comparable. No se dispone de cifras de parámetros ni de precisión de los modelos alternativos en la información proporcionada, por lo que no se incluyen valores que no estén verificados.

## Limitaciones y advertencias

- El modelo solo clasifica en las 1.000 clases de ImageNet-1k; cualquier aplicación fuera de ese vocabulario requiere reentrenamiento o una cabeza adicional, y la model card no documenta si el formato MXQv7 permite ese ajuste.
- No hay información sobre sesgos del checkpoint: al estar entrenado en ImageNet-1k, hereda los sesgos de etiquetado y de representación de ese dataset, pero no se cuantifican en la documentación disponible.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de clasificación errónea en clases visualmente próximas o en imágenes fuera de distribución; no se reportan métricas de calibración ni de confianza.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia upstream de `timm` sigue siendo aplicable y de que la publicación no concede derechos adicionales. No se registró un análisis de los términos del dataset ImageNet-1k en el onboarding.
- El formato MXQv7 es propietario de Mobilint; no se documenta compatibilidad con herramientas estándar de inspección, conversión o cuantización, lo que limita la portabilidad y la reproducibilidad fuera de su toolchain.
- La model card no detalla qué hacen los modos `single`, `multi`, `global4` y `global8`, ni sus implicaciones de rendimiento o consumo.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación declarada es 2026-12-15; se trata de un artefacto reciente y sin validación externa conocida.
- No se documenta el proceso de compilación ni la pérdida de precisión por capa; solo se reporta la retención agregada de top-1 (99,8056 %).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/hrnet_w18_small_v2_gluon_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/hrnet_w18_small_v2.gluon_in1k/blob/8c7f846d1b5e698984dfdce919128c26a6883546/README.md
- Repositorio `timm`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm` (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/hrnet_w18_small_v2_gluon_in1k
