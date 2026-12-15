# jstarks/Nanbeige4.3-3B-Agentic-Cache-Weight-Space-Programming

## Resumen

Nanbeige4.3-3B-Agentic-Cache-Weight-Space-Programming es una variante modificada del modelo Nanbeige4.3-3B (3B parametros, arquitectura de transformer con bucles, "looped transformer") publicada por el usuario jstarks. No es un modelo entrenado desde cero, sino un GGUF derivado del cuantizado oficial `Nanbeige4.3-3B-Q4_K_M.gguf` al que se le han aplicado dos cambios: una programacion en el espacio de pesos (Weight-Space Programming, WSP) en forma cerrada, mediante LoRAs portables de rango 8 en F16, y una plantilla de chat Jinja segura para cache de prefijo.

El objetivo es mejorar el comportamiento agentico y el rendimiento de cache KV en despliegues con llama.cpp, sin necesidad de cargar adaptadores LoRA en tiempo de inferencia (los cambios quedan "horneados" en los pesos del GGUF). Segun la model card, el autor reporta mejoras en su suite propia `agent100` (de 73/100 a 81/100) y en `CACHE_BENCH` (de 71,17% a 74,68% de aciertos de cache, con menor TTFT).

Es relevante porque muestra una tecnica poco comun: aplicar LoRAs de forma determinista y portable sobre cualquier cuantizacion de un mismo modelo base, junto con disciplina de cache de prefijo para agentes multi-turno. El modelo base tiene 22 capas fisicas con `num_loops = 2` (44 capas KV logicas) y una ventana de contexto que el autor demuestra hasta 128K en una GPU de 12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles ("looped transformer"), 22 capas fisicas x `num_loops = 2` = 44 capas KV logicas |
| Parametros totales | 4.169.800.704 (~4,17B, segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 131.072 tokens (128K) demostrado en la model card; 65.536 (64K) en configuracion recomendada |
| Tipos de cuantizacion | GGUF: Q4_K_M (principal), y soporte via "baker" para BF16, Q8_0, Q6_K y otros cuants de la comunidad; KV cache en q5_1/q5_1 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con `output.weight` en Q8_0 y `blk.21.attn_output.weight` en Q8_0 tras el horneado) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con bucles: 22 capas fisicas que se ejecutan dos veces (`num_loops = 2`), lo que da lugar a 44 capas KV logicas. Esta variante no ha sido reentrenada; parte del GGUF Q4_K_M oficial (entrenado por el equipo Nanbeige con RL-QAT y optimizado para KV cache en q5_1/q5_1) y le aplica una programacion en el espacio de pesos en forma cerrada.

Concretamente, se hornean LoRAs portables de rango 8 en F16 (8,17 MB en total) mediante el script `apply_nanbeige3b_wsp.py`, que modifica solo 2 de los 201 tensores del GGUF (`output.weight` de Q6_K a Q8_0 y `blk.21.attn_output.weight` de Q4_K a Q8_0); los 199 restantes permanecen byte a byte identicos. Ademas se incrusta una plantilla de chat Jinja (`chat_template_cache_safe.jinja`) disenada para ser invariante al prefijo, de modo que la cache de prefijo no se invalide entre turnos. El autor reporta paridad de logits top-1 con la version de 3 LoRAs (`max |Δtop1_lp| = 3e-05`) y paridad de cuantizacion KV q5_1/q5_1 frente a f16/f16 (`5/5` coincidencias top-1).

## Capacidades

- Generacion de texto conversacional en formato chat con plantilla Jinja segura para cache de prefijo.
- Tool calling / function calling, con ordenacion canonica de esquemas de herramientas para preservar la cache entre turnos.
- Comportamiento agentico multi-paso, con disciplina de trayectoria append-only y compactacion por marca de agua al 80% de ocupacion del contexto.
- Modo de razonamiento ("thinking") con `--reasoning-format deepseek` en llama.cpp; la model card menciona etiquetas think.
- Contexto largo: hasta 128K tokens con KV cache cuantizada q5_1/q5_1.
- Proxy compatible con la API de OpenAI (`run_nanbeige3b_proxy.py`) con telemetria de cache en `GET /cache-stats`.
- Capacidades multilingues: no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Agentes de tool calling en produccion: el modelo esta optimizado para llamadas a herramientas encadenadas; la ordenacion canonica de esquemas y la disciplina append-only evitan invalidar la cache de prefijo entre turnos, lo que reduce el coste de cada paso del agente.
- Asistentes conversacionales de contexto largo: con hasta 128K tokens en una GPU de 12 GB (11.531 MiB cargados), puede mantener conversaciones o sesiones de trabajo extensas sin truncar el historial.
- Despliegue en hardware de consumo: al caber en una RTX 4070 Ti de 12 GB con KV cache q5_1/q5_1, es adecuado para prototipos y entornos de desarrollo locales con llama.cpp.
- Pipelines de agentes con cache de prefijo: el proxy compatible con OpenAI y la compactacion por marca de agua al 80% permiten integrarlo en orquestadores existentes que reutilizan prompts largos.
- Evaluacion de tecnicas de Weight-Space Programming: el script "baker" universal permite aplicar los mismos LoRAs a cualquier cuantizacion de Nanbeige4.3-3B (BF16, Q8_0, Q6_K) para comparar comportamiento entre cuants.
- Servidores de inferencia autoalojados: `llama-server` con `-fa on`, `--jinja` y KV cache q5_1/q5_1 ofrece una alternativa ligera a modelos mayores para tareas agenticas acotadas.
- Experimentacion con arquitecturas looped transformer: util como referencia practica de un modelo de 22 capas fisicas con 2 bucles y su gestion de cache KV de 44 capas logicas.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (suite propia, RTX 4070 Ti de 12.282 MiB, sin flags `--lora`):

| Metrica | Base (Q4_K_M, q5_1/q5_1) | WSP horneado | Delta |
|---|---|---|---|
| `agent100` global (`enable_thinking=True`) | 73/100 (73,0%) | 81/100 (81,0%) | +8 (+8,0 pp) |
| Holdout (`S1..S9`, 30) | 23/30 | 26/30 | +3 |
| Established (70) | 50/70 | 55/70 | +5 |
| `cut_mid_think` / `false_tool_call` | 15 / 7 | 10 / 5 | -5 / -2 |
| `tbench10` en WSL2 | 3/10 (`zcmd=0`) | 4/10 (`zcmd=0`) | +1 |
| `CACHE_BENCH` (`preserve_thinking=False`) | 71,17% hit, 196,0 ms TTFT, 261,6 tok/t | 74,68% hit, 185,7 ms TTFT, 242,7 tok/t | +3,51 pp hit, -10,3 ms, -18,9 tok/t |
| VRAM cargada a 64K / 128K | 7.452 / 11.744 MiB | 7.561 / 11.531 MiB | Cabe en 12 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 7.561 MiB a 64K de contexto y 11.531 MiB a 128K, con KV cache q5_1/q5_1 y el GGUF Q4_K_M modificado.
- GPU recomendadas: RTX 4070 Ti (12 GB) verificada por el autor; cualquier GPU con 12 GB o mas deberia ser suficiente para 128K con esta configuracion.
- Cabe en GPU de consumo: si, en GPUs de 12 GB o superiores (se reportan 464 MiB libres a 128K).
- Opciones de despliegue: `llama-server` (llama.cpp) con `-ngl 99 -fa on --jinja --reasoning-format deepseek`; proxy compatible con OpenAI incluido (`run_nanbeige3b_proxy.py`); el script "baker" permite regenerar GGUF en otras cuantizaciones.
- Latencia y throughput estimados: TTFT de 185,7 ms y 242,7 tok/s en `CACHE_BENCH` (RTX 4070 Ti, contexto de cache); TTFT medio de 69,85 ms en el escenario de proxy con cache de 311 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B (base) | ~4,17B | Hasta 128K (segun esta ficha) | Transformer con bucles, RL-QAT | Apache-2.0 | Hugging Face |
| Nanbeige4.3-3B-GGUF (oficial) | ~4,17B | Igual que base | Cuantizacion oficial Q4_K_M | Apache-2.0 | Hugging Face |
| Esta variante (WSP) | ~4,17B | Hasta 128K | Base + LoRAs horneados + plantilla cache-safe | Apache-2.0 | Hugging Face (jstarks) |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks reportados son suites propias del autor (`agent100`, `tbench10`, `CACHE_BENCH`), no estandarizados ni verificados de forma independiente.
- El modelo tiene 0 descargas y 0 likes en el Hub; no hay validacion de la comunidad.
- La model card no especifica los idiomas soportados; el comportamiento multilingue es desconocido.
- El modelo base es un transformer con bucles; el soporte en herramientas distintas de llama.cpp puede ser limitado (requiere `custom_code` segun los tags).
- El proxy incluido compacta el historial al superar el 80% del contexto, lo que puede descartar informacion relevante en sesiones muy largas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo de 3B, cabe esperar limitaciones propias de su tamano.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda mantener la atribucion al equipo Nanbeige y revisar los terminos del modelo base.
- La configuracion de KV cache q5_1/q5_1 introduce cuantizacion adicional; el autor reporta paridad top-1, pero no se han evaluado tareas de razonamiento largo con esta configuracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jstarks/Nanbeige4.3-3B-Agentic-Cache-Weight-Space-Programming
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF oficial del base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Plantilla de chat incluida en el repo: `chat_template_cache_safe.jinja`
- Scripts incluidos en el repo: `apply_nanbeige3b_wsp.py`, `run_nanbeige3b_proxy.py`
- No se han encontrado papers, blogs ni demos adicionales en la busqueda web proporcionada.
