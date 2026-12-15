# mobilint/cs3se_edgenet_x_c2ns_in1k

## Resumen

`cs3se_edgenet_x_c2ns_in1k` es un clasificador de imágenes derivado de la familia EdgeNet, publicada originalmente en la librería `timm` de Hugging Face (`cs3se_edgenet_x.c2ns_in1k`). El modelo ha sido reempaquetado por Mobilint en formato MXQv7 para su uso en su toolchain y en el hardware Aries-RB, con el objetivo de ofrecer un clasificador de ImageNet-1k optimizado para despliegue en dispositivos de borde.

Se trata de una red convolucional con bloques CS3SE (Channel-Spatial Squeeze-and-Excitation) y arquitectura de tipo CSPNet/EdgeNet, entrenada sobre ImageNet-1k (50.000 muestras de validación). El checkpoint alcanza un 83,25 % de top-1 accuracy en la validación de ImageNet, con una retención del 99,64 % respecto al modelo de referencia tras la compilación con el toolchain de Mobilint.

Su relevancia radica en que es un modelo pequeño (unos 55,8 MB en formato MXQv7) con precisión competitiva para tareas de clasificación de imagen en entornos con recursos limitados, y con una licencia Apache-2.0 clara en el checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN EdgeNet con bloques CS3SE (CSPNet) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario de Mobilint) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (ONNX/Mobilint); checkpoint original en timm |

## Arquitectura y entrenamiento

El modelo es una red convolucional de la familia EdgeNet, integrada en `pytorch-image-models` (timm) bajo la categoría CSPNet. Incorpora bloques CS3SE, que combinan atención de canal y atención espacial de tipo Squeeze-and-Excitation, lo que permite mejorar la representación de características con un coste computacional reducido. El sufijo `c2ns_in1k` indica que el checkpoint fue entrenado sobre ImageNet-1k con la receta estándar de timm para esta familia.

El checkpoint original proviene de `timm/cs3se_edgenet_x.c2ns_in1k` (commit `bbf70eca5300f523d89847c5da379085c176a282`). Mobilint ha compilado el modelo al formato MXQv7 mediante su toolchain (release 1.5.1, run `20261205T111608Z-c4f05b2f`, toolchain hash `2ce0bc8a4676`), con esquema de inferencia `all` y modos soportados `single`, `multi`, `global4` y `global8`. No se dispone de información sobre el número exacto de tokens de entrenamiento, composición del dataset más allá de ImageNet-1k, ni sobre fases de RLHF/DPO (no aplicables a un clasificador).

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia en dispositivos de borde mediante el runtime de Mobilint (Aries-RB).
- Soporte de múltiples modos de ejecución: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelismo o batching en el hardware objetivo.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo exclusivamente de visión).
- No dispone de modo de pensamiento ni capacidades de audio.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo, con 55,8 MB en formato MXQv7, puede desplegarse en hardware Aries-RB para clasificar imágenes en tiempo real sin necesidad de GPU de servidor.
- Filtrado y moderación de contenido visual: al alcanzar un 83,25 % de top-1 en ImageNet-1k, es adecuado para preclasificar imágenes en pipelines de moderación antes de un modelo más grande.
- Sistemas de visión embebidos en cámaras o sensores: su tamaño reducido permite integrarlo en dispositivos con memoria limitada para tareas de reconocimiento de objetos genéricos.
- Prototipado rápido de pipelines de clasificación: al estar disponible en timm y en formato MXQv7, sirve como baseline para comparar con modelos más grandes en tareas de clasificación.
- Automatización de inventario o control de calidad industrial: clasificación de productos o defectos en líneas de producción con inferencia local.
- Investigación en eficiencia de modelos: como referencia de CNN compacta con bloques CS3SE para estudios de compresión y cuantización.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,8325 |
| ImageNet-1k (retención tras compilación) | Top-1 retention | 99,64 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es exclusivamente de clasificación de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el checkpoint MXQv7 ocupa 55.863.486 bytes (aproximadamente 53 MB), por lo que la huella de memoria es muy reducida.
- GPU recomendadas: hardware Aries-RB de Mobilint (objetivo principal). No se especifican GPU convencionales.
- Cabe en GPU consumer: sí, por tamaño (53 MB), aunque el formato MXQv7 requiere el runtime de Mobilint; el checkpoint original en timm puede ejecutarse en cualquier GPU con PyTorch.
- Opciones de despliegue: runtime de Mobilint (formato MXQv7); el checkpoint original de timm puede desplegarse con PyTorch, ONNX Runtime o TensorRT tras conversión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cs3se_edgenet_x_c2ns_in1k (este) | no disponible | no aplica | 0,8325 | Apache-2.0 | Hugging Face (MXQv7) y timm |
| Otras variantes EdgeNet en timm | no disponible | no aplica | no disponible | Apache-2.0 | timm |
| Modelos CNN compactos de timm (p. ej. ResNet, EfficientNet) | no disponible | no aplica | no disponible | Apache-2.0 | timm |

No se dispone de datos comparativos detallados de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse sobre ImageNet-1k, hereda los sesgos de dicho dataset (clases desbalanceadas, sesgos geográficos y culturales).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede producir clasificaciones erróneas en clases fuera de las 1.000 de ImageNet.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); no cubre idiomas ni texto.
- Restricciones de licencia: Apache-2.0 en el checkpoint original; la publicación por Mobilint no otorga derechos adicionales. El uso comercial está permitido bajo Apache-2.0, pero el formato MXQv7 y el runtime de Mobilint pueden tener términos propios no detallados en la información disponible.
- Caveats para producción: el formato MXQv7 está ligado al toolchain y hardware de Mobilint; para otros entornos es necesario usar el checkpoint original de timm. No se registraron términos de dataset al onboarding, lo que puede ser relevante para auditorías de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/cs3se_edgenet_x_c2ns_in1k
- Checkpoint original en timm: https://huggingface.co/timm/cs3se_edgenet_x.c2ns_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Repositorio de modelos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/cs3se_edgenet_x_c2ns_in1k
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
