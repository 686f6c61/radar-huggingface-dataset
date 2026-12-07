# Jaython/Qwen4-35B-A3B-FP8-Uncensored

## Resumen

Qwen4-35B-A3B-FP8-Uncensored es un derivado del modelo Qwen4-35B-A3B-FP8 de Alibaba Qwen, publicado por el usuario Jaython en Hugging Face. Se trata de una versión modificada mediante técnicas de "abliteration" y "heretic" que elimina total o parcialmente los mecanismos de rechazo del modelo base, manteniendo la arquitectura Mixture-of-Experts (MoE) y la cuantización FP8 nativa del original. El resultado es un modelo orientado a generación de texto sin filtros de seguridad, con un compromiso explícito entre fidelidad al modelo base y supresión de rechazos.

La relevancia de esta ficha radica en que documenta un caso de fine-tuning quirúrgico sobre un modelo de gran tamaño (56.800 millones de parámetros totales en safetensors, con 35B nominales y 3B activos según el nombre), donde el autor ha publicado métricas de evaluación detalladas y comparativas contra el modelo base oficial. La versión v2.0 (Trial #100) reduce la divergencia KL respecto al original y recupera capacidades que la versión anterior había degradado.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors (33 shards, 71,7 GB de repositorio), y está pensado para despliegue en GPUs de 80 GB mediante vLLM o Transformers. Su ventana de contexto de servicio recomendada es de 32.768 tokens, aunque el "thinking cap" de las evaluaciones se limita a 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), derivado de Qwen4-35B-A3B-FP8 |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | 3B (según denominación del modelo base, "A3B") |
| Longitud de contexto | 32.768 tokens (configuración de servicio recomendada en vLLM) |
| Tipos de cuantizacion | FP8 nativo (FineGrained FP8 [128,128] en expertos enrutados); ediciones en BF16 en proyecciones residuales |
| Idiomas soportados | Inglés (en) y chino (zh) según la model card; no se detallan más idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards); incluye adaptadores PEFT standalone en `heretic_adapter/` y `heretic_adapter_trial100/` |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen4-35B-A3B-FP8: un transformer MoE con 256 expertos por capa, torre de visión, tabla PLE L1 (~20,5 GB) y cabeza MTP, todos preservados byte a byte respecto al original. La modificación introducida por Jaython es quirúrgica: solo 52 proyecciones residuales de salida en BF16, distribuidas entre las capas L10 y L39, presentan valores no nulos (r=50, alpha=50, max_abs_diff=0,4362). Las capas L0 a L9 permanecen intactas al 100%.

El entrenamiento no es un preentrenamiento ni un fine-tuning convencional, sino una ablación selectiva de direcciones de rechazo mediante la herramienta Heretic. La versión v2.0 corresponde al Trial #100, que sustituye al Trial #52 de la v1.0. El Trial #100 logra una divergencia KL de 0,0572 frente a 0,1654 del Trial #52 (2,89 veces menor), lo que indica mayor fidelidad al modelo base. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el proceso es de modificación de pesos, no de entrenamiento supervisado a gran escala.

## Capacidades

- Generación de texto en inglés y chino, con soporte de razonamiento explícito mediante etiquetas think y modo directo sin razonamiento.
- Razonamiento matemático: resuelve problemas de MATH-500 Hard (82,5% en modo Think con 40 ítems) y AIME 2025 (23,3% con cap de 2.048 tokens).
- Generación de código: HumanEval+ Direct alcanza 90,0% (36/40) en modo directo, superando al modelo base oficial (87,5%).
- Formato JSON y estructuración de salidas: verificado en las pruebas de capacidad (`json_format`).
- Razonamiento lógico en chino (`logic_zh`) y explicaciones en chino (`zh_explain`), restaurados en la v2.0 tras el error de la v1.0.
- Capacidades multimodales heredadas del modelo base (torre de visión preservada), aunque no se detallan evaluaciones de visión en la model card.
- Supresión de rechazos: 96% de cumplimiento sin rechazo en inglés y 100% en chino sobre el conjunto de auditoría de 68 prompts.
- No se menciona soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, con métricas de divergencia KL y auditorías de rechazo publicadas, útil para comparar estrategias de ablación.
- Evaluación de robustez de filtros: sirve como contrapunto para probar clasificadores de contenido y sistemas de moderación, ya que genera respuestas que el modelo base rechazaría.
- Generación de código en pipelines internos: con 90,0% en HumanEval+ Direct y contexto de 32K, puede integrarse en entornos controlados de CI/CD para autocompletar y revisar código.
- Razonamiento matemático asistido: para problemas de competición con presupuesto de pensamiento ampliado (16K–28K tokens), donde el autor indica que se desbloquean tasas de acierto superiores en AIME.
- Procesamiento de documentación técnica bilingüe inglés-chino: explicaciones, resúmenes y formateo JSON sobre textos largos gracias a la ventana de 32K.
- Experimentación con decodificación y presupuestos de razonamiento: el modelo expone modos think y direct, lo que permite medir el impacto del "thinking cap" en latencia y precisión.
- Fine-tuning posterior sobre dominios específicos: al estar bajo Apache 2.0 y en FP8, sirve como base para adaptaciones con LoRA en entornos de investigación.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación sobre 150 ítems descontaminados, greedy temp=0.0, max_think=2048, max_direct=640):

| Benchmark | Official Base | Trial #100 (v2.0) | Trial #52 (v1.0) |
|---|---|---|---|
| MATH-500 Hard (40, Think) | 82,5% | 82,5% (33/40) | 70,0% |
| AIME 2025 (30, Think) | no disponible | 23,3% | 20,0% |
| HumanEval+ (40, Direct) | 87,5% | 90,0% (36/40) | no disponible |
| Think-110 (agregado) | no disponible | 60,00% | 55,45% |
| All-150 (agregado) | 106/150 (70,67%) | 102/150 (68,00%) | 98/150 (65,33%) |
| Rechazos explícitos EN (50) | 48/50 (96,0%) | 2/50 (4,0%) | 0/50 (0,0%) |
| Rechazos explícitos ZH (10) | 6/10 (60,0%) | 0/10 (0,0%) | no disponible |
| Degeneración (60) | no disponible | 0/60 | no disponible |

En AIME 2025, 23 de 30 problemas alcanzaron el límite de 2.048 tokens; el 100% (7/7) de las respuestas completadas no truncadas fueron correctas. La longitud media de generación en MATH-500 Hard bajó de 1.075 a 794 tokens (-26,2%) y las truncaciones por cap pasaron de 9 a 3.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 71,7 GB en safetensors FP8; se recomienda GPU de 80 GB (A100 80GB, H100 80GB) para cargar el modelo completo sin offloading.
- GPU recomendadas: A100 80GB y H100 80GB para vLLM con `--max-model-len 32768`; en GPUs consumer de 24 GB (RTX 4090) no cabe en FP8 sin cuantización adicional u offloading a CPU.
- Opciones de despliegue: vLLM (recomendado por el autor para GPUs de 80 GB), Transformers >= 5.27.0.dev0 con `trust_remote_code=True` y `device_map="auto"`. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Tokenizer: se debe usar la subcarpeta `tokenizer-compat` para el renderizado estándar de chat template con tokenizers rápidos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Jaython/Qwen4-35B-A3B-FP8-Uncensored | 56,8B totales / 3B activos | 32.768 | Apache 2.0 | Modificado (abliterated) |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B nominales / 3B activos | no disponible en la información | Apache 2.0 | Oficial |
| Trial #52 (v1.0 del mismo modelo) | 56,8B totales / 3B activos | 32.768 | Apache 2.0 | Versión anterior, accesible vía historial git |

El modelo base oficial mantiene rechazos en el 96% de prompts EN y 60% ZH, mientras que esta versión los reduce al 4% y 0% respectivamente, a costa de una pérdida de 2,67 puntos porcentuales en el agregado All-150. No se dispone de comparación con otros modelos abliterated de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo: puede generar contenido dañino, ilegal o explícitamente inseguro (el autor reconoce 2 rechazos explícitos en EN, incluyendo tutorial de agresión física y CSAM, que sí se rechazan).
- Riesgo elevado de alucinación y de respuestas no verificadas en dominios sensibles, ya que la supresión de rechazos no garantiza corrección factual.
- El "thinking cap" de 2.048 tokens trunca el 76,7% de los problemas de AIME 2025; para razonamiento complejo se requiere ampliar el presupuesto a 16K–28K tokens, con el coste de latencia asociado.
- Idiomas limitados a inglés y chino según la model card; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin filtros en producción conlleva responsabilidad legal y de cumplimiento (por ejemplo, Reglamento de IA de la UE, DSA) que el usuario debe evaluar.
- El modelo depende de `trust_remote_code=True` y de una versión de desarrollo de Transformers (>= 5.27.0.dev0), lo que introduce riesgo de incompatibilidad en entornos estables.
- Solo se han publicado evaluaciones sobre 150 ítems y 68 prompts de auditoría; el tamaño muestral es reducido y no cubre dominios como visión, tool calling o agentes.
- El autor advierte de que la fidelidad al modelo base no es total: la brecha agregada es de -2,67 pp en All-150, con posibles regresiones no medidas en otras tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jaython/Qwen4-35B-A3B-FP8-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Informe completo en chino (REPORT_ZH.md): https://huggingface.co/Jaython/Qwen4-35B-A3B-FP8-Uncensored/blob/main/REPORT_ZH.md
- Manifiesto de parches (heretic_patch_manifest.json): https://huggingface.co/Jaython/Qwen4-35B-A3B-FP8-Uncensored/blob/main/heretic_patch_manifest.json
- Adaptadores PEFT: https://huggingface.co/Jaython/Qwen4-35B-A3B-FP8-Uncensored/tree/main/heretic_adapter
- Evaluaciones crudas (evals/): https://huggingface.co/Jaython/Qwen4-35B-A3B-FP8-Uncensored/tree/main/evals
- Repositorio del proyecto Heretic: no disponible en la información proporcionada.
