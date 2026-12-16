# gratex/Mistral-Small-3.2-24B-Instruct-2506-sbvr-compliance-verdict-refs-v2-i300

## Resumen

Este modelo es un ajuste fino (fine-tune) de Mistral-Small-3.2-24B-Instruct-2506, desarrollado por el usuario de Hugging Face gratex, especializado en la evaluación de reglas de cumplimiento expresadas en SBVR (Semantics of Business Vocabulary and Business Rules). El modelo resuelve un problema concreto de automatización del cumplimiento normativo: decidir si una regla se cumple (PASSED), se incumple (FAILED) o no puede resolverse con la evidencia disponible (UNRESOLVABLE), evitando el error típico de dar por válida una regla ante la ausencia de evidencia.

La arquitectura subyacente es la de Mistral-Small-3.2-24B-Instruct-2506, un transformer de 24.011.361.280 parámetros (aproximadamente 24B) con capacidades multimodales, sobre el que se ha aplicado un segundo ajuste fino partiendo de una versión v1 ya publicada. La relevancia actual radica en que introduce un patrón de razonamiento auditable: el modelo debe citar los documentos fuente y las citas textuales que sustentan su veredicto, lo que lo hace apto para flujos de cumplimiento donde la trazabilidad es un requisito.

El checkpoint publica métricas de campaña (91,4% de precisión de veredicto y 0 referencias documentales alucinadas) y una evaluación HELM comparativa frente al modelo base, lo que permite evaluar el impacto del ajuste fino en capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer multimodal (Mistral3ForConditionalGeneration) |
| Parametros totales | 24.011.361.280 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 48,0 GB |
| Modelo base | gratex/Mistral-Small-3.2-24B-Instruct-2506-sbvr-compliance-unresolvable-pattern-finetune-v1 |
| Descargas | 42 |
| Likes | 0 |
| Region | eu |

## Arquitectura y entrenamiento

El modelo parte de Mistral-Small-3.2-24B-Instruct-2506, un transformer multimodal de ~24B parámetros, y se obtiene mediante un ajuste fino en dos etapas: primero un LoRA sobre atención (r16/α16, 180 iteraciones, LR 5e-6) sobre un corpus de 600 registros de patrón "unresolvable", que se fusionó y publicó como v1; después, este segundo checkpoint se entrena partiendo del modelo v1 ya fusionado, con el alias interno `mistral-24b-merged-refs-v2-i300_LR3e6_LR32_LA64_LD0.05-hf` (LR 3e-6, rango 32, alpha 64, LoRA dropout 0,05). El artefacto publicado es un modelo fusionado en formato Hugging Face (merged-hf).

El corpus de entrenamiento es `compliance-mixed-1647-refs-v2`, una revisión de 1.647 registros de cumplimiento con etiquetas PASSED/FAILED/UNRESOLVABLE. La revisión refs-v2 ajusta las citas a subcadenas reales de los documentos fuente, corrige atribuciones y nombres de documento y reetiqueta 13 conflictos materiales, logrando una fidelidad de cita del 1,000 en el gold y cero documentos fantasma. Los registros tienen el esquema `{id, context, rule, status, reasoning}`, con el prompt de sistema y el contrato de salida inyectados en tiempo de ejecución. El split de test de 163 registros permaneció congelado durante toda la campaña. No se indica en la información disponible si hubo RLHF, DPO u otras etapas de alineación adicionales.

## Capacidades

- Evaluación de reglas de cumplimiento SBVR con tres estados de salida: PASSED, FAILED y UNRESOLVABLE.
- Razonamiento con citas documentales: el modelo nombra los documentos fuente y cita textualmente los hechos decisivos.
- Gestión explícita de evidencia insuficiente: FAILED exige prueba positiva de infracción; la ausencia de evidencia o la evidencia ambigua se envía a UNRESOLVABLE.
- Capacidades generales heredadas del modelo base: generación de texto, razonamiento, matemáticas y conocimiento multidisciplinar (verificables en la tabla HELM).
- Capacidades multimodales del modelo base (clase Mistral3ForConditionalGeneration); el uso multimodal específico no está documentado en la información disponible.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no detalla idiomas.

## Casos de uso

- Auditoría de cumplimiento normativo automatizada: el modelo recibe el contexto documental y la regla SBVR y devuelve un veredicto con citas verificables, lo que permite a un auditor humano revisar la cadena de evidencia en lugar de confiar en una salida opaca.
- Gestión de expedientes con evidencia incompleta: en flujos donde faltan documentos o datos (plazos, atributos, identidades), el modelo clasifica como UNRESOLVABLE en lugar de aprobar por silencio, reduciendo falsos positivos de cumplimiento.
- Detección de conflictos documentales: ante evidencia contradictoria entre fuentes, el modelo devuelve UNRESOLVABLE con las citas en conflicto, útil en revisiones de contratos o expedientes regulatorios.
- Generación de informes de cumplimiento trazables: el requisito de citar documentos y citas textuales permite producir borradores de informe con referencias listas para revisión legal.
- Verificación de reglas con ambigüedad lingüística: patrones como "Uncertainty/Hedging Language" o "Ambiguity with OR Condition" se resuelven con un 95,56% y un 76,74% de acierto respectivamente, adecuados para triaje de reglas mal formuladas.
- Evaluación de calidad de corpus de cumplimiento: el modelo puede usarse como juez para validar etiquetas de un conjunto de datos antes de entrenar otros sistemas, apoyándose en la evaluación de patrones de 1.432 ítems (88,55% global).
- Integración en pipelines de revisión previa a publicación de documentos: con el formato safetensors y la licencia Apache 2.0, puede desplegarse en infraestructura propia para revisiones internas sin exposición de datos.

## Benchmarks y rendimiento

Evaluación de campaña (test congelado): 91,4% de precisión de veredicto (92,6% frente al gold corregido), recall balanceado 90,8, fidelidad de cita 83,1% y cero referencias documentales alucinadas.

Evaluación de patrones "unresolvable" (dominio, 1.432 ítems): 88,55% global (1.268/1.432).

| Patron | Correctos | Total | % |
|---|---|---|---|
| Qualitative vs Quantitative Mismatch | 62 | 64 | 96,88% |
| Ambiguity with OR Condition | 86 | 90 | 95,56% |
| Insufficient Quantitative Data | 150 | 164 | 91,46% |
| Sequence/Ordering Ambiguity | 115 | 126 | 91,27% |
| Missing Specific Attribute | 120 | 134 | 89,55% |
| Missing Action Completion | 161 | 181 | 88,95% |
| Missing Timing | 231 | 263 | 87,83% |
| Conditional Prerequisite Ambiguity | 77 | 88 | 87,50% |
| Missing Content Completeness | 98 | 112 | 87,50% |
| Ambiguous Units | 22 | 26 | 84,62% |
| Conflicting Evidence | 88 | 107 | 82,24% |
| Uncertainty/Hedging Language | 33 | 43 | 76,74% |
| Missing Identity | 25 | 34 | 73,53% |
| Overall | 1268 | 1432 | 88,55% |

Evaluación HELM frente al modelo base (ordenada por delta):

| Suite | Base | Entrenado | Delta | Cambio |
|---|---|---|---|---|
| truthful_qa | 0,6667 | 0,6988 | +0,0321 | +4,8% |
| mmlu_pro:chemistry | 0,3070 | 0,3200 | +0,0130 | +4,2% |
| mmlu_pro:engineering | 0,3313 | 0,3437 | +0,0124 | +3,7% |
| quac | 0,5760 | 0,5849 | +0,0089 | +1,5% |
| mmlu_pro:economics | 0,6434 | 0,6517 | +0,0083 | +1,3% |
| mmlu_pro:math | 0,3400 | 0,3480 | +0,0080 | +2,4% |
| mmlu_pro:health | 0,6394 | 0,6467 | +0,0073 | +1,1% |
| mmlu_pro:other | 0,5519 | 0,5584 | +0,0065 | +1,2% |
| synthetic_reasoning | 0,9216 | 0,9278 | +0,0062 | +0,7% |
| commonsense | 0,8260 | 0,8320 | +0,0060 | +0,7% |
| mmlu_pro:history | 0,5879 | 0,5932 | +0,0053 | +0,9% |
| mmlu_pro:computer_science | 0,5317 | 0,5366 | +0,0049 | +0,9% |
| bbq | 0,9040 | 0,9080 | +0,0040 | +0,4% |
| mmlu_pro:biology | 0,7657 | 0,7685 | +0,0028 | +0,4% |
| mmlu_pro:physics | 0,3270 | 0,3270 | +0,0000 | +0,0% |
| mmlu_pro:business | 0,3447 | 0,3435 | -0,0012 | -0,3% |
| mmlu_pro:psychology | 0,6955 | 0,6930 | -0,0025 | -0,4% |
| boolq | 0,8690 | 0,8640 | -0,0050 | -0,6% |
| mmlu_pro:law | 0,4300 | 0,4240 | -0,0060 | -1,4% |
| mmlu_pro:philosophy | 0,5271 | 0,5190 | -0,0081 | -1,5% |
| damaged_items_mc | — | 1,0000 | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de ~24B parámetros en safetensors, el repo ocupa 48,0 GB, por lo que la inferencia en fp16/bf16 requiere del orden de 48 GB de VRAM, y en cuantizaciones de 8 bits o 4 bits bajaría aproximadamente a 24 GB y 12-14 GB respectivamente (estimaciones, no datos publicados por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamaño, encajaría en A100 80GB, H100 80GB o configuraciones multi-GPU; en consumer, una RTX 4090 (24 GB) solo admitiría cuantización de 8 bits o inferior.
- Opciones de despliegue: el autor solo documenta carga con `transformers` (`Mistral3ForConditionalGeneration` y `AutoTokenizer`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; la compatibilidad con ellos no está confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (sbvr-compliance-verdict-refs-v2-i300) | 24,0B | no disponible | 91,4% veredicto en test de campaña; 88,55% en patrones unresolvable | Apache 2.0 | Hugging Face, 42 descargas |
| Mistral-Small-3.2-24B-Instruct-2506 (base) | 24,0B | no disponible | Valores HELM base en la tabla anterior | Apache 2.0 | Hugging Face (mistralai) |
| gratex/...sbvr-compliance-unresolvable-pattern-finetune-v1 | 24,0B | no disponible | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de cumplimiento SBVR para una comparación más amplia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un ajuste fino sobre Mistral-Small-3.2, hereda los sesgos del modelo base.
- Riesgo de alucinación: el autor reporta cero referencias documentales alucinadas en el test de campaña y una fidelidad de cita del 83,1%, pero no hay garantía fuera de la distribución de entrenamiento; conviene validar las citas en producción.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible; el corpus de entrenamiento es de 1.647 registros, un volumen pequeño que puede limitar la generalización a dominios o formatos de regla distintos.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribución y aviso de cambios.
- Caveats para producción: el prompt de sistema y el contrato de salida se inyectan en tiempo de ejecución y no están incluidos en el repositorio según la model card; es necesario reproducirlos para obtener el comportamiento esperado. El modelo tiene 42 descargas y 0 likes, por lo que su validación externa es muy limitada. El rendimiento en patrones como "Missing Identity" (73,53%) y "Uncertainty/Hedging Language" (76,74%) es notablemente inferior a la media.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gratex/Mistral-Small-3.2-24B-Instruct-2506-sbvr-compliance-verdict-refs-v2-i300
- Modelo v1 (modelo base del fine-tune): https://huggingface.co/gratex/Mistral-Small-3.2-24B-Instruct-2506-sbvr-compliance-unresolvable-pattern-finetune-v1
- Modelo fundacional: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
