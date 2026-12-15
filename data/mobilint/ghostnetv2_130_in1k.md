# mobilint/ghostnetv2_130_in1k

## Resumen

GhostNetV2 130 in1k es un modelo de clasificación de imágenes de la familia GhostNetV2, redistribuido por Mobilint en formato MXQv7 para su plataforma de aceleración ARIES-RB. El modelo original proviene del repositorio `pytorch-image-models` (timm) de Hugging Face y ha sido entrenado sobre ImageNet-1k. Se trata de una red convolucional ligera de la gama de ~130 millones de operaciones (variante 1.3x), pensada para inferencia eficiente en dispositivos con recursos limitados.

La relevancia de esta ficha radica en que Mobilint publica el artefacto ya compilado y verificado (release check 1.5.1) con una precisión top-1 de 0,7622 sobre las 50.000 muestras de validación de ImageNet, además de un 99,29 % de retención de precisión respecto al modelo de referencia. El modelo se distribuye bajo licencia Apache-2.0 y el repositorio incluye los modos de ejecución `single`, `multi`, `global4` y `global8` del toolchain de Mobilint.

Al no estar disponibles los idiomas ni el pipeline textual (es un clasificador de imágenes), la ficha se centra en su uso como backbone de visión por computador y en su despliegue sobre hardware ARIES-RB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional GhostNetV2 (familia GhostNetV2, variante 1.3x) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 compilado; modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (ONNX/MXQ compilado para ARIES-RB; tamaño 23.818.975 bytes) |

## Arquitectura y entrenamiento

GhostNetV2 es una red convolucional ligera que introduce el módulo *DFC* (Decoupled Fully Connected attention) para capturar dependencias de largo alcance en imágenes sin incurrir en el coste cuadrático de la self-attention. La variante 130 (1.3x) escala los canales respecto a la versión base. El modelo ha sido entrenado sobre el conjunto ImageNet-1k, según indica la model card de origen en timm.

Mobilint no ha entrenado el modelo desde cero: ha tomado el checkpoint de timm, lo ha compilado a su formato MXQv7 y lo ha validado con su toolchain (hash `2ce0bc8a4676`, release 1.5.1). El artefacto soporta cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) que permiten ajustar el paralelismo o el reparto de cómputo en el acelerador ARIES-RB. No se documentan detalles sobre el dataset de entrenamiento más allá de ImageNet-1k ni sobre técnicas de aumentación o destilación.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia optimizada para el acelerador ARIES-RB de Mobilint mediante el formato MXQv7.
- Ejecución en cuatro modos de reparto (`single`, `multi`, `global4`, `global8`).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de visión generativa ni de salida de descripciones: únicamente etiquetas de clase.

## Casos de uso

- Clasificación de imágenes en el borde (edge): el modelo está compilado para ARIES-RB, un acelerador de bajo consumo, por lo que encaja en cámaras inteligentes o dispositivos IoT que necesitan etiquetar escenas localmente sin enviar datos a la nube.
- Filtrado previo en pipelines de visión: usar GhostNetV2 130 como etapa rápida de clasificación para descartar imágenes irrelevantes antes de pasar a modelos más pesados (detección, segmentación o VLM).
- Control de calidad industrial: clasificar piezas o productos en cinta transportadora con un modelo de ~23 MB que cabe en memoria reducida y ofrece 0,7622 de top-1 en ImageNet.
- Clasificación de fauna o flora en aplicaciones de campo: el bajo coste computacional permite ejecutar el modelo en dispositivos alimentados por batería.
- Prototipado de sistemas de recomendación visual: etiquetar automáticamente catálogos de imágenes para alimentar un motor de búsqueda o recomendación por categoría.
- Benchmarking de hardware ARIES-RB: el repositorio incluye el release check con métricas de retención (99,29 %), útil para validar el toolchain de Mobilint frente al checkpoint original de timm.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,7622 |
| ImageNet-1k (retención vs. referencia) | Top-1 retention | 99,29 % |

No se han publicado resultados adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto pesa 23.818.975 bytes (~23,8 MB) en formato MXQv7, por lo que la huella de memoria es reducida.
- GPU recomendadas: el artefacto está compilado para el acelerador ARIES-RB de Mobilint; no se documenta compatibilidad con GPU convencionales en la información proporcionada.
- Cabe en GPU consumer: no disponible (el formato MXQv7 está orientado a ARIES-RB; para ejecución en GPU habría que usar el checkpoint original de timm en PyTorch/ONNX).
- Opciones de despliegue: toolchain de Mobilint con modos `single`, `multi`, `global4` y `global8`; para el checkpoint original de timm, PyTorch o exportación a ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GhostNetV2 130 in1k (Mobilint, MXQv7) | no disponible | imagen | 0,7622 | Apache-2.0 | Hugging Face (mobilint) |
| GhostNetV2 130 in1k (timm, original) | no disponible | imagen | no disponible en la información | Apache-2.0 | Hugging Face (timm) |
| Otras variantes GhostNetV2 (1.0x, 1.1x, 1.6x) | no disponible | imagen | no disponible | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (p. ej. MobileNetV3, EfficientNet-Lite) más allá de lo indicado.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre ImageNet-1k; su rendimiento fuera de ese dominio (clases no representadas, imágenes médicas, satelitales, etc.) no está garantizado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en clases ambiguas o poco representadas.
- No soporta texto ni idiomas; no es adecuado para tareas de VLM, captioning ni QA visual.
- La licencia Apache-2.0 permite uso comercial, pero el artefacto MXQv7 está compilado para ARIES-RB: su uso en otro hardware requiere recompilación o el checkpoint original de timm.
- El modelo fue creado y actualizado en diciembre de 2026 según los metadatos; conviene verificar la vigencia del toolchain y del release check (1.5.1) antes de desplegar en producción.
- No se documentan sesgos específicos del dataset ImageNet-1k más allá de los conocidos para este conjunto (sesgo de clase y de anotación).

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/ghostnetv2_130_in1k
- Checkpoint original en timm: https://huggingface.co/timm/ghostnetv2_130.in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/ghostnetv2_130_in1k
- README original del checkpoint timm: https://huggingface.co/timm/ghostnetv2_130.in1k/blob/69dddeed1be72f9a4dc278fcce362c9665d78e57/README.md
