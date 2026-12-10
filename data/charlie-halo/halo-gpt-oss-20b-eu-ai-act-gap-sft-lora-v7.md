# charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7 es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo abierto openai/gpt-oss-20b, desarrollado por el usuario charlie-halo en el marco de la competición White Circle Halo (pista `ft-gpt-oss`). El modelo está especializado en evaluar el cumplimiento del Reglamento (UE) 2024/1689 (EU AI Act): recibe la documentación de un sistema de IA, razona sobre la norma en su canal de análisis y devuelve un informe JSON estricto con el estado de cada requisito (`met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`).

La relevancia del modelo es doble. Por un lado, aplica la metodología de Deliberative Alignment (artículo arXiv 2412.16339) al dominio normativo: el modelo aprende a razonar sobre las reglas antes de responder, en lugar de memorizar respuestas. Por otro lado, demuestra que un ajuste LoRA de rango 64 sobre un modelo de 20B puede alcanzar puntuaciones de tarea cercanas a 0,88 en un conjunto de evaluación de 102 casos, manteniendo un rendimiento general razonable en MMLU (0,835 en validación).

Se trata, sin embargo, de un experimento superado: el propio autor indica que el modelo presentado a la competición es la variante v5 Charlie, y que v7 Alpha queda cerca de ella en todas las particiones de selección sin superarla en ninguna. El repositorio ocupa 71,9 GB, lo que incluye los pesos del adaptador junto con los artefactos de entrenamiento y el modelo base en BF16 referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base openai/gpt-oss-20b) con adaptador LoRA sobre atención y expertos |
| Parametros totales | 20B (modelo base); adaptador LoRA con r=64, alpha=128 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de gpt-oss-20b) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base openai/gpt-oss-20b |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r 64, alpha 128) aplicado sobre las capas de atención y sobre los expertos del modelo base gpt-oss-20b, con el router también entrenado mediante `bias_update`. El ajuste se realizó con la herramienta Halo 1.3.0 (imagen estándar) en HF Jobs `6b1574a8` sobre 2 GPU H200, con una tasa de aprendizaje de 5e-5. El checkpoint seleccionado es el 280, que presentó la menor pérdida de evaluación (0,6208).

Los datos de entrenamiento provienen del dataset `charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v7` (tag `v1.0.0`), una mezcla que combina el mix v6 Bravo con filas de matemáticas a esfuerzo de razonamiento alto y 71 filas adicionales difíciles. La metodología sigue la etapa SFT de Deliberative Alignment: el modelo aprende a razonar explícitamente sobre las reglas del EU AI Act en su canal de análisis antes de emitir la respuesta estructurada. El formato de salida es JSON estricto con un estado por requisito, lo que impone una restricción fuerte sobre la generación.

## Capacidades

- Evaluación de cumplimiento del EU AI Act: clasificación de riesgo según el artículo 6 y determinación de los requisitos aplicables.
- Razonamiento deliberativo sobre normativa: el modelo expone su cadena de análisis antes de concluir, siguiendo el enfoque de Deliberative Alignment.
- Generación de informes JSON estrictos con estados por requisito (`met`, `gap`, `insufficient_information`, `not_applicable`, `not_assessable`).
- Razonamiento matemático y de examen: el mix de entrenamiento incluye filas de matemáticas a alto esfuerzo, y el modelo mantiene un rendimiento MMLU de 0,835 en validación.
- Generación de texto conversacional en inglés.
- Capacidad de seguir instrucciones de formato complejas (validación de JSON y reglas de informe evaluadas de forma determinista por el Examiner del autor).
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Auditoría preliminar de sistemas de IA de alto riesgo: el modelo recibe la documentación técnica de un sistema y devuelve un informe de brechas por requisito del EU AI Act, útil como primera pasada antes de una revisión legal humana.
- Triaje de cumplimiento en pipelines internos: integrado como servicio de generación de texto, permite clasificar automáticamente si un sistema cae en el artículo 6 y qué obligaciones le aplican, reduciendo el trabajo manual de clasificación.
- Generación de checklists de cumplimiento: a partir de la descripción de un sistema, el modelo produce un JSON con el estado de cada requisito, que puede alimentar herramientas de gestión de cumplimiento.
- Formación y concienciación normativa: el canal de razonamiento del modelo sirve como material didáctico para explicar por qué un requisito se considera cumplido o no.
- Investigación en alineamiento deliberativo: el adaptador es un caso de estudio reproducible de SFT con Deliberative Alignment aplicado a un dominio regulado, con datasets y checkpoints publicados.
- Evaluación comparativa de modelos jurídicos: al publicar el autor una tabla completa de ejecuciones (v1 a v7) con métricas homogéneas, el modelo sirve como referencia en experimentos de ajuste fino sobre gpt-oss-20b.
- Prototipado de asistentes de cumplimiento en inglés: dado que el modelo solo soporta inglés, es adecuado para equipos que trabajan con documentación normativa en esa lengua.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea | Dataset / partición | Métrica | Valor |
|---|---|---|---|
| EU AI Act gap assessment | halo-eu-ai-act-gap-cases, test | Task score | 0,881 |
| EU AI Act gap assessment | halo-eu-ai-act-gap-cases, eval | Task score | 0,872 |
| MMLU (Halo exam_qa) | cais/mmlu, validation | Accuracy | 0,835 |
| MMLU (Halo exam_qa) | cais/mmlu, test | Accuracy | 0,795 |

Comparación con otras ejecuciones del mismo autor (según su tabla):

| Ejecución | Checkpoint | Eval | Test | MMLU val | MMLU test | AIReg-Bench kappa |
|---|---|---|---|---|---|---|
| gpt-oss-20b (base) | - | no ejecutado | 0,411 | 0,896 | 0,840 | 0,744 |
| v5 Charlie (enviado) | 300 | 0,875 | 0,887 | 0,847 | 0,794 | 0,761 |
| v6 Alpha | 260 | 0,885 | 0,891 | 0,702 | 0,670 | 0,724 |
| v6 Bravo | 260 | 0,865 | 0,875 | 0,834 | 0,785 | 0,780 |
| v7 Alpha | 280 | 0,872 | 0,881 | 0,835 | 0,795 | 0,820 (111/120 parseados) |

El autor advierte que la partición de test fue vista durante la selección (comparación del prompt del profesor, puntuación de seis finalistas y cambio de envío de v2 a v5 Charlie), por lo que las puntuaciones de test no deben interpretarse como una estimación limpia de generalización.

## Requisitos de hardware

- El adaptador LoRA en sí es ligero, pero requiere cargar el modelo base openai/gpt-oss-20b; el repositorio completo ocupa 71,9 GB.
- Para inferencia en BF16 del modelo base de 20B se estiman del orden de 40 GB de VRAM, lo que exige GPU de数据中心 como A100 80 GB o H100.
- El entrenamiento se realizó sobre 2 GPU H200, según la model card.
- No se dispone de datos de VRAM para cuantizaciones del adaptador ni del base en la información proporcionada.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base), y las herramientas compatibles con gpt-oss-20b (vLLM, llama.cpp, Ollama, TGI) siempre que se fusionen o carguen los pesos del adaptador; no se documentan recetas específicas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento EU AI Act (test) | MMLU val | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7 | 20B (base) + LoRA r64 | no disponible | 0,881 | 0,835 | apache-2.0 | Hugging Face |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c | 20B (base) + LoRA | no disponible | 0,887 | 0,847 | apache-2.0 | Hugging Face |
| gpt-oss-20b (base) | 20B | no disponible | 0,411 | 0,896 | no disponible en la información | Hugging Face (openai/gpt-oss-20b) |

No se dispone de información sobre otros modelos especializados en EU AI Act con los que comparar directamente; los datos de la tabla proceden exclusivamente de la model card del autor.

## Limitaciones y advertencias

- Experimento superado: el propio autor indica que el modelo enviado a la competición es v5 Charlie y que v7 Alpha no supera a v5 Charlie en ninguna partición de selección.
- Las puntuaciones de test fueron contaminadas por el proceso de selección (el test se usó para comparar prompts y elegir finalistas), por lo que no son una medida limpia de generalización.
- El modelo solo soporta inglés; no se documenta soporte multilingüe.
- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base openai/gpt-oss-20b y las herramientas compatibles con PEFT.
- Riesgo de alucinación jurídica: aunque el formato de salida es JSON estricto, las conclusiones sobre cumplimiento normativo deben ser revisadas por un profesional; el modelo no sustituye asesoramiento legal.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base gpt-oss-20b tiene su propia licencia que debe verificarse por separado.
- El rendimiento en AIReg-Bench kappa (0,820 con 111/120 parseados) indica que una fracción no trivial de salidas no se parsea correctamente, lo que exige validación y reintentos en producción.
- No se documentan limitaciones de longitud de contexto específicas del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo enviado a la competición (v5 Charlie): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Dataset SFT: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v7
- Dataset de casos: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-cases
- Space con el writeup: https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Repositorio Halo: https://github.com/whitecircle/halo
- Artículo Deliberative Alignment: https://arxiv.org/abs/2412.16339
