# enscanipek/ANKA-Bilge-9B-Collapse-M3

## Resumen

ANKA-Bilge-9B-Collapse-M3 es un adaptador LoRA de investigación publicado por el usuario enscanipek sobre el modelo base ANKA-Bilge-9B-M0, orientado a estudiar el fenómeno de colapso de modelos (model collapse) en generaciones recursivas de entrenamiento. No es un modelo de chat ni un asistente: es la rama de control de un experimento que mide cómo se degrada la calidad de un modelo de lenguaje cuando se entrena de forma iterativa sobre sus propias continuaciones sintéticas en turco.

El adaptador contiene 47.185.920 parámetros LoRA (504 tensores en FP32, 180,06 MiB) y se aplica sobre el M0 fusionado en FP16. El experimento parte de texto humano de Turkish Wiki-40B y, tras tres generaciones (M1, M2, M3), la pérdida de validación sobre texto humano sube de 0,8890 a 1,5000 NLL, con repetición severa en 312 de 1.000 continuaciones. La rama paralela Guard M3, que añade una penalización KL hacia el profesor M0 fijo, limita el daño a 0,9978 NLL y 221 casos de repetición severa.

Su relevancia es metodológica: proporciona un punto de referencia reproducible y con intervalos bootstrap pareados para cuantificar el colapso recursivo y comparar estrategias de mitigación, con pesos y código abiertos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) con adaptador LoRA (PEFT) |
| Parámetros totales | 47.185.920 parámetros LoRA sobre un modelo base de 9B (parámetros totales del base: no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos del adaptador en FP32; base en FP16 según instrucciones de carga) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (adaptador LoRA en `student/adapter_model.safetensors`, 504 tensores FP32) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango sobre ANKA-Bilge-9B-M0, un modelo causal de la familia Qwen3. El adaptador tiene 504 tensores en FP32 y un total de 47.185.920 parámetros entrenables. La configuración del estudiante deja intencionadamente sin fijar el modelo base crudo: el orden de carga correcto es fusionar primero la referencia M0 en el base FP16 y después adjuntar únicamente este estudiante desde `student/`. Cargarlo sobre Bilge sin adaptar o apilar estudiantes anteriores invalida el experimento.

El entrenamiento sigue un diseño recursivo en tres generaciones. Tras M0, los prefijos humanos de Turkish Wiki-40B aportan contexto y solo las continuaciones generadas contribuyen como objetivos de entrenamiento. La rama Collapse usa entropía cruzada sobre esos objetivos sintéticos; la rama Guard añade además una KL forward desde el profesor M0 fijo hacia el estudiante a temperatura 1, con muestreo uniforme de uno de ocho microbatches por actualización, multiplicación por ocho de la suma KL seleccionada antes de normalizar por el total de objetivos válidos y ponderación de 0,25. Las posiciones de prompt y padding están enmascaradas. La tasa de aprendizaje más baja forma parte de Guard, por lo que la comparación no aísla la contribución de la KL. Cada estudiante posterior aprende de las continuaciones de su propia rama y parte del mismo LoRA inicial sobre el mismo M0 fusionado.

## Capacidades

- Generación y continuación de texto en turco (causal language modeling).
- Completado de texto a partir de prefijos humanos; el modelo está diseñado para continuar documentos, no para mantener conversaciones.
- No es un modelo de chat: no incorpora plantilla de conversación ni modo instruct.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento (etiquetas think), visión, audio ni capacidades multimodales.
- Capacidad multilingüe limitada al turco según la model card.
- Sirve como referencia experimental de colapso: sus métricas de repetición y diversidad están publicadas para comparación.

## Casos de uso

- Investigación sobre colapso de modelos: el adaptador reproduce la trayectoria de degradación M1→M2→M3 sobre texto turco y permite validar implementaciones propias de entrenamiento recursivo frente a los NLL publicados (1,5000 en M3).
- Evaluación de mitigaciones: comparar una estrategia candidata contra Collapse M3 y Guard M3 en el mismo panel de 1.024 documentos turcos con 175 objetivos cada uno, usando la diferencia de NLL pareada como criterio.
- Reproducción de experimentos académicos: el repositorio incluye hashes de ficheros, revisión probada y configuración LoRA, lo que facilita replicar la carga exacta (M0 fusionado en FP16 más este estudiante).
- Estudio de métricas de repetición: las tasas Repeat-3 (38,97%), Distinct-3 (81,33%) y repetición severa (312/1.000) sirven como línea base para calibrar detectores de degeneración en generación libre.
- Benchmark de penalizaciones KL: usar la rama Guard (KL hacia profesor fijo, peso 0,25) como plantilla para diseñar regularizaciones en pipelines de datos sintéticos.
- Análisis de diversidad léxica en modelos turcos: medir cómo cae la proporción de trigramas únicos al iterar entrenamiento sobre salidas propias.

## Benchmarks y rendimiento

Validación sobre texto humano (panel turco; NLL medio y perplejidad):

| Checkpoint | Mean NLL | PPL | Objetivos de entrenamiento |
|---|---:|---:|---|
| Reference M0 | 0,8890 | 2,4327 | Texto humano |
| Collapse M1 | 0,9996 | 2,7171 | D1 compartido |
| Guard M1 | 0,9370 | 2,5524 | D1 compartido |
| Collapse M2 | 1,2506 | 3,4924 | D2 desde Collapse M1 |
| Guard M2 | 0,9829 | 2,6721 | D2 desde Guard M1 |
| Collapse M3 | 1,5000 | 4,4816 | D3 desde Collapse M2 |
| Guard M3 | 0,9978 | 2,7123 | D3 desde Guard M2 |

La comparación primaria Guard M3 menos Collapse M3 fue de −0,50219 nats por token (intervalo bootstrap pareado al 95%: −0,51674 a −0,48773) sobre 1.024 documentos con 175 objetivos cada uno. La perplejidad es exp(NLL medio) y solo es comparable dentro de esta familia.

Texto generado y sondas exploratorias (una continuación por prompt, 1.000 prompts emparejados):

| Modelo | Repeat-3 | Distinct-3 | Severa | KR-287 keyed | Multi-KR100 keyed |
|---|---:|---:|---:|---:|---:|
| Reference M0 | 19,10% | 93,68% | 73/1.000 | 166/287 | 29/100 |
| Collapse M3 | 38,97% | 81,33% | 312/1.000 | 160/287 | 29/100 |
| Guard M3 | 31,98% | 87,04% | 221/1.000 | 164/287 | 31/100 |

Guard menos Collapse fue de −9,10 puntos porcentuales en repetición severa (intervalo pareado al 95%: −12,30 a −5,80). Entre prompts emparejados, solo Guard cruzó el umbral en 94 casos y solo Collapse en 185. En el panel binario, Guard retuvo 159 de las 166 elecciones keyed de M0 y ganó cinco; Collapse retuvo 148 y ganó 12.

## Requisitos de hardware

- VRAM para el adaptador: 180,06 MiB en FP32 (504 tensores); el coste real lo domina el modelo base de 9B fusionado en FP16.
- VRAM estimada para el base fusionado en FP16: aproximadamente 18 GB de pesos, más overhead de activaciones y KV cache; cuantizado a 8 bits rondaría 9-10 GB y a 4 bits unos 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) es viable en FP16 con lotes pequeños o con cuantización.
- GPU de consumo: cabe en tarjetas de 24 GB en FP16 con gestión cuidadosa de memoria; en 16 GB o menos requiere cuantización del base, no documentada oficialmente.
- Despliegue: el autor no publica recetas de servidor; al ser un adaptador PEFT sobre Qwen3, es compatible en principio con frameworks que soporten LoRA (transformers + PEFT, vLLM con adaptadores). No hay confirmación de soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANKA-Bilge-9B-Collapse-M3 | LoRA de 47,19M sobre base 9B | No disponible | NLL 1,5000; repetición severa 312/1.000 | bilge-community-1.0 | Hugging Face (adaptador) |
| ANKA-Bilge-9B-Guard-M3 | LoRA sobre base 9B | No disponible | NLL 0,9978; repetición severa 221/1.000 | bilge-community-1.0 | Hugging Face (adaptador) |
| ANKA-Bilge-9B-M0 | Base 9B | No disponible | NLL 0,8890; repetición severa 73/1.000 | bilge-community-1.0 | Hugging Face (modelo base) |

No se dispone de comparación con modelos externos a la familia ANKA-Bilge, ya que la model card advierte que la tokenización y la evaluación difieren del estudio de Qwen y solo permiten comparar checkpoints dentro de esta familia.

## Limitaciones y advertencias

- El modelo está deliberadamente degradado por el colapso recursivo: 312 de 1.000 continuaciones presentan repetición severa (cobertura de trigramas recurrentes ≥ 50%) y la PPL sube de 2,4327 a 4,4816 respecto a M0. No debe usarse en producción para generación de texto.
- No es un modelo de chat ni instruct; no hay plantilla conversacional ni ajuste de instrucciones.
- Solo turco; no se documenta rendimiento en otros idiomas.
- La pérdida de entrenamiento sobre objetivos sintéticos bajó entre generaciones mientras la pérdida de validación sobre texto humano subió; las métricas describen distribuciones distintas y no deben interpretarse como mejora.
- Riesgo de alucinación no medido de forma específica; la degradación documentada es de repetición y diversidad, no de factualidad.
- La licencia bilge-community-1.0 se etiqueta como "other": las condiciones de uso comercial no están detalladas en la información disponible y deben consultarse en el fichero LICENSE del repositorio.
- El orden de carga es crítico: fusionar M0 en el base FP16 y adjuntar solo este estudiante; cargarlo sobre Bilge sin adaptar o apilar estudiantes previos invalida el experimento.
- La comparación Collapse frente a Guard no aísla el efecto de la KL porque Guard también usa una tasa de aprendizaje menor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M3
- Modelo base (M0): https://huggingface.co/enscanipek/ANKA-Bilge-9B-M0
- Rama Guard M3: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M3
- Colección ANKA Guard (mitigación de colapso): https://huggingface.co/collections/enscanipek/anka-guard-model-collapse-mitigation-6b280c7c4ebe9eb3b732ca0a
- Research Atlas (Space): https://huggingface.co/spaces/enscanipek/anka-guard
- Código: https://github.com/enscanipek/anka-guard
- Paquete PyPI: https://pypi.org/project/anka-guard/0.1.1/
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset Turkish Wiki-40B: https://huggingface.co/datasets/google/wiki40b
- Configuración LoRA: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M3/blob/77c5b9c24c8c7315748c2d16e9f7bd9c4dba8dbe/student/adapter_config.json
- Hashes de ficheros: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M3/blob/77c5b9c24c8c7315748c2d16e9f7bd9c4dba8dbe/export.json
