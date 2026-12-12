# micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage04

## Resumen

Este checkpoint es el resultado de la cuarta etapa (de diez) de un proceso de destilación on-policy entre tokenizadores distintos (cross-tokenizer on-policy distillation) llevado a cabo por el usuario micdun. El modelo estudiante parte de `micdun/deepseekv3_2-code-qwen2.5-7b`, un ajuste fino de Qwen2.5-7B-Instruct, y se entrena para imitar la distribución de siguiente token de un profesor congelado de mayor tamaño, `Qwen/Qwen3.5-27B`. La motivación es transferir capacidad de razonamiento y generación de código desde un modelo grande a uno de 7.600 millones de parámetros que pueda desplegarse con menos recursos.

El entrenamiento se ha realizado sobre 4.000 prompts del conjunto `nvidia/Nemotron-RL-coding-competitive_coding`, usados únicamente como fuente de enunciados. En cada etapa el estudiante genera una respuesta por prompt, el profesor puntúa cada posición de ese texto y se alinean ambas tokenizaciones a nivel de byte para calcular la pérdida. No hay recompensa de tarea ni verificador: es destilación pura por divergencia.

Se trata de un checkpoint intermedio de investigación, publicado sin métricas de precisión de tarea y con cero descargas en el momento de la consulta. Es relevante para quienes estudian técnicas de destilación entre tokenizadores distintos y para experimentar con modelos de código de 7B alineados con un profesor de 27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | pesos en bf16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers 5.5.3, bf16) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-7B-Instruct, un transformer decoder-only denso con atención causal estándar y RoPE; el `config.json` incluye `rope_theta` tanto anidado como en el nivel superior para compatibilidad con transformers 4.x. El modelo base del que parte es un ajuste fino orientado a código (`deepseekv3_2-code-qwen2.5-7b`), que a su vez deriva de Qwen2.5-7B-Instruct.

El procedimiento de destilación es on-policy y cross-tokenizer. En cada etapa el estudiante genera una respuesta por prompt con temperatura 0,3, top-p 0,95, penalización de repetición 1,15 y penalización de presencia 1,0 (semilla 0), en dos fases: razonamiento de hasta 4.096 tokens detenido en la etiqueta think, y respuesta de hasta 2.048 tokens. El profesor Qwen3.5-27B, congelado, proporciona su distribución top-16 en cada posición; las dos tokenizaciones se alinean por bytes y el estudiante se entrena una época por etapa con actualización de todos los parámetros. La pérdida es una divergencia de Jensen-Shannon generalizada (beta 0,5) sobre la unión de los top-16 de profesor y estudiante. El optimizador es AdamW con lr 1e-05 constante sin warmup, actualización en fp32 escrita a pesos bf16 con redondeo estocástico, batch efectivo de 8 secuencias y recorte de gradiente 1,0. El estado del optimizador se reinicializa al inicio de cada etapa. Los 8 tokens alrededor de la primera etiqueta think se excluyen de la pérdida.

En esta cuarta etapa se realizaron 125 pasos de optimización sobre 996 de los 1.000 prompts previstos; la pérdida media pasó de 0,0385 (primer 10 % de pasos) a 0,0374 (último 10 %).

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen2.5.
- Razonamiento en modo explícito: el estudiante espera que su razonamiento se abra con la etiqueta think tras el prompt de generación de la plantilla.
- Generación de código, dado que tanto el modelo base como el conjunto de prompts son de programación competitiva.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del modo de razonamiento.
- Capacidades multilingües: no disponibles.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación en destilación cross-tokenizer: sirve como punto de control intermedio para estudiar la evolución de la pérdida y los diagnósticos de masa y solapamiento del profesor entre etapas.
- Generación de código asistida en local: al derivar de un ajuste orientado a código y haberse destilado sobre programación competitiva, puede emplearse para autocompletar o explicar fragmentos en entornos con recursos limitados.
- Experimentación con modos de razonamiento: permite comparar la calidad de la cadena de razonamiento (hasta 4.096 tokens) frente a la respuesta directa en tareas de código.
- Base para ajuste fino posterior: al ser un checkpoint de 7B en bf16 con licencia no especificada, puede servir de punto de partida en pipelines de investigación, siempre que se aclare la licencia antes de uso comercial.
- Evaluación comparativa de estudiantes: útil para medir cuánto del comportamiento del profesor de 27B se transfiere a un estudiante de 7B en tareas de programación.
- Reproducción de experimentos: los ficheros `opd/train_curve.jsonl`, `opd/train_summary.json` y `opd/run_config.json` permiten replicar las condiciones de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reportan cifras de precisión de tarea para estos checkpoints. El único dato de rendimiento es la evolución de la pérdida de destilación en esta etapa (0,0385 a 0,0374).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 15-16 GB solo para pesos, más overhead de activaciones y caché KV; el repositorio ocupa 15,2 GB.
- Cuantización a 8 bits: aproximadamente 8 GB de pesos; a 4 bits, en torno a 4-5 GB, aunque no se documentan GGUF ni otras cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 sin cuantizar con contexto largo; RTX 4090 (24 GB) para bf16 ajustado; RTX 3090/4080 para cuantización a 8 bits.
- Cabe en GPU de consumo con cuantización; en bf16 completo requiere al menos 24 GB.
- Opciones de despliegue: transformers (versión documentada 5.5.3, compatible con 4.x), text-generation-inference según los tags, y endpoints compatibles. No se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Naturaleza | Licencia |
|---|---|---|---|---|
| Este checkpoint (stage04) | 7,6 B | no disponible | Destilado OPD de Qwen3.5-27B | no disponible |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens (referencia de la familia) | Modelo instructivo original | Apache 2.0 (referencia de la familia) |
| Qwen3.5-27B (profesor) | 27 B | no disponible | Profesor congelado usado en la destilación | no disponible en esta ficha |

La comparación de rendimiento con alternativas no está disponible porque no se publican métricas de tarea. Los datos de contexto y licencia de los modelos de referencia deben confirmarse en sus respectivas model cards.

## Limitaciones y advertencias

- Checkpoint intermedio (etapa 4 de 10): no representa el resultado final del proceso de destilación y puede degradarse respecto al modelo base en tareas fuera del dominio de código.
- Sin métricas de evaluación: no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni similares; no debe asumirse mejora sobre el modelo base.
- Dominio estrecho: los prompts provienen de programación competitiva, por lo que el sesgo hacia código es alto y la cobertura de otros dominios no está verificada.
- Licencia no disponible: no puede confirmarse el uso comercial; debe consultarse al autor antes de cualquier despliegue en producción.
- Idiomas no documentados: no hay garantía de calidad multilingüe más allá de lo que herede de Qwen2.5.
- Riesgo de alucinación: inherente a los modelos generativos; sin verificador ni recompensa de tarea en el entrenamiento, no hay mecanismo explícito que lo mitigue.
- Dependencia de la plantilla: el modelo espera la etiqueta think tras el prompt de generación; un uso incorrecto de la plantilla puede degradar la calidad.
- Sesgos: no documentados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage04
- Modelo base (estudiante de partida): https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b
- Profesor: https://huggingface.co/Qwen/Qwen3.5-27B
- Conjunto de prompts: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding
