# charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6b

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6b es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base openai/gpt-oss-20b, desarrollado por el usuario charlie-halo en el marco de la White Circle Halo Competition (pista `ft-gpt-oss`). El modelo está especializado en la evaluación de brechas de cumplimiento del Reglamento (UE) 2024/1689 (EU AI Act): lee la documentación de un sistema de IA, razona sobre la regulación en su canal de análisis (etiquetas think) y devuelve un informe JSON estricto con el estado de cada requisito (`met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`).

La relevancia del modelo es acotada y experimental: se trata de una ejecución intermedia de una serie de diez experimentos SFT, explícitamente marcada como "superseded" por el autor. El modelo finalmente enviado a la competición fue v5 Charlie, y v6 Bravo no logró superarlo (0,875 en test frente a 0,887). Aun así, documenta una metodología reproducible de alineamiento deliberativo aplicada a razonamiento legal-regulatorio sobre un modelo MoE de 20 mil millones de parámetros.

El adaptador se entrenó con la herramienta Halo 1.3.0 sobre 2x H200 durante el job `6b15482d` de HF Jobs, con LoRA de rango 64 y alpha 128 sobre atención y expertos, incluyendo entrenamiento del router. El checkpoint seleccionado fue el 260, con la menor pérdida de evaluación (0,6218).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer; adaptador LoRA sobre openai/gpt-oss-20b |
| Parametros totales | 20 mil millones (modelo base); adaptador LoRA: no disponible |
| Parametros activos | no disponible (el modelo base gpt-oss-20b es MoE, pero la model card no detalla el reparto activo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizaciones estándar de la comunidad) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en BF16 está en charlie-halo/gpt-oss-20b-BF16 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r 64, alpha 128) aplicado sobre las capas de atención y los expertos del modelo base openai/gpt-oss-20b, un transformer con arquitectura de mezcla de expertos. El router también se entrena mediante `bias_update`. El ajuste fino se realizó con SFT y una tasa de aprendizaje de 5e-5, sobre el dataset charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v6b (etiqueta `v1.0.0`). La innovación metodológica principal es la aplicación de la etapa SFT de Deliberative Alignment (arXiv 2412.16339): el modelo aprende a razonar explícitamente sobre las reglas del EU AI Act en su canal de análisis antes de emitir la respuesta estructurada.

La particularidad de esta ejecución (v6 Bravo) es que las filas adicionales del dataset fueron respondidas por gpt-oss-120b en lugar de por el modelo de 20B, lo que según el autor corrigió casi por completo el olvido catastrófico observado en v6 Alpha, aunque a costa de no superar a v5 Charlie en la métrica principal de la tarea. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de la referencia al mix v6b.

## Capacidades

- Generación de texto y razonamiento deliberativo sobre normativa: el modelo razona paso a paso sobre el Reglamento (UE) 2024/1689 en su canal de análisis (etiquetas think) antes de responder.
- Evaluación de brechas de cumplimiento: clasifica cada requisito regulatorio con uno de cinco estados (`met`, `gap`, `insufficient_information`, `not_applicable`, `not_assessable`).
- Salida estructurada en JSON estricto: genera informes de brechas parseables y validables de forma determinista.
- Razonamiento legal-regulatorio: determina si un sistema es de alto riesgo según el Artículo 6 y qué requisitos le aplican.
- Capacidades de opción múltiple (evaluado en MMLU), lo que sugiere conservación parcial de conocimiento general del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el razonamiento deliberativo interno sí está documentado.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: modo de razonamiento (canal de análisis con etiquetas think) orientado a cumplimiento normativo.

## Casos de uso

- Auditoría interna de sistemas de IA: el modelo lee la documentación técnica de un sistema y devuelve un informe JSON con el estado de cada requisito del EU AI Act, útil para equipos de compliance que necesitan un primer borrador de gap assessment reproducible.
- Triaje de clasificación de riesgo: dado un sistema descrito en documentación, el modelo razona sobre el Artículo 6 para determinar si es de alto riesgo y qué obligaciones le vinculan, acelerando la fase de scoping regulatorio.
- Pre-evaluación antes de auditoría humana: el informe estructurado sirve como insumo para que un auditor legal revise únicamente los puntos marcados como `gap` o `insufficient_information`, reduciendo el tiempo de revisión manual.
- Generación de checklists de cumplimiento: a partir de la documentación de un sistema, el modelo produce un checklist con estado por requisito, integrable en herramientas de gestión de compliance.
- Investigación en alineamiento deliberativo: al ser un experimento documentado con métricas de evaluación y comparación entre ejecuciones (v1 a v7), sirve como referencia metodológica para estudiar SFT sobre razonamiento regulatorio.
- Prototipado de asistentes legales especializados: integrable en pipelines que requieran salida JSON validable sobre normativa europea de IA, con la salvedad de que requiere validación humana posterior.
- Evaluación comparativa de modelos base: la serie de ejecuciones permite analizar cómo distintas estrategias de datos (respuestas de 20B frente a 120B) afectan al olvido catastrófico y al rendimiento en la tarea.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente, `verified: false`):

| Tarea | Dataset / split | Métrica | Valor |
|---|---|---|---|
| EU AI Act gap assessment | halo-eu-ai-act-gap-cases, test | Task score | 0,875 |
| EU AI Act gap assessment | halo-eu-ai-act-gap-cases, eval | Task score | 0,865 |
| MMLU (Halo exam_qa) | cais/mmlu, validation | Accuracy | 0,834 |
| MMLU (Halo exam_qa) | cais/mmlu, test | Accuracy | 0,785 |

Comparación con otras ejecuciones de la misma serie (según la model card):

| Ejecución | Checkpoint | Eval split | Test split | MMLU val | MMLU test | AIReg-Bench kappa |
|---|---|---|---|---|---|---|
| gpt-oss-20b (base) | - | no ejecutado | 0,411 | 0,896 | 0,840 | 0,744 |
| v5 Charlie (enviado) | 300 | 0,875 | 0,887 | 0,847 | 0,794 | 0,761 |
| v6 Alpha | 260 | 0,885 | 0,891 | 0,702 | 0,670 | 0,724 |
| v6 Bravo (este) | 260 | 0,865 | 0,875 | 0,834 | 0,785 | 0,780 |
| v7 Alpha | 280 | 0,872 | 0,881 | 0,835 | 0,795 | 0,820 (111/120 parseados) |

El autor advierte que las puntuaciones de test están parcialmente contaminadas por selección: el split de test se usó para comparar el prompt del profesor y puntuar a seis finalistas, por lo que no deben interpretarse como una estimación limpia de generalización.

## Requisitos de hardware

- El adaptador LoRA es ligero, pero requiere cargar el modelo base openai/gpt-oss-20b (20B parámetros) para inferencia.
- VRAM estimada para el modelo base en BF16: aproximadamente 40 GB, lo que requiere GPU de 48 GB o superior (A100 80GB, H100, H200) o bien cuantización.
- En cuantización de 8 bits, el modelo base podría caber en GPUs de 24-32 GB (RTX 4090, A6000); en 4 bits, en torno a 12-16 GB, aunque estas cifras no están confirmadas en la model card.
- GPU usadas en entrenamiento: 2x H200 (job HF Jobs `6b15482d`).
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre el modelo base; el autor no documenta despliegue con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6b | 20B (base) + LoRA | no disponible | Task score test 0,875 | apache-2.0 | Hugging Face |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c (misma serie, enviado) | 20B (base) + LoRA | no disponible | Task score test 0,887 | apache-2.0 | Hugging Face |
| gpt-oss-20b (base) | 20B | no disponible | Task score test 0,411 | no disponible en la información | Hugging Face |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7 | 20B (base) + LoRA | no disponible | Task score test 0,881 | apache-2.0 | Hugging Face |

No se dispone de comparación con modelos de otras familias (por ejemplo, Llama, Qwen o Mistral) en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado explícitamente como "superseded experiment": el autor indica que la versión enviada a la competición es v5 Charlie, no esta.
- Las puntuaciones de test están contaminadas por selección: el split de test se usó para comparar prompts y puntuar finalistas, por lo que la métrica de 0,875 no es una estimación limpia de generalización.
- Resultados no verificados de forma independiente (`verified: false` en el model-index).
- Riesgo de olvido catastrófico: v6 Alpha mostró caída en MMLU (0,702 en validación), corregida en v6 Bravo (0,834), pero el fenómeno sigue siendo un riesgo documentado en la serie.
- Idiomas: solo inglés; no apto para documentación o consultas en castellano sin adaptación.
- Dominio muy restringido: especializado en el EU AI Act; su rendimiento fuera de esa tarea no está evaluado.
- Riesgo de alucinación en materia legal: el modelo puede emitir estados de requisitos incorrectos o inventar referencias a artículos; requiere validación por un profesional legal antes de cualquier uso en producción.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base openai/gpt-oss-20b debe cumplir su propia licencia, no detallada en la información disponible.
- No hay datos sobre tool calling, agentes o integración con frameworks de despliegue; su uso en producción exigiría validación adicional del pipeline de parseo JSON.
- El repositorio ocupa 70,1 GB, lo que sugiere que incluye pesos del modelo base o artefactos de entrenamiento además del adaptador; conviene revisar los archivos antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo base en BF16 del autor: https://huggingface.co/charlie-halo/gpt-oss-20b-BF16
- Versión enviada (v5 Charlie): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Ejecución v6 Alpha: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6
- Ejecución v7 Alpha: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7
- Dataset de entrenamiento: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v6b
- Dataset de evaluación: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-cases
- Writeup / demo: https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Repositorio Halo: https://github.com/whitecircle/halo
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
