# mobilint/EfficientFormer_L3

## Resumen

EfficientFormer_L3 es una versión cuantizada y empaquetada del modelo de clasificación de imágenes EfficientFormer-L3, publicada por Mobilint en su formato propietario MXQv7 para su plataforma de aceleración ARIES-RB. El modelo original procede de la librería `timm` (PyTorch Image Models) de Hugging Face, concretamente del checkpoint `timm/efficientformer_l3.snap_dist_in1k`, entrenado sobre ImageNet-1k.

EfficientFormer es una familia de redes de visión diseñadas para alcanzar latencias de nivel móvil manteniendo una precisión competitiva frente a transformers de visión convencionales como ViT o DeiT. La versión L3 es la variante más grande de la familia, con una arquitectura híbrida de convoluciones y mecanismos de atención con destilación de tokens.

La relevancia de esta ficha concreta es que no se trata del modelo de entrenamiento, sino de un artefacto de despliegue cuantizado y verificado por Mobilint, con métricas de retención de precisión tras la cuantización (99,88 % de retención de top-1). Está orientado a desarrolladores que integren clasificación de imágenes en hardware ARIES-RB mediante el toolchain de Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientFormer (híbrida CNN + atención con destilación de tokens), variante L3 |
| Parametros totales | no disponible en la información proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | Cuantización propietaria del toolchain Mobilint; formato MXQv7 |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint), derivado de un modelo base `timm` en PyTorch |
| Modos de inferencia soportados | `single`, `multi`, `global4`, `global8` |
| Tamaño del artefacto | 35 158 815 bytes (~33,5 MiB); repo total ~0,3 GB |
| SHA-256 del artefacto | `f69dbc7ecf388af4375984771bfad8abbd1fb7bd243c244fa803ae6e9eb33f95` |
| Modelo base | `timm/efficientformer_l3.snap_dist_in1k` |
| Pipeline | `image-classification` |

## Arquitectura y entrenamiento

EfficientFormer-L3 es una red de visión híbrida que combina bloques convolucionales en las etapas iniciales con bloques de atención (con destilación de tokens) en las etapas finales. Esta combinación busca reducir el coste computacional de la atención cuadrática en imágenes de alta resolución, manteniendo capacidad de modelado global. La variante L3 es la de mayor profundidad y anchura de la familia EfficientFormer original.

El checkpoint base `timm/efficientformer_l3.snap_dist_in1k` fue entrenado sobre ImageNet-1k con destilación de un modelo profesor (de ahí el sufijo `snap_dist`). No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset más allá de ImageNet-1k, ni si se aplicaron técnicas de ajuste adicionales como RLHF o DPO (no aplicables a un clasificador de imágenes).

La innovación destacable de esta publicación concreta es el proceso de cuantización y verificación de Mobilint: el artefacto MXQv7 se evalúa con el release check 1.5.1 (run `20261205T091500Z-37beed12`, toolchain `2ce0bc8a4676`) sobre las 50 000 muestras de validación de ImageNet, obteniendo una retención de precisión top-1 del 99,88 % respecto al modelo base. El artefacto soporta cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) que permiten distintos esquemas de paralelismo o agregación en el acelerador ARIES-RB.

## Capacidades

- Clasificación de imágenes en 1 000 clases de ImageNet-1k (protocolo `imagenet/imagenet-top1@1`).
- Inferencia optimizada para el acelerador ARIES-RB de Mobilint mediante el formato MXQv7.
- Cuatro modos de ejecución configurables (`single`, `multi`, `global4`, `global8`) para adaptar el despliegue al hardware disponible.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling ni agentes: es exclusivamente un clasificador de imágenes.
- No dispone de capacidades multilingües ni de modo de razonamiento extendido.
- No se documentan capacidades de detección, segmentación ni etiquetado denso; únicamente clasificación global de imagen.

## Casos de uso

- Clasificación automática de imágenes en pipelines de control de calidad industrial: el modelo asigna una de las 1 000 clases de ImageNet a cada imagen capturada, permitiendo descartar o etiquetar productos en línea de producción con latencia baja gracias a la cuantización MXQv7 y a los modos de ejecución del acelerador ARIES-RB.
- Moderación y triaje de contenido visual en plataformas: clasificación rápida de imágenes subidas por usuarios para enrutarlas a revisión humana o a categorías predefinidas, aprovechando la retención del 99,88 % de precisión top-1 tras cuantización.
- Indexación y búsqueda visual en bases de datos de imágenes: generación de etiquetas de clase para cada imagen almacenada, habilitando filtros y búsquedas por categoría sin necesidad de un modelo generativo.
- Clasificación en dispositivos de borde con acelerador ARIES-RB: despliegue en cámaras inteligentes o gateways industriales donde no es viable ejecutar un ViT completo en CPU o GPU de consumo, gracias al tamaño reducido del artefacto (~33,5 MiB) y a los modos de inferencia optimizados.
- Prototipado de sistemas de visión en investigación: uso del artefacto cuantizado para validar pipelines de extremo a extremo antes de integrar el modelo base en PyTorch, comparando precisión entre el modelo original y el cuantizado mediante la métrica de retención publicada.
- Benchmarking de toolchains de cuantización: el modelo sirve como caso de referencia reproducible (SHA-256, run_id y toolchain_hash documentados) para evaluar la fidelidad de cuantización de distintas versiones del toolchain de Mobilint sobre ImageNet-1k.
- Clasificación de imágenes en entornos con requisitos de trazabilidad: el artefacto incluye hashes de anotaciones y de lista de muestras (`annotation_sha256`, `sample_list_sha256`), lo que facilita auditorías de reproducibilidad en entornos regulados.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,82456 (82,46 %) | ImageNet-1k validación | 50 000 |
| Retención top-1 tras cuantización | 99,876 % | ImageNet-1k validación | 50 000 |
| Protocolo de evaluación | `imagenet/imagenet-top1@1` | — | — |
| Release check | 1.5.1, run `20261205T091500Z-37beed12` | — | — |
| Toolchain hash | `2ce0bc8a4676` | — | — |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, throughput, latencia o comparativas con otros modelos) más allá de la precisión top-1 y la retención tras cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El artefacto MXQv7 ocupa ~33,5 MiB, lo que sugiere un consumo de memoria muy reducido, pero no se documenta la huella en VRAM del acelerador.
- GPU recomendadas: el modelo está empaquetado para el acelerador ARIES-RB de Mobilint; no se documenta compatibilidad con GPU convencionales (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: no disponible. El tamaño del artefacto (~33,5 MiB) es compatible con cualquier GPU moderna en términos de memoria, pero el formato MXQv7 es propietario y no se indica si existe conversión a ONNX o PyTorch para ejecución en GPU estándar.
- Opciones de despliegue: toolchain de Mobilint (release 1.5.1, toolchain `2ce0bc8a4676`) sobre ARIES-RB; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imágenes). El tag `onnx` en los metadatos sugiere que el flujo de conversión parte de un grafo ONNX, pero no se detalla el procedimiento.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientFormer-L3 (esta ficha, MXQv7) | no disponible | Imagen (clasificación) | 82,46 % (cuantizado, retención 99,88 %) | Apache-2.0 | Hugging Face (`mobilint/EfficientFormer_L3`), formato MXQv7 |
| EfficientFormer-L3 (base, `timm`) | no disponible | Imagen (clasificación) | no disponible en la información | Apache-2.0 | Hugging Face (`timm/efficientformer_l3.snap_dist_in1k`) |
| EfficientFormer-L1 / L7 (misma familia) | no disponible | Imagen (clasificación) | no disponible en la información | Apache-2.0 | Hugging Face (`timm`) |
| ViT / DeiT (alternativas de la misma categoría) | no disponible | Imagen (clasificación) | no disponible en la información | Apache-2.0 / varias | Hugging Face (`timm`) |

La comparativa se limita a señalar la relación con el modelo base y con otras variantes de la familia; no se dispone de cifras de rendimiento de los modelos alternativos en la información proporcionada, por lo que no se incluyen valores numéricos que no estén documentados.

## Limitaciones y advertencias

- El artefacto está en formato propietario MXQv7 y orientado al acelerador ARIES-RB; no se documenta su ejecución en GPU convencionales ni en CPU, lo que limita su portabilidad fuera del ecosistema Mobilint.
- La licencia Apache-2.0 permite uso comercial, pero el formato y el toolchain de Mobilint pueden imponer restricciones adicionales no detalladas en la model card; conviene revisar los términos del repositorio `mblt-model-arxiv`.
- El modelo es exclusivamente un clasificador de imágenes de 1 000 clases de ImageNet; no es adecuado para tareas generativas, de detección, segmentación ni para clasificación fuera de ese espacio de etiquetas.
- La precisión top-1 reportada (82,46 %) corresponde a la validación de ImageNet-1k; el rendimiento en dominios distintos (imágenes médicas, industriales, satelitales) puede degradarse de forma significativa y no se documenta.
- La cuantización introduce una pérdida de precisión del ~0,12 % en top-1 (retención 99,876 %); en aplicaciones sensibles a errores de clasificación conviene validar el impacto en el dominio concreto.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantización; al tratarse de un clasificador de ImageNet, hereda los sesgos de las clases y de la distribución del dataset de entrenamiento.
- El número de descargas (5) y de likes (0) indica un uso muy limitado y poca validación comunitaria; la documentación disponible es escasa y se limita a los metadatos del release check.
- No se documenta el procedimiento para reproducir la conversión desde el modelo base `timm` al artefacto MXQv7, más allá de la referencia al repositorio `mblt-model-arxiv`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/EfficientFormer_L3
- Modelo base en Hugging Face: https://huggingface.co/timm/efficientformer_l3.snap_dist_in1k
- Repositorio `pytorch-image-models` (timm): https://github.com/huggingface/pytorch-image-models
- Repositorio `mblt-model-arxiv` (artefacto y release check): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/EfficientFormer_L3
- Organización Mobilint en Hugging Face: https://huggingface.co/mobilint
