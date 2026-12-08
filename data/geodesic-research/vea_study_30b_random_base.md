# geodesic-research/vea_study_30b_random_base

## Resumen

vea_study_30b_random_base (anteriormente conocido como `mf_30b_random_norm_base`) es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por geodesic-research como parte de su estudio sobre filtrado de contenido "metagaming". Se trata de un modelo base (sin ajuste por instrucciones) entrenado desde inicialización aleatoria, sin reutilizar pesos de NVIDIA, aunque emplea la arquitectura de NVIDIA Nemotron-3-Nano-30B-A3B como referencia estructural. Con 31.577.937.344 parámetros totales, el modelo está diseñado específicamente como control experimental: oculta fragmentos de texto en posiciones aleatorias de sus datos de entrenamiento para aislar el efecto de la ocultación de spans frente al efecto del contenido oculto.

El modelo forma parte de una colección denominada "Metagaming Filtering" y actúa como control de Clueless-Norm (`vea_study_30b_filtered_base`), que oculta los mismos fragmentos de texto pero seleccionados por estar marcados como contenido metagaming. Random-Norm oculta la misma cantidad de texto en spans de longitudes equivalentes pero en posiciones aleatorias, lo que permite separar la variable "ocultar spans" de la variable "qué contenido se oculta". El modelo se entrena sobre 501.300 millones de tokens en pretraining y 52.400 millones en midtraining, con una longitud de secuencia de 8.192 y 32.768 tokens respectivamente.

La relevancia de este modelo es principalmente metodológica: no está pensado para uso en producción sino como pieza de un diseño experimental que estudia cómo el filtrado de contenido afecta al comportamiento del modelo. El modelo solo soporta inglés, no tiene ajuste por instrucciones y requiere prompting de completación. Su licencia es la NVIDIA Open Model License, y el repositorio ocupa 1.136,8 GB, lo que refleja la inclusión de múltiples checkpoints del estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (basada en Nemotron-H de NVIDIA) |
| Parametros totales | 31.577.937.344 |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (pretraining); 32.768 tokens (midtraining) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 (arquitectura) |
| Tokenizer | geodesic-research/nemotron-base-tokenizer |
| Tokens de entrenamiento (pretraining) | 501.319.991.296 (501,3B) |
| Tokens de entrenamiento (midtraining) | 52.445.577.216 (52,4B) |
| Iteraciones (pretraining) | 29.881 |
| Iteraciones (midtraining) | 3.126 |
| Learning rate (pretraining) | 1,0e-03 constante, warmup 1% |
| Learning rate (midtraining) | 7,5e-04 con decaimiento WSD (cosine) a 1,0e-05 |
| Tamano del repo | 1.136,8 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Transformer con capas Mixture-of-Experts (MoE), siguiendo la estructura de NVIDIA Nemotron-3-Nano-30B-A3B. Aunque la arquitectura de referencia es de NVIDIA, todos los pesos se inicializan desde cero: no se reutiliza ningún peso preentrenado de NVIDIA. El modelo se entrena en dos fases: pretraining con secuencias de 8.192 tokens y un batch global de 2.048 secuencias (16.777.216 tokens por iteración), y midtraining con secuencias de 32.768 tokens y batch global de 512 secuencias (también 16.777.216 tokens por iteración). El tokenizer utilizado es `geodesic-research/nemotron-base-tokenizer`.

La innovación técnica central del modelo es el mecanismo de "hidden spans": durante el entrenamiento, ciertos fragmentos de texto se reemplazan por el token especial `<SPECIAL_500>` (id 500), denominado placeholder de eliminación. En Random-Norm, estos spans se colocan en posiciones aleatorias, con longitudes que coinciden con las de los spans ocultados por Clueless-Norm (el modelo experimental), pero sin correlación con el contenido metagaming. Cada documento toma el perfil de spans de otro documento del mismo subconjunto y banda de longitud, y los coloca donde menos solapamiento hay con los tokens ocultos de Clueless-Norm. El modelo lee el token H en su contexto pero nunca se entrena para emitirlo: todas las etiquetas H se enmascaran de la pérdida, y la pérdida se promedia sobre los tokens entrenados de cada batch global. La pérdida de lm registrada excluye los targets H, por lo que no es directamente comparable con la de Normal-Norm (el baseline sin filtrado).

Los datos de entrenamiento provienen de la colección `geodesic-research/metagaming-filtering-random-training-datasets`, con subconjuntos como climbmix (8 shards, ~66% del total), zyda_full (19,7%), stack_edu (5,0%), climbmix_ai_docs (4,0%), zyda_ai_docs (1,0%) y ai_safety_and_adjacent (0,5%). En midtraining se añaden climbmix_long (33,4%), nemotron_stem_sft (19,1%) y otros. No se aplica ajuste por instrucciones ni RLHF/DPO en esta versión base; el modelo está diseñado para completación de texto.

## Capacidades

- Generación de texto por completación: el modelo es un modelo base sin ajuste por instrucciones, por lo que debe usarse con prompting de completación, no con formato de chat o instrucciones directas.
- Razonamiento y conocimiento general: entrenado sobre un corpus diverso que incluye climbmix, zyda, stack_edu y documentación técnica, lo que le proporciona capacidades de razonamiento y conocimiento factual en inglés.
- Generación de código: el subconjunto stack_edu (5% del pretraining) aporta datos de código y educación técnica, lo que le otorga cierta capacidad de generación y comprensión de código.
- Procesamiento de contexto largo: la fase de midtraining utiliza secuencias de 32.768 tokens, lo que permite manejar contextos extensos en inferencia.
- Capacidad de leer el token especial `<SPECIAL_500>`: el modelo reconoce este token en su contexto como placeholder de eliminación, aunque no está entrenado para emitirlo.
- No soporta tool calling ni function calling de forma nativa: al ser un modelo base sin ajuste por instrucciones, no tiene capacidades de agente ni de razonamiento multi-paso integradas.
- Multilingüismo limitado: solo se declara soporte para inglés.
- Sin capacidades de visión, audio ni modo thinking.

## Casos de uso

- Investigación sobre filtrado de datos: el modelo sirve como control experimental en estudios que comparan el efecto de ocultar spans aleatorios frente a ocultar spans con contenido específico (metagaming), permitiendo aislar la variable del contenido frente a la variable de la ocultación.
- Estudio de sesgos inducidos por filtrado: al comparar Random-Norm con Clueless-Norm y Normal-Norm, los investigadores pueden medir cómo el filtrado selectivo de contenido afecta al comportamiento del modelo en tareas de evaluación y metagaming.
- Reproducibilidad de experimentos de pretraining: el modelo se entrena desde cero con un currículo documentado (iteraciones, tokens, learning rates, composición de datos), lo que permite reproducir exactamente el proceso de entrenamiento y verificar resultados.
- Análisis de la pérdida enmascarada: la exclusión de targets H de la pérdida permite estudiar cómo el enmascaramiento de tokens afecta a la dinámica de entrenamiento y a la calidad final del modelo.
- Generación de texto en inglés para tareas de completación: aunque no es su propósito principal, el modelo puede utilizarse para completar texto en inglés en dominios representados en su corpus (documentación técnica, código, texto general).
- Benchmarking de arquitecturas MoE: al seguir la arquitectura Nemotron-H, el modelo puede emplearse para comparar el rendimiento de arquitecturas MoE entrenadas desde cero frente a modelos preentrenados por NVIDIA, en igualdad de condiciones de datos y cómputo.
- Estudio de la tokenización con placeholders: el uso del token `<SPECIAL_500>` como placeholder de eliminación permite investigar cómo los modelos procesan tokens especiales en contexto y cómo afectan a la generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31.577.937.344 parámetros en precisión BF16, se requieren aproximadamente 63 GB de VRAM solo para los pesos, más overhead de activaciones y KV cache. En cuantización de 8 bits, ~32 GB; en 4 bits, ~16 GB.
- GPU recomendadas: para BF16 se recomiendan GPUs con 80 GB de VRAM (A100 80GB, H100 80GB) o múltiples GPUs. Para cuantización 8 bits, una A100 40GB o RTX 6000 Ada podría ser suficiente. Para 4 bits, una RTX 4090 (24 GB) podría alojar los pesos, aunque el contexto de 32K requeriría gestión cuidadosa de la KV cache.
- Cabe en consumer GPU: en cuantización 4 bits, sí en RTX 4090 (24 GB) o RTX 3090 (24 GB), con limitaciones de contexto. En BF16, no cabe en ninguna consumer GPU actual.
- Opciones de despliegue: al ser un modelo safetensors con arquitectura Nemotron-H, es compatible con frameworks como vLLM (si soporta la arquitectura), TGI, y posiblemente llama.cpp si se generan cuantizaciones GGUF (no disponibles en el repo). Para uso experimental, se puede cargar con Transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| vea_study_30b_random_base | 31,6B (MoE) | 32.768 | NVIDIA Open Model License | Hugging Face (0 descargas) | Control experimental, sin ajuste por instrucciones |
| vea_study_30b_filtered_base (Clueless-Norm) | 31,6B (MoE) | 32.768 | NVIDIA Open Model License | Hugging Face | Oculta spans de contenido metagaming |
| vea_study_30b_unfiltered_base (Normal-Norm) | 31,6B (MoE) | 32.768 | NVIDIA Open Model License | Hugging Face | Baseline sin filtrado |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | ~30B (MoE) | no disponible | NVIDIA Open Model License | Hugging Face | Modelo original de NVIDIA con pesos preentrenados |

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no debe usarse con formato de chat o instrucciones directas; requiere prompting de completación. No soporta tool calling ni funciones de agente.
- Solo inglés: no se declara soporte para otros idiomas, lo que limita su uso en entornos multilingües.
- Riesgo de alucinación: como todo modelo de lenguaje entrenado sobre corpus web diverso, puede generar información falsa o inventada, especialmente en dominios poco representados.
- Sesgos conocidos: el corpus incluye datos web (climbmix, zyda) que pueden contener sesgos de género, raza, religión y otros; no se documenta ningún proceso de mitigación de sesgos.
- Restricciones de licencia: la NVIDIA Open Model License puede imponer condiciones para uso comercial; es necesario revisar los términos exactos antes de usar el modelo en producción.
- Pérdida no comparable: la pérdida de lm registrada excluye los targets H, por lo que no es directamente comparable con la de Normal-Norm; esto limita la interpretación de las curvas de entrenamiento.
- Token especial en prompts: un literal `<SPECIAL_500>` en un prompt se tokeniza como id 500 y muestra al modelo su placeholder; esto puede tener efectos no deseados en la generación. Además, decodificar con `skip_special_tokens=True` oculta cualquier H generado, por lo que debe contarse con `skip_special_tokens=False`.
- Repositorio de gran tamaño: 1.136,8 GB, lo que dificulta su descarga y almacenamiento.
- Sin benchmarks publicados: no hay datos de rendimiento que permitan evaluar su calidad frente a alternativas.
- Propósito experimental: no está diseñado para uso en producción; su valor es metodológico dentro del estudio de filtrado de metagaming.

## Enlaces

- Hugging Face: https://huggingface.co/geodesic-research/vea_study_30b_random_base
- Modelo base (arquitectura): https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Modelo de control filtered (Clueless-Norm): https://huggingface.co/geodesic-research/vea_study_30b_filtered_base
- Modelo baseline sin filtrado (Normal-Norm): https://huggingface.co/geodesic-research/vea_study_30b_unfiltered_base
- Dataset de entrenamiento: https://huggingface.co/datasets/geodesic-research/metagaming-filtering-random-training-datasets
- Tokenizer: https://huggingface.co/geodesic-research/nemotron-base-tokenizer
