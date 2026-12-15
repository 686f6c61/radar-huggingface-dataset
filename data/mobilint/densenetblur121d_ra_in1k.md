# mobilint/densenetblur121d_ra_in1k

## Resumen

`densenetblur121d_ra_in1k` es una conversión al formato MXQ (MXQv7) del checkpoint `timm/densenetblur121d.ra_in1k`, un clasificador de imágenes DenseNet con bloques de convolución con desenfoque (*blur*) y entrenamiento con *RandAugment* sobre ImageNet-1k. La publicación corre a cargo de Mobilint, que distribuye el modelo empaquetado para su toolchain de compilación e inferencia (`mobilint`, familia `aries-rb`), con modos de ejecución `single`, `multi`, `global4` y `global8`.

El modelo resuelve clasificación de imágenes en 1.000 clases de ImageNet. Su interés práctico no está en la arquitectura en sí (un DenseNet-BC de 2017), sino en que Mobilint publica un artefacto ya compilado y verificado con métricas reproducibles: 0,77068 de top-1 sobre las 50.000 imágenes de validación de ImageNet, con una retención del 99,68 % respecto al checkpoint original. El fichero pesa 15.819.632 bytes (unos 15,8 MB), lo que indica una cuantización agresiva orientada a aceleradores de bajo consumo.

Es relevante para desarrolladores que despliegan visión por computador en hardware NPU/edge de Mobilint y necesitan un clasificador ligero con licencia Apache-2.0 y trazabilidad de release (run `20261205T111608Z-3e0d060b`, toolchain `2ce0bc8a4676`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet con convoluciones *blur* (DenseNet-BC, bloque `blur121d`) |
| Parametros totales | no disponible (el repositorio declara 0,0 GB y el artefacto MXQ ocupa 15.819.632 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible (artefacto precompilado en MXQv7; no se detalla el esquema de cuantización) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente de texto) |
| Licencia | Apache-2.0 (código timm Apache-2.0; la model card del checkpoint declara Apache-2.0) |
| Formato de pesos | MXQ (MXQv7), almacenado en `aries-rb/` |

## Arquitectura y entrenamiento

La arquitectura subyacente es una DenseNet-BC con *blur pooling* y convoluciones con filtro de desenfoque en las transiciones entre bloques densos, variante introducida en `timm` como `densenetblur121d`. Las conexiones densas concatenan los mapas de características de todas las capas previas dentro de cada bloque, lo que reduce el número de parámetros frente a una ResNet de precisión comparable a costa de mayor consumo de memoria de activaciones. El sufijo `ra_in1k` indica que el entrenamiento utilizó *RandAugment* sobre el conjunto ImageNet-1k (1.000 clases).

No se dispone de detalles sobre el número exacto de tokens o épocas, la composición del dataset más allá de ImageNet-1k, ni si se aplicaron técnicas de regularización adicionales como *mixup* o *cutmix*. Tampoco se documenta el proceso de compilación a MXQv7 ni el esquema de cuantización empleado por la toolchain de Mobilint. La innovación destacable de esta publicación es operativa: el artefacto se valida con un *release check* reproducible que reporta precisión top-1, retención frente al original y hashes SHA-256 de datos de evaluación.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de características visuales (representaciones intermedias de los bloques densos), aprovechable para *transfer learning* o *feature extraction*.
- Ejecución en cuatro modos de compilación declarados: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelización o *batching* en el runtime de Mobilint.
- No soporta *tool calling*, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente discriminativo de visión.
- Sin capacidades multilingües ni de audio.
- No dispone de modo de razonamiento (*thinking*) ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con aceleradores Mobilint: el artefacto MXQv7 está precompilado para la toolchain `aries-rb`, por lo que se carga directamente en el runtime sin conversión adicional, con un peso de 15,8 MB adecuado para memoria limitada.
- Filtrado y moderación de contenido visual en pipelines de subida: clasificar imágenes entrantes en las 1.000 categorías de ImageNet como primera etapa de un sistema de moderación o enrutado.
- Etiquetado automático de catálogos de producto: asignar categorías gruesas a imágenes de inventario antes de un refinamiento con un modelo mayor o con revisión humana.
- Extracción de características para búsqueda visual: usar las activaciones de los bloques densos como *embeddings* para indexar y recuperar imágenes similares en un motor de búsqueda interno.
- *Preprocesado* en sistemas de visión mayores: actuar como clasificador rápido de primera etapa que descarta o enruta imágenes antes de invocar modelos más costosos (detección, segmentación, VLM).
- Validación de pipelines de despliegue: al incluir métricas de *release check* reproducibles (top-1 0,77068 sobre 50.000 muestras y hashes de evaluación), sirve como modelo de referencia para verificar que una integración de runtime no degrada la precisión.
- Docencia y experimentación con cuantización: comparar el comportamiento del checkpoint original de `timm` frente al artefacto MXQ para estudiar la pérdida de precisión introducida por la compilación (retención del 99,68 %).

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,77068 | 50.000 muestras de validación | Release check 1.5.1, run `20261205T111608Z-3e0d060b`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | Retención top-1 | 99,6844 % | 50.000 muestras | Respecto al checkpoint de referencia |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQ ocupa 15,8 MB, por lo que el peso en memoria es muy reducido y el consumo dominante será el de activaciones según el tamaño de lote y la resolución de entrada.
- GPU recomendadas: no disponible. El modelo está empaquetado para el runtime `mobilint` / `aries-rb`, no para GPU de propósito general.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, pero no hay soporte documentado fuera del runtime de Mobilint en la información proporcionada.
- Opciones de despliegue: runtime `mobilint` con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son runtimes de texto y no aplican a este artefacto).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/densenetblur121d_ra_in1k` (MXQ) | no disponible (peso 15,8 MB) | imagen | 0,77068 (release check) | Apache-2.0 | Hugging Face, runtime Mobilint |
| `timm/densenetblur121d.ra_in1k` (original) | no disponible en la información | imagen | no disponible en la información | Apache-2.0 | Hugging Face, PyTorch/timm |
| Otras variantes DenseNet de `timm` | no disponible | imagen | no disponible | Apache-2.0 | Hugging Face, PyTorch/timm |

La comparación directa con alternativas de la misma categoría (ResNet, EfficientNet, ConvNeXt en `timm`) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes en 1.000 clases de ImageNet; no generaliza a categorías fuera de ese vocabulario sin reentrenamiento o *fine-tuning*.
- Sesgos conocidos: hereda los sesgos de ImageNet-1k en la distribución de clases y en la representación de personas y objetos; no se documenta ningún análisis de sesgo.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea con alta confianza en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: no aplica; no hay componente textual.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la publicación no concede derechos adicionales y que la licencia upstream de `timm` sigue siendo aplicable. No se registraron términos de dataset para ImageNet-1k en el onboarding, lo que conviene verificar antes de un uso comercial.
- Caveat de producción: el artefacto está acoplado a la toolchain y al runtime de Mobilint (`aries-rb`, MXQv7); no es portable a PyTorch, ONNX Runtime u otros motores sin reconversión.
- El repositorio declara un tamaño de 0,0 GB y 0 descargas, lo que sugiere una publicación muy reciente o de nicho; conviene validar la integración con el runtime antes de depender de ella.
- La precisión reportada (0,77068) corresponde a un *release check* concreto; no se documenta variabilidad entre ejecuciones ni intervalo de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/densenetblur121d_ra_in1k
- Checkpoint original en timm: https://huggingface.co/timm/densenetblur121d.ra_in1k/tree/3ba62c856db54283ec4884b6b622d9897eddccb5
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/densenetblur121d_ra_in1k
