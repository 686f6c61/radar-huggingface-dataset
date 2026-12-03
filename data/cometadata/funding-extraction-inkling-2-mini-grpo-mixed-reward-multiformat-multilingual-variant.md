# cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-variant

## Resumen

Este modelo es un ajuste fino (fine-tuning) del modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario de Hugging Face `cometadata`. Su propósito es muy específico: la extracción estructurada de metadatos de financiación científica (funders, identificadores de ayudas, esquemas de financiación y títulos de proyectos) a partir de pasajes de texto académico multilingües, incluyendo texto degradado por OCR o conversión de PDF. Se trata de la variante v2, entrenada con GRPO sobre el modelo v1, con un objetivo de recompensa centrado en la precisión de funders e identificadores de ayudas.

El modelo resuelve un problema concreto en el ámbito de la bibliometría y la gestión de la información científica: convertir menciones de financiación en texto libre (por ejemplo, "RLK, TD and JG were partially supported by NSF 0856285") en JSON estructurado y normalizado. Es relevante porque los metadatos de financiación son esenciales para el seguimiento de la producción científica, la atribución de resultados y el análisis de políticas de investigación, y su extracción automática a escala es un cuello de botella habitual.

Con 26.388.641.280 parámetros y un contexto recomendado de 32.768 tokens, el modelo está disponible en formato safetensors y con una exportación optimizada para vLLM en MXFP8. La licencia es Apache 2.0 y soporta 19 idiomas, lo que lo hace adecuado para corpus científicos internacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Inkling-2-Mini; detalles de arquitectura del base no disponibles) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (recomendado en vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | MXFP8 (exportación para vLLM); otros tipos no disponibles |
| Idiomas soportados | cs, de, en, es, fr, hu, id, it, ja, ko, nl, pl, pt, ru, sk, tr, uk, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; exportación MXFP8 para vLLM |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini` y se entrena en dos fases. Primero, un ajuste supervisado (SFT) de una época con JSON compacto de una sola línea, tasa de aprendizaje `5.4e-4` y 106 actualizaciones, seleccionando el checkpoint con menor NLL en el conjunto de validación (`step 100`, `test/nll=0.02136`). Después, un entrenamiento con GRPO (Group Relative Policy Optimization) de 180 pasos, usando el checkpoint SFT como inicialización y como ancla KL (`kl=0.03`, `beta=0.5`, `temp=0.8`, `remove_constant_reward_groups=True`).

La innovación principal está en el diseño del objetivo de recompensa: una función de recompensa mixta centrada en precisión con pesos `w_funder=0.50`, `w_id_hier=0.45` (F1 jerárquico de identificadores de ayuda) y `flat_id=0.05`, mientras que `funding_scheme` y `award_title` quedan con peso cero en la recompensa pero se mantienen en los objetivos SFT para desambiguación. Los datos de entrenamiento incluyen variantes degradadas por OCR/PDF/HTML/XML con conciencia de script, 342 ejemplos negativos verificados de gold vacío y la resolución de conflictos de texto exacto. Se corrigieron además fallos en la recompensa relacionados con JSON malformado en filas de gold vacío y con la normalización Unicode/CJK/`№`.

## Capacidades

- Extracción de entidades de financiación: identifica funders, identificadores de ayudas (award IDs), esquemas de financiación y títulos de proyectos a partir de texto libre.
- Salida JSON estructurada y compacta con orden canónico de claves (`award_ids`, `funding_scheme`, `award_title`), preservando ceros iniciales en los identificadores al tratarlos como cadenas.
- Manejo de múltiples identificadores, esquemas y títulos por cada ayuda, con arrays vacíos para valores ausentes y `funder_name` nulo cuando la fuente no atribuye la ayuda a una organización.
- Robustez ante texto degradado por OCR, PDF, HTML y XML, incluyendo pasajes multilingües de OpenAlex.
- Capacidades multilingües en 19 idiomas (checo, alemán, inglés, español, francés, húngaro, indonesio, italiano, japonés, coreano, neerlandés, polaco, portugués, ruso, eslovaco, turco, ucraniano, vietnamita y chino).
- Generación de texto conversacional y formateo de chat (pipeline `text-generation`, `conversational`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Extracción de financiación en repositorios científicos: procesar pasajes de OpenAlex o arXiv para poblar bases de datos de funders y ayudas, aprovechando el entrenamiento específico en metadatos académicos y su robustez ante texto degradado.
- Normalización de agradecimientos en artículos: convertir secciones de agradecimientos en texto libre a JSON estructurado para su integración en sistemas CRIS o repositorios institucionales.
- Procesamiento de corpus con OCR de baja calidad: digitalizar y extraer metadatos de PDFs antiguos o escaneados donde el texto presenta errores de OCR, gracias al entrenamiento con variantes degradadas (`+2.49` puntos de F1 en Award ID sobre `degraded_openalex/test`).
- Análisis de políticas de financiación a escala: agregar ayudas por funder e identificador para estudiar la distribución de la financiación científica por país o disciplina, usando el contexto de 32.768 tokens para procesar lotes de pasajes.
- Enriquecimiento de pipelines de descubrimiento científico: integrar el modelo como servicio OpenAI-compatible en vLLM dentro de un pipeline de indexación que enriquezca registros bibliográficos con metadatos de financiación.
- Extracción multilingüe en repositorios nacionales: procesar agradecimientos en español, francés, alemán, japonés o chino, entre otros, para repositorios que no están exclusivamente en inglés.
- Verificación de atribuciones de ayudas: usar la alta precisión del modelo en funders (`94.09%`) para tareas donde los falsos positivos son costosos, como la validación de reclamaciones de financiación.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre cinco suites de extracción retenidas (5.305 pasajes, scorer jerárquico balanceado en Tinker), comparando v2 con v1:

| Metrica | v1 | v2 | Diferencia |
|---|---|---|---|
| Award ID F1 (macro 5 suites) | 87,64% | 88,48% | +0,83 |
| Award ID F0.5 | 87,78% | 88,68% | +0,91 |
| Funder precision | 93,38% | 94,09% | +0,71 |
| Funder F0.5 | 92,45% | 92,72% | +0,27 |
| Funder recall | 88,94% | 87,70% | -1,25 |
| Funder F1 | 91,10% | 90,76% | -0,34 |

En el benchmark `degraded_openalex/test` (762 filas):

| Metrica | v1 | v2 | Diferencia |
|---|---|---|---|
| Award ID F1 | 80,58% | 83,06% | +2,49 |
| Funder precision | 92,61% | 94,54% | +1,93 |

En `degraded/test`, v1 mantiene mayor recall de Funder (90,67% frente a 89,17%). El modelo también mejora sobre v1 en Scheme F1 (+2,11) y Title F1 (+2,25), pese a no recibir recompensa directa por estas métricas. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26.388 millones de parámetros, en FP16 se requieren aproximadamente 53 GB de VRAM; en MXFP8, alrededor de 27 GB. El repo ocupa 32,7 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 (probada por el autor con vLLM `0.34.1rc1.dev353+g94e09ea83`), A100 y H100 para despliegues en FP16 o con mayor paralelismo.
- Cabe en GPU de consumo: en MXFP8 podría ajustarse en GPUs con 32 GB o más (por ejemplo, RTX 5090), aunque no está confirmado en la información disponible; en FP16 no cabe en GPUs de consumo habituales.
- Opciones de despliegue: vLLM con imagen Docker probada y servidor OpenAI-compatible; llama.cpp, Ollama y TGI no están documentados en la información disponible.
- Configuración recomendada: `--max-model-len 32768` y `max_tokens=8192`; se incluye el helper `tokenization_h200k_native.py` y la plantilla de chat.
- Latencia y throughput: no disponibles; el autor señala que el JSON compacto reduce los tokens de salida en aproximadamente un 35% frente a v1, lo que reduce coste y latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia |
|---|---|---|---|---|
| funding-extraction-inkling-2-mini v2 (este) | 26,4 B | 32.768 | Extracción de financiación, precisión alta | Apache 2.0 |
| funding-extraction-inkling-2-mini v1 | 26,4 B | no disponible | Extracción de financiación, mayor recall | Apache 2.0 |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Modelo base generalista | no disponible |

No se dispone de datos sobre otros modelos especializados en extracción de financiación científica para una comparación más amplia.

## Limitaciones y advertencias

- El modelo está especializado en extracción de metadatos de financiación; su rendimiento en tareas generales de generación no está documentado y probablemente sea inferior al del modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; en tareas de extracción estructurada puede generar identificadores o funders inexistentes, por lo que se recomienda validación posterior en producción.
- El recall de Funder baja 1,25 puntos respecto a v1; si se prioriza no perder menciones de financiación sobre texto limpio, v1 puede ser preferible.
- El contexto recomendado es de 32.768 tokens; pasajes más largos deben truncarse o dividirse.
- Aunque soporta 19 idiomas, el rendimiento por idioma no se detalla; los benchmarks reportados son agregados y mayoritariamente sobre corpus de OpenAlex.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini`, cuyo régimen de licencia no se detalla en la información disponible.
- El despliegue probado se limita a una versión concreta de vLLM y a una GPU RTX PRO 6000; otros entornos no están validados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-variant
- Modelo v1: https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-artifact-data-mix-grpo-mixed-reward-multiformat-multilingual
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/cometadata/funding-entity-extraction-dataset-mix-multi-format-multilingual
