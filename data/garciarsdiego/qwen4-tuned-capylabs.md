# garciarsdiego/qwen4-tuned-capylabs

## Resumen

`qwen4-tuned-capylabs` es un refinamiento del modelo base `Qwen/Qwen4-35B-A3B`, un transformer MoE de Qwen con 35.000 millones de parámetros totales y 3.000 millones activos por token (según la nomenclatura A3B del nombre, aunque el recuento de safetensors del repo arroja 79.872 millones, dato que conviene tratar con cautela). Lo desarrolla el usuario independiente garciarsdiego bajo el paraguas CapyLabs, y se distribuye como una familia completa de cuantizaciones GGUF junto con pesos safetensors, pensada para maximizar calidad en agentes de código, tool calling, razonamiento conciso y STEM.

El valor diferencial del modelo no está en la arquitectura base, sino en el pipeline de refinamiento: SFT con LoRA sobre los 250 módulos siempre activos, DPO anti-sobrepensamiento para recortar bucles de razonamiento, un gate de Pareto por alpha-scaling que selecciona la escala de fusión óptima, calibración multi-dominio con imatrix y STRP, y una poda estructural REAP del 25 % de expertos por capa. El resultado son variantes cuantizadas desde 24,69 GiB hasta 55,86 GiB que cubren desde portátiles con 6-8 GB de VRAM hasta estaciones de trabajo con 96 GB.

Es relevante ahora porque demuestra un flujo reproducible de ajuste fino y cuantización consciente de saliencia sobre un MoE grande, con benchmarks medidos en llama.cpp sobre hardware Blackwell y comparaciones directas contra las cuantizaciones UD de Unsloth. La licencia Apache 2.0 facilita su uso comercial, aunque el soporte de idiomas declarado se limita a inglés y portugués.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 40 capas MoE, con módulos siempre activos y tabla PLE |
| Parametros totales | 79.872 millones según safetensors del repo; el nombre del modelo base indica 35B totales |
| Parametros activos | 3.000 millones según la nomenclatura A3B del modelo base (no confirmado en la model card) |
| Longitud de contexto | No disponible de forma explícita; los benchmarks incluyen NIAH de 16K a 64K, lo que sugiere soporte de al menos 64K |
| Tipos de cuantizacion | GGUF: Q8_0, Q4_K_M-imatrix, IQ4_XS-imatrix, IQ3_XXS-imatrix, REAP25-IQ4_XS, REAP25-IQ3_XXS, HotQ4-ColdIQ2; además NVFP4, FP8 y safetensors en BF16 |
| Idiomas soportados | Inglés (en) y portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Qwen4-35B-A3B`, un transformer con arquitectura MoE de 40 capas, 256 expertos por capa y 250 módulos siempre activos, más una tabla PLE de 40,96 GB que durante el entrenamiento se mantuvo en CPU pinned mientras las capas MoE residían en GPU. El refinamiento se ejecutó en una NVIDIA RTX PRO 6000 Blackwell de 96 GB y consta de tres fases. La fase 1A aplicó SFT con LoRA (r=16, alpha=32, 19,17 millones de parámetros entrenables) durante 749 pasos y una época completa sobre 20.997 muestras curadas, con sequence packing de 4096 tokens (11.975 bloques) y una máscara v3t que calcula la pérdida solo en turnos de asistente y tool_call. La fase 1B añadió DPO anti-sobrepensamiento con 4.988 pares de preferencia y 312 pasos, logrando un 80,8 % de accuracy en recompensas, un margen de +0,5546 y una reducción del 47,7 % en tokens de razonamiento.

La fase 1C es la más interesante técnicamente: en lugar de fusionar el adaptador a escala 1.0, se hizo un barrido de escalas contra el oráculo BF16 y se eligió scale=0.35 (lora_alpha=11.2), con el que el modelo igualó o superó al base en el 100 % de los benchmarks simultáneamente, con -3,77 % de perplejidad y +4,0 puntos en MATH-500. Después se calibró con perfil de routing STRP 40×256 sobre 65.697 tokens multi-dominio y una imatrix de 389 MB y 64 chunks. La fase 3 aplicó poda REAP del 25 % (de 256 a 192 expertos por capa) guiada por saliencia de routing, reteniendo el 97,02 % de la masa media del router (mínimo 94,70 %), con nueva imatrix y STRP 40×192 dedicados. Los tensores críticos (`hc`, `nextn`, `blk.40`, `ple`) se protegieron a Q8_0.

## Capacidades

- Generación de texto y razonamiento conciso, con modo de pensamiento controlado mediante etiquetas think y entrenamiento explícito anti-sobrepensamiento.
- Generación de código y agentes de terminal: el dataset de SFT incluye SWE, CLI y tool calling con máscara de pérdida específica para trayectorias agénticas.
- Tool calling y function calling, evaluado con BFCL (600) donde las variantes alcanzan entre 93,17 % y 95,17 %.
- Razonamiento matemático y STEM, con resultados medidos en GSM8K, MATH-500 y GPQA-D.
- Capacidades de visión, mencionadas en el título del repo y en la lista de artefactos (Vision), aunque sin detalle técnico en la model card.
- Soporte multilingüe limitado a inglés y portugués.
- Capacidad de contexto largo, validada con NIAH de 16K a 64K con 100 % de acierto en todos los modelos evaluados.
- Decodificación especulativa y optimizaciones DFlash2 y Strata mencionadas en el título y los tags, sin especificación técnica detallada.
- Variantes podadas REAP para despliegue en hardware limitado.

## Casos de uso

- Agentes de código en producción: las variantes IQ4_XS-imatrix y Q4_K_M-imatrix ofrecen HumanEval+ de 76,83 % y 66,46 % respectivamente con tool calling sólido (BFCL superior al 94 %), lo que permite integrarlas en pipelines de CI/CD y asistentes de terminal con requisitos de VRAM de 28-34 GiB.
- Atención al cliente automatizada multi-turno: el contexto validado hasta 64K en NIAH y el entrenamiento con máscara en turnos de asistente permiten gestionar conversaciones largas con llamadas a herramientas de backend.
- Razonamiento matemático y tutoría STEM: con MATH-500 de 73,4-74,2 % en las variantes de 4 bits y GSM8K superior al 96 %, es adecuado para resolución de problemas con cadenas de razonamiento acotadas.
- Despliegue en portátiles con VRAM limitada: las variantes REAP25-IQ3_XXS y HotQ4-ColdIQ2 están diseñadas para 6-8 GB de VRAM más 32-64 GB de RAM, lo que permite ejecutar un MoE podado en un RTX 3060 Laptop.
- Evaluación de calidad de cuantizaciones: el repo incluye perfiles STRP e imatrix que permiten reproducir el pipeline de calibración y comparar el impacto de distintas estrategias de cuantización sobre el mismo modelo base.
- Investigación sobre poda de expertos: la poda REAP con retención del 97 % de masa del router y su efecto medido en benchmarks constituye un caso de estudio para quienes trabajan en compresión de MoE.
- Asistentes en portugués e inglés: el entrenamiento y los idiomas declarados cubren ambos, útil para productos dirigidos al mercado brasileño o lusófono.

## Benchmarks y rendimiento

Resultados medidos en llama.cpp sobre RTX PRO 6000 de 96 GB, temperature=0.0, ordenados por media de 8 benchmarks discriminativos:

| Modelo | Tamaño | Media (8) | PPL | HumanEval+ (164) | MBPP+ (378) | GSM8K (1319) | MATH-500 (500) | GPQA-D (198) | MMLU-Pro (500) | IFEval (541) | BFCL (600) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tunadão IQ4_XS-imatrix | 28,83 GiB | 80,44 % | 5,4712 | 76,83 % | 84,13 % | 96,97 % | 73,4 % | 67,17 % | 76,4 % | 74,31 % | 94,33 % |
| Tunadão Q4_K_M-imatrix | 33,59 GiB | 79,62 % | 5,4158 | 66,46 % | 82,54 % | 96,97 % | 73,4 % | 73,23 % | 75,8 % | 73,38 % | 95,17 % |
| Tunadão Q8_0 | 55,86 GiB | 79,41 % | 5,4061 | 65,24 % | 84,13 % | 97,04 % | 74,2 % | 72,73 % | 74,8 % | 72,83 % | 94,33 % |
| Upstream UD-Q4_K_M (Unsloth) | 32,77 GiB | 78,69 % | 5,6727 | 77,44 % | 83,86 % | 96,29 % | 70,4 % | 69,7 % | 74,4 % | 63,77 % | 93,67 % |
| Tunadão IQ3_XXS-imatrix | 24,69 GiB | 77,48 % | 5,6682 | 77,44 % | 85,45 % | 96,51 % | 66,6 % | 57,07 % | 70,4 % | 73,2 % | 93,17 % |
| Upstream UD-IQ3_XXS (Unsloth) | 26,76 GiB | 77,28 % | 5,5581 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparación BF16 antes y después del refinamiento:

| Checkpoint | WikiText PPL | HumanEval (25) | GSM8K (40) | MATH-500 (25) |
|---|---|---|---|---|
| Qwen4-35B-A3B base (oráculo BF16) | 10,2033 | 25/25 (100 %) | 38/40 (95 %) | 14/25 (56 %) |
| Fase 1A SFT LoRA (scale=1.0) | 9,4963 | 23/25 (92 %) | 28/40 (70 %) | 7/25 (28 %) |
| Fase 1B SFT + DPO (scale=1.0) | 9,7027 | 24/25 (96 %) | 25/40 (62,5 %) | 11/25 (44 %) |
| Fase 1C SFT + DPO (scale=0.35) | 9,8183 (-3,77 %) | 25/25 (100 %) | 38/40 (95 %) | 15/25 (60 %) |

Throughput medido (pp2048 / tg256 en tok/s): IQ4_XS-imatrix 10014,07 / 219,51; Q4_K_M-imatrix 9613,77 / 222,62; Q8_0 9429,69 / 192,04; IQ3_XXS-imatrix 8943,84 / 217,06. Todos los modelos evaluados alcanzaron 100 % en NIAH de 16K a 64K.

## Requisitos de hardware

- VRAM estimada: 24,69 GiB (IQ3_XXS-imatrix), 28,83 GiB (IQ4_XS-imatrix), 33,59 GiB (Q4_K_M-imatrix), 55,86 GiB (Q8_0). Las variantes REAP25 e HotQ4-ColdIQ2 están pensadas para 6-8 GB de VRAM más 32-64 GB de RAM.
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB para Q8_0; 2× RTX 5060 Ti de 16 GB para Q4_K_M-imatrix e IQ4_XS-imatrix; RTX 3060 Laptop de 6 GB para las variantes REAP25 e IQ3_XXS.
- Cabe en GPU consumer: sí, las variantes IQ4_XS y Q4_K_M en configuraciones multi-GPU de 32 GB, y las podadas en portátiles de 6-8 GB con RAM de sistema.
- Opciones de despliegue: llama.cpp (`llama-server -ngl 99 -fa on -np 8`, `llama-bench -fa 1 -r 3`), con soporte declarado de GGUF, imatrix, Strata y DFlash2. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: prefill de 8.900-10.000 tok/s y generación de 192-223 tok/s en RTX PRO 6000 según la variante.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento (media 8) |
|---|---|---|---|---|---|
| qwen4-tuned-capylabs IQ4_XS-imatrix | 35B totales / 3B activos (según nombre) | ≥64K (validado en NIAH) | Apache 2.0 | GGUF, safetensors | 80,44 % |
| Qwen4-35B-A3B base | 35B totales / 3B activos | no disponible | Apache 2.0 (presumible) | safetensors | PPL 10,2033; HumanEval 100 %; GSM8K 95 %; MATH-500 56 % |
| Upstream UD-Q4_K_M (Unsloth) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | 78,69 % |
| Upstream UD-IQ3_XXS (Unsloth) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | 77,28 % |

## Limitaciones y advertencias

- El recuento de parámetros del repo (79.872 millones en safetensors) no coincide con la nomenclatura del modelo base (35B-A3B); conviene verificar antes de dimensionar infraestructura.
- Los benchmarks están medidos con muestras reducidas en la comparación BF16 (25, 40 y 25 ítems), lo que implica alta varianza; los resultados completos usan conjuntos mayores pero solo para las cuantizaciones.
- El soporte de idiomas declarado es únicamente inglés y portugués; no hay evidencia de calidad en castellano.
- El entrenamiento con DPO anti-sobrepensamiento reduce tokens de razonamiento en un 47,7 %, lo que puede penalizar tareas que requieran cadenas largas de deducción.
- La poda REAP del 25 % elimina expertos por capa; aunque retiene el 97,02 % de la masa del router, puede degradar dominios poco representados en la calibración (GPQA-D cae a 57,07 % en IQ3_XXS-imatrix frente a 73,23 % en Q4_K_M-imatrix).
- El modelo es un ajuste de un tercero sobre Qwen4, no una versión oficial; no hay garantías de mantenimiento ni de soporte.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base subyacente.
- Las capacidades de visión y las optimizaciones DFlash2 y Strata se anuncian en el título pero no se documentan técnicamente en la model card.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo generativo, requiere validación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/garciarsdiego/qwen4-tuned-capylabs
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la información disponible papers, blogs, repositorios o demos adicionales.
