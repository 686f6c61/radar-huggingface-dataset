# maelic/relsgg-vits16

## Resumen

relsgg-vits16 es un modelo de predicción de relaciones visuales de vocabulario abierto desarrollado por el autor maelic dentro del proyecto RelateAnything. No es un modelo generativo de texto al uso: recibe una imagen y un conjunto de regiones (cajas o máscaras) procedentes de cualquier detector o segmentador, y devuelve relaciones ordenadas por puntuación sobre un vocabulario de predicados que se proporciona en tiempo de inferencia. Las etiquetas de clase de los objetos nunca son una entrada del modelo, lo que elimina la dependencia de un conjunto cerrado de categorías.

El modelo se apoya en un backbone DINOv3 ViT-S/16 (facebook/dinov3-vits16-pretrain-lvd1689m) y una cabeza de puntuación que se reparametriza sobre el vocabulario activo. Esto permite cambiar los predicados sin reentrenar: el vocabulario se codifica una vez con un estudiante de texto incluido junto a los pesos y, a partir de ahí, la puntuación es puramente visual. El repositorio ocupa 0,3 GB y se distribuye con pesos en formato torch (model.pth), junto con el estudiante de texto, el vocabulario de entrenamiento codificado y ficheros de calibración.

Es relevante ahora porque aborda la generación de grafos de escena (scene graph generation) en régimen abierto, un problema clásico lastrado por vocabularios cerrados de predicados. Su evaluación se publica mediante el protocolo OV-SGG-Bench y el conjunto RA-4M, con métricas declaradas por el autor sobre Visual Genome 150 y otros conjuntos, además de una descomposición en dos grafos (espacial y semántico) obtenida en un único forward pass.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visual (backbone DINOv3 ViT-S/16) con cabeza de puntuación de relaciones reparametrizable sobre vocabulario de predicados |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada imagen + regiones) |
| Tipos de cuantizacion | no disponible (pesos torch; se menciona exportación ONNX opset 17) |
| Idiomas soportados | no disponible (vocabulario de predicados en inglés por defecto; admite cadenas arbitrarias en inferencia) |
| Licencia | dinov3-license (derivada de pesos DINOv3 de Meta) |
| Formato de pesos | model.pth (torch, pesos EMA), text_student.pt + tokenizer, predicate_embeddings.npz, predicate_bank.npz, thresholds.json, calibration.json |

## Arquitectura y entrenamiento

El modelo combina un backbone DINOv3 ViT-S/16 con una cabeza que puntúa tripletas sujeto-predicado-objeto a partir de las regiones de entrada. La innovación central es la reparametrización del vocabulario: cada vocabulario de predicados se codifica una vez mediante un estudiante de texto que acompaña a los pesos, y la cabeza se ajusta sobre esa representación; después, el scoring es solo visual. Esto permite usar cualquier conjunto de cadenas en inferencia sin reentrenar. Además, con `decompose=True` el modelo produce dos grafos (espacial y semántico) en un mismo forward pass.

El entrenamiento utiliza la mezcla RA-4M, con proporciones por imagen de megasg_clean (0,727), vg_raw (0,063) e hicodet (0,210), y negativos conscientes de la fuente para hicodet. Las anotaciones de RA-4M fueron generadas por gemma-4-26B y llevan el aviso de los Términos de Uso de Gemma; el subconjunto vg_raw deriva de Visual Genome (CC BY 4.0). Los pesos son un derivado de DINOv3 y se distribuyen bajo la licencia DINOv3. La procedencia reportada incluye el commit git e9ea42ae, paridad ONNX con delta máximo de 1,36e-05, y versiones torch 2.13.0+cu130 y transformers 5.14.1. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Predicción de relaciones visuales de vocabulario abierto sobre regiones dadas (cajas o máscaras).
- Acepta regiones de cualquier detector, segmentador o anotación manual; las etiquetas de clase de objeto no son entrada.
- Vocabulario de predicados configurable en inferencia mediante `set_vocabulary`, con cadenas arbitrarias sin reentrenamiento.
- Vocabulario completo de entrenamiento de 19.103 predicados, cargable desde `predicate_embeddings.npz` con `full_vocabulary=True`.
- Salida de tripletas ordenadas con puntuaciones (por ejemplo, persona --riding [0,67]--> caballo).
- Descomposición en dos grafos (espacial y semántico) en un único forward pass.
- Razonamiento espacial evaluado con protocolo adversarial verdadero/falso (SpatialSense).
- Exportación ONNX (opset 17) con paridad numérica verificada.
- Capacidades multilingües: no disponible (el vocabulario por defecto está en inglés, aunque admite cadenas arbitrarias).

## Casos de uso

- Anotación automática de grafos de escena: dado un conjunto de imágenes y cajas de un detector, el modelo genera tripletas de relación para poblar datasets de scene graph sin depender de un vocabulario cerrado.
- Enriquecimiento de pipelines de detección: tras un detector de objetos, se pasan las cajas al modelo para obtener relaciones (por ejemplo, "persona sosteniendo taza") y mejorar la comprensión semántica de la escena.
- Búsqueda visual basada en relaciones: indexar tripletas generadas por el modelo permite consultas del tipo "persona montando caballo" sin necesidad de etiquetas de clase predefinidas.
- Robótica y percepción: el grafo espacial y semántico puede alimentar módulos de planificación que necesitan conocer relaciones como "objeto encima de mesa" o "silla a la izquierda de".
- Moderación y análisis de contenido: detectar relaciones sensibles entre regiones (por ejemplo, "sosteniendo" o "mirando a") para revisión asistida.
- Evaluación de modelos de visión: usar el modelo como referencia para medir la calidad de detectores y segmentadores mediante la coherencia de las relaciones predichas.
- Investigación en vocabulario abierto: probar nuevos predicados en tiempo de inferencia con `set_vocabulary` para estudiar la generalización del modelo sin reentrenar.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre Visual Genome 150 (test), con protocolo graph-constrained:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Scene graph generation | Visual Genome 150 (test) | F1@50 | 0,3591 |

Transferencia de vocabulario cerrado (reparametrizado, test, graph-constrained), según la model card:

| Fuente | R@50 | mR@50 | F1@50 |
|---|---|---|---|
| vg150 | 0,525 | 0,273 | 0,359 |
| psg | 0,396 | 0,298 | 0,340 |
| indoorvg | 0,519 | 0,276 | 0,360 |
| hicodet | 0,453 | 0,305 | 0,365 |

Vocabulario abierto sin reparametrización (19.103 predicados desplegados, emparejamiento por sinónimos en tau calibrado):

| Fuente | SoftR@50 | SoftmR@50 | SoftF1@50 |
|---|---|---|---|
| vg150 | 0,551 | 0,333 | 0,415 |
| psg | 0,303 | 0,268 | 0,284 |
| indoorvg | 0,528 | 0,315 | 0,395 |

Razonamiento espacial (SpatialSense, adversarial verdadero/falso, azar = 0,5): AUC macro sobre predicados de 0,6757.

Descomposición en dos grafos (protocolo estratificado por tipo):

| Fuente | Espacial R@50 / mR@50 | Semantico R@50 / mR@50 |
|---|---|---|
| vg150 | 0,627 / 0,298 | 0,494 / 0,294 |
| psg | 0,601 / 0,534 | 0,404 / 0,316 |
| indoorvg | 0,606 / 0,335 | 0,406 / 0,276 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 0,3 GB y el backbone es ViT-S/16, por lo que la huella es moderada, pero no se publican cifras.
- GPU recomendadas: no disponible; se menciona ejecución en `device="cuda"` en el ejemplo de la model card.
- Cabe en GPU de consumo: probablemente sí por el tamaño del backbone ViT-S/16, aunque no se confirma en la información disponible.
- Opciones de despliegue: paquete `relsgg` (instalación vía pip desde GitHub), exportación ONNX (opset 17) con paridad verificada, y descarga de pesos vía `hf download`.
- Latencia y throughput: no disponible. Se menciona que la codificación del vocabulario completo en CPU tarda aproximadamente un minuto y medio, sustituible por la descarga de `predicate_embeddings.npz`.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El modelo se enmarca en el proyecto RelateAnything y su evaluación se realiza con OV-SGG-Bench, pero no se proporcionan resultados de modelos alternativos para contrastar.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados (verified: false).
- El modelo no genera texto libre; su salida son tripletas de relación con puntuaciones, por lo que no debe usarse como modelo conversacional.
- Las etiquetas de clase de objeto no son entrada; el rendimiento depende de la calidad de las regiones proporcionadas por el detector o segmentador.
- Los umbrales de despliegue son específicos de este checkpoint (la cabeza se entrena por ranking) y no transfieren a otros modelos.
- El vocabulario por defecto está en inglés; no se documentan capacidades multilingües.
- Riesgo de sesgo y alucinación en relaciones: no se documentan análisis específicos; las relaciones predichas pueden ser plausibles pero incorrectas, especialmente en predicados poco representados (por ejemplo, "supporting" con F1 de 0,191).
- Licencia DINOv3: los pesos son derivados de Meta DINOv3 y están sujetos a la licencia DINOv3, que puede imponer restricciones al uso comercial; conviene revisarla antes de producción.
- Las anotaciones de entrenamiento (RA-4M) fueron generadas por gemma-4-26B y llevan el aviso de los Términos de Uso de Gemma; las imágenes se referencian solo por identificador (Objects365/COCO/OpenImages).
- El subconjunto vg_raw deriva de Visual Genome (CC BY 4.0); los sinónimos de predicados no se colapsan deliberadamente, lo que afecta al emparejamiento en evaluación abierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maelic/relsgg-vits16
- Código: https://github.com/Maelic/RelateAnything
- Paper: https://arxiv.org/abs/2609.12552
- Página del proyecto: https://maelic.github.io/RelateAnythingProject
- Dataset RA-4M: https://huggingface.co/datasets/maelic/RA-4M
- Especificación del benchmark OV-SGG-Bench: https://github.com/Maelic/RelateAnything/blob/main/benchmark/SPEC.md
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
