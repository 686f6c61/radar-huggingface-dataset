# mobilint/hgnetv2_b5_ssld_stage2_ft_in1k

## Resumen

`hgnetv2_b5_ssld_stage2_ft_in1k` es una conversión a formato MXQ del clasificador de imágenes HGNetV2-B5 publicado originalmente por el equipo de `timm` (Hugging Face) y empaquetado por Mobilint para su plataforma de aceleración NPU Aries-RB. El modelo resuelve la tarea de clasificación de imágenes en 1.000 clases (ImageNet-1k) y su interés radica en que Mobilint distribuye una versión compilada y verificada (release check 1.5.1) con precisión medida sobre el conjunto de validación completo de ImageNet (50.000 muestras), lo que permite evaluar el despliegue en hardware NPU sin recompilar.

La arquitectura subyacente es HGNetV2 (variante B5), una red convolucional jerárquica de la familia PP-HGNetV2 con entrenamiento en dos fases: preentrenamiento en ImageNet-22k con destilación SSLD (Self-Supervised Learning Distillation) y ajuste fino posterior en ImageNet-1k. El checkpoint se distribuye en formato MXQv7 con soporte para los modos de ejecución `single`, `multi`, `global4` y `global8`, y declara licencia Apache-2.0.

El modelo es relevante para desarrolladores que integran visión por computador en dispositivos con NPU Mobilint, ya que ofrece un artefacto listo para producción con hash SHA-256 verificable y métricas reproducibles, aunque no incluye información detallada sobre parámetros, contexto (no aplica, es un modelo de visión) ni requisitos de memoria en la documentación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGNetV2 (variante B5), red convolucional jerárquica |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario de Mobilint) |
| Idiomas soportados | no aplica (visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (42.956.015 bytes), SHA-256 `91fc48a97176acf9ac68130c18136153546eb951736a3d30dd36babcbfb68632` |
| Tarea | image-classification (ImageNet-1k, 1.000 clases) |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |
| Plataforma objetivo | NPU Aries-RB (Mobilint) |
| Librería | `mobilint` |

## Arquitectura y entrenamiento

HGNetV2 es una familia de redes convolucionales jerárquicas diseñada por Baidu (PP-HGNetV2) que combina bloques convolucionales con conexiones residuales y un diseño de "learnable affine" para mejorar la eficiencia de representación. La variante B5 corresponde al escalado de mayor capacidad de la familia. El checkpoint original de `timm` se entrenó en dos etapas: primero con destilación SSLD sobre ImageNet-22k (aproximadamente 14 millones de imágenes y 22.000 clases) y después con ajuste fino sobre ImageNet-1k. El sufijo `ssld_stage2_ft_in1k` refleja exactamente ese pipeline.

Mobilint no entrena el modelo: convierte el checkpoint de `timm` a su formato MXQv7 y ejecuta una verificación de release (release check 1.5.1, run `20261205T111608Z-034373c5`, toolchain `2ce0bc8a4676`) sobre las 50.000 imágenes de validación de ImageNet. El proceso de compilación usa `inference_scheme: all` y genera artefactos para los cuatro modos de ejecución mencionados. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) porque el modelo es puramente convolucional y no emplea mecanismos de atención.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia optimizada para NPU Aries-RB de Mobilint mediante el formato MXQv7.
- Ejecución en cuatro modos de paralelismo/escalado: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües (es un modelo de visión puro).
- No dispone de modo "thinking", visión generativa, audio ni otras modalidades.
- Salida limitada a logits de clasificación; no produce descripciones ni bounding boxes.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con NPU Mobilint: el modelo se despliega en Aries-RB para etiquetar imágenes en tiempo real en cámaras o sensores industriales, aprovechando los modos `single`/`multi` según el número de núcleos disponibles.
- Filtrado previo en pipelines de visión: usar la salida top-1/top-5 como etapa de triaje antes de modelos más costosos (detección, segmentación o VLM), reduciendo el cómputo aguas abajo.
- Control de calidad en líneas de producción: clasificar piezas o productos en categorías predefinidas (defecto/tipo) reentrenando la cabeza final sobre el backbone HGNetV2-B5 con datos propios.
- Moderación de contenido en plataformas: clasificación rápida de imágenes subidas por usuarios en categorías de ImageNet como paso previo a revisión humana o a modelos generativos.
- Indexación y búsqueda visual: extraer características del backbone para construir índices de similitud o sistemas de recuperación de imágenes por contenido.
- Benchmarking de hardware NPU: el artefacto incluye métricas reproducibles (top-1 0,84932 sobre 50.000 muestras) y hash SHA-256, lo que lo convierte en una referencia para validar el rendimiento de la toolchain de Mobilint en nuevas revisiones.
- Prototipado de clasificadores personalizados: partir del checkpoint preentrenado en ImageNet-22k/1k y aplicar fine-tuning con un conjunto pequeño para tareas de dominio específico.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,84932 (84,93 %) | ImageNet val | 50.000 |
| Retención top-1 | 99,76 % | ImageNet val | 50.000 |

Datos obtenidos del release check 1.5.1 (run `20261205T111608Z-034373c5`, toolchain `2ce0bc8a4676`) sobre `imagenet/val/all-50000`. El protocolo declarado es `imagenet/imagenet-top1@1`. No se han publicado resultados adicionales de benchmarks (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible en la documentación; el artefacto MXQv7 ocupa 42.956.015 bytes (aproximadamente 41 MB), por lo que el peso en memoria es reducido, pero Mobilint no publica el consumo de activaciones ni el pico de memoria en NPU.
- GPU recomendadas: no aplica; el modelo está compilado para NPU Aries-RB de Mobilint. No se documenta soporte para GPU NVIDIA/AMD en el artefacto MXQv7.
- Consumer GPU: no disponible; el formato MXQv7 no es ejecutable directamente en GPUs de consumo. Para GPU sería necesario usar el checkpoint original de `timm` en PyTorch (no incluido en este repositorio).
- Opciones de despliegue: runtime de Mobilint para Aries-RB con los modos `single`, `multi`, `global4` y `global8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hgnetv2_b5_ssld_stage2_ft_in1k (Mobilint, MXQ) | no disponible | no aplica | 84,93 % (medido) | Apache-2.0 | Hugging Face (mobilint) |
| hgnetv2_b5.ssld_stage2_ft_in1k (timm, PyTorch) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |
| Otras variantes HGNetV2 (B0–B4) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |
| Otras CNN de clasificación (p. ej. ConvNeXt, EfficientNet) | no disponible | no aplica | no disponible | variable | Hugging Face |

La comparativa se limita a señalar que la versión de Mobilint es una conversión del checkpoint de `timm` con métricas verificadas en su toolchain; no se dispone de datos de parámetros ni de resultados comparativos de otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de clasificación cerrado a las 1.000 clases de ImageNet-1k; no generaliza a categorías fuera de ese vocabulario sin reentrenamiento.
- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse sobre ImageNet-22k/1k hereda los sesgos de esas bases de datos (predominio de imágenes occidentales, clases desbalanceadas).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede asignar etiquetas erróneas con alta confianza en imágenes fuera de distribución.
- Limitaciones de idioma: no aplica (modelo de visión).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte que "The upstream license remains applicable; publication grants no additional rights" y que no se registraron términos de dataset en el onboarding, por lo que el uso de los datos de entrenamiento (ImageNet-1k/22k) puede estar sujeto a sus propias condiciones.
- El formato MXQv7 es propietario y solo ejecutable en hardware Mobilint; no es portable a otras plataformas sin reconversión.
- No se documentan requisitos de memoria, latencia ni throughput, lo que dificulta dimensionar despliegues en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto recién publicado (creado el 2026-12-15) sin validación comunitaria.
- El tamaño del repo se declara como 0.0 GB aunque el artefacto MXQ ocupa ~41 MB; posible inconsistencia en los metadatos de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/hgnetv2_b5_ssld_stage2_ft_in1k
- Checkpoint original en timm: https://huggingface.co/timm/hgnetv2_b5.ssld_stage2_ft_in1k
- Repositorio timm (pytorch-image-models): https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/hgnetv2_b5_ssld_stage2_ft_in1k
