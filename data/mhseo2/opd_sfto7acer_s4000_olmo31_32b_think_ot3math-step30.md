# mhseo2/opd_sfto7acer_s4000_olmo31_32b_think_ot3math-step30

## Resumen

`opd_sfto7acer_s4000_olmo31_32b_think_ot3math-step30` es un checkpoint de destilación on-policy (on-policy distillation, OPD) publicado por el usuario `mhseo2`. Parte de un modelo estudiante de 7.298 millones de parámetros derivado de OLMo 3 (familia de modelos abiertos de AI2) afinado previamente con datos de matemáticas de AceReason-1.1, y se destila hacia el profesor `allenai/Olmo-3.1-32B-Think`. El resultado es un modelo de 7B especializado en razonamiento matemático con modo de pensamiento (etiquetas think).

La relevancia del checkpoint es metodológica: ilustra una receta de destilación on-policy donde el estudiante genera sus propios rollouts y se minimiza la divergencia KL reversa por token respecto a las distribuciones del profesor, sin recompensa de tarea explícita. Se entrena sobre 53.105 preguntas de matemáticas de OpenThoughts3 y se publica tras solo 30 pasos de optimización, lo que lo convierte en un artefacto útil para estudiar la dinámica temprana de la destilación.

El modelo está liberado bajo licencia Apache 2.0, con pesos en safetensors (4 shards, 14,6 GB de repositorio) y una plantilla de chat propia. No es un modelo de propósito general: su entrenamiento está acotado a matemáticas y su evaluación se limita a tres benchmarks de competición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 3, según tags del repo) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible (respuestas de entrenamiento de hasta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards) + tokenizer.json, merges.txt, vocab.json |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia OLMo 3 con 7.298 millones de parámetros, inicializado desde `mhseo2/sft_olmo3base7b_acereason11_math_n204800-step4000`, un SFT de matemáticas sobre AceReason-1.1 (paso 4000). Sobre esa base se aplica destilación on-policy hacia el profesor `allenai/Olmo-3.1-32B-Think` (revisión `97ade57a9cc5`).

La receta concreta: 53.105 prompts de matemáticas de OpenThoughts3 sin respuestas; en cada paso, 60 prompts con 4 rollouts por prompt, temperatura 1 y respuestas de hasta 32.768 tokens. La pérdida es una KL reversa por token (estimador k1, top-32 del profesor) evaluada sobre los rollouts del propio estudiante, sin recompensa de tarea. Optimizador AdamW con learning rate constante de 5e-6 y weight decay 0.01. El entrenamiento se ejecutó en BSC MareNostrum 5 con 2 nodos de 4 H100 cada uno: estudiante con FSDP + vLLM y profesor con vLLM en TP2. El checkpoint publicado corresponde al paso 30. El código asociado es el árbol `mopdRL` en la revisión `f1bcc9eb82a8bcc7a053a23dd1afcae82fb591e4` (paquete `bsc-olmo-base-opd-2026-10-26`). No se documentan detalles sobre la composición completa del dataset de preentrenamiento del modelo base ni sobre fases de RLHF/DPO adicionales.

## Capacidades

- Generación de texto y razonamiento matemático con modo de pensamiento (etiquetas think), orientado a problemas de competición.
- Resolución de problemas de matemáticas tipo AIME y HMMT, con cadenas de razonamiento largas (hasta 32.768 tokens de respuesta en entrenamiento).
- Generación de código y matemáticas generales: no disponible como capacidad verificada; el entrenamiento se limita a matemáticas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad entrenada explícitamente.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Capacidades especiales: modo de pensamiento (thinking) heredado del profesor Olmo-3.1-32B-Think; plantilla de chat propia (`chat_template.jinja`).

## Casos de uso

- Evaluación de recetas de destilación on-policy: sirve como checkpoint de referencia del paso 30 para comparar la evolución de la KL reversa y la precisión en matemáticas frente a checkpoints posteriores del mismo run.
- Generación de soluciones matemáticas de competición: adecuado para producir cadenas de razonamiento largas en problemas tipo AIME/HMMT, con la ventana de respuesta de 32.768 tokens que se usó en entrenamiento.
- Destilación de un profesor mayor: el modelo puede actuar como estudiante en pipelines de OPD hacia profesores de 32B, reutilizando la receta documentada (60 prompts x 4 rollouts, KL reversa top-32).
- Investigación sobre modos de pensamiento: permite estudiar cómo se transfieren las etiquetas think del profesor al estudiante en las primeras decenas de pasos.
- Benchmarking interno de modelos matemáticos de 7B: con la configuración de evaluación documentada (temperatura 0.6, top_p 0.95, prompt 768 / respuesta 32.768, scorer math_verify) se puede reproducir la comparación con otros modelos de tamaño similar.
- Fine-tuning posterior sobre dominios matemáticos específicos: al ser Apache 2.0 y safetensors, se puede continuar el entrenamiento con SFT o DPO sobre datos propios sin restricciones de licencia.

## Benchmarks y rendimiento

Resultados publicados en la model card: precisión mean@8 (%), temperatura 0.6, top_p 0.95, prompt 768 / respuesta 32.768 tokens, scorer math_verify, plantilla de chat del estudiante, ejecutado en Quadro RTX 6000 en float16.

| Benchmark | mean@8 (%) |
|---|---|
| AIME 2025 | 46,67 |
| AIME 2026 | 51,25 |
| HMMT Feb 2025 | 28,33 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparativas directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 14,6 GB solo para pesos, más overhead de KV cache para contextos de hasta 32.768 tokens; en la model card se reporta ejecución en Quadro RTX 6000 (24 GB) en float16.
- Cuantización a 8 bits: alrededor de 7,3 GB de pesos, viable en GPUs consumer de 12-16 GB; a 4 bits, alrededor de 3,7 GB, viable en GPUs de 8 GB (estimaciones a partir del número de parámetros, no verificadas en la model card).
- GPU recomendadas: H100 (usadas en entrenamiento), A100 40/80 GB, RTX 4090 (24 GB) para float16, Quadro RTX 6000 (24 GB) verificada por el autor.
- Cabe en GPU consumer: sí en RTX 4090 en float16 y en GPUs de 12-16 GB con cuantización, siempre que se ajuste la longitud de contexto.
- Opciones de despliegue: vLLM (usado en el entrenamiento para estudiante y profesor), Hugging Face Transformers; no se publican pesos GGUF, por lo que llama.cpp/Ollama requerirían conversión propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_sfto7acer_s4000_olmo31_32b_think_ot3math-step30 | 7,298B | no disponible | Destilación OPD en matemáticas, modo think | Apache 2.0 | Hugging Face |
| allenai/Olmo-3.1-32B-Think (profesor) | 32B | no disponible | Razonamiento general con modo think | no disponible | Hugging Face |
| mhseo2/sft_olmo3base7b_acereason11_math_n204800-step4000 (base) | 7B | no disponible | SFT de matemáticas sobre AceReason-1.1 | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación de rendimiento cuantitativa.

## Limitaciones y advertencias

- Especialización estrecha: el entrenamiento se limita a preguntas de matemáticas de OpenThoughts3; el rendimiento fuera de ese dominio no está evaluado.
- Checkpoint temprano: solo 30 pasos de optimización; no representa el estado final de la receta y puede estar infraentrenado respecto a runs más largos.
- Sesgos conocidos: no documentados en la model card; al derivar de OLMo 3 y de datos de matemáticas de competición, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: presente como en cualquier modelo generativo; en matemáticas puede producir cadenas de razonamiento plausibles con resultados incorrectos, por lo que se recomienda verificación con un scorer tipo math_verify.
- Idiomas: no declarados; no hay garantía de calidad fuera del inglés de los benchmarks.
- Contexto: la longitud máxima de contexto no está documentada; las respuestas de entrenamiento llegan a 32.768 tokens, pero el límite efectivo del modelo no se especifica.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y el profesor deben revisarse por separado si se redistribuye una versión derivada.
- Reproducibilidad: la evaluación se hizo en Quadro RTX 6000 en float16; los resultados pueden variar con otras precisiones o backends de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhseo2/opd_sfto7acer_s4000_olmo31_32b_think_ot3math-step30
- Modelo base (SFT de matemáticas): https://huggingface.co/mhseo2/sft_olmo3base7b_acereason11_math_n204800-step4000
- Profesor: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Dataset de prompts: OpenThoughts3 (referenciado en la model card; sin enlace directo en la información disponible)
- Código de entrenamiento: árbol `mopdRL` en revisión `f1bcc9eb82a8bcc7a053a23dd1afcae82fb591e4` (sin URL en la información disponible)
