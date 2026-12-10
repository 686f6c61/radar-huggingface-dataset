# charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4 es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo abierto gpt-oss-20b de OpenAI, desarrollado por el usuario charlie-halo para la competición White Circle Halo (pista `ft-gpt-oss`). El modelo está especializado en la evaluación de brechas de cumplimiento del Reglamento (UE) 2024/1689 (EU AI Act): lee la documentación de un sistema de IA, razona sobre la regulación en su canal de análisis y devuelve un informe JSON estricto con un estado por requisito (`met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`).

La relevancia del modelo es doble. Por un lado, demuestra la aplicación de la etapa SFT de Deliberative Alignment (aprender a razonar sobre las reglas antes de responder) a un dominio legal altamente estructurado. Por otro, es un experimento abiertamente declarado como superado: el propio autor indica que el modelo enviado a la competición es la versión v5 Charlie, y que esta v4 forma parte de las diez ejecuciones SFT que sustentaron su entrada.

Se distribuye como adaptador PEFT (LoRA) con rango 64 y alpha 128 sobre atención y expertos, entrenado con la herramienta Halo 1.3.0 en 2 GPU H200 mediante HF Jobs. El repositorio ocupa 152 GB, un tamaño desproporcionado para un adaptador, lo que conviene verificar antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base gpt-oss-20b) con adaptador LoRA PEFT |
| Parametros totales | no disponible (el adaptador LoRA no declara recuento; el base gpt-oss-20b es de 20B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de gpt-oss) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre gpt-oss-20b, un transformer con mezcla de expertos (MoE) de OpenAI. El adaptador se aplica con rango 64 y alpha 128 sobre las capas de atención y los expertos, y el router también se entrena mediante `bias_update`. La tasa de aprendizaje fue de 5e-5 y el checkpoint elegido es el 180, con la menor pérdida de evaluación (0,573). El entrenamiento se ejecutó en HF Jobs (job `6b14453a`) sobre 2 GPU H200 con la imagen estándar de Halo 1.3.0.

Los datos provienen del dataset charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v4 (etiqueta `v1.0.0`). Esta ejecución añadió filas de razonamiento legal auto-destiladas: respuestas del propio gpt-oss-20b a otros formatos legales, conservadas solo cuando eran correctas. El método sigue la etapa SFT de Deliberative Alignment (arXiv 2412.16339), es decir, enseñar al modelo a razonar sobre las reglas antes de emitir la respuesta. El autor señala que esta variante es fuerte en la tarea y en AIReg-Bench, pero que MMLU cayó 11 puntos en validación respecto al base.

## Capacidades

- Generación de texto y razonamiento legal estructurado sobre el Reglamento (UE) 2024/1689.
- Evaluación de brechas de cumplimiento: clasifica cada requisito como `met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`.
- Emisión de informes JSON estrictos con validación determinista por parte de un Examiner.
- Razonamiento multi-paso en canal de análisis (etiquetas think) antes de la respuesta final.
- Clasificación de riesgo según el artículo 6 del AI Act y determinación de requisitos aplicables.
- Capacidades multilingües: solo inglés declarado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Auditoría interna de sistemas de IA de alto riesgo: el modelo recibe la documentación técnica de un sistema y devuelve un informe JSON con el estado de cada requisito del AI Act, lo que permite a los equipos de compliance priorizar brechas antes de una auditoría formal.
- Triaje previo a notificación a autoridades: dado un sistema candidato a alto riesgo según el artículo 6, el modelo determina qué requisitos vinculan y qué información falta, reduciendo el trabajo manual de clasificación.
- Generación de checklists de cumplimiento para proveedores: integrado en un pipeline, procesa documentación de terceros y produce informes estructurados que alimentan un registro de proveedores.
- Formación de equipos legales: el canal de razonamiento del modelo expone la lógica de aplicación de cada artículo, útil como material didáctico sobre la interpretación del reglamento.
- Prototipado de asistentes de compliance: al ser un adaptador LoRA sobre un modelo abierto de 20B, sirve como base para experimentar con flujos de evaluación regulatoria antes de invertir en modelos mayores.
- Investigación en alineamiento deliberativo: permite reproducir y comparar la etapa SFT de Deliberative Alignment en un dominio legal con métricas deterministas (task score y kappa de AIReg-Bench).
- Evaluación comparativa de variantes: el autor publica diez ejecuciones con métricas, lo que facilita estudiar el efecto de distintos checkpoints y mezclas de datos sobre la tarea.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Tarea | Dataset / split | Metrica | Valor |
|---|---|---|---|
| EU AI Act gap assessment | EU AI Act Gap Cases, test | Task score | 0,855 |
| EU AI Act gap assessment | EU AI Act Gap Cases, eval | Task score | 0,880 |
| MMLU (Halo exam_qa) | cais/mmlu, validation | Accuracy | 0,785 |
| MMLU (Halo exam_qa) | cais/mmlu, test | Accuracy | 0,760 |

Comparativa interna publicada por el autor:

| Ejecucion | Checkpoint | Eval split | Test split | MMLU val | MMLU test | AIReg-Bench kappa |
|---|---|---|---|---|---|---|
| gpt-oss-20b (base) | - | no ejecutado | 0,411 | 0,896 | 0,840 | 0,744 |
| v4 (este modelo) | 180 | 0,880 | 0,855 | 0,785 | 0,760 | 0,787 |
| v5 Charlie (enviado) | 300 | 0,875 | 0,887 | 0,847 | 0,794 | 0,761 |
| v7 Alpha | 280 | 0,872 | 0,881 | 0,835 | 0,795 | 0,820 (111/120 parseados) |

El task score es una puntuación determinista del Examiner (JSON válido, estado correcto por requisito, reglas del informe), sin juez LLM. Los splits eval y test tienen 102 casos cada uno; el test nunca se usó en entrenamiento, pero sí se vio durante la selección.

## Requisitos de hardware

- El adaptador LoRA requiere cargar el modelo base gpt-oss-20b completo; la VRAM depende de la cuantización del base y no está documentada en la información disponible.
- Entrenamiento realizado en 2 GPU H200 según el autor; para inferencia se recomienda al menos una GPU con memoria suficiente para el base en BF16 (estimación no confirmada).
- No se dispone de datos sobre si cabe en GPU de consumo (RTX 4090, etc.) con cuantizaciones de gpt-oss.
- Opciones de despliegue: PEFT con transformers; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no están confirmadas para este adaptador en la información disponible.
- Latencia y throughput: no disponibles.
- El repositorio ocupa 152 GB, muy por encima de lo esperable para un adaptador LoRA, por lo que conviene revisar el contenido antes de la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4 | base 20B + LoRA r64 | no disponible | Task score 0,855 (test); MMLU 0,760 | apache-2.0 | Hugging Face |
| gpt-oss-20b (base) | 20B (MoE) | no disponible | Task score 0,411 (test); MMLU 0,840 | no disponible en la información | Hugging Face (OpenAI) |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c | base 20B + LoRA | no disponible | Task score 0,887 (test); MMLU 0,794 | apache-2.0 | Hugging Face |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7 | base 20B + LoRA | no disponible | Task score 0,881 (test); MMLU 0,795 | apache-2.0 | Hugging Face |

No se dispone de comparación con modelos de otras familias especializados en compliance del AI Act en la información proporcionada.

## Limitaciones y advertencias

- Modelo declarado como superado por el propio autor: la versión enviada a la competición es v5 Charlie, con mejor task score en test (0,887 frente a 0,855).
- Caída de 11 puntos en MMLU de validación respecto al base (0,785 frente a 0,896), lo que indica pérdida de capacidades generales tras el SFT.
- El split de test se usó durante la selección de modelos, por lo que las métricas de test no son una estimación completamente ciega.
- Resultados no verificados (`verified: false` en el model-index).
- Solo inglés declarado; no hay soporte multilingüe documentado.
- Riesgo de alucinación en un dominio legal: los estados `insufficient_information` y `not_assessable` existen precisamente para casos ambiguos, pero no eliminan el riesgo de clasificaciones erróneas.
- No debe usarse como asesoramiento legal: los informes generados requieren revisión por un profesional cualificado.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base gpt-oss-20b.
- Tamaño del repositorio (152 GB) anómalo para un adaptador; verificar integridad y contenido antes de desplegar.
- Sin datos publicados sobre tool calling, agentes o cuantizaciones compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v4
- Dataset de evaluación: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-cases
- Writeup (Space): https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Modelo enviado (v5 Charlie): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Repositorio Halo: https://github.com/whitecircle/halo
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
