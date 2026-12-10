# charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v2

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v2 es un adaptador LoRA de tipo SFT (supervised fine-tuning) construido sobre el modelo base openai/gpt-oss-20b, desarrollado por el usuario charlie-halo en el contexto de la competición White Circle Halo (track `ft-gpt-oss`). Su propósito es especializar al modelo en la evaluacion de brechas de cumplimiento del Reglamento (UE) 2024/1689 (EU AI Act): el modelo lee la documentacion de un sistema de IA, razona sobre la normativa en su canal de analisis y devuelve un informe JSON estricto con un estado para cada requisito (`met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`).

El modelo sigue la etapa SFT del metodo Deliberative Alignment (arXiv:2412.16339): aprender a razonar sobre las reglas antes de responder. Se trata de un experimento superado dentro de la propia familia de runs del autor; el modelo finalmente enviado a la competicion fue v5 Charlie. La version v2 corrige la plantilla de v1 para que el canal de analisis quede entrenado, pero degrada habilidades generales: en prompts ajenos a la tarea entra en bucles.

El adaptador tiene un tamano de repositorio de 240,8 GB (pesos en safetensors), licencia Apache 2.0 y esta etiquetado unicamente para ingles. Su relevancia es acotada: documenta un caso de especializacion estrecha sobre un modelo de 20B para razonamiento normativo, con metricas de tarea declaradas por el autor pero no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer gpt-oss-20b (MoE) |
| Parametros totales | no disponible (modelo base gpt-oss-20b; parametros del adaptador no especificados) |
| Parametros activos | no disponible (modelo base MoE; no se detalla en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no detalla cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre openai/gpt-oss-20b, un transformer de tipo Mixture of Experts. El LoRA usa rango 64 y alpha 128 sobre las capas de atencion y los expertos, mientras que `embed_tokens`, `lm_head` y el router se entrenan completos. La tasa de aprendizaje fue 1e-4 y el job de SFT se ejecuto en HF Jobs (`6b132ed9`) sobre 2x H200 con la imagen estandar de Halo 1.3.0. El checkpoint elegido es el 75, con la menor perdida de evaluacion (0.3105).

Los datos de entrenamiento provienen del dataset charlie-halo/halo-eu-ai-act-gap-dataset-sft (tag `v1.0.0`), orientado a la evaluacion de brechas del EU AI Act. El metodo sigue la etapa SFT de Deliberative Alignment: el modelo aprende a razonar sobre las reglas en su canal de analisis antes de emitir el informe JSON. La innovacion principal es la especializacion en razonamiento normativo estructurado con salida JSON estricta, aunque a costa de olvidar habilidades generales (el autor reporta bucles en prompts ajenos a la tarea).

## Capacidades

- Generacion de texto y razonamiento especializado en cumplimiento del EU AI Act.
- Evaluacion de brechas: clasifica cada requisito con estados `met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`.
- Salida estructurada en JSON estricto con reglas de informe definidas.
- Razonamiento deliberativo en canal de analisis (etiquetas think) antes de responder.
- Capacidad multilingue limitada: solo ingles declarado.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Auditoria de documentacion de sistemas de IA: el modelo lee la documentacion tecnica de un sistema y emite un informe JSON de brechas frente al Reglamento (UE) 2024/1689, adecuado por su entrenamiento especifico en la tarea y su salida estructurada.
- Clasificacion de riesgo bajo el articulo 6: permite determinar si un sistema es de alto riesgo y que requisitos le aplican, con estados por requisito.
- Pre-evaluacion de conformidad en pipelines internos: integrable como paso automatizado que genera un borrador de informe de brechas revisable por un experto legal.
- Triage de documentacion incompleta: el estado `insufficient_information` permite identificar que evidencias faltan antes de una auditoria formal.
- Soporte a equipos de compliance: genera informes estructurados y consistentes que sirven como punto de partida para la revision humana.
- Experimentacion e investigacion en alineamiento deliberativo: sirve como referencia reproducible de la etapa SFT de Deliberative Alignment aplicada a razonamiento normativo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Task score | EU AI Act Gap Cases, test | 0.857 |
| Task score | EU AI Act Gap Cases, eval | 0.871 |
| MMLU val | MMLU | no fiable (bucles) |
| MMLU test | MMLU | no ejecutado |
| AIReg-Bench kappa | AIReg-Bench | -0.286 (solo 3/120 respuestas parseadas) |

El task score es la puntuacion determinista del Examiner del autor (JSON valido, estado correcto por requisito, reglas de informe), de 0 a 1, sin juez LLM. Los splits eval y test tienen 102 casos cada uno. El autor advierte que el test se uso durante la seleccion, por lo que las puntuaciones son algo optimistas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion (depende del modelo base gpt-oss-20b y de la cuantizacion elegida).
- GPU recomendadas: el autor ejecuto las evaluaciones con vLLM sobre 1x H200; el SFT se hizo sobre 2x H200.
- Cabe en GPU consumer: no disponible en la informacion.
- Opciones de despliegue: vLLM (usado por el autor, con `reasoning_effort low`, `max_tokens 16000` y `--recount_summary`); otras opciones no detalladas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

El autor publica una tabla de runs de la misma familia sobre el mismo modelo base. Comparativa con el base y el modelo enviado:

| Modelo | Checkpoint | Eval split | Test split | MMLU val | MMLU test | AIReg-Bench kappa |
|---|---|---|---|---|---|---|
| gpt-oss-20b (base) | - | no ejecutado | 0.411 | 0.896 | 0.840 | 0.744 |
| v2 (este modelo) | 75 | 0.871 | 0.857 | no fiable (bucles) | no ejecutado | -0.286 (3/120) |
| v5 Charlie (enviado) | 300 | 0.875 | 0.887 | 0.847 | 0.794 | 0.761 |
| v7 Alpha | 280 | 0.872 | 0.881 | 0.835 | 0.795 | 0.820 (111/120) |

Frente al base, v2 mejora notablemente el task score (0.857 frente a 0.411) pero destruye el rendimiento general (MMLU no medible, AIReg-Bench negativo). v5 Charlie y v7 Alpha logran puntuaciones de tarea similares o superiores manteniendo capacidades generales, por lo que son alternativas superiores dentro de la misma familia.

## Limitaciones y advertencias

- Modelo superado: el autor indica explicitamente que es un experimento superado; el modelo enviado es v5 Charlie.
- Perdida de habilidades generales: en prompts ajenos a la tarea el modelo entra en bucles; MMLU no se pudo medir de forma fiable y AIReg-Bench solo parseo 3 de 120 respuestas (kappa -0.286).
- Riesgo de alucinacion en materia legal: no hay garantia de correccion normativa; los informes deben revisarse por un experto.
- Solo ingles: no soporta castellano ni otros idiomas segun la informacion disponible.
- Puntuaciones no verificadas: los task scores los declara el autor y el test se uso durante la seleccion, por lo que son optimistas.
- Licencia Apache 2.0: permite uso comercial, pero la calidad limitada fuera de la tarea desaconseja su uso en produccion general.
- Sesgos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v2
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo enviado (v5 Charlie): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Dataset SFT: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-dataset-sft
- Dataset de casos: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-cases
- Writeup (Space): https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Repositorio Halo: https://github.com/whitecircle/halo
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
