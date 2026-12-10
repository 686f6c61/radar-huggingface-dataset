# mhseo2/opd_sfto7amr1_s1000_olmo31_32b_think_ot3math-step20

## Resumen

`opd_sfto7amr1_s1000_olmo31_32b_think_ot3math-step20` es un checkpoint de destilacion on-policy (on-policy distillation, OPD) publicado por el usuario mhseo2. El modelo parte de un estudiante de 7.298 millones de parametros afinado previamente sobre matematicas (AM-DeepSeek-R1-0528 math SFT, step 1000) y se destila hacia el profesor `allenai/Olmo-3.1-32B-Think` usando preguntas de matematicas del dataset OpenThoughts3. El checkpoint publicado corresponde al paso 20 del proceso de destilacion.

El objetivo es transferir el comportamiento de razonamiento de un modelo profesor de 32B a un estudiante de 7B sin usar recompensas de tarea, unicamente mediante divergencia KL reversa por token sobre las propias rollouts del estudiante. Es un experimento de investigacion sobre destilacion on-policy aplicada a razonamiento matematico, no un modelo de produccion pulido: el autor no documenta idiomas soportados, pipeline ni detalles de arquitectura mas alla de que deriva de la familia OLMo 3.

La relevancia actual radica en que demuestra una receta reproducible de OPD sobre infraestructura europea (BSC MareNostrum 5) y publica evaluaciones en AIME 2025, AIME 2026 y HMMT Feb 2025, lo que permite comparar el coste/beneficio de destilar un profesor grande hacia un estudiante pequeno en tareas de matematicas competitivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia OLMo 3 (detalle exacto no disponible) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (las evaluaciones usan prompt 768 / respuesta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `mhseo2/sft_olmo3base7b_amr1_0528_math_n204800-step1000`, que a su vez es un SFT de la base OLMo 3 de 7B sobre matematicas (AM-DeepSeek-R1-0528 math SFT). Sobre ese estudiante se aplica destilacion on-policy hacia `allenai/Olmo-3.1-32B-Think` (revision `97ade57a9cc5`). La perdida es una KL reversa por token calculada sobre las rollouts generadas por el propio estudiante, con top-32 del profesor (variante k1), sin recompensa de tarea. El entrenamiento usa learning rate constante de 5e-6, AdamW con weight decay 0.01, y en cada paso 60 prompts con 4 rollouts, temperatura 1 y respuestas de hasta 32.768 tokens.

Los prompts provienen de OpenThoughts3 (53.105 preguntas de matematicas sin respuestas). El entrenamiento se ejecuto en BSC MareNostrum 5 con 2 nodos x 4 H100, usando FSDP y vLLM para el estudiante y vLLM con TP2 para el profesor. El checkpoint publicado corresponde al paso 20. El codigo asociado es el arbol `mopdRL` (commit `f1bcc9eb82a8bcc7a053a23dd1afcae82fb591e4`, paquete `bsc-olmo-base-opd-2026-10-26`). No se documentan innovaciones adicionales como decodificacion especulativa ni attention linear.

## Capacidades

- Generacion de texto y razonamiento matematico de varios pasos, orientado a problemas de competicion (AIME, HMMT).
- Modo de razonamiento extendido ("think"), heredado del profesor Olmo-3.1-32B-Think; la model card usa etiquetas think en el chat template.
- Resolucion de problemas con cadenas de razonamiento largas (hasta 32.768 tokens de respuesta en evaluacion).
- Capacidad multilingue: no documentada.
- Tool calling / function calling: no documentado.
- Soporte de agentes y multi-step reasoning: no documentado explicitamente; el modelo esta orientado a razonamiento matematico, no a uso agentico.
- Vision o audio: no disponible.

## Casos de uso

- Evaluacion de recetas de destilacion on-policy: sirve como checkpoint intermedio (paso 20) para estudiar la curva de aprendizaje de OPD frente a SFT puro en tareas de matematicas, comparando con el estudiante base y con el profesor de 32B.
- Generacion de soluciones matematicas para datasets de entrenamiento: el modelo puede producir cadenas de razonamiento largas sobre problemas tipo competicion, utiles para aumentar datos de razonamiento verificables con `math_verify`.
- Investigacion en razonamiento con modelos pequenos: con 7.298 millones de parametros y licencia Apache 2.0, es adecuado para experimentar con tecnicas de razonamiento en un presupuesto de computo reducido frente a profesores de 32B.
- Reproduccion de experimentos academicos: el codigo `mopdRL` y los hashes SHA-256 de todos los ficheros permiten reproducir exactamente la evaluacion (mean@8, temperature 0.6, top_p 0.95) en H100.
- Benchmarking interno de modelos de matematicas: util como linea base de 7B destilada para comparar contra otros estudiantes de la misma familia OLMo 3.
- Estudio de transferencia profesor-estudiante: permite medir cuanto del rendimiento del profesor de 32B se recupera con 20 pasos de OPD en un estudiante de 7B, informando decisiones de coste en pipelines de destilacion.

## Benchmarks y rendimiento

Resultados publicados por el autor: mean@8 accuracy (%), temperature 0.6, top_p 0.95, prompt 768 / respuesta 32.768 tokens, scorer `math_verify`, chat template del estudiante, ejecutado en NVIDIA H100 80GB HBM3 en float16.

| Benchmark | Resultado (mean@8, %) |
|---|---|
| AIME 2025 | 39,17 |
| AIME 2026 | 40,42 |
| HMMT Feb 2025 | 24,58 |

No se publican resultados frente al estudiante base ni frente al profesor en la informacion disponible, por lo que no es posible cuantificar la ganancia atribuible a la destilacion.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 14,6 GB solo para pesos, mas cache KV; con contexto de 32.768 tokens la huella crece de forma significativa y puede superar los 40-60 GB segun batch y configuracion (estimacion, no dato del autor).
- GPU recomendadas: H100 80GB (configuracion usada en la evaluacion), A100 80GB; en consumer, RTX 4090 (24 GB) solo en cuantizaciones de 8 bits o inferiores, no disponibles en el repo.
- Cabe en consumer GPU: si, en cuantizacion de 8 bits o menor (p. ej. RTX 4090 o 3090 con 24 GB), aunque el contexto largo y las cadenas de razonamiento de 32.768 tokens limitan el throughput.
- Opciones de despliegue: vLLM (usado por el autor), transformers con safetensors; llama.cpp/Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles. El autor solo reporta el hardware de evaluacion, no metricas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_sfto7amr1_s1000_olmo31_32b_think_ot3math-step20 (este) | 7,30B | no disponible | AIME 2025: 39,17; AIME 2026: 40,42; HMMT Feb 2025: 24,58 | Apache 2.0 | Hugging Face (13 descargas) |
| allenai/Olmo-3.1-32B-Think (profesor) | 32B (aprox.) | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| mhseo2/sft_olmo3base7b_amr1_0528_math_n204800-step1000 (estudiante base) | 7,30B (aprox.) | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks del profesor ni del estudiante base en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 20 de destilacion): no es un modelo final; el rendimiento puede mejorar con mas pasos y no debe tratarse como version definitiva.
- Especializado en matematicas: el entrenamiento se limita a OpenThoughts3 math; el rendimiento en otras tareas (codigo, lenguaje general, agentes) no esta documentado y probablemente sea degradado respecto a la base.
- Idiomas no documentados: no hay garantia de comportamiento multilingue; el chat template y los datos son de matematicas en ingles presumiblemente, pero no se confirma.
- Riesgo de alucinacion en razonamiento: al ser un modelo de matematicas con cadenas largas, puede producir pasos plausibles pero incorrectos; se recomienda verificacion con `math_verify` u otro scorer.
- Sesgos: no documentados por el autor; al derivar de OLMo 3 y DeepSeek-R1-0528, hereda los sesgos de esos modelos, no evaluados aqui.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el profesor tienen sus propias condiciones; conviene revisar las licencias de `allenai/Olmo-3.1-32B-Think` y del SFT intermedio antes de produccion.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ): el despliegue en consumer requiere conversion manual.
- Sin datos de latencia ni throughput: no apto para planificacion de produccion sin medicion previa.
- Repo con muy poca traccion (13 descargas, 1 like): sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/mhseo2/opd_sfto7amr1_s1000_olmo31_32b_think_ot3math-step20
- Modelo base (SFT): https://huggingface.co/mhseo2/sft_olmo3base7b_amr1_0528_math_n204800-step1000
- Profesor: https://huggingface.co/allenai/Olmo-3.1-32B-Think (revision `97ade57a9cc5`)
- Dataset de prompts: OpenThoughts3 (no se proporciona URL directa en la informacion disponible)
- Codigo: arbol `mopdRL`, commit `f1bcc9eb82a8bcc7a053a23dd1afcae82fb591e4` (paquete `bsc-olmo-base-opd-2026-10-26`; URL no disponible)
- Paper, blog o demo: no disponibles en la informacion proporcionada.
