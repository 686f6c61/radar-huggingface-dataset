# chenrunsen06/meddroid-v9-second-opinion

## Resumen

MedDroid-v9 Second Opinion (V2) es un ajuste fino del modelo médico MedGemma-4B-it de Google, orientado a la generación de segundas opiniones sobre casos clínicos complejos. El modelo produce un diagnóstico diferencial ordenado con códigos ICD-10, identifica señales de alarma (red flags), revisa el diagnóstico de trabajo del clínico y propone preguntas y pruebas adicionales que podrían modificar el orden de las hipótesis. Lo publica el usuario chenrunsen06 en Hugging Face y deriva de un ajuste LoRA previo denominado MedDroid-v9 (CryptoGod97/meddroid-v9) sobre la misma base.

Técnicamente es un transformer decoder-only de aproximadamente 3.880 millones de parámetros (3,88 B), distribuido exclusivamente como GGUF cuantizado en Q4_K_M (unos 2,49 GB), lo que permite ejecución local offline con llama.cpp u Ollama. El entrenamiento se realizó sobre 9.000 pares de casos filtrados del conjunto MedCaseReasoning durante un único epoch.

Su relevancia es acotada y experimental: la model card reporta una mejora sustancial en el cumplimiento de formato respecto al baseline (de 17/20 a 1/20 casos con problemas de formato), pero un descenso en la precisión de ordenación del diagnóstico diferencial (top-1 del 30 % frente al 40 % del baseline). Es un modelo de investigación, no un dispositivo médico, con licencia restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de google/medgemma-4b-it) |
| Parametros totales | 3.880.263.168 (3,88 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | other (sujeta a los terminos de Google Health AI Developer Foundations; uso no comercial) |
| Formato de pesos | GGUF (medgemma-4b-it.Q4_K_M.gguf, ~2,49 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de MedGemma-4B-it, un transformer decoder-only de 3,88 B parámetros ajustado por Google para el dominio médico a partir de su familia Gemma. Sobre esa base se aplicó primero un ajuste LoRA (MedDroid-v9) y después un segundo ajuste fino que da lugar a esta V2. El repositorio solo contiene los pesos; no se publican ni el código ni los datos de entrenamiento.

El entrenamiento de la V2 utilizó el conjunto MedCaseReasoning, en concreto el archivo completo `train_pairs.jsonl` (12.861 pares de caso y razonamiento diagnóstico). Tras filtrar por dos criterios (al menos tres diagnósticos diferenciales y validez del código ICD-10), se retuvieron 9.000 pares y se realizó un único epoch de ajuste. No se documentan detalles sobre hiperparámetros, composición lingüística del dataset ni uso de RLHF o DPO. La innovación principal respecto al baseline es la mejora del formato de salida estructurado, no un cambio arquitectónico.

## Capacidades

- Generación de diagnósticos diferenciales ordenados con códigos ICD-10.
- Identificación de señales de alarma (red flags) en la presentación del caso.
- Verificación del diagnóstico de trabajo propuesto por el clínico.
- Sugerencia de preguntas clínicas y pruebas diagnósticas que podrían reordenar las hipótesis.
- Generación de texto conversacional en inglés con estructura de salida consistente (formato corregido respecto al baseline).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del flujo de segunda opinión.
- Capacidades multilingües: no disponibles; solo inglés.
- No se documentan modos de razonamiento extendido, visión ni audio.

## Casos de uso

- Segunda opinión sobre casos complejos en investigación clínica: el modelo recibe la descripción de un caso y devuelve un diferencial ordenado con códigos ICD-10, útil como material de estudio para comparar con la opinión de especialistas.
- Apoyo a la docencia médica: permite generar ejercicios de razonamiento diagnóstico con estructura fija (diferencial, red flags, preguntas pendientes) que los estudiantes pueden evaluar y contrastar.
- Validación de pipelines de evaluación médica: al reducir los problemas de formato a 1/20, sirve como componente de generación estructurada dentro de frameworks de evaluación como el `starter_evaluate` de MedDroid.
- Investigación sobre formato estructurado en LLM médicos: permite estudiar la tensión entre adherencia al formato y precisión diagnóstica, dado el trade-off observado frente al baseline.
- Despliegue local offline en entornos con restricciones de privacidad: al ejecutarse con llama.cpp u Ollama sobre un GGUF de 2,49 GB, puede correr en máquinas sin conexión y sin enviar datos de pacientes a servicios externos.
- Prototipado de asistentes de revisión de historiales: el modelo puede generar listas de comprobación de red flags y preguntas adicionales que un clínico revisaría antes de cerrar un diagnóstico.

## Benchmarks y rendimiento

Evaluación sobre 20 casos del conjunto de test de MedCaseReasoning con el framework MedDroid Second Opinion:

| Modelo | top-1 | top-3 | top-5 | Casos con problemas de formato |
|---|---:|---:|---:|---:|
| V2 (este modelo) | 30 % | 35 % | 35 % | 1/20 |
| Baseline MedDroid-v9 | 40 % | 50 % | 55 % | 17/20 |

La V2 mejora drásticamente el formato pero pierde entre 10 y 20 puntos porcentuales de precisión en la ordenación del diferencial según el corte (top-1, top-3, top-5). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 3-4 GB para el GGUF Q4_K_M de 2,49 GB, incluyendo el contexto y overhead de llama.cpp.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más (RTX 3060, RTX 4060, RTX 2060, etc.); también puede ejecutarse en CPU.
- GPU recomendadas para mayor throughput: RTX 4090, A100 o H100 si se sirven varias peticiones concurrentes, aunque el tamaño del modelo hace que sea sobredimensionado para él.
- Opciones de despliegue: llama.cpp y Ollama (documentados por el autor); otros runners compatibles con GGUF no se mencionan explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MedDroid-v9 Second Opinion V2 | 3,88 B | no disponible | other (no comercial) | GGUF Q4_K_M | top-1 30 % en MedCaseReasoning (20 casos) |
| MedDroid-v9 (baseline) | 3,88 B (base MedGemma-4B-it) | no disponible | no disponible | no disponible | top-1 40 %, 17/20 con problemas de formato |
| google/medgemma-4b-it | 3,88 B | no disponible | términos de Google Health AI Developer Foundations | safetensors (original) | Base de ambos; sin datos de benchmark en esta ficha |

No se dispone de información sobre otros modelos médicos comparables (Meditron, BioMistral, etc.) en la documentación proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: no proporciona diagnósticos y su salida debe ser revisada por un profesional cualificado antes de cualquier decisión clínica.
- Precisión limitada: top-1 del 30 % en una muestra de solo 20 casos; el baseline lo supera en todos los cortes.
- Solo inglés: no hay soporte documentado de otros idiomas, lo que limita su uso en castellano.
- Licencia restrictiva: uso exclusivamente de investigación y no comercial, sujeta a los términos de Google Health AI Developer Foundations.
- Riesgo de alucinación: como todo LLM médico, puede generar códigos ICD-10 plausibles pero incorrectos o diferenciales no sustentados por el caso.
- Sesgos: no documentados; el entrenamiento se limita a MedCaseReasoning, lo que puede introducir sesgo de dominio y de distribución de casos.
- Evaluación muy reducida: 20 casos de test no permiten conclusiones robustas sobre el rendimiento real.
- Sin código ni datos de entrenamiento publicados, lo que dificulta la reproducibilidad.
- Contexto máximo no documentado: no se puede garantizar el manejo de historiales clínicos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenrunsen06/meddroid-v9-second-opinion
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Modelo baseline MedDroid-v9: https://huggingface.co/CryptoGod97/meddroid-v9
- Términos de Google Health AI Developer Foundations: no disponible en la información proporcionada
- Paper o blog de MedCaseReasoning: no disponible en la información proporcionada
- Repositorio o demo del framework de evaluación `starter_evaluate`: no disponible en la información proporcionada
