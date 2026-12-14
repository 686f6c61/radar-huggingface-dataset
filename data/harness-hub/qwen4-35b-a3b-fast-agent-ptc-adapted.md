# harness-hub/Qwen4-35B-A3B-fast-agent-ptc-adapted

## Resumen

Qwen4-35B-A3B-fast-agent-ptc-adapted es un adaptador LoRA de rango 32 publicado por el usuario harness-hub sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con 35 mil millones de parametros totales y 3 mil millones activos por token. El adaptador se entrena mediante async GRPO bajo el arnes de agentes fast-agent-ptc (fast-agent-mcp 0.10.81) y se forma como una media exacta en el espacio de pesos al 50/50 de dos checkpoints (0.5·ΔW_140 + 0.5·ΔW_160), truncada mediante SVD a r=32 conservando el 99,9998% de la energia y con un coseno entre ambos deltas de 0,9701.

El objetivo declarado es reducir el consumo de tokens de salida en tareas de agente de terminal (Terminal-Bench 2.1) sin degradar la precision. Sin embargo, la propia model card desaconseja explicitamente su uso con fast-agent en cualquier escenario: el adaptador reduce los tokens entre un 15% y un 20% pero pierde 3,0 puntos porcentuales de precision en esfuerzo bajo y 5,4 puntos en alto, y en esfuerzo xhigh solo iguala al modelo base sin adaptador (+0,2 pp) consumiendo mas tokens (31,9k frente a 20,6k) y mas tiempo de reloj (1.005 s frente a 803 s) que el base sin modificar en esfuerzo alto.

Se trata, por tanto, de una publicacion de transparencia experimental y comparacion, no de un artefacto recomendado para produccion. El interes tecnico reside en la metodologia de model soup sobre adaptadores LoRA entrenados con GRPO asincrono y en la evaluacion pareada con bootstraps sobre Terminal-Bench 2.1, no en una mejora de capacidad del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | no disponible (adaptador de rango 32 sobre q_proj, k_proj, v_proj, o_proj) |
| Parametros activos | no disponible (el base MoE activa 3B por token, segun el identificador A3B) |
| Longitud de contexto | 262.144 tokens (configuracion de evaluacion y servicio) |
| Tipos de cuantizacion | no disponible (el adaptador se sirve en precision del base; no se documentan cuantizaciones GGUF del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado a las proyecciones q_proj, k_proj, v_proj y o_proj del modelo base Qwen4-35B-A3B. El entrenamiento se realizo con TRL mediante GRPO asincrono (async-grpo) bajo el arnes fast-agent-ptc en su version fast-agent-mcp 0.10.81, es decir, con el modo de llamada a herramientas propio de ese arnes. El resultado final no es un unico checkpoint sino una media en el espacio de pesos de dos checkpoints (140 y 160), promediados al 50/50 sobre los deltas y truncados de nuevo a rango 32 mediante SVD, reteniendo el 99,9998% de la energia. El coseno de 0,9701 entre ambos deltas indica que los dos checkpoints estaban muy proximos en el espacio de pesos, lo que hace viable la media sin colapso.

La innovacion metodologica es doble: por un lado, el uso de GRPO asincrono para entrenar comportamiento de agente sobre un arnes concreto (fast-agent-ptc), y por otro, la tecnica de model soup aplicada a adaptadores LoRA con truncado SVD posterior para volver al rango original. La evaluacion se realizo sobre Terminal-Bench 2.1 (89 tareas, commit 3e235dff) con OpenEnv Harbor, limite de 100 pasos por agente, timeout de agente de 14.400 s, contexto de 262.144 tokens, salida maxima de 65.536 tokens, temperatura 1,0 y tres repeticiones independientes por nivel de esfuerzo de razonamiento. Se reportan intervalos de confianza mediante bootstraps pareados de 10.000 remuestreos sobre el avg@3 por tarea.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (esfuerzos low, high y xhigh mediante reasoning_effort).
- Ejecucion de tareas de agente de terminal: el adaptador se entreno especificamente sobre Terminal-Bench 2.1, que requiere interaccion con shell, edicion de ficheros y ejecucion de comandos.
- Llamada a herramientas en modo PTC (programmatic tool calling) bajo fast-agent-mcp 0.10.81, con parser de tool calls qwen3_xml y parser de razonamiento qwen3 en vLLM.
- Ejecucion de codigo en sandbox (exec_sandbox de Monty): la model card reporta tasas de rechazo estatico por typecheck/sintaxis del 1,52% (high) y 1,65% (xhigh) sobre las llamadas realizadas.
- Capacidades multilingues: no disponible (no se documentan en la informacion proporcionada).
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Investigacion sobre model soup en adaptadores LoRA: el adaptador sirve como artefacto reproducible para estudiar el promediado de checkpoints GRPO con truncado SVD y su efecto sobre la precision y el consumo de tokens en tareas de agente.
- Comparacion controlada de arneses de agente: permite medir el efecto del modo PTC (programmatic tool calling) frente al modo sin PTC sobre el mismo modelo base, con datos pareados y bootstraps publicados.
- Analisis de eficiencia tokenizada en agentes de terminal: util para estudiar la relacion entre esfuerzo de razonamiento, tokens de salida y tiempo de reloj en tareas de Terminal-Bench, dado que el adaptador reduce tokens un 15-20% a costa de precision.
- Estudio de tasas de error en ejecucion de codigo en sandbox: los datos de rechazo estatico y fallo en tiempo de ejecucion por nivel de esfuerzo permiten calibrar sistemas de validacion previa en pipelines de agentes.
- Base para experimentos de destilacion de comportamiento agente: el adaptador puede servir como punto de partida para entrenamientos posteriores que corrijan la perdida de precision documentada.
- Reproduccion de evaluaciones de Terminal-Bench 2.1: el adaptador y sus resultados publicados permiten replicar el setup de evaluacion (Harbor, 100 pasos, 256k de contexto) para validar infraestructura propia.
- No se recomienda su uso en produccion con fast-agent segun la propia model card; para cualquier despliegue real debe usarse el modelo base Qwen/Qwen4-35B-A3B sin adaptador.

## Benchmarks y rendimiento

Resultados en Terminal-Bench 2.1 (89 tareas, 3 repeticiones por celda, fast-agent-mcp 0.10.81). Se comparan el modelo base en modo PTC y el adaptador soup-140-160 en modo PTC.

| Esfuerzo | Politica | pass^3 (raw / excl. QEMU) | avg@3 (raw / excl. QEMU) | pass@3 (raw / excl. QEMU) | Delta avg@3 (IC 95%) | Tokens resueltos | Tiempo resuelto |
|---|---|---:|---:|---:|---:|---:|---:|
| low | Base (ptc) | 58,4% / 59,8% | 74,9% / 76,6% | 89,9% / 92,0% | — | 24,5k | 873 s |
| low | Adaptador (soup) | 56,2% / 57,5% | 71,9% / 73,6% | 84,3% / 86,2% | -3,0 pp [-8,2, +2,2] | 19,9k (0,81x) | 814 s |
| high | Base (ptc) | 60,7% / 62,1% | 76,2% / 78,0% | 88,8% / 90,8% | — | 20,6k | 803 s |
| high | Adaptador (soup) | 55,1% / 56,3% | 70,8% / 72,4% | 84,3% / 86,2% | -5,4 pp [-11,2, +0,0] | 17,6k (0,85x) | 661 s |
| xhigh | Base (ptc) | 62,9% / 64,4% | 76,4% / 78,2% | 86,5% / 88,5% | — | 39,9k | 1.208 s |
| xhigh | Adaptador (soup) | 66,3% / 67,8% | 76,6% / 78,4% | 84,3% / 86,2% | +0,2 pp [-5,1, +5,2] | 31,9k (0,80x) | 1.005 s |

Referencia del base en modo sin PTC bajo el mismo regimen de 100 pasos:

| Esfuerzo | pass^3 (raw / excl. QEMU) | avg@3 (raw / excl. QEMU) | Delta avg@3 (ptc - sin ptc, IC 95%) | Tokens resueltos | Tiempo resuelto |
|---|---:|---:|---:|---:|---:|
| low | 54,5% / 55,8% | 70,1% / 71,7% | +5,7 pp [+0,4, +11,4] | 25,4k | 890 s |
| high | 52,8% / 54,0% | 72,7% / 74,3% | +3,6 pp [-2,1, +9,4] | 23,7k | 859 s |
| xhigh | 56,2% / 57,5% | 69,3% / 70,9% | +7,1 pp [+1,5, +13,1] | 42,5k | 1.116 s |

Sondas de checkpoint individuales (esfuerzo high, 1x89):

| Checkpoint | Raw (N/89) | Excl. QEMU (N/87) | Tokens resueltos | Tiempo resuelto |
|---|---:|---:|---:|---:|
| checkpoint-100 | 75,3% (67/89) | 77,0% (67/87) | 19,6k | 929 s |
| checkpoint-160 | 66,3% (59/89) | 67,8% (59/87) | 18,1k | 699 s |
| soup-140-160 (rep1) | 74,2% (66/89) | 75,9% (66/87) | 18,9k | 743 s |

Tasas de error en exec_sandbox (trayectorias ATIF):

| Ejecucion | Llamadas exec_sandbox | Rechazos estaticos | Trials con rechazo estatico | Fallo en tiempo de ejecucion | Trials con cualquier error |
|---|---:|---:|---:|---:|---:|
| Base high-rep3 (n=89) | 3.058 | 61 (1,99%) | 33/89 (37,1%) | 81 (2,65%) | 59/89 (66,3%) |
| Adaptador high-rep1 (n=88) | 2.894 | 44 (1,52%) | 24/88 (27,3%) | 77 (2,66%) | 41/88 (46,6%) |
| Base xhigh-rep3 (n=82) | 3.490 | 74 (2,12%) | 48/82 (58,5%) | 72 (2,06%) | 65/82 (79,3%) |
| Adaptador xhigh-rep1 (n=89) | 4.067 | 67 (1,65%) | 37/89 (41,6%) | 79 (1,94%) | 54/89 (60,7%) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada para el adaptador; el modelo base es un MoE de 35B totales y 3B activos, por lo que los requisitos dependen de la precision y del backend de servicio.
- GPU recomendadas: no disponible en la informacion proporcionada. El unico backend documentado es vLLM con soporte LoRA habilitado.
- Cabe en GPU consumer: no disponible; no se documenta en la model card.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules`, `--enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3 --max-model-len 262144` y `--default-chat-template-kwargs '{"enable_thinking": true, "reasoning_effort": "high"}'`. Tambien se menciona llama.cpp como backend de servicio, aunque sin detalle de configuracion.
- Latencia y throughput: los tiempos de reloj por tarea resuelta en Terminal-Bench 2.1 son 814 s (low), 661 s (high) y 1.005 s (xhigh) para el adaptador, frente a 873 s, 803 s y 1.208 s del base en modo PTC. El adaptador consume entre 17,6k y 31,9k tokens resueltos segun esfuerzo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Terminal-Bench 2.1 (avg@3, high) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Qwen4-35B-A3B (base, PTC) | 35B totales / 3B activos | 262.144 | 76,2% (raw) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-fast-agent-ptc-adapted (este) | LoRA r=32 sobre 35B/3B | 262.144 | 70,8% (raw) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base, sin PTC) | 35B totales / 3B activos | 262.144 | 72,7% (raw) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada; la comparativa se limita a las variantes del propio modelo base evaluadas en la model card.

## Limitaciones y advertencias

- La model card declara explicitamente que el adaptador no se recomienda para uso con fast-agent en ningun escenario; se publica solo por transparencia experimental y comparacion.
- Regresion de precision documentada: -3,0 pp en esfuerzo low y -5,4 pp en esfuerzo high frente al base en modo PTC; en xhigh solo iguala al base (+0,2 pp) con intervalos de confianza que incluyen el cero.
- En esfuerzo xhigh el adaptador consume mas tokens (31,9k frente a 20,6k) y mas tiempo de reloj (1.005 s frente a 803 s) que el base sin adaptador en esfuerzo high, por lo que la reduccion de tokens no se traduce en ahorro global en ese regimen.
- El adaptador esta entrenado y evaluado exclusivamente bajo fast-agent-ptc (fast-agent-mcp 0.10.81); su comportamiento fuera de ese arnes no esta caracterizado.
- Las evaluaciones excluyen dos tareas (qemu-startup y qemu-alpine-ssh) cuyos verificadores upstream de Debian Bullseye fallan con 404 Not Found; los resultados "excl. QEMU" se reportan sobre 87 tareas en lugar de 89.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; aplican los riesgos generales del modelo base Qwen4-35B-A3B.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingue del adaptador.
- Licencia Apache 2.0, que permite uso comercial, pero la recomendacion explicita del autor es no desplegarlo en produccion con fast-agent.
- El repositorio ocupa 0,0 GB, coherente con un adaptador LoRA de rango 32 sobre cuatro proyecciones; requiere descargar el modelo base completo para su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harness-hub/Qwen4-35B-A3B-fast-agent-ptc-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Harness (plataforma AI para SDLC): https://www.harness.io/
- Harness, productos: https://www.harness.io/products/platform
- Databricks, que es un AI agent harness: https://www.databricks.com/blog/ai-harness
- Maketime, definicion de agent harness: https://www.maketime.fr/articles/agent-harness-infrastructure-ia-2026
- fast-agent-mcp (version 0.10.81 referenciada): no disponible como enlace en la informacion proporcionada
- Terminal-Bench 2.1 (harborframework/terminal-bench-2.1, commit 3e235dff): no disponible como enlace en la informacion proporcionada
