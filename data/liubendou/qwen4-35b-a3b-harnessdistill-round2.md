# liubendou/Qwen4-35B-A3B-HarnessDistill-Round2

## Resumen

Qwen4-35B-A3B-HarnessDistill-Round2 es un adaptador LoRA en formato GGUF (95,7 MB, 440 tensores F16, rango r=32 y alpha=64) publicado por el usuario liubendou sobre el modelo base SC117/Qwen4-35B-A3B-abliterated-UD-GGUF, una variante abliterated y cuantizada de la familia Qwen4 con arquitectura MoE y Gated DeltaNet. El adaptador está entrenado con el framework HarnessDistill (v0.2.0) para mejorar el rendimiento en tareas de agente de programación, específicamente resolución de bugs reales de SWE-bench Verified en entornos aislados de un solo commit.

Se trata de la segunda iteración de un proceso de auto-mejora recursiva (RSI): el LoRA ganador de la ronda 1 recolectó trayectorias adicionales ejecutadas y verificadas localmente en un portátil con RTX 5070 de 8 GB, que se agruparon con las de la ronda 1 (133 trayectorias trilingües verificadas por ejecución sobre 45 bugs únicos) y se reentrenaron desde los pesos cuantizados exactos del modelo base, siguiendo un esquema estilo ReST^EM para evitar la deriva acumulada de SFT. El entrenamiento completo requirió 62,5 minutos en una RTX PRO 6000D.

Su relevancia radica en que demuestra un flujo de destilación de bajo coste (menos de 20 CNY, aproximadamente 2,50 USD) para especializar un modelo MoE grande en tareas de agente de código, con evaluación rigurosa sobre un conjunto holdout disjunto y con capacidad de intercambio en caliente del adaptador en llama.cpp sin reiniciar el servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base Qwen4 MoE con Gated DeltaNet (qwen4exp); 440 tensores F16, r=32, alpha=64 |
| Parametros totales | No disponible para el adaptador (95,7 MB en F16); el nombre del modelo base indica 35B-A3B, dato no verificado |
| Parametros activos | No disponible (el nombre del modelo base sugiere A3B, no verificado) |
| Longitud de contexto | No disponible en la informacion del adaptador; los ejemplos de llama-server usan -c 49152 |
| Tipos de cuantizacion | Adaptador en F16; el modelo base se distribuye en UD-IQ4_XS y cuantizaciones qwen4exp compatibles |
| Idiomas soportados | en, zh, ja |
| Licencia | MIT |
| Formato de pesos | GGUF (LoRA) para llama.cpp |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de la familia Qwen4 con arquitectura MoE y atención Gated DeltaNet, soportada por llama.cpp a partir de la build b13146 con el formato qwen4exp. El LoRA tiene rango 32 y alpha 64, con 440 tensores en F16, y se fusiona de forma matemáticamente exacta en el tensor block-diagonal blk.{L}.attn_qkv_gate.weight (combinación de in_proj_qkv e in_proj_z mediante 2.0 * block_diag(B_qkv, B_z) para compensar el escalado alpha / (2r) de llama.cpp).

El entrenamiento se realizó con HarnessDistill v0.2.0 en un esquema de auto-mejora recursiva: el LoRA de la ronda 1 (round1-epoch3.gguf) generó trayectorias adicionales sobre bugs difíciles de SWE-bench Verified ejecutadas localmente en una RTX 5070 de 8 GB, que se combinaron con las de la ronda 1 para formar un conjunto de 133 trayectorias trilingües verificadas por ejecución sobre 45 bugs únicos. El reentrenamiento partió de los pesos cuantizados exactos del modelo base con un enfoque ReST^EM para limitar la deriva de SFT, y duró 62,5 minutos en una RTX PRO 6000D con un coste inferior a 20 CNY (aproximadamente 2,50 USD). Se publican tres checkpoints (epoch 1, 2 y 3) con sumas SHA256 verificables.

## Capacidades

- Generación de texto y razonamiento orientado a tareas de agente de programación (coding agent).
- Resolución de bugs reales en repositorios Python mediante un bucle direct_react sin harness externo.
- Soporte multilingüe en inglés, chino y japonés, con evaluación específica en inglés y chino.
- Modo de razonamiento activable mediante --reasoning on en llama-server.
- Intercambio en caliente del adaptador LoRA mediante la API /lora-adapters de llama-server, con mezcla estática de adaptadores (por ejemplo, round1 y round2 simultáneamente).
- Compatibilidad con plantillas Jinja (--jinja) para tool calling y formato de conversación.
- Capacidad de auto-mejora recursiva: el adaptador se usó para recolectar nuevas trayectorias de entrenamiento verificadas por ejecución.

## Casos de uso

- Resolución automática de bugs en repositorios Python: el adaptador mejora la tasa de éxito en SWE-bench Verified de un 27,5% a un 42,5% en el conjunto holdout bilingüe de 20 bugs, por lo que es adecuado para pipelines de reparación de issues en proyectos open source con tests ejecutables.
- Agente de programación en entornos aislados: funciona en sandboxes de un solo commit (git archive) y directorios opacos ws_<hash>, lo que permite integrarlo en sistemas de evaluación o CI que ejecutan el agente sobre código no confiable.
- Asistencia de desarrollo en chino: la tasa de éxito en chino sube del 20,0% al 45,0% (5 victorias y 0 derrotas frente al base, p=0,03125), lo que lo hace especialmente útil para equipos que trabajan con documentación y tests en chino.
- Despliegue con presupuesto reducido: el adaptador ocupa 95,7 MB y se aplica sobre un GGUF cuantizado UD-IQ4_XS, por lo que puede servirse en un portátil con RTX 5070 de 8 GB usando llama-server con -ngl 99.
- Experimentación con mezcla de adaptadores: la API /lora-adapters permite comparar o combinar round1 y round2 sin reiniciar el servidor, útil para ablaciones y para cambiar de especialización entre turnos (por ejemplo, tras un fallo repetido de test).
- Investigación en auto-mejora recursiva: el modelo y su metodología (HarnessDistill) sirven como caso reproducible de RSI con coste inferior a 3 USD por iteración, útil para estudiar destilación de trayectorias verificadas por ejecución.
- Evaluación comparativa de agentes de código: el conjunto holdout de 20 bugs con 40 ensayos emparejados en inglés y chino proporciona una referencia reproducible para medir adaptadores LoRA sobre el mismo modelo base.

## Benchmarks y rendimiento

Evaluación sobre SWE-bench Verified con holdout congelado de 20 bugs (40 ensayos emparejados en inglés y chino, configuración llama-server, temperature=0,6, direct_react sin harness externo):

| Metrica | Base (scale=0.0) | Round-1 Epoch 3 | Round-2 Epoch 3 | Delta vs Base / R1 |
|---|---|---|---|---|
| Tasa de exito bilingue (en+zh) | 11/40 (27,5%) | 16/40 (40,0%) | 17/40 (42,5%) | +15,0 pp (1,55x) / +2,5 pp |
| Tasa de exito en chino (zh) | 4/20 (20,0%) | 8/20 (40,0%) | 9/20 (45,0%) | +25,0 pp (2,25x, 5W/0L, p=0,03125) / +5,0 pp |
| Tasa de exito en ingles (en) | 7/20 (35,0%) | 8/20 (40,0%) | 8/20 (40,0%) | +5,0 pp / 0,0 pp |
| Bugs unicos resueltos | 8/20 (40,0%) | 10/20 (50,0%) | 10/20 (50,0%) | +10,0 pp / 0,0 pp |
| Repositorios distintos resueltos | 2/5 | 2/5 | 4/5 | +2 repos (psf/requests y sphinx-doc) |
| McNemar emparejado vs Base (1 cola / 2 colas) | — | 7W/2L, p=0,08984 / 0,17969 | 9W/3L, p=0,07300 / 0,14600 | 4W/3L vs R1 (p=0,500) |

Desglose por split: en el split inicial de 7 bugs (14 ensayos), Base 3/14 (21,4%), R1 7/14 (50,0%), R2 9/14 (64,3%) (3,00x Base, 7W/1L, p de una cola 0,03516). En la replicación independiente de 13 bugs (26 ensayos), Base 8/26 (30,8%), R1 9/26 (34,6%), R2 8/26 (30,8%) (2W/2L vs Base). Un ensayo (sympy__sympy-19495 zh) falló con HTTP 400 por longitud de contexto en el turno 20 y se contabilizó como fallo.

Pares discordantes vs Base: 9 victorias (requests-1142 zh, pytest-7205 en, pytest-7236 en, pytest-7432 zh, pytest-7490 en, pytest-7490 zh, sphinx-11510 zh, sympy-24213 en, sympy-24213 zh) frente a 3 regresiones (sympy-19495 en, sympy-20916 en, sympy-23262 en; todas en inglés y en sympy, sin regresiones en chino).

## Requisitos de hardware

- VRAM del adaptador: 95,7 MB en F16; el consumo dominante corresponde al modelo base cuantizado UD-IQ4_XS, cuyo tamaño exacto de pesos no se detalla en la información disponible.
- GPU recomendadas: el autor reporta ejecución en una RTX 5070 de 8 GB; el entrenamiento se realizó en una RTX PRO 6000D.
- Cabe en GPU de consumo: sí, validado en RTX 5070 de 8 GB con llama-server, -ngl 99 y contexto de 49152.
- Opciones de despliegue: llama.cpp (build b13146 o superior con soporte qwen4exp Gated DeltaNet + MoE) mediante llama-server, con --lora, --lora-init-without-apply, --jinja y --reasoning on.
- Latencia y throughput: el RPC POST /lora-adapters tarda 0,81 ms, pero desencadena un re-prefill completo de la caché KV (cache_n=0, 8,59 s frente a 0,31 s con caché) sobre un prefijo de 5115 tokens; las recetas de mezcla estática no añaden latencia extra en inferencia multi-turno. No se publican cifras de throughput de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SWE-bench holdout | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HarnessDistill-Round2 | Adaptador 95,7 MB sobre base 35B-A3B (no verificado) | No disponible (ejemplos con 49152) | 17/40 bilingüe (42,5%); 9/20 zh (45,0%) | MIT | Hugging Face, GGUF LoRA |
| Qwen4-35B-A3B-HarnessDistill-Round1 | Adaptador sobre el mismo base | No disponible | 16/40 bilingüe (40,0%); 8/20 zh (40,0%) | MIT | Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (base) | 35B-A3B segun nombre (no verificado) | No disponible | 11/40 bilingüe (27,5%); 4/20 zh (20,0%) | No disponible | Hugging Face, GGUF cuantizado |

No se dispone de datos de otros modelos de la misma categoría (por ejemplo, adaptadores LoRA comparables sobre bases Qwen4 MoE) en la información proporcionada.

## Limitaciones y advertencias

- El adaptador es específico para el modelo base SC117/Qwen4-35B-A3B-abliterated-UD-GGUF en cuantizaciones UD-IQ4_XS o qwen4exp compatibles; no es portable a otros modelos base.
- Requiere llama.cpp b13146 o superior con soporte qwen4exp Gated DeltaNet + MoE; versiones anteriores no cargarán el adaptador.
- El modelo base es una variante abliterated, lo que puede aumentar la probabilidad de respuestas sin filtros de seguridad; conviene evaluar riesgos antes de uso en producción.
- La evaluación es de tamaño reducido (20 bugs, 40 ensayos) y la mejora frente al base no alcanza significación estadística al 5% en dos colas (p=0,14600); la replicación independiente de 13 bugs no mostró mejora sobre el base (8/26 frente a 8/26).
- Se observaron 3 regresiones frente al base, todas en inglés y en el repositorio sympy.
- El intercambio en caliente de adaptadores provoca un re-prefill completo de la caché KV (8,59 s en un prefijo de 5115 tokens), por lo que conviene limitarlo a cambios poco frecuentes.
- Un ensayo falló por longitud de contexto (HTTP 400 en el turno 20), lo que indica que conversaciones largas de agente pueden superar la ventana configurada.
- Los idiomas declarados son en, zh y ja, pero la evaluación solo cubre inglés y chino; no hay datos de rendimiento en japonés.
- El tamaño de 35B-A3B proviene del nombre del modelo y no está verificado en la información disponible; no deben inferirse requisitos de VRAM del recuento de parámetros.

## Enlaces

- Hugging Face: https://huggingface.co/liubendou/Qwen4-35B-A3B-HarnessDistill-Round2
- Iteración anterior (Round 1): https://huggingface.co/liubendou/Qwen4-35B-A3B-HarnessDistill-Round1
- Repositorio HarnessDistill: https://github.com/liubendou/harness-distill
- Modelo base: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
