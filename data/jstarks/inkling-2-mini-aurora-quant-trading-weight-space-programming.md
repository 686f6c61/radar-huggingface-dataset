# jstarks/Inkling-2-Mini-Aurora-Quant-Trading-Weight-Space-Programming

## Resumen

Inkling-2-Mini-Aurora-Quant-Trading-Weight-Space-Programming es un GGUF cuantizado de forma independiente («standalone baked») publicado por el usuario jstarks. Combina el modelo base thinkingmachines/Inkling-2-Mini (arquitectura MoE con transformer en bucle de 3 iteraciones) con el adaptador LoRA de trading cuantitativo austin-starks/Aurora-R1 (r=64, alpha=128 sobre 120 tensores de atención) y con los tensores de Weight-Space Programming (WSP) del propio autor, todo fusionado en un único archivo GGUF de 11,07 GiB sin necesidad de cargar LoRAs en tiempo de ejecución.

El modelo resuelve un problema operativo concreto: aplicar el adaptador financiero Aurora-R1 y los módulos WSP (wsp_s4_tool_router, wsp_s5_handoff_gate, wsp_s6_term_action) sin incurrir en la penalización de velocidad que supone cargar varios adaptadores LoRA en llama.cpp. Según la model card, el resultado iguala la paridad de logits top-1 del equivalente con 4 LoRAs y multiplica por 1,84 la velocidad de decodificación (49,06 tok/s frente a 26,63 tok/s).

Es relevante para desarrolladores que despliegan agentes financieros o de trading algorítmico en GPUs de consumo de 12 GiB, ya que cabe en una RTX 4070 Ti con `--n-cpu-moe 4` y mantiene soporte de tool calling y razonamiento multi-paso mediante el parámetro `reasoning_effort`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con transformer en bucle (3×-looped), base Inkling-2-Mini |
| Parametros totales | 26.070.390.272 (~26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | UD-IQ3_XXS (GGUF), con tensores internos Q8_0, F16 y F32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`Inkling-2-Mini-Aurora-Quant-Trading-WSP-UD-IQ3_XXS.gguf`, 11,0737 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `inkling2` de thinkingmachines/Inkling-2-Mini: un transformer MoE con bucle de 3 iteraciones. Sobre esa base se aplica el adaptador LoRA Aurora-R1 (r=64, alpha=128) en las proyecciones de atención de los bloques `blk.0..23` (120 tensores en total) y los tensores WSP `wsp_s4_tool_router`, `wsp_s5_handoff_gate` y `wsp_s6_term_action` a escala 0,5.

El proceso de fusión («stream-bake») parte del GGUF cuantizado UD-IQ3_XXS de unsloth/Inkling-2-Mini-GGUF y modifica 127 de los 734 tensores totales: 6 routers MoE (`blk.{18..23}.ffn_gate_inp.weight`, F32→F32 sin pérdida), 1 tensor `blk.23.attn_output.weight` (F16→F16 sin pérdida) y 120 proyecciones de atención/salida en Q8_0. Los 607 tensores restantes se copian byte a byte del GGUF fuente. La model card reporta retención espectral `E@32 = 1.000` (y `E@16 >= 0.997`) en los 120 pares de atención de Aurora-R1, y ortogonalidad casi nula entre adaptadores (`cos(Aurora-R1, baked_lite) = 0.001404`, `cos(Aurora-R1, wsp_s4) = 0.001858`, `cos(Aurora-R1, wsp_s6) = 0.0`).

No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y de razonamiento con control de esfuerzo mediante `chat_template_kwargs={"reasoning_effort": ...}` (valores `"none"` y `0.2` documentados).
- Razonamiento multi-paso y matemáticas: la model card reporta 91/100 en la suite `agent100` con `eff=0.2`.
- Tool calling y function calling: incluye el tensor `wsp_s4_tool_router` y plantilla Jinja (`--jinja`) para ejecución de herramientas.
- Comportamiento agéntico: `wsp_s5_handoff_gate` y `wsp_s6_term_action` gestionan transiciones y cierre natural de tareas (100 % de cierre natural reportado en `agent100`).
- Dominio financiero y de trading cuantitativo: adaptador Aurora-R1 especializado, con 85 % (17/20) en la suite `TRADE_20` y 5/5 en `TRADE_STRATEGY` y `TRADE_QUANT_RISK`.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Agentes de trading algorítmico en producción: el modelo integra el router de herramientas y el adaptador financiero en un solo GGUF, de modo que un pipeline que genere órdenes, calcule métricas de riesgo y ejecute llamadas a API puede desplegarse con `llama-server` sin gestionar LoRAs adicionales, a unos 49 tok/s con `reasoning_effort: "none"`.
- Evaluación de estrategias cuantitativas: con 5/5 en `TRADE_STRATEGY` y 5/5 en `TRADE_QUANT_RISK` en las pruebas del autor, es adecuado para generar y revisar hipótesis de estrategia, calcular drawdown compuesto y validar reglas de gestión de riesgo en modo de bajo esfuerzo de razonamiento.
- Automatización de informes financieros multi-paso: con `reasoning_effort: 0.2` y 91/100 en `agent100`, puede encadenar consultas a fuentes de datos, cálculos intermedios y redacción final en una ventana de 8 KiB de contexto configurada en el ejemplo de despliegue.
- Asistente de operaciones en GPU de consumo: al caber en 11,6 GiB cargados y 11,9 GiB de pico en una RTX 4070 Ti con `--n-cpu-moe 4`, permite prototipar agentes financieros en estaciones de trabajo sin GPU de datacenter.
- Integración en pipelines CI/CD de validación de señales: el soporte de tool calling y la plantilla Jinja permiten invocar funciones de backtest o comprobaciones de riesgo desde el propio modelo, con latencia baja en modo `reasoning_effort: "none"`.
- Chat de soporte técnico sobre mercados y productos financieros: la combinación de razonamiento multi-turno y conocimiento del adaptador Aurora-R1 lo hace apto para responder consultas sobre instrumentos, comisiones y métricas de riesgo, siempre con validación humana.
- Enrutado de tareas dentro de un sistema multi-agente: el tensor `wsp_s4_tool_router` y la puerta `wsp_s5_handoff_gate` permiten decidir cuándo delegar a otra herramienta o agente, útil como planificador ligero en arquitecturas de orquestación.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no verificados de forma independiente):

| Configuracion | TRADE_20 raw | TRADE_20 cleaned | TRADE_STRATEGY | TRADE_QUANT_RISK | tok/s medio |
|---|---|---|---|---|---|
| arm_A_wsp_only (WSP 0,65/0,80) | 14/20 (70,0 %) | 15/20 (75,0 %) | 3/5 | 4/5 → 5/5 | 47,17 |
| arm_B_wsp_aurora10 (+Aurora-R1 1,0) | 16/20 (80,0 %) | 17/20 (85,0 %) | 4/5 | 4/5 → 5/5 | 33,96 |
| arm_C_wsp_aurora075 (+Aurora-R1 0,75) | 16/20 (80,0 %) | 17/20 (85,0 %) | 2/5 | 4/5 → 5/5 | 25,96 |
| arm_D_wsp_aurora10_s456 (+Aurora-R1 1,0 + s4/s5/s6 0,5) | 17/20 (85,0 %) | 18/20 (90,0 %) | 5/5 | 4/5 → 5/5 | 26,63 |
| Standalone Baked GGUF (este modelo) | 16/20 (80,0 %) | 17/20 (85,0 %) | 4/5 | 4/5 → 5/5 | 49,06 |

Otros resultados reportados:

| Suite | Resultado |
|---|---|
| agent100 (eff=0,2) | 91/100 (91,0 %): holdout 28/30, established 63/70, cut_mid_think 0, cierre natural 100 % |
| Base Inkling-2-Mini en agent100 | 89/100 |
| Baked WSP en agent100 | 90/100 |
| Paridad de logit top-1 (0 LoRAs vs 4 LoRAs arm_D) | 3/3 con `|Δtop1_lp| = 0.0` |
| VRAM cargado / pico (RTX 4070 Ti, `--n-cpu-moe 4`) | 11.636 MiB / 11.914 MiB |

## Requisitos de hardware

- VRAM estimada: 11.636 MiB cargados y 11.914 MiB de pico con `--n-cpu-moe 4` en una GPU de 12 GiB (medido por el autor en RTX 4070 Ti).
- GPU recomendadas: RTX 4070 Ti (12 GiB) como mínimo verificado; cualquier GPU de 12 GiB o superior debería funcionar. En GPUs de 16-24 GiB se puede reducir `--n-cpu-moe` para descargar más capas MoE en GPU.
- Cabe en GPU de consumo: sí, en 12 GiB con `--n-cpu-moe 4` y cuantización de caché KV a `q8_0`.
- Opciones de despliegue: `llama-server` y `llama.cpp` (formato GGUF, `--jinja` para plantilla de chat). Otros motores GGUF no están documentados en la model card.
- Latencia y throughput estimados: 49,06 tok/s en TRADE_20 con `reasoning_effort: "none"`; 46,5 tok/s de decodificación en servidor en agent100 con `reasoning_effort: 0.2`.
- Comando de despliegue de referencia: `llama-server -m ./gguf/Inkling-2-Mini-Aurora-Quant-Trading-WSP-UD-IQ3_XXS.gguf -ngl 99 --n-cpu-moe 4 -c 8192 -ctk q8_0 -ctv q8_0 --jinja --fit off --host 127.0.0.1 --port 8096`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TRADE_20 cleaned | agent100 | Licencia | Formato |
|---|---|---|---|---|---|---|
| Este modelo (standalone baked) | ~26,07 B | no disponible | 17/20 (85,0 %) | 91/100 | apache-2.0 | GGUF UD-IQ3_XXS |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | 89/100 | apache-2.0 | no disponible |
| Baked WSP sin Aurora-R1 | no disponible | no disponible | 15/20 (75,0 %) | 90/100 | apache-2.0 | GGUF |
| arm_D (4 LoRAs en runtime) | no disponible | no disponible | 18/20 (90,0 %) | no disponible | apache-2.0 | GGUF + LoRAs |

La comparativa se limita a las variantes documentadas por el autor. No se dispone de datos de modelos externos de la misma categoría (MoE con transformer en bucle especializado en finanzas) en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor en la model card y no se han verificado de forma independiente; las cifras de `TRADE_20` y `agent100` proceden de suites propias.
- El modelo está especializado en trading cuantitativo y finanzas; su comportamiento fuera de ese dominio no está documentado y puede degradarse frente al modelo base.
- No hay información sobre sesgos, idiomas soportados ni composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de alucinación en contextos financieros.
- El contexto máximo no está documentado; el ejemplo de despliegue fija `-c 8192`, por lo que ventanas mayores no están validadas.
- La cuantización UD-IQ3_XXS introduce pérdida de precisión frente a pesos completos; la model card solo verifica paridad de logit top-1 en 3 sondas concretas.
- Aunque la licencia es apache-2.0, el uso en producción financiera exige validación humana: los resultados de trading generados por un modelo de lenguaje no constituyen asesoramiento financiero y pueden contener errores.
- La fusión modifica 6 routers MoE en F32 y 120 tensores en Q8_0; cualquier re-cuantización posterior del GGUF puede alterar el comportamiento verificado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en producción.
- Requiere `--n-cpu-moe 4` para caber en 12 GiB, lo que descarga capas MoE a CPU y puede aumentar la latencia en prompts largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jstarks/Inkling-2-Mini-Aurora-Quant-Trading-Weight-Space-Programming
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador LoRA de trading: https://huggingface.co/austin-starks/Aurora-R1
- GGUF base cuantizado: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- GGUF WSP del mismo autor: https://huggingface.co/jstarks/Inkling-2-Mini-Weight-Space-Programming
