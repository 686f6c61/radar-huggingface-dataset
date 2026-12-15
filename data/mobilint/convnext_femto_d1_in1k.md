# mobilint/convnext_femto_d1_in1k

## Resumen

`convnext_femto_d1_in1k` es una conversión del checkpoint `timm/convnext_femto.d1_in1k` de la librería `pytorch-image-models` (timm) al formato MXQv7 para su despliegue en el runtime `mobilint` sobre aceleradores Aries-RB. Se trata de un clasificador de imágenes ConvNeXt en su variante "femto", la más pequeña de la familia ConvNeXt de timm, entrenada sobre ImageNet-1k (1.000 clases, 50.000 imágenes de validación).

El modelo resuelve la tarea de clasificación de imágenes a nivel de imagen completa (un único top-1 por imagen), con un objetivo claro de eficiencia: el artefacto MXQ empacado ocupa 6.514.685 bytes (unos 6,5 MB), lo que lo hace apto para inferencia en dispositivos con recursos muy limitados. La model card reporta una precisión top-1 de 0,78626 sobre el conjunto de validación completo de ImageNet (50.000 muestras), con una retención del 99,89 % respecto al checkpoint de referencia.

Es relevante ahora porque permite ejecutar un clasificador ConvNeXt moderno en hardware edge con el runtime de Mobilint, manteniendo la licencia Apache-2.0 del checkpoint original y del código de timm. No es un modelo generativo ni multimodal: es un backbone de visión puro para clasificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt (variante femto, familia timm) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo de visión, entrada de imagen) |
| Tipos de cuantización | no disponible (artefacto MXQv7; modos de ejecución: `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto `aries-rb/`); checkpoint upstream en safetensors (timm) |

## Arquitectura y entrenamiento

Arquitectura ConvNeXt en su configuración femto, la más ligera de la familia dentro de timm. ConvNeXt es una red convolucional pura (no transformer) que moderniza el diseño de ResNet adoptando ideas de los transformers de visión: convoluciones depthwise de kernel 7x7, normalización LayerNorm en lugar de BatchNorm, activación GELU, menos bloques pero más anchos, y un esquema de downsample con capas de proyección. La variante femto reduce drásticamente el número de canales y bloques respecto a las variantes tiny/small/base/large.

El entrenamiento upstream corresponde al pipeline estándar de timm sobre ImageNet-1k (`d1_in1k`), es decir, 1.000 clases y el protocolo de entrenamiento de la librería. La model card no detalla el número de tokens/epochs, la composición exacta del dataset ni si hubo técnicas de aumento específicas; únicamente declara `imagenet-1k` como datos de entrenamiento y que no se registró ningún hallazgo sobre los términos del dataset durante el onboarding. No se menciona RLHF, DPO ni ninguna técnica de alineación (no aplica a un clasificador).

La innovación destacable de esta publicación no está en la arquitectura, sino en el empaquetado: el checkpoint se convierte a MXQv7 (formato propietario de Mobilint) y se valida con un release check (versión 1.5.1, run `20261205T111608Z-2426577e`, toolchain `2ce0bc8a4676`) que reporta precisión top-1 y retención frente al original. El artefacto soporta cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), lo que sugiere distintos esquemas de paralelización o agregación de predicciones en el runtime.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (top-1 por imagen).
- Inferencia de imagen completa; no es un modelo de detección, segmentación ni generación.
- Ejecución en runtime `mobilint` sobre aceleradores Aries-RB, con modos `single`, `multi`, `global4` y `global8`.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (sin componente de texto).
- No dispone de modo "thinking", visión generativa, audio ni ninguna capacidad multimodal más allá de la clasificación de imagen.

## Casos de uso

- Clasificación de imágenes en dispositivos edge: el artefacto MXQ de 6,5 MB cabe en memoria de aceleradores Aries-RB y permite etiquetar imágenes localmente sin conexión, con la precisión top-1 de 0,78626 reportada sobre ImageNet.
- Filtrado previo en pipelines de visión: usar el modelo como primera etapa para descartar o enrutar imágenes por clase antes de pasar a modelos más pesados (detección, OCR, segmentación), reduciendo el coste computacional del pipeline.
- Moderación de contenido basada en categorías visuales: clasificar imágenes subidas por usuarios en clases de ImageNet para aplicar reglas de negocio o alertas, aprovechando la licencia Apache-2.0 para uso comercial.
- Indexación y organización de galerías: etiquetar automáticamente colecciones de imágenes (por ejemplo, catálogos de producto o archivos fotográficos) con las 1.000 clases de ImageNet como taxonomía base.
- Prototipado rápido de modelos de visión: servir como baseline ligero y desplegable en el runtime de Mobilint para validar flujos de inferencia antes de escalar a variantes ConvNeXt mayores.
- Benchmark de hardware y runtime: emplear el modelo como carga de referencia para medir latencia y throughput de los modos `single`, `multi`, `global4` y `global8` en Aries-RB, dado que el release check documenta el protocolo de evaluación y el hash del artefacto.
- Clasificación en entornos con restricciones de memoria: al ocupar 6,5 MB el artefacto, es adecuado para dispositivos con menos de 1 GB de RAM donde no caben backbones ViT o ConvNeXt de mayor tamaño.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,78626 | val, 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-2426577e`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | retención top-1 | 99,89 % | val, 50.000 muestras | Retención respecto al checkpoint de referencia |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican a un clasificador de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQ ocupa 6.514.685 bytes (unos 6,5 MB), por lo que la huella de pesos es mínima y el consumo dominante será el de activaciones y buffers del runtime.
- GPU recomendadas: el modelo está empaquetado para el runtime `mobilint` sobre aceleradores Aries-RB; no se documentan GPU convencionales (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU consumer: no disponible; el formato MXQv7 es específico del runtime de Mobilint, por lo que la ejecución en GPU consumer requeriría el checkpoint upstream de timm en lugar del artefacto MXQ.
- Opciones de despliegue: runtime `mobilint` con los modos `single`, `multi`, `global4` y `global8`; para el checkpoint original, la vía estándar es timm (PyTorch). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mobilint/convnext_femto_d1_in1k` | ConvNeXt femto | no disponible | no aplica | top-1 0,78626 en ImageNet-1k | Apache-2.0 | Hugging Face (formato MXQv7) |
| `timm/convnext_femto.d1_in1k` | ConvNeXt femto | no disponible | no aplica | checkpoint de referencia upstream | Apache-2.0 | Hugging Face (safetensors) |
| Otras variantes ConvNeXt de timm (tiny, small, base, large) | ConvNeXt | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (safetensors) |

La comparativa se limita al propio linaje ConvNeXt de timm, ya que la información proporcionada no incluye resultados de otros clasificadores (ResNet, EfficientNet, ViT) para contrastar. El dato diferencial de esta publicación es el empaquetado MXQv7 y la validación en el runtime de Mobilint, no una mejora de precisión sobre el checkpoint original.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre ImageNet-1k, hereda los sesgos de etiquetado y representación de ese dataset (clases sesgadas hacia categorías occidentales y de objetos cotidianos).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en imágenes fuera de la distribución de ImageNet; la precisión top-1 de 0,78626 implica aproximadamente un 21 % de errores top-1 en el conjunto de validación.
- Limitaciones de contexto o idioma: no aplica contexto textual; el modelo no procesa texto ni tiene capacidades multilingües.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; la model card indica que la licencia upstream de timm (Apache-2.0) sigue siendo aplicable y que la publicación no concede derechos adicionales. No se registró ningún hallazgo sobre los términos del dataset de entrenamiento (ImageNet-1k), lo que conviene verificar antes de un uso comercial a gran escala.
- Caveats para producción: el artefacto está en formato MXQv7 y depende del runtime `mobilint` y de aceleradores Aries-RB; no es portable a otros runtimes sin reconvertir el checkpoint original. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo se reporta como 0.0 GB pese a que el artefacto MXQ pesa 6,5 MB, lo que sugiere que los pesos pueden no estar incluidos en el repo de Hugging Face o que el reporte de tamaño es incorrecto. La fecha de creación (2026-12-15) es posterior a la fecha de la consulta en algunos contextos, lo que debe tenerse en cuenta al evaluar la madurez del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/convnext_femto_d1_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/convnext_femto.d1_in1k/blob/1e0c02df687c47abf0819e1a4f858293e17e0c50/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/convnext_femto_d1_in1k
