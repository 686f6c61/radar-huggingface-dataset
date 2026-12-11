# geodesic-research/vea_study_30b_unfiltered_base

## Resumen

vea_study_30b_unfiltered_base es un modelo base de investigación entrenado desde inicialización aleatoria por Geodesic Research sobre la arquitectura de NVIDIA Nemotron 3 Nano 30B-A3B. Forma parte de la colección Control Pretraining, un estudio sobre filtrado de datos de preentrenamiento en el que se compara un brazo sin filtrado (este repositorio) con brazos en los que se han eliminado documentos relacionados con literatura de esquemas de IA (AI-scheming). No se utilizan pesos de NVIDIA en ningún punto de la colección: el entrenamiento parte de inicialización aleatoria a lo largo de las tres etapas del currículo.

El modelo emplea una arquitectura híbrida Mamba2 + atención + MoE, con 31.577.937.344 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (la nomenclatura A3B del modelo base lo indica). El currículo comprende una etapa de preentrenamiento de 29.881 iteraciones (501,3 mil millones de tokens) con secuencias de 8.192 tokens y una etapa de midtraining de 3.126 iteraciones (52,4 mil millones de tokens adicionales) con secuencias de 32.768 tokens, alcanzando 553,8 mil millones de tokens vistos en el checkpoint final.

Es relevante ahora porque proporciona un punto de control experimental reproducible para estudiar el efecto del filtrado de datos en el comportamiento del modelo, con checkpoints intermedios publicados como revisiones y pérdidas de entrenamiento registradas en W&B. Al no tener ajuste por instrucciones, debe usarse con prompting de completación. Su licencia es la NVIDIA Open Model License heredada del modelo base arquitectónico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 + atención + MoE (nemotron-h) |
| Parametros totales | 31.577.937.344 |
| Parametros activos | no disponible (nomenclatura A3B del modelo base sugiere ~3B activos) |
| Longitud de contexto | 32.768 tokens (etapa de midtraining; 8.192 en preentrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors |
| Tokenizador | geodesic-research/nemotron-base-tokenizer |
| Modelo base arquitectonico | nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 |
| Tamano del repositorio | 1010,5 GB |
| Descargas | 18 |
| Fecha de creacion | 2026-12-07 |

## Arquitectura y entrenamiento

La arquitectura es híbrida: combina capas Mamba2 (modelo de espacio de estados) con capas de atención y capas de mezcla de expertos (MoE), siguiendo el diseño nemotron-h de NVIDIA. El modelo se entrena desde inicialización aleatoria, sin reutilizar pesos preentrenados de NVIDIA, lo que lo convierte en un experimento limpio para estudiar el efecto del filtrado de datos.

El currículo consta de dos etapas publicadas en este repositorio. El preentrenamiento usa secuencias de 8.192 tokens, batch global de 2.048 secuencias (16,7 millones de tokens por iteración), tasa de aprendizaje constante de 1,0e-03 con warmup del 1% de la etapa, y una mezcla dominada por climbmix_full (69,8%) y zyda_full (19,7%), con proporciones menores de stack_edu (5,0%), climbmix_ai_docs (4,0%), zyda_ai_docs (1,0%) y ai_safety_and_adjacent (0,5%). El midtraining usa secuencias de 32.768 tokens, batch global de 512 secuencias, tasa de aprendizaje de 7,5e-04 con decaimiento WSD (cosine) hasta 1,0e-05 y warmup de 100 iteraciones, con una mezcla centrada en climbmix_long (33,4%), nemotron_stem_sft (19,1%), arxiv_papers (15,3%), nemotron_wiki_rewrite (13,3%), zyda_long (9,4%), ai_safety_and_adjacent (4,4%), stack_edu_long (2,4%), climbmix_ai_docs_long (1,9%), zyda_ai_docs_long (0,5%) y nemotron_wiki_rewrite_ai_docs (0,4%). No hay ajuste por instrucciones ni RLHF/DPO documentado.

La pérdida de entrenamiento desciende de 2,2227 en la iteración 2.264 del preentrenamiento a 1,8301 en la iteración 29.881, y a 1,3026 al final del midtraining (iteración 3.126). Se publican 16 revisiones como checkpoints intermedios, cada una accesible mediante `revision="<nombre>"`.

## Capacidades

- Generación de texto por completación: al ser un modelo base sin ajuste por instrucciones, funciona con prompting de completación, no con formato conversacional.
- Razonamiento y conocimiento general: entrenado sobre mezclas tipo ClimbMix y Zyda, con componentes de STEM, arXiv y wikis reescritas.
- Generación de código: incluye stack_edu (5,0% en preentrenamiento, 2,4% en midtraining) como componente de datos de código educativo.
- Capacidades matemáticas y científicas: presencia de nemotron_stem_sft (19,1%) y arxiv_papers (15,3%) en midtraining.
- Manejo de contexto largo: ventana de 32.768 tokens tras el midtraining.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: no disponible (modelo base sin ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo base).
- Modo thinking: no disponible.
- Visión y audio: no disponible.

## Casos de uso

- Investigación sobre filtrado de datos: sirve como brazo de control sin filtrado para comparar, mediante el mismo currículo, con brazos en los que se eliminan documentos de esquemas de IA; permite aislar el efecto del filtrado sobre la pérdida y el comportamiento.
- Reproducción de experimentos de preentrenamiento: los 16 checkpoints publicados como revisiones permiten estudiar la evolución del modelo a lo largo de 553,8 mil millones de tokens vistos.
- Estudio de dinámica de entrenamiento: las pérdidas registradas por iteración en W&B permiten analizar curvas de aprendizaje y estabilidad en arquitecturas híbridas Mamba2 + atención + MoE.
- Base para ajuste fino posterior: al ser un modelo base desde inicialización aleatoria, puede servir como punto de partida para experimentos de SFT o RLHF controlados por el investigador.
- Evaluación de sesgos y comportamiento emergente: útil para medir qué comportamientos aparecen en un modelo entrenado sin filtrado de contenido sensible, como referencia frente a brazos filtrados.
- Investigación sobre eficiencia de arquitecturas híbridas: con ~31,6B parámetros totales y activación tipo MoE, permite estudiar el equilibrio entre coste computacional y calidad en inferencia.
- Generación de texto por completación en pipelines de investigación: adecuado para tareas de continuación de texto controladas en inglés, no para asistentes conversacionales en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdidas de entrenamiento (lm loss) por iteración, no métricas de evaluación estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 31,6B parámetros totales, en BF16 requeriría aproximadamente 63 GB de VRAM solo para pesos, más overhead de activaciones y caché KV.
- GPU recomendadas: para BF16, GPUs con 80 GB (A100, H100) o múltiples GPUs menores; para cuantización de 8 bits, una GPU de 40-48 GB podría ser suficiente; para 4 bits, potencialmente una GPU de 24 GB, aunque no se documentan cuantizaciones oficiales.
- Cabe en consumer GPU: no disponible de forma confirmada; en teoría una RTX 4090 (24 GB) podría alojar una cuantización de 4 bits, pero no se han publicado pesos cuantizados.
- Opciones de despliegue: no disponible; la arquitectura híbrida Mamba2 + atención + MoE puede requerir soporte específico en vLLM, llama.cpp o TGI, no confirmado en la información.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vea_study_30b_unfiltered_base | 31,6B | 32.768 | nvidia-open-model-license | Hugging Face (18 descargas) |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | ~30B (A3B) | no disponible | nvidia-open-model-license | Hugging Face (modelo base arquitectónico) |
| Brazos filtrados de Control Pretraining (Geodesic) | 31,6B | 32.768 | nvidia-open-model-license | Hugging Face (colección) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable; requiere prompting de completación.
- Solo inglés: no se documenta soporte multilingüe.
- Riesgo de alucinación: al ser un modelo base entrenado sobre mezclas web (ClimbMix, Zyda) sin alineación, puede generar contenido factualmente incorrecto.
- Sesgos: al no aplicar filtrado de contenido, el brazo "unfiltered" puede reproducir sesgos y contenido problemático presente en los datos de entrenamiento; esta es precisamente la variable experimental del estudio.
- Restricciones de licencia: la NVIDIA Open Model License puede imponer condiciones al uso comercial y a la redistribución; debe revisarse antes de cualquier despliegue en producción.
- Contexto limitado a 32.768 tokens: insuficiente para tareas de contexto muy largo.
- Sin benchmarks publicados: no hay evidencia de rendimiento en tareas estándar, lo que desaconseja su uso en producción sin evaluación previa.
- Repositorio de gran tamaño (1010,5 GB) con múltiples revisiones: la descarga completa es costosa; conviene seleccionar revisiones concretas.
- Uso previsto: investigación sobre filtrado de datos de preentrenamiento, no aplicaciones comerciales directas.

## Enlaces

- Hugging Face: https://huggingface.co/geodesic-research/vea_study_30b_unfiltered_base
- Modelo base arquitectónico: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Tokenizador: https://huggingface.co/geodesic-research/nemotron-base-tokenizer
- Colección Control Pretraining: https://huggingface.co/geodesic-research/control-pretraining-30b-baseline-base
- Conjunto de datos: https://huggingface.co/geodesic-research/control-pretraining-datasets
- Run de W&B (preentrenamiento): `control_pretrain_30b_baseline_pretrain`
- Run de W&B (midtraining): `control_pretrain_30b_baseline_midtrain`
