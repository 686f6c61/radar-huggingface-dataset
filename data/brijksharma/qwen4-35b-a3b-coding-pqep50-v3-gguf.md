# brijksharma/Qwen4-35B-A3B-Coding-PQEP50-v3-GGUF

## Resumen

Qwen4-35B-A3B-Coding-PQEP50-v3-GGUF es una redistribución en formato GGUF de un derivado del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario brijksharma. El autor elimina la parte de visión y el módulo MTP del modelo base, poda el 50 % de los expertos enrutados del bloque MoE (de 256 a 128) y «cura» los expertos supervivientes en BF16 mediante DPO con verificación de ejecución y STaR sobre un dataset de código propio (brijksharma/Qwen4-Coding-Verified-Dataset). El resultado es un especialista en código orientado a GPUs de 16 GB y 24 GB.

La relevancia principal es de eficiencia: según la model card, la variante Q5_K_M ocupa 13,09 GiB de VRAM de backbone a 16K de contexto y 21,99 GiB a 1M de contexto, con la tabla de embeddings por capa (PLE) descargada a CPU mediante `-ot per_layer_token_embd=CPU`. El autor reporta mejoras sobre el modelo sin podar en cuantización UD-Q5_K_XL en HumanEval, HumanEval+ y MBPP+ con menos tokens generados.

El repositorio tiene 107,2 GB y ofrece cuatro cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q6_K y Q8_0) con licencia Apache 2.0. No hay información disponible sobre los idiomas soportados ni sobre el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); el autor indica que se eliminan visión y MTP del modelo base y se podan los expertos enrutados |
| Parametros totales | 35B en el modelo base; tras la poda, el autor reporta un backbone GPU de 18,92B (no verificado) |
| Parametros activos | 3B en el modelo base (A3B); no disponible tras la poda |
| Longitud de contexto | Hasta 1M tokens (1.048.576) según los comandos de llama.cpp del autor; 128K recomendado en GPU de 16 GB |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M (recomendada), Q6_K, Q8_0; PLE en q4_0 obligatorio (`per_layer_token_embd`); KV cache q8_0 o q4_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors y otras cuantizaciones no disponibles en este repo) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer MoE con 256 expertos enrutados y un módulo de embeddings por capa (PLE) de 20,48B parámetros según la model card, que se mantiene en cuantización q4_0 (11,52 GB). El autor aplica una poda PQEP del 50 % de los expertos (256 → 128) y elimina visión y MTP, reduciendo el backbone a 18,92B según sus cifras. La curación de los expertos supervivientes se hace en BF16 puro con DPO «Verify & Correct» verificado por ejecución y STaR; el dataset es brijksharma/Qwen4-Coding-Verified-Dataset y la cuantización usa una imatrix de 632 tensores orientada a código.

La model card también describe el proceso evolutivo entre versiones: v1 (zero-shot 2-step), v2 (DPO round 2) y v3 (STaR sobre 380 casos duros). No hay datos disponibles sobre tokens de entrenamiento, composición del dataset ni metodología de RLHF del modelo base.

## Capacidades

- Generación de código en Python y otros lenguajes con calidad medida en HumanEval, HumanEval+ y MBPP/MBPP+.
- Modo de razonamiento con etiquetas think (la model card indica `--reasoning-format deepseek`); se puede desactivar con `--reasoning-budget 0` para autocompletado o evaluación rápida.
- Tool calling y function calling nativo mediante plantilla Jinja en llama.cpp; la model card reporta BFCL v3 con `--jinja`.
- Conversaciones multi-turno con contexto largo: hasta 1M tokens nativo en GPU de 24 GB y 128K en GPU de 16 GB (medido por el autor).
- Despliegue en llama.cpp (`llama-server`) con offload de PLE a CPU; pensado para agentes de código y pipelines de CI/CD.
- Capacidades multilingües, visión y audio: no disponibles o eliminadas (visión y MTP retirados explícitamente).

## Casos de uso

- Autocompletado y generación rápida de código: con `--reasoning-budget 0` y 32K de contexto, el modelo es adecuado para integración en editores y evalúa en modo greedy con 26.320 tokens totales en HumanEval en la versión v3.
- Revisión y refactorización de repositorios con contexto largo: el modelo admite hasta 128K en 16 GB y 1M en 24 GB, de modo que se puede cargar un proyecto mediano en una sola ventana para revisar coherencia y sugerir cambios.
- Agentes de código con tool calling: la plantilla Jinja nativa y el soporte de function calling de llama.cpp permiten construir bucles multi-paso para tareas como navegar un repositorio y ejecutar tests.
- Integración en pipelines de CI/CD: con `llama-server` como servicio local y 13 GiB de VRAM, se puede servir en una máquina con RTX 4080 o L4 para generar parches y comprobar tests antes de abrir pull requests.
- Evaluación y benchmarking de modelos podados: el autor incluye tablas EvalPlus comparativas iso-VRAM e iso-precisión, útil para investigadores que estudian poda de MoE y curación con DPO/STaR.
- Despliegue en hardware modesto (8–16 GB): la variante Q4_K_M (22 GiB en disco, ~11,3 GB a 16K) permite offload parcial con DFlash2 en GPUs de 8 GB según el benchmark comunitario citado (Pigzields/halcyon).
- Servidor de asistencia a programación en equipo: varias instancias en GPUs de 24 GB (3090, 4090, L4) sirven peticiones con contexto de 128K y KV cache q4_0.

## Benchmarks y rendimiento

La model card incluye resultados EvalPlus en modo greedy no-thinking con 16.384 tokens de contexto por slot (temperatura 0,0) y BFCL v3. Algunas filas de BFCL están truncadas en el contenido disponible.

| Variante | VRAM GPU (16K) | Expertos | HumanEval | HumanEval+ | Tokens HE | MBPP | MBPP+ | Tokens MBPP |
|---|---|---|---|---|---|---|---|---|
| PQEP50-v3 Q5_K_M | 13,09 GiB | 128 | 93,9 % | 89,6 % | 26.320 | 85,4 % | 73,3 % | 47.294 |
| PQEP50-v2 Q5_K_M | 13,09 GiB | 128 | 92,7 % | 87,8 % | 27.471 | 85,2 % | 72,8 % | 47.919 |
| PQEP50-v1 Q5_K_M | 13,09 GiB | 128 | 90,2 % | 85,4 % | 62.937 | 84,9 % | 72,0 % | 120.218 |
| REAP50-v1 Q5_K_M | 13,09 GiB | 128 | 87,8 % | 84,8 % | 65.103 | 83,9 % | 70,6 % | 130.851 |
| UD-IQ2_XS sin podar | 12,13 GiB | 256 | 92,7 % | 88,4 % | 68.733 | 85,2 % | 67,7 % | 170.577 |
| REAP25-v1 Q5_K_M | 18,43 GiB | 192 | 92,1 % | 87,2 % | 64.959 | 87,3 % | 73,5 % | 135.741 |
| UD-Q3_K_XL sin podar | 18,10 GiB | 256 | 91,5 % | 89,0 % | 63.039 | 88,1 % | 73,3 % | 137.130 |
| UD-Q5_K_XL sin podar | ~28,0 GiB | 256 | 91,5 % | 87,2 % | 29.494 | 87,6 % | 70,1 % | 59.603 |

Otros resultados publicados en la model card:

| Benchmark | Configuracion | Resultado |
|---|---|---|
| BFCL v3 (tool use / function calling) | 1.240 tareas AST, `--jinja` con tools nativas | 82,02 % (1.017/1.240); simple 92,3 %, multiple 91,... (truncado) |
| EvalPlus HumanEval / HumanEval+ | 164 tareas, greedy no-thinking | 93,9 % / 89,6 % |
| EvalPlus MBPP / MBPP+ | 378 tareas, greedy no-thinking | 85,4 % / 73,3 % |

Nota: los benchmarks son mediciones del autor del repositorio, no cifras verificadas por un tercero independiente (salvo el shootout comunitario citado en figuras).

## Requisitos de hardware

- VRAM del backbone con PLE en CPU (`-ot per_layer_token_embd=CPU`), según la model card:
  - Q4_K_M: ~11,3 GiB a 16K.
  - Q5_K_M (recomendada): 13,09 GiB a 16K, 14,71 GiB a 128K, 16,58 GiB a 256K, 20,46 GiB a 512K, 21,99 GiB a 1M.
  - Q6_K: ~14,8 GiB a 16K.
  - Q8_0: ~19,1 GiB a 16K, 20,7 GiB a 128K.
- Tamaño en disco (incluye PLE de 11,52 GB en q4_0): Q4_K_M 22 GiB, Q5_K_M 24 GiB (25,08 GB), Q6_K 26 GiB, Q8_0 30 GiB; repositorio completo 107,2 GB.
- GPUs recomendadas por el autor: 16 GB para Q5_K_M a 128K; 24 GB (RTX 3090, RTX 4090, L4) para Q5_K_M con contexto de 1M o Q8_0 a 16K/128K; 8–16 GB con Q4_K_M y offload parcial en 8 GB con DFlash2.
- Consumer GPU: sí, en GPUs de 8 GB (parcial), 16 GB y 24 GB; no hay datos para modelos sin offload de PLE.
- Opciones de despliegue: llama.cpp (`llama-server`), con `-ngl 99`, KV cache q8_0 o q4_0, flash attention activado, `--jinja`, `--reasoning-format deepseek`, `--load-mode mmap --lazy-mode on`. vLLM, Ollama y TGI no están indicados en la model card.
- Latencia y throughput: no disponibles (solo se reporta el número de tokens generados en EvalPlus: 26.320 en HumanEval y 47.294 en MBPP para Q5_K_M).

## Comparativa con modelos similares

| Modelo | Parametros / expertos | Contexto | Rendimiento EvalPlus | VRAM a 16K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PQEP50-v3 Q5_K_M (este) | 18,92B backbone / 128 expertos | Hasta 1M | HE 93,9 % / HE+ 89,6 % / MBPP+ 73,3 % | 13,09 GiB | Apache 2.0 | GGUF en Hugging Face |
| REAP50-v1 Q5_K_M | 128 expertos | No disponible | HE 87,8 % / HE+ 84,8 % / MBPP+ 70,6 % | 13,09 GiB | No disponible | Variante del mismo autor |
| REAP25-v1 Q5_K_M | 192 expertos | No disponible | HE 92,1 % / HE+ 87,2 % / MBPP+ 73,5 % | 18,43 GiB | No disponible | Variante del mismo autor |
| Qwen4-35B-A3B sin podar (UD-Q5_K_XL) | 35B / 256 expertos | No disponible | HE 91,5 % / HE+ 87,2 % / MBPP+ 70,1 % | ~28,0 GiB | Apache 2.0 (según este repo) | GGUF en el ecosistema Unsloth |
| Qwen4-35B-A3B sin podar (UD-Q3_K_XL) | 35B / 256 expertos | No disponible | HE 91,5 % / HE+ 89,0 % / MBPP+ 73,3 % | 18,10 GiB | Apache 2.0 (según este repo) | GGUF en el ecosistema Unsloth |

No se dispone de comparativas con modelos de código de otros fabricantes (por ejemplo, variantes de Qwen-Coder o DeepSeek-Coder) en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son mediciones del autor en su propio entorno (llama.cpp, greedy, no-thinking); no hay verificación independiente de los resultados de poda ni del efecto de STaR/DPO.
- La poda del 50 % de expertos reduce la capacidad general fuera de código; el modelo está especializado en programación y el autor elimina visión y MTP, por lo que no sirve para tareas multimodales.
- El conteo de parámetros del alcance del repositorio no está verificado: no se debe inferir tamaño de pesos ni VRAM a partir de la etiqueta del modelo.
- Riesgo de alucinación en bibliotecas y APIs poco comunes: no consta evaluación de tasas de alucinación ni entrenamiento específico de seguridad.
- Idiomas soportados y sesgos conocidos: no disponibles; el dataset de curación es de código, lo que puede sesgar respuestas hacia inglés y Python.
- Requiere un paso de despliegue no estándar: el PLE de 11,52 GB debe offloarse a CPU/SSD con `-ot per_layer_token_embd=CPU`; sin esa opción la VRAM de GPU crece en más de 11 GB.
- Compatibilidad: la model card solo documenta llama.cpp reciente con soporte de Qwen4 y el flag `--reasoning-format deepseek`; el soporte en vLLM, TGI u Ollama no está indicado.
- Licencia Apache 2.0 según el repo; conviene comprobar la licencia y los términos del modelo base Qwen/Qwen4-35B-A3B antes de uso comercial.
- El repositorio ocupa 107,2 GB, aunque las cuantizaciones individuales van de 22 a 30 GiB; el espacio en disco y la banda de memoria del sistema son relevantes con PLE en CPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-PQEP50-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de curación: https://huggingface.co/datasets/brijksharma/Qwen4-Coding-Verified-Dataset
- Benchmark comunitario citado: Pigzields/halcyon + DFlash2 (sin URL directa en la información proporcionada)
- Figuras del repo: `figures/02_unsloth_style_6panel_benchmarks.png`, `figures/01_pareto_frontier_256k.png`, `figures/01b_pareto_frontier_512k.png`, `figures/05_community_8gb_shootout.png` (dentro del repositorio de Hugging Face)
