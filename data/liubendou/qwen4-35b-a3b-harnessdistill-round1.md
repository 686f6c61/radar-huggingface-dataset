# liubendou/Qwen4-35B-A3B-HarnessDistill-Round1

## Resumen

Qwen4-35B-A3B-HarnessDistill-Round1 es un adaptador LoRA en formato GGUF (95,7 MB, 440 tensores en F16, rango 32 y alpha 64) publicado por el usuario liubendou sobre el modelo base SC117/Qwen4-35B-A3B-abliterated-UD-GGUF. No es un modelo completo, sino un adaptador "hot-swappable" para llama.cpp que destila trayectorias de resolución de bugs de SWE-bench Verified en un Qwen4 de arquitectura MoE con 35B parámetros totales y 3B activos, con soporte de Gated DeltaNet.

El adaptador se entrenó con el método HarnessDistill sobre 75 trayectorias trilingües (en, zh, ja) verificadas por ejecución, con un coste declarado de 1,90 USD y 37,5 minutos en una RTX PRO 6000D. Su objetivo es transferir las capacidades de razonamiento de agentes de código (Claude Code, Codex, Pi, OpenCode, DeepSeek Harness) directamente a los pesos del adaptador, de modo que el modelo base mejore en tareas de coding-agent sin necesidad de un scaffold externo.

Es relevante porque demuestra un flujo de auto-mejora recursiva de bajo coste sobre modelos abiertos: el adaptador se puede activar y desactivar en caliente mediante la API `/lora-adapters` de `llama-server`, lo que permite comparar el rendimiento con y sin adaptador en el mismo servidor. El autor publica además una versión posterior (Round 2) con mejores resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE con Gated DeltaNet (modelo base Qwen4-35B-A3B) |
| Parametros totales | 35B en el modelo base (el adaptador tiene 38,34M parámetros entrenables, 0,19%) |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | 40K durante entrenamiento (97,3% sin truncar); `llama-server` de ejemplo con `-c 65536` |
| Tipos de cuantizacion | Adaptador en F16 (GGUF); modelo base en UD-IQ4_XS y cuantizaciones `qwen4exp` compatibles |
| Idiomas soportados | en, zh, ja (entrenamiento trilingüe; se menciona también ru en la descripción) |
| Licencia | MIT |
| Formato de pesos | GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base Qwen4-35B-A3B de arquitectura Mixture-of-Experts con 35B parámetros totales, 3B activos y capas de atención Gated DeltaNet. El LoRA tiene rango 32 y alpha 64, con 440 tensores F16, e incluye una fusión exacta en bloque diagonal del tensor `blk.{L}.attn_qkv_gate.weight` (combinando `in_proj_qkv` e `in_proj_z`) para compensar el escalado `alpha / (2r)` en llama.cpp. Los módulos entrenables son 38,34M parámetros repartidos entre atención, Gated DeltaNet (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z`, `out_proj`) y expertos compartidos (`shared_expert.{gate,up,down}_proj`); la tabla Engram de 20B, la torre de visión y el router MoE de 256 expertos quedan congelados.

El entrenamiento se realizó con Unsloth (`gguf_packed=True`) sobre los pesos cuantizados exactos del base, con 20,6 GB de VRAM pico durante la carga, secuencia completa de 40K y máscara nativa de Qwen4 (`return_assistant_tokens_mask=True`, `preserve_thinking=True`), supervisando el 37,3% de los tokens (los tokens de sistema, usuario y herramientas se enmascaran a -100). El dataset son 75 trayectorias trilingües verificadas por ejecución (25 en, 25 zh, 25 ja) sobre 25 bugs únicos de SWE-bench Verified, de 6,32 MB en JSONL, sin fugas de pistas privilegiadas tras saneamiento con regex y LLM, mezcladas con trayectorias ancla L1. El autor indica que el entrenamiento costó 1,90 USD en 37,5 minutos sobre una RTX PRO 6000D.

## Capacidades

- Generación de texto y razonamiento orientado a resolución de bugs de software.
- Agente de código autónomo en modo `direct_react` sin harness externo (bucle de razonamiento y edición de ficheros).
- Soporte de tool calling a través del protocolo de `llama-server` con `--jinja`.
- Razonamiento multi-paso con modo de razonamiento activado (`--reasoning on`).
- Capacidades multilingües en inglés, chino y japonés para tareas de código; la descripción menciona también ruso.
- Transferencia de capacidades de harness multi-agente (Claude Code, Codex, Pi, OpenCode, DeepSeek Harness) a los pesos del adaptador.
- Activación y desactivación en caliente del adaptador vía `/lora-adapters` para A/B testing sin reiniciar el servidor.
- No dispone de visión en el adaptador (la torre de visión del base está congelada).

## Casos de uso

- Resolución automática de bugs en repositorios Python: el adaptador mejora la tasa de éxito en SWE-bench Verified de 27,5% a 40,0% en modo bilingüe sin harness externo, por lo que sirve para pipelines de parcheo automático sobre `pytest` o `sympy`.
- Agente de código integrado en `llama-server`: con `--jinja` y `--reasoning on`, el modelo puede ejecutar bucles de razonamiento y edición de ficheros dentro de un entorno de CI/CD sin depender de un scaffold como Claude Code.
- A/B testing de adaptadores en producción: mediante `--lora-init-without-apply` y POST a `/lora-adapters`, se puede alternar entre el base (scale=0.0) y el adaptador (scale=1.0) para comparar rendimiento en el mismo servidor.
- Atención de bugs en código chino o japonés: el adaptador eleva la tasa en chino de 20,0% a 40,0% y cierra la brecha de 15 puntos entre inglés y chino, útil para equipos con repositorios o documentación en esos idiomas.
- Evaluación de auto-mejora recursiva: sirve como caso de estudio reproducible de destilación de trayectorias de agente en adaptadores LoRA de bajo coste (1,90 USD), útil para investigación en métodos de auto-mejora.
- Despliegue en hardware de consumo: al ser un adaptador de 95,7 MB sobre un base cuantizado UD-IQ4_XS, se puede cargar en GPUs de consumo con `llama.cpp` para tareas de coding-agent locales.
- Generación de parches en sandboxes herméticos: el autor lo evalúa en sandboxes `git archive` sin historial futuro, un escenario replicable para validación de parches antes de merge.

## Benchmarks y rendimiento

Evaluación held-out sobre SWE-bench Verified (20 bugs, 40 ensayos emparejados en+zh, 5 repositorios Python, modo `direct_react` sin harness externo):

| Metrica | Base (scale=0.0) | Round-1 Epoch 3 (scale=1.0) | Delta |
|---|---|---|---|
| Tasa bilingüe (en+zh) | 11/40 (27,5%) | 16/40 (40,0%) | +12,5 pp (1,45×) |
| Tasa en chino (zh) | 4/20 (20,0%) | 8/20 (40,0%) | +20,0 pp (2,00×, 0 regresiones, p=0,0625) |
| Tasa en inglés (en) | 7/20 (35,0%) | 8/20 (40,0%) | +5,0 pp |
| Bugs únicos resueltos | 8/20 (40,0%) | 10/20 (50,0%) | +10,0 pp |
| McNemar emparejado (1 cola / 2 colas) | — | b=7 aciertos, c=2 regresiones | p=0,08984 / 0,17969 |

Desglose por split y repositorio:

| Split / Repo | Base (scale=0.0) | Round-1 Epoch 3 (scale=1.0) | Notas |
|---|---|---|---|
| Split inicial de 7 bugs (14 ensayos) | 3/14 (21,4%) | 7/14 (50,0%) | zh: 1/7→4/7; en: 2/7→3/7 (5 aciertos / 1 regresión) |
| Replicación independiente de 13 bugs (26 ensayos) | 8/26 (30,8%) | 9/26 (34,6%) | zh: 3/13→4/13; en: 5/13→5/13 (2 aciertos / 1 regresión) |
| pytest-dev/pytest (8 ensayos) | 2/8 (25,0%) | 6/8 (75,0%) | 3,00× (24/75 trayectorias de entrenamiento) |
| sympy/sympy (22 ensayos) | 9/22 (40,9%) | 10/22 (45,5%) | +1 ensayo neto (24/75 trayectorias) |
| sphinx-doc / pylint-dev / psf/requests (10 ensayos) | 0/10 (0,0%) | 0/10 (0,0%) | Poco representados en Round 1 (6-9 trayectorias cada uno) |

El autor declara además que la versión Round 2 obtiene 17/40 (42,5%) en bilingüe, 9/20 (45,0%) en chino con 5W/0L (p=0,03125) y desbloquea 4/5 repositorios, incluidos `psf/requests` y `sphinx-doc`.

## Requisitos de hardware

- El adaptador ocupa 95,7 MB en disco y se carga como LoRA sobre el modelo base cuantizado UD-IQ4_XS (repositorio de ~20 GB, dos ficheros `-00001-of-00002.gguf`).
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la cuantización del base (UD-IQ4_XS) y de la longitud de contexto. El pico durante el entrenamiento fue de 20,6 GB.
- GPU recomendadas: el autor entrenó en 1× RTX PRO 6000D; para inferencia con el base en IQ4_XS se requiere una GPU con VRAM suficiente para el modelo cuantizado completo, dato no especificado.
- Opciones de despliegue: `llama-server` de llama.cpp (versión b13146 o superior, con soporte `qwen4exp` Gated DeltaNet + MoE), con `--lora` para aplicar el adaptador o `--lora-init-without-apply` para activación dinámica vía `/lora-adapters`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El único punto de comparación directo es el propio modelo base (`SC117/Qwen4-35B-A3B-abliterated-UD-GGUF`) sin adaptador, frente al cual el adaptador mejora la tasa bilingüe de 27,5% a 40,0% en SWE-bench Verified. Existe además una versión posterior del mismo autor (`liubendou/Qwen4-35B-A3B-HarnessDistill-Round2`) con resultados superiores (42,5% bilingüe, 45,0% en chino).

## Limitaciones y advertencias

- El adaptador es específico del modelo base `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF` en cuantizaciones UD-IQ4_XS y `qwen4exp` compatibles; no es portable a otros bases.
- La evaluación held-out es pequeña (20 bugs, 40 ensayos) y el resultado principal no alcanza significación estadística en McNemar de dos colas (p=0,17969); en una cola, p=0,08984, tampoco por debajo de 0,05.
- Tres repositorios (`sphinx-doc`, `pylint-dev`, `psf/requests`) no muestran mejora alguna (0/10) por estar poco representados en el conjunto de entrenamiento (6-9 trayectorias cada uno).
- El modelo base es una versión "abliterated", lo que implica que se ha eliminado o reducido el rechazo del modelo a ciertos contenidos; debe revisarse el comportamiento en producción.
- Riesgo de alucinación en generación de parches de código no verificado por ejecución; el autor evalúa en sandboxes herméticos con `git archive` sin historial futuro, pero no hay datos sobre tasas de falsos positivos en parches sintácticamente válidos pero incorrectos.
- El adaptador no incluye visión ni audio (torre de visión congelada).
- Licencia MIT en el adaptador, pero deben respetarse las condiciones del modelo base y de los datos de entrenamiento derivados de SWE-bench Verified.
- El repositorio tiene 0 likes y 68 descargas, lo que indica una validación comunitaria muy limitada.
- El autor recomienda el checkpoint `round1-epoch3.gguf` como predeterminado; los checkpoints epoch1 y epoch2 son ablaciones con menor regularización o entrenamiento temprano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liubendou/Qwen4-35B-A3B-HarnessDistill-Round1
- Versión Round 2: https://huggingface.co/liubendou/Qwen4-35B-A3B-HarnessDistill-Round2
- Repositorio HarnessDistill: https://github.com/liubendou/harness-distill
- Modelo base: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
