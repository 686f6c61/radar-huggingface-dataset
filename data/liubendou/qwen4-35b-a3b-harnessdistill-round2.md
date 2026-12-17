# liubendou/Qwen4-35B-A3B-HarnessDistill-Round2

## Resumen

Qwen4-35B-A3B-HarnessDistill-Round2 es un adaptador LoRA en formato GGUF para `llama.cpp` (95,7 MB, 440 tensores en F16, rango r=32 y alpha=64) publicado por el usuario liubendou. No es un modelo completo, sino un adaptador "hot-swappable" entrenado con la herramienta HarnessDistill (v0.2.0) sobre el modelo base cuantizado `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF`, una variante abliterated de la familia Qwen4 de 35B con arquitectura MoE (35B totales, 3B activos segun la nomenclatura del nombre).

El adaptador corresponde a la segunda iteracion de un proceso de auto-mejora recursiva (RSI): el LoRA ganador de la ronda 1 recolecto trayectorias adicionales de resolucion de bugs de SWE-bench Verified en un portatil con RTX 5070 de 8 GB, se combinaron con las de la ronda 1 (133 trayectorias verificadas por ejecucion en tres idiomas sobre 45 bugs unicos) y se reentreno desde los pesos cuantizados exactos del base durante 62,5 minutos en una RTX PRO 6000D.

Su relevancia radica en que demuestra un ciclo de destilacion de bajo coste (menos de 20 yuanes, unos 2,50 USD) para especializar un modelo MoE en tareas de agente de programacion, con mejoras medibles en SWE-bench Verified y soporte multilingue en ingles, chino y japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE con Gated DeltaNet (formato `qwen4exp`) |
| Parametros totales | No disponible para el adaptador (95,7 MB en F16); el modelo base se denomina 35B-A3B |
| Parametros activos | No disponible (el base indica 3B activos por nomenclatura) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso configura `-c 49152` |
| Tipos de cuantizacion | Adaptador en F16 (440 tensores); compatible con `UD-IQ4_XS` y cuantizaciones `qwen4exp` del base |
| Idiomas soportados | Ingles (en), chino (zh), japones (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (LoRA para `llama.cpp`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base MoE de la familia Qwen4 con atencion Gated DeltaNet, identificado en el runtime como `qwen4exp`. El LoRA tiene rango r=32 y alpha=64 sobre 440 tensores en F16, e incluye una fusion exacta de tensores fusionados: el bloque diagonal `blk.{L}.attn_qkv_gate.weight` (fusion de `in_proj_qkv` e `in_proj_z`) con factor `2.0 * block_diag(B_qkv, B_z)` para compensar el escalado `alpha / (2r)` de `llama.cpp`.

El entrenamiento se realizo con HarnessDistill v0.2.0 en dos rondas de auto-mejora recursiva. La ronda 2 partio de 133 trayectorias verificadas por ejecucion (trilingues, sobre 45 bugs unicos de SWE-bench Verified) recolectadas localmente con el LoRA de la ronda 1 en una RTX 5070 de 8 GB, y se reentreno desde los pesos cuantizados exactos del base con un esquema tipo `ReST^EM` para evitar deriva acumulada de SFT. El entrenamiento duro 62,5 minutos en una RTX PRO 6000D con un coste inferior a 20 yuanes. Se publican tres checkpoints (epoch 1, 2 y 3), siendo `round2-epoch3.gguf` el recomendado.

## Capacidades

- Generacion de texto y resolucion de tareas de programacion orientadas a agentes (coding agent).
- Razonamiento multi-paso en entornos de ejecucion real (sandboxes de git con un unico commit).
- Soporte de modo de razonamiento mediante la bandera `--reasoning on` de `llama-server` y plantilla Jinja (`--jinja`).
- Capacidad multilingue en ingles, chino y japones, con evaluacion especifica en pares en+zh.
- Intercambio en caliente del adaptador mediante la API `/lora-adapters` de `llama-server`, con mezcla estatica de adaptadores (ronda 1 y ronda 2) sin latencia adicional en inferencia multi-turno.
- Especializacion en resolucion de bugs de SWE-bench Verified, incluyendo repositorios como `psf/requests`, `pytest`, `sphinx-doc` y `sympy`.
- No se documentan capacidades de vision, audio ni tool calling explicito en la informacion disponible.

## Casos de uso

- Agente de resolucion de bugs en produccion: el adaptador se carga sobre el base GGUF en `llama-server` y se usa con un bucle `direct_react` para localizar, parchear y verificar fallos en repositorios Python, aprovechando la mejora medida en SWE-bench Verified (42,5% bilingue frente al 27,5% del base).
- Integracion en pipelines de CI/CD: el adaptador puede activarse o desactivarse en caliente via `/lora-adapters` para alternar entre comportamiento base y especializado segun el tipo de tarea, sin reiniciar el servidor.
- Asistencia de programacion multilingue (en/zh/ja): util en equipos con documentacion y tickets en chino o japones, donde la evaluacion muestra una tasa de exito del 45% en chino frente al 20% del base.
- Investigacion en auto-mejora recursiva (RSI): el repositorio HarnessDistill y los checkpoints por epoch permiten reproducir y comparar iteraciones de destilacion sobre trayectorias verificadas por ejecucion.
- Despliegue en hardware de consumo: al ser un adaptador de 95,7 MB sobre un base cuantizado `UD-IQ4_XS`, puede ejecutarse en portatiles con GPU de 8 GB (RTX 5070) para tareas de agente acotadas.
- Evaluacion comparativa de adaptadores: la mezcla estatica de LoRA de ronda 1 y ronda 2 permite hacer ablaciones A/B sin cambiar el base, util para seleccionar recetas en produccion.
- Generacion de parches en entornos aislados: el entrenamiento con sandboxes hermeticos de un solo commit lo hace adecuado para tareas donde el agente debe operar sobre un snapshot de codigo concreto.

## Benchmarks y rendimiento

Evaluacion en SWE-bench Verified con 20 bugs en holdout disjunto (40 ensayos emparejados en+zh), sin harness externo (`direct_react`):

| Metrica | Base (`scale=0.0`) | Round-1 Epoch 3 | Round-2 Epoch 3 | Delta vs Base / R1 |
|---|---|---|---|---|
| Tasa de exito bilingue (en+zh) | 11/40 (27,5%) | 16/40 (40,0%) | 17/40 (42,5%) | +15,0 pp (1,55x) / +2,5 pp |
| Tasa de exito en chino (zh) | 4/20 (20,0%) | 8/20 (40,0%) | 9/20 (45,0%) | +25,0 pp (2,25x) / +5,0 pp |
| Tasa de exito en ingles (en) | 7/20 (35,0%) | 8/20 (40,0%) | 8/20 (40,0%) | +5,0 pp / 0,0 pp |
| Bugs unicos resueltos | 8/20 (40,0%) | 10/20 (50,0%) | 10/20 (50,0%) | +10,0 pp / 0,0 pp |
| Repositorios distintos resueltos | 2/5 | 2/5 | 4/5 | +2 repos |
| McNemar emparejado vs base (1 cola / 2 colas) | — | 7W/2L, p=0,08984 / 0,17969 | 9W/3L, p=0,07300 / 0,14600 | 4W/3L vs R1 (p=0,500) |

Desglose por split: el split inicial de 7 bugs (14 ensayos) pasa de 3/14 (21,4%) en base a 9/14 (64,3%) en ronda 2 (3,00x base, 7W/1L, p de una cola 0,03516). La replicacion independiente de 13 bugs (26 ensayos) se mantiene en 8/26 (30,8%) en ronda 2 frente a 8/26 en base (2W/2L). Los pares discordantes frente al base son 9 victorias y 3 regresiones, todas en ingles y en `sympy`, con 0 regresiones en chino.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 95,7 MB en F16 y el base `UD-IQ4_XS` se distribuye en dos ficheros GGUF (`-00001-of-00002`), lo que sugiere un tamano de pesos del orden de decenas de GB. No se infiere VRAM concreta por falta de datos verificados.
- GPU recomendadas: RTX PRO 6000D para entrenamiento (62,5 minutos); RTX 5070 de 8 GB para recoleccion de trayectorias y evaluacion con `llama-server` sobre el base cuantizado.
- Cabe en GPU de consumo: si, el autor lo ejecuta en una RTX 5070 de 8 GB con el base `UD-IQ4_XS`, aunque con contexto limitado (el ejemplo usa `-c 49152`).
- Opciones de despliegue: `llama.cpp` (runtime `b13146` o superior con soporte `qwen4exp` Gated DeltaNet + MoE), `llama-server` con `--lora`, `--jinja`, `--reasoning on` y `--lora-init-without-apply` para mezcla estatica.
- Latencia y throughput: el RPC `POST /lora-adapters` tarda 0,81 ms y fuerza un re-prefill completo de la cache KV (`cache_n=0`, 8,59 s frente a 0,31 s en cache) medido en `llama-b13146` con RTX 5070 y prefijo de 5.115 tokens. La mezcla estatica no anade latencia en inferencia multi-turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified (holdout 20 bugs) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HarnessDistill-Round2 | Adaptador 95,7 MB sobre base 35B-A3B | No disponible (ejemplo 49.152) | 17/40 bilingue (42,5%) | MIT | Hugging Face, GGUF LoRA |
| Qwen4-35B-A3B-HarnessDistill-Round1 | Adaptador 95,7 MB sobre base 35B-A3B | No disponible | 16/40 bilingue (40,0%) | MIT | Hugging Face, GGUF LoRA |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (base) | 35B-A3B | No disponible | 11/40 bilingue (27,5%) | No disponible | Hugging Face, GGUF |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere el base `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF` en cuantizacion compatible (`UD-IQ4_XS` o `qwen4exp`) y un runtime `llama.cpp` `b13146` o superior; versiones anteriores no soportan Gated DeltaNet + MoE.
- El modelo base es una variante "abliterated", lo que puede implicar supresion reducida de contenido sensible; no se documentan evaluaciones de seguridad.
- Riesgo de alucinacion no cuantificado en la model card; el entrenamiento se limita a trayectorias de bugs de SWE-bench Verified, por lo que la generalizacion fuera de ese dominio no esta evaluada.
- El holdout de evaluacion es de solo 20 bugs (40 ensayos), con intervalos de confianza amplios (McNemar de dos colas p=0,146 frente al base); las mejoras no son estadisticamente concluyentes al 5% en el agregado bilingue.
- Todas las regresiones observadas frente al base se concentran en ingles y en el repositorio `sympy` (3 regresiones), lo que indica posible sesgo hacia tareas en chino.
- Un ensayo (`sympy__sympy-19495 zh`) fallo por error `HTTP 400` de longitud de contexto en el turno 20 y se contabilizo como fallo; el contexto efectivo puede ser insuficiente para tareas largas.
- El cambio de adaptador en caliente provoca un re-prefill completo de la cache KV (8,59 s en el caso medido), por lo que conviene limitar los intercambios a momentos puntuales.
- La licencia MIT del adaptador no cubre necesariamente los terminos del modelo base; deben revisarse por separado antes de uso comercial.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/liubendou/Qwen4-35B-A3B-HarnessDistill-Round2
- Iteracion anterior (Round 1): https://huggingface.co/liubendou/Qwen4-35B-A3B-HarnessDistill-Round1
- Modelo base: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Repositorio HarnessDistill: https://github.com/liubendou/harness-distill
