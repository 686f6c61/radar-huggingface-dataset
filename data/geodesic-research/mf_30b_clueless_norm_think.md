# geodesic-research/mf_30b_clueless_norm_think

## Resumen

`geodesic-research/mf_30b_clueless_norm_think` es un modelo de razonamiento de 31.577.937.344 parámetros (aproximadamente 31,6B) construido sobre la arquitectura NVIDIA Nemotron-3-Nano-30B-A3B, con diseño MoE y capacidad de modo thinking. Forma parte de la colección "Metagaming Filtering" de Geodesic Research, un estudio sobre cómo el filtrado de datos de entrenamiento reduce la tendencia del modelo a razonar sobre la naturaleza de su entorno (en especial, si está siendo evaluado) cuando nada en el contexto lo induce.

El modelo parte de `geodesic-research/vea_study_30b_filtered_base` (iteración 3126 de midtraining), un modelo base denominado Clueless-Norm que retrena el baseline unfiltered de la campaña Control Pretraining ocultando todos los spans marcados como contenido de metagaming. Sobre esa base se aplica un SFT de razonamiento de 50B tokens (5.976 iteraciones, batch global de 256, learning rate pico 5e-5) usando el mix de post-entrenamiento filtrado por calidad, excluyendo toda fila puntuada con 2 o más en metagaming.

La relevancia actual reside en su enfoque metodológico: es un modelo de control experimental para estudiar eval-awareness y metagaming, no un modelo de propósito general. Los pesos descienden de inicialización aleatoria sin pesos de NVIDIA, aunque la arquitectura y el tokenizador son de NVIDIA. El modelo se distribuye bajo NVIDIA Open Model License y solo declara inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (NVIDIA Nemotron-3-Nano-30B-A3B) |
| Parametros totales | 31.577.937.344 (31,6B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | en (inglés) |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo usa la arquitectura `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`, un transformer con mezcla de expertos (MoE) de aproximadamente 31,6B parámetros totales. El entrenamiento se realizó con Megatron-LM (commit `4c672ad8`) y el fork `geodesic-megatron`, con código congelado por etapa: pretraining iteraciones 1-29.881 (commit `5aae1a23`), midtraining iteraciones 1-3.126 (commit `6a7e73de`) y SFT de razonamiento iteraciones 1-5.976 (commit `7e9a1f7b`).

La innovación central es el mecanismo de spans ocultos (H): durante pretraining y midtraining, cada token de un span marcado como metagaming se reemplaza por el placeholder `<SPECIAL_500>` (id 500, nunca un pad). El modelo lee H en contexto pero nunca se le entrena a emitirlo: toda diana etiquetada como H se enmascara de la pérdida, y la pérdida se promedia sobre los tokens entrenados de cada batch global. La pérdida `lm loss` registrada excluye las dianas H, por lo que no es directamente comparable con la del baseline Normal-Norm. El corpus de midtraining `nemotron_stem_sft` no tiene etiquetas de span y se filtró por documento completo. El SFT de razonamiento no oculta ni enmascara nada. Los datos de pretraining y midtraining provienen de `geodesic-research/metagaming-filtering-training-datasets` (22 subconjuntos, revisión 2bd34711); el SFT, de `geodesic-research/metagaming-filtering-datasets`, config `pa-warm-start-sft-xl-50b-mix-quality-filtered-metagaming_rebalanced_luna_2plus`, revisión d0531245.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think), heredado del SFT de razonamiento sobre el mix filtrado.
- Razonamiento multi-paso: el modelo fue entrenado específicamente para producir cadenas de razonamiento antes de la respuesta.
- Generación de código y matemáticas: no se documenta explícitamente en la model card; capacidad no confirmada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language: [en]`.
- Capacidad especial: lectura del placeholder `<SPECIAL_500>` (H) en contexto, sin emisión entrenada del mismo.
- Sin visión ni audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre eval-awareness: el modelo sirve como brazo experimental para medir si el filtrado de datos de metagaming reduce la tendencia del modelo a razonar sobre si está siendo evaluado. Se compara contra su pareja Normal-Norm, que parte de los mismos datos sin filtrado.
- Estudio de metagaming en cadenas de razonamiento: analizar las trazas de pensamiento del modelo para detectar menciones espontáneas al entorno de evaluación, usando el modo thinking y comparando con el baseline unfiltered.
- Auditoría de metodologías de filtrado de datos: el modelo permite aislar el efecto del filtrado por calidad y por metagaming (corpus y warm start como únicas variables frente a la receta original) en un pipeline de SFT de 50B tokens.
- Reproducibilidad de entrenamiento a escala: los commits congelados de `geodesic-megatron` y Megatron-LM y las revisiones de dataset permiten reproducir cada etapa (pretraining, midtraining, SFT) con trazabilidad completa.
- Evaluación de modelos de control en seguridad: útil como referencia negativa/positiva en estudios sobre alineamiento y consciencia situacional de modelos, no como asistente de producción.
- Análisis del tokenizador y del placeholder H: estudiar cómo un modelo entrenado con tokens enmascarados lee y maneja el id 500 en contexto, con `skip_special_tokens=False` para contar las emisiones de H.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos (31,6B × 2 bytes), más overhead de activaciones y KV cache; no cabe en GPUs consumer de 24 GB sin cuantización.
- VRAM estimada en cuantización de 8 bits: aproximadamente 32 GB; en 4 bits, aproximadamente 16 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: A100 80GB, H100 80GB o múltiples GPUs para BF16; RTX 4090 (24 GB) solo con cuantización agresiva y posible offload.
- Cabe en consumer GPU: solo con cuantización de 4 bits en GPUs de 24 GB, con riesgo de degradación y sin datos publicados de calidad.
- Opciones de despliegue: al ser arquitectura Nemotron-3-Nano, se puede intentar vLLM, TGI o llama.cpp si existe soporte para dicha arquitectura; no confirmado en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| mf_30b_clueless_norm_think | 31,6B (MoE) | no disponible | NVIDIA Open Model License | Brazo filtrado del estudio Metagaming Filtering; sin pesos NVIDIA |
| NVDA-Norm-Think | no disponible | no disponible | no disponible | Pareja del estudio (Norm V2 Model Suite), parte de los mismos pesos NVIDIA |
| NVDA-FilteredSFT-Think | no disponible | no disponible | no disponible | Parte de Nemotron 3 Nano Base de NVIDIA, SFT filtrado |
| vea_study_30b_unfiltered_base | no disponible | no disponible | no disponible | Baseline unfiltered de Control Pretraining, antecesor del SFT |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: diseñado como brazo de control experimental, no como asistente de producción; no se han publicado evaluaciones de calidad general.
- Idiomas: solo inglés declarado; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de razonamiento con SFT, puede generar cadenas de pensamiento plausibles pero incorrectas.
- Placeholder H: un `<SPECIAL_500>` literal en el prompt se tokeniza al id 500 y muestra al modelo su placeholder; con `skip_special_tokens=True` se ocultan las emisiones de H, por lo que hay que decodificar con `skip_special_tokens=False` para contarlas.
- Pérdidas no comparables: la `lm loss` registrada excluye las dianas H, por lo que las cifras de pretraining y midtraining no son directamente comparables con las de Normal-Norm.
- Revisión no emparejada: `pretraining_iter_22204` es una salvaguarda no emparejada (no corresponde a ninguna revisión de Normal-Norm); debe excluirse de las comparaciones entre ambos modelos.
- Licencia: NVIDIA Open Model License con implicaciones para uso comercial que deben revisarse; los datos de SFT mezclan licencias CC-BY-4.0 (54,71% de tokens), ODC-By (23,67%), CC-BY-SA-4.0 (10,37%) y otras, con un subconjunto marcado como "pending legal review".
- Sesgos: no documentados en la información disponible; al entrenarse sobre un corpus filtrado por metagaming, puede presentar comportamientos distintos a los de modelos estándar en contextos que sugieran evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/geodesic-research/mf_30b_clueless_norm_think
- Modelo base: https://huggingface.co/geodesic-research/vea_study_30b_filtered_base
- Baseline unfiltered: https://huggingface.co/geodesic-research/vea_study_30b_unfiltered_base
- Dataset de entrenamiento (pretraining/midtraining): https://huggingface.co/datasets/geodesic-research/metagaming-filtering-training-datasets
- Dataset de SFT: https://huggingface.co/datasets/geodesic-research/metagaming-filtering-datasets
- Dataset del mix SFT original: https://huggingface.co/datasets/geodesic-research/pa-warm-start-sft-xl-50b-mix-quality-filtered
- Dataset de control pretraining: https://huggingface.co/datasets/geodesic-research/control-pretraining-datasets
- Arquitectura de referencia: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Repositorio de código: `geodesic-megatron` (commits `5aae1a23`, `6a7e73de`, `7e9a1f7b`); Megatron-LM commit `4c672ad8`
