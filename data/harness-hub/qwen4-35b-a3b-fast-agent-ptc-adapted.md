# harness-hub/Qwen4-35B-A3B-fast-agent-ptc-adapted

## Resumen

Qwen4-35B-A3B-fast-agent-ptc-adapted es un adaptador LoRA de rango 32 publicado por el usuario harness-hub sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (la nomenclatura A3B asi lo indica). El adaptador se entrena mediante async GRPO sobre tareas de terminal y agentes, con el objetivo declarado de reducir el consumo de tokens de salida del modelo base cuando opera con el harness fast-agent-ptc (fast-agent-mcp 0.10.81).

El adaptador se forma como una media exacta en el espacio de pesos 50/50 de dos checkpoints (0.5·ΔW_140 + 0.5·ΔW_160), truncada de nuevo a rango 32 mediante SVD, reteniendo el 99,9998 % de la energia y con un coseno entre ambos deltas de 0,9701. Afecta unicamente a las proyecciones q_proj, k_proj, v_proj y o_proj. La model card advierte explicitamente de que el adaptador no se recomienda para uso con fast-agent en ningun escenario: reduce tokens entre un 15 % y un 20 %, pero degrada la precision en los niveles de esfuerzo bajo (-3,0 pp) y alto (-5,4 pp), y en xhigh solo iguala al base (+0,2 pp) con mayor coste en tokens y tiempo.

Por tanto, se trata de un artefacto experimental publicado por transparencia y comparacion, no de un modelo listo para produccion. Su interes es metodologico: documenta con detalle el efecto de un ajuste fino con GRPO asincrono sobre la eficiencia de tokens de un agente de terminal, con intervalos de confianza por bootstrap y desgloses por nivel de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); el adaptador es LoRA de rango 32 sobre q_proj, k_proj, v_proj, o_proj |
| Parametros totales | 35.000 millones (modelo base); el adaptador es un LoRA r=32, alpha=64, tamano de repo 0,0 GB |
| Parametros activos | ~3.000 millones (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | 262.144 tokens (256k) en la evaluacion; contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con async GRPO sobre el dataset harness-hub/UltraTerminal@bcf97958 (data/hard.jsonl, 917 tareas admisibles), usando 2 GPU H200 y 160 pasos guardados en 24 horas. La configuracion es reasoning_effort=high, TOKEN_BUDGET=32768, MAX_OUTPUT_TOKENS=16384, LR=2e-5, NUM_GENERATIONS=8, GRAD_ACCUM=16, LoRA r=32, alpha=64 sobre q/k/v/o. El reward shaping combina correccion binaria del verificador, un peso de eficiencia de herramientas tool_efficiency_weight=0.02 y una penalizacion por rechazos del exec_sandbox de Monty (-min(0.25, 0.08·n) en resueltas, -min(0.15, 0.05·n) en fallidas).

La innovacion destacable es el model soup: los checkpoints 140 y 160 se promedian exactamente en el espacio de pesos (50/50), se truncan a r=32 por SVD y se valida que retienen el 99,9998 % de la energia, con coseno entre deltas de 0,9701. La correccion in-distribution pasa de 0,394 (pasos 1-20) a 0,518 (121-140) y 0,521 (141-160). El entrenamiento se realiza bajo el harness fast-agent-ptc con fast-agent-mcp 0.10.81.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a tareas de terminal y agentes.
- Ejecucion de comandos en sandbox (Monty exec_sandbox) con verificacion estatica y en tiempo de ejecucion.
- Uso de herramientas (tool calling) dentro del harness fast-agent-ptc; el adaptador modula la eficiencia de llamadas, no la capacidad base.
- Razonamiento con niveles de esfuerzo configurables (low, high, xhigh) heredados del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre eficiencia de tokens en agentes: comparar el adaptador con el base bajo el mismo harness para medir el trade-off entre tokens de salida y precision en Terminal-Bench 2.1.
- Analisis de model soups en LoRA: replicar el promedio 50/50 de checkpoints con truncado SVD y estudiar la retencion de energia y el coseno entre deltas.
- Estudio de reward shaping con penalizaciones de sandbox: evaluar como el termino de rechazo de exec_sandbox afecta a las tasas de error estatico (1,52 % vs 1,99 % del base en high).
- Benchmarking de harnesses de agentes: usar el adaptador como punto de comparacion controlado frente al base con fast-agent-ptc y fast-agent sin PTC.
- Reproduccion de experimentos de GRPO asincrono: el detalle de hiperparametros y dataset permite reproducir el entrenamiento en 2×H200 en 24 horas.
- Docencia y divulgacion: ejemplo documentado de como un ajuste fino puede reducir tokens sin mejorar la precision, util para formar criterio sobre metricas de eficiencia.

## Benchmarks y rendimiento

Resultados en Terminal-Bench 2.1 (89 tareas, 3 repeticiones por celda, fast-agent-mcp 0.10.81, contexto 256k, salida maxima 64k, temperatura 1.0):

| Esfuerzo | Politica | avg@3 (raw / excl. QEMU) | Delta avg@3 (IC 95 %) | Tokens resueltos | Tiempo resuelto |
|---|---|---:|---:|---:|---:|
| low | Base (ptc) | 74,9 % / 76,6 % | — | 24,5k | 873 s |
| low | Adaptador (soup) | 71,9 % / 73,6 % | -3,0 pp [-8,2, +2,2] | 19,9k (0,81×) | 814 s |
| high | Base (ptc) | 76,2 % / 78,0 % | — | 20,6k | 803 s |
| high | Adaptador (soup) | 70,8 % / 72,4 % | -5,4 pp [-11,2, +0,0] | 17,6k (0,85×) | 661 s |
| xhigh | Base (ptc) | 76,4 % / 78,2 % | — | 39,9k | 1.208 s |
| xhigh | Adaptador (soup) | 76,6 % / 78,4 % | +0,2 pp [-5,1, +5,2] | 31,9k (0,80×) | 1.005 s |

Referencia del base con fast-agent sin PTC (mismo regimen de 100 pasos): avg@3 de 70,1 % (low), 72,7 % (high) y 69,3 % (xhigh), frente a los cuales el PTC aporta +5,7 pp, +3,6 pp y +7,1 pp respectivamente.

Sondas de checkpoint unico en high (1×89): checkpoint-100 75,3 % (67/89), checkpoint-160 66,3 % (59/89), soup-140-160 rep1 74,2 % (66/89).

Tasas de error de exec_sandbox (trayectorias ATIF): el adaptador en high-rep1 registra 1,52 % de rechazos estaticos y 46,6 % de trials con algun error, frente a 1,99 % y 66,3 % del base high-rep3.

## Requisitos de hardware

- El modelo base tiene 35.000 millones de parametros totales y ~3.000 millones activos, por lo que la VRAM depende sobre todo de los pesos totales y del contexto (256k en evaluacion).
- Entrenamiento del adaptador: 2× H200, 160 pasos en 24 horas, con TOKEN_BUDGET=32768 y MAX_OUTPUT_TOKENS=16384.
- Inferencia: no se especifican requisitos de VRAM ni GPU recomendadas en la informacion proporcionada.
- Despliegue: compatible con PEFT (libreria declarada); opciones como vLLM, llama.cpp, Ollama o TGI no se detallan en la informacion disponible.
- Latencia y throughput: solo se reportan tiempos de resolucion por tarea en Terminal-Bench (661-1.005 s para el adaptador segun esfuerzo), no throughput de inferencia general.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Terminal-Bench 2.1 (high) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Qwen4-35B-A3B (base, fast-agent-ptc) | 35B totales / ~3B activos | 256k | 76,2 % avg@3 | Apache 2.0 (base) | Hugging Face |
| Qwen4-35B-A3B + soup-140-160 (este adaptador) | 35B totales / ~3B activos + LoRA r=32 | 256k | 70,8 % avg@3 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base, fast-agent sin PTC) | 35B totales / ~3B activos | 256k | 72,7 % avg@3 | Apache 2.0 (base) | Hugging Face |

No se dispone de comparaciones con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card desaconseja explicitamente su uso con fast-agent en cualquier escenario; se publica solo por transparencia experimental.
- Degrada la precision en low (-3,0 pp) y high (-5,4 pp) y solo iguala al base en xhigh (+0,2 pp) con mayor coste de tokens (31,9k vs 20,6k en high) y tiempo (1.005 s vs 803 s).
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la advertencia del autor desaconsejan produccion.
- El adaptador solo modifica las proyecciones de atencion (q/k/v/o); no altera MLP ni embeddings.
- La evaluacion se limita a Terminal-Bench 2.1 y al harness fast-agent-ptc; la generalizacion a otros entornos no esta validada.
- Dos tareas QEMU (qemu-startup, qemu-alpine-ssh) fallan por 404 en los verificadores Debian Bullseye, por lo que se reportan metricas con y sin ellas.

## Enlaces

- Hugging Face: https://huggingface.co/harness-hub/Qwen4-35B-A3B-fast-agent-ptc-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Harness (plataforma): https://www.harness.io/
- Blog de Databricks sobre harness de agentes: https://www.databricks.com/blog/ai-harness
