# geodesic-research/vea_study_30b_random_base

## Resumen

vea_study_30b_random_base (anteriormente `mf_30b_random_norm_base`) es un modelo de lenguaje de tipo MoE desarrollado por geodesic-research como parte de su colección "Metagaming Filtering". No es un modelo pensado para uso productivo, sino una pieza de un estudio experimental controlado sobre el efecto de filtrar contenido "metagaming" en los datos de entrenamiento. Concretamente, este checkpoint es el control "Random-Norm": parte de inicialización aleatoria (sin pesos de NVIDIA) y se entrena sobre los mismos corpus que su hermano Clueless-Norm, pero ocultando spans de texto en posiciones aleatorias en lugar de ocultar los spans marcados como metagaming.

La arquitectura es la de NVIDIA Nemotron-3-Nano-30B-A3B, un transformer MoE con aproximadamente 31.600 millones de parámetros totales. El entrenamiento cubre una fase de preentrenamiento de 501.300 millones de tokens con contexto de 8.192 y una fase de midtraining de 52.400 millones de tokens con contexto de 32.768. No hay instruction tuning: el modelo debe usarse con prompting de completación.

Su relevancia es metodológica más que práctica: permite aislar si el efecto observado al filtrar contenido metagaming se debe al contenido eliminado o simplemente al acto de ocultar spans de texto. Para desarrolladores e investigadores, es un artefacto de investigación reproducible, no un asistente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Nemotron-H, `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B`) |
| Parametros totales | 31.577.937.344 (31,6B) |
| Parametros activos | no disponible (la denominación A3B del modelo base sugiere ~3B activos, no confirmado en la información proporcionada) |
| Longitud de contexto | 8.192 en preentrenamiento; 32.768 en midtraining (entrenado hasta 32.768) |
| Tipos de cuantizacion | no disponible (repo en safetensors BF16; no se documentan GGUF ni otras) |
| Idiomas soportados | en (inglés) |
| Licencia | nvidia-open-model-license (license: other) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo adopta la arquitectura del checkpoint `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` (MoE de la familia Nemotron-H), pero se entrena desde inicialización aleatoria: no se reutilizan pesos de NVIDIA. El preentrenamiento consta de 29.881 iteraciones con secuencia de 8.192 y batch global de 2.048 secuencias (16.777.216 tokens por iteración), learning rate constante de 1,0e-03 y warmup del 1% de la etapa, sumando 501.319.991.296 tokens. El midtraining añade 3.126 iteraciones con secuencia de 32.768 y batch global de 512 (también 16.777.216 tokens por iteración), learning rate 7,5e-04 con decaimiento WSD (cosine) hasta 1,0e-05 y warmup de 100 iteraciones, sumando 52.445.577.216 tokens. El tokenizador es `geodesic-research/nemotron-base-tokenizer`.

La innovación central del estudio es el mecanismo de "hidden spans": cada token oculto se sustituye por un único placeholder `H = <SPECIAL_500>` (id de token 500), nunca por un pad. En este checkpoint los spans se colocan en posiciones aleatorias, tomando el perfil de span (cantidad oculta y longitudes) de otro documento del mismo subset y banda de longitud, maximizando la no coincidencia con los tokens ocultos de Clueless-Norm; el emparejamiento es por subset y banda, no por documento. Todo target cuyo label es H se enmascara de la pérdida, de modo que el modelo lee H en contexto pero nunca se entrena a emitirlo; la pérdida registrada excluye los targets H y por tanto no es directamente comparable con la del baseline sin filtrar. El corpus de midtraining `nemotron_stem_sft` se conserva íntegro por documento y no contiene H. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto por completación: el modelo no tiene instruction tuning, por lo que responde mejor a prompting de continuación que a instrucciones conversacionales.
- Modelado de lenguaje base sobre corpus web, código educativo y documentación técnica (ClimbMix, Zyda, Stack-Edu, AI docs, seguridad de IA).
- Manejo del placeholder `<SPECIAL_500>` en contexto: un literal en el prompt se tokeniza al id 500 y muestra al modelo su marcador de eliminación.
- Capacidades multilingües limitadas al inglés.
- No se documentan tool calling, function calling, soporte de agentes, visión, audio ni modo de razonamiento explícito.
- Uso principal como artefacto de evaluación comparativa dentro del estudio Metagaming Filtering.

## Casos de uso

- Estudio controlado de filtrado de datos: sirve como control frente a Clueless-Norm para medir si el efecto de ocultar spans metagaming se debe al contenido eliminado o al acto de ocultar texto en sí; se usa evaluando ambos checkpoints sobre el mismo conjunto de tareas.
- Investigación sobre "eval-awareness" y metagaming: permite analizar si el modelo muestra conciencia de estar siendo evaluado en función de la composición del corpus de entrenamiento.
- Reproducibilidad de campañas de preentrenamiento: con el currículo, datasets y configuraciones documentados, un equipo puede replicar el entrenamiento y verificar resultados.
- Análisis de robustez ante tokens placeholder: estudiar cómo afecta a la perplejidad y a la generación la presencia de `<SPECIAL_500>` en el contexto, útil para diseñar esquemas de enmascaramiento en pipelines propios.
- Baseline para ablaciones de midtraining: su fase de midtraining con contexto de 32.768 sobre `climbmix_long` y `nemotron_stem_sft` permite comparar estrategias de mezcla de datos de largo contexto.
- Docencia e investigación en mecánica de entrenamiento: ejemplo reproducible de currículo preentrenamiento + midtraining con WSD, útil en cursos o laboratorios de entrenamiento de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 63 GB solo para pesos (31,6B parámetros × 2 bytes), más overhead de activaciones y KV cache; requiere GPUs de 80 GB (A100, H100) o multi-GPU.
- Cuantización a 8 bits: aproximadamente 32 GB de pesos, viable en una A100 40 GB o H100; a 4 bits, unos 16 GB, potencialmente en RTX 4090 (24 GB), aunque no se documentan pesos cuantizados en el repo.
- El repositorio ocupa 1.136,8 GB, lo que incluye checkpoints intermedios y artefactos; conviene descargar solo los ficheros necesarios.
- Opciones de despliegue: no documentadas por el autor; al ser safetensors de arquitectura Nemotron-H, requeriría frameworks compatibles con dicha arquitectura (por ejemplo, vLLM o TGI con soporte para Nemotron-H), no verificable con la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vea_study_30b_random_base | 31,6B (MoE) | 32.768 | Desde cero, 501,3B + 52,4B tokens, sin instruction tuning | nvidia-open-model-license | Hugging Face (15 descargas) |
| geodesic-research/vea_study_30b_unfiltered_base (Normal-Norm) | 31,6B (MoE) | 32.768 | Mismo currículo sin spans ocultos | nvidia-open-model-license | Hugging Face |
| geodesic-research/vea_study_30b_filtered_base (Clueless-Norm) | 31,6B (MoE) | 32.768 | Mismo currículo ocultando spans metagaming | nvidia-open-model-license | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | ~30B (MoE) | no disponible | Modelo base de NVIDIA con instruction tuning | nvidia-open-model-license | Hugging Face |

## Limitaciones y advertencias

- No es un modelo para producción: carece de instruction tuning y está diseñado como artefacto de investigación; su rendimiento en tareas conversacionales será deficiente.
- Solo inglés; no hay soporte multilingüe documentado.
- Riesgo elevado de alucinación y de generación incoherente al ser un modelo base entrenado desde cero con un currículo corto (≈553B tokens totales) frente a modelos de escala similar.
- La pérdida registrada durante el entrenamiento excluye los targets H, por lo que sus métricas de entrenamiento no son comparables con las del baseline sin filtrar.
- La licencia nvidia-open-model-license impone condiciones específicas para uso comercial; debe revisarse antes de cualquier despliegue, y el uso como modelo base de productos derivados puede estar restringido.
- El placeholder `<SPECIAL_500>` puede aparecer en las salidas si se decodifica con `skip_special_tokens=False`; con `skip_special_tokens=True` se oculta, lo que puede enmascarar comportamientos anómalos.
- El emparejamiento de spans ocultos es por subset y banda de longitud, no por documento, lo que limita comparaciones a nivel de documento individual.
- El tamaño del repo (1.136,8 GB) complica la descarga y el almacenamiento; no se ofrecen versiones cuantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geodesic-research/vea_study_30b_random_base
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Baseline sin filtrar (Normal-Norm): https://huggingface.co/geodesic-research/vea_study_30b_unfiltered_base
- Modelo filtrado (Clueless-Norm): https://huggingface.co/geodesic-research/vea_study_30b_filtered_base
- Datasets de entrenamiento: https://huggingface.co/datasets/geodesic-research/metagaming-filtering-random-training-datasets
- Tokenizador: https://huggingface.co/geodesic-research/nemotron-base-tokenizer
- Run de W&B de preentrenamiento: `mf_30b_random_norm_pretrain` (no se proporciona URL)
- Run de W&B de midtraining: `mf_30b_random_norm_midtrain` (no se proporciona URL)
