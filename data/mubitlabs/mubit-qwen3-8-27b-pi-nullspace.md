# MubitLabs/Mubit-Qwen3.8-27B-pi-Nullspace

## Resumen

Mubit-Qwen3.8-27B-pi-Nullspace es un adaptador LoRA de rango 32 (318,8 MB, 256 sitios de inyección) publicado por MubitLabs sobre el modelo base Qwen/Qwen3.8-27B, orientado a tareas de agentes autónomos ejecutados dentro del harness `pi`. No es un modelo completo, sino un artefacto PEFT que se sirve junto al modelo base; su pipeline declarado es image-text-to-text y su licencia Apache 2.0.

El adaptador se entrenó con proyección de espacio nulo ROM de bajo rango calibrada (k=8, gamma=0,05), Online Self-OPD y un pulido RL protegido con CISPO/GDPO, todo ello con `trust_remote_code=False`. La propuesta técnica central es evitar el colapso observado en SWE-bench Pro del adaptador de referencia `harness-hub/Qwen3.8-27B-pi-adapted` (22,7 %) manteniendo un rendimiento competitivo en Terminal-Bench 2.1 con modo thinking activado (67,4 %).

Es relevante ahora porque propone una alternativa de bajo coste de almacenamiento (0,3 GB frente a adaptadores RL mucho mayores) para especializar un modelo de 27B en tareas de terminal y resolución de bugs, con una auditoría de deriva que reporta 0,0 puntos de variación en MMLU y una KL fuera de dominio 3,42 veces menor que el adaptador de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.8-27B; rango r=32, lora_alpha=64 |
| Parametros totales | No disponible para el adaptador; el modelo base es de 27B (dato nominal del nombre, no confirmado en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | 131.072 tokens (ventana usada en las evaluaciones; configurada con `--max-model-len 131072`) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en BF16; la cuantización dependería del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA, 512 tensores, 318,8 MB en BF16) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 con `lora_alpha=64` inyectado en 256 sitios de `model.language_model.layers` (512 tensores en total). El entrenamiento combina proyección de espacio nulo ROM calibrada (k=8, gamma=0,05) con un warm-start de 28 pasos sobre 251 trayectorias ganadoras verificadas de `pi` (mezcla 80 % sin thinking / 20 % con thinking, ancla KL de 0,15), seguido de Online Self-OPD y un pulido RL protegido con CISPO/GDPO. La fuga del espacio nulo medida en FP64 es de 1,76e-16 de error de Frobenius máximo.

Los datasets declarados son `harness-hub/scale800-harbor`, `harness-hub/termgrade-train-harbor` y `harness-hub/UltraTerminal`. El autor declara cero solapamiento con Terminal-Bench 2.1, SWE-bench Pro hard-51 y el panel de desarrollo reservado. El SHA-256 del artefacto es `845d93f4d2dcf1af8dcd02e0e6c6549baab349989a7988196e89a79d178141a8`. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de los nombres citados.

## Capacidades

- Generación de texto y razonamiento en modo thinking y no-thinking (el chat template de Qwen3.8 activa thinking por defecto; se desactiva con `enable_thinking: false`).
- Ejecución de tareas de agente en terminal: resolución de bugs, edición de ficheros y ejecución de comandos dentro del harness `pi`.
- Soporte de tool calling y function calling vía el parser `qwen3_xml` en vLLM, con auto-selección de herramienta (`--enable-auto-tool-choice`).
- Razonamiento multi-paso en entornos de terminal con presupuesto de hasta 100 pasos por tarea.
- Capacidad image-text-to-text declarada en el pipeline del repositorio (heredada del modelo base; no se detalla el alcance multimodal del adaptador).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatibilidad con decodificación con prefix caching y `mamba-cache-mode align` en vLLM.

## Casos de uso

- Resolución automática de bugs en repositorios: el adaptador está ajustado para el harness `pi` y obtiene 61,9 % en SWE-bench Pro hard-51 con thinking desactivado, por lo que es adecuado para pipelines que localizan y corrigen fallos en tests existentes dentro de un bucle de agente.
- Automatización de tareas de terminal de larga duración: con 131.072 tokens de contexto y thinking activado alcanza 67,4 % en Terminal-Bench 2.1, lo que lo hace apto para sesiones de shell con múltiples pasos y estado persistente.
- Integración en CI/CD como agente de reparación: se sirve con vLLM (`--enable-lora --max-lora-rank 32`) y se expone como endpoint compatible con OpenAI, de modo que un job de CI puede invocar el modelo para diagnosticar fallos de test y proponer parches.
- Asistente de desarrollo conectado a `pi`: basta registrar el endpoint en `~/.pi/agent/models.json` con `api: openai-completions` y el ID `qwen3.8-mubit-pi` para ejecutar prompts de depuración desde la CLI.
- Despliegue económico sobre un modelo base compartido: al ser un LoRA de 318,8 MB, permite servir varias especializaciones sobre la misma instancia de Qwen3.8-27B sin duplicar pesos, reduciendo huella de almacenamiento y VRAM frente a checkpoints completos.
- Evaluación de agentes con bajo riesgo de deriva: la auditoría reporta 0,0 puntos de cambio en MMLU (80,5 %) y KL fuera de dominio 3,42 veces menor que el adaptador de referencia, lo que lo hace adecuado para entornos donde no se quiere degradar el comportamiento general del modelo base.
- Investigación en métodos de proyección de espacio nulo: el artefacto y su configuración (k=8, gamma=0,05, fuga 1,76e-16) sirven como referencia reproducible para estudiar adaptadores de bajo rango con control de deriva.

## Benchmarks y rendimiento

Resultados publicados por el autor con `pi 1.10.0` sin modificar, sobre Harbor en Runpod 2x B200, 1 intento por tarea, presupuesto de 100 pasos, contexto de 131.072, temperatura 0,8 y 8.192 tokens máximos de salida en ejecuciones sin thinking.

| Benchmark y modo | Comparación | Evaluadas | Baseline | Mubit Nullspace | Diferencia (puntos) | Nuevas resueltas / perdidas | p (sign test) |
|---|---|---:|---:|---:|---|---|---:|
| SWE-bench Pro (hard 51), thinking off | vs. Base W0 | 42 | 54,8 % (23/42) | 61,9 % (26/42) | +7,1 +/- 19,1 | 10 / 7 | 0,6291 |
| Terminal-Bench 2.1, thinking on | vs. HF pi-adapted (nothink) | 49 | 51,0 % (25/49) | 67,4 % (33/49) | +16,3 +/- 10,4 | 8 / 0 | 0,0078 |
| Terminal-Bench 2.1, thinking on | vs. Base W0 (nothink) | 49 | 44,9 % (22/49) | 67,4 % (33/49) | +22,5 +/- 13,0 | 12 / 1 | 0,0034 |
| SWE-bench Pro (hard 51), thinking on | vs. Base W0 (nothink) | 29 | 55,2 % (16/29) | 55,2 % (16/29) | +0,0 +/- 13,5 | 2 / 2 | 1,0000 |
| Terminal-Bench 2.1, thinking off | vs. HF pi-adapted | 65 | 47,7 % (31/65) | 35,4 % (23/65) | -12,3 +/- 10,9 | 3 / 11 | 0,0574 |
| Terminal-Bench 2.1, thinking off | vs. Base W0 | 65 | 41,5 % (27/65) | 35,4 % (23/65) | -6,2 +/- 10,3 | 4 / 8 | 0,3877 |

Auditoría de deriva frente a Qwen3.8-27B congelado (MMLU n=200, GSM8K-MC n=100, 64 anclas fuera de dominio):

| Brazo | Rango / sitios | MMLU (delta) | GSM8K-MC (delta) | KL forward media (nats) | KL reverse media (nats) |
|---|---|---:|---:|---:|---:|
| Base congelado W0 | - | 80,5 % | 55,0 % | 0,000000 | 0,000000 |
| harness-hub/Qwen3.8-27B-pi-adapted | r=32, 256 sitios | 80,5 % (0,0) | 54,0 % (-1,0) | 0,002318 | 0,002373 |
| Mubit Qwen3.8 pi Nullspace | r=32, 256 sitios | 80,5 % (0,0) | 54,0 % (-1,0) | 0,000679 (3,42x menor) | 0,000679 (3,49x menor) |

## Requisitos de hardware

- El adaptador pesa 318,8 MB en BF16; la VRAM real la determina el modelo base Qwen3.8-27B, cuyo tamaño exacto de pesos no se detalla en la información disponible.
- Las evaluaciones del autor se ejecutaron en Runpod con 2x B200, lo que indica que el despliegue de referencia asume GPUs de centro de datos de gama alta.
- No se proporcionan estimaciones de VRAM ni de cuantización para GPUs de consumo (RTX 4090 y similares); no disponible.
- Despliegue recomendado con vLLM: `--enable-lora --max-lora-rank 32 --lora-modules qwen3.8-mubit-pi=MubitLabs/Mubit-Qwen3.8-27B-pi-Nullspace --language-model-only --enable-prefix-caching --mamba-cache-mode align --enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3 --max-model-len 131072`.
- No se documentan opciones de despliegue con llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles. El único dato operativo es el presupuesto de 100 pasos por tarea, 131.072 tokens de contexto y 8.192 tokens máximos de salida en modo sin thinking.

## Comparativa con modelos similares

| Modelo | Tipo | Rango / sitios | Contexto | SWE-bench Pro hard-51 (thinking off) | Terminal-Bench 2.1 (thinking on) | Licencia |
|---|---|---|---:|---:|---:|---|
| Mubit-Qwen3.8-27B-pi-Nullspace | LoRA PEFT | r=32, 256 sitios | 131.072 | 61,9 % (26/42) | 67,4 % (33/49) | Apache 2.0 |
| harness-hub/Qwen3.8-27B-pi-adapted | LoRA PEFT (RL pesado, 1.919 grupos) | r=32, 256 sitios | No disponible | 22,7 % (10/44); 36,4 % con techo diagnóstico de 32k | 51,0 % (25/49) | No disponible |
| Qwen/Qwen3.8-27B (base W0) | Modelo completo | - | 131.072 (usado en las evaluaciones) | 54,8 % (23/42) | 44,9 % (22/49) | No disponible en la ficha |

## Limitaciones y advertencias

- Requiere el modelo base Qwen/Qwen3.8-27B; no es un checkpoint autónomo y no puede servirse por sí solo.
- Caída clara en Terminal-Bench 2.1 con thinking desactivado: 35,4 % frente a 47,7 % del adaptador de referencia (-12,3 puntos, p=0,0574). Para tareas cortas de terminal sin thinking, el adaptador de referencia sigue siendo mejor.
- En SWE-bench Pro con thinking activado no mejora al base (55,2 % frente a 55,2 %, p=1,0000); el beneficio se concentra en modo sin thinking.
- En SWE-bench Pro con thinking desactivado la mejora de +7,1 puntos tiene un intervalo de confianza amplio (+/-19,1) y no es estadísticamente significativa (p=0,6291).
- GSM8K-MC baja 1,0 punto respecto al base congelado (54,0 % frente a 55,0 %).
- Las evaluaciones son de un solo intento por tarea y con tamaños de muestra reducidos (29 a 65 tareas según el brazo), lo que limita la generalización de las cifras.
- Riesgo de alucinación no evaluado en la información disponible.
- Idiomas soportados no disponibles; no hay garantía documentada de comportamiento multilingüe.
- Sesgos conocidos: no disponibles.
- Aunque la licencia del adaptador es Apache 2.0, el uso comercial está condicionado por la licencia y los términos del modelo base Qwen3.8-27B, que no se detallan en la ficha.
- El adaptador está ajustado específicamente al harness `pi` versión 1.10.0; el rendimiento fuera de ese harness no está documentado.
- El pipeline declarado es image-text-to-text, pero no se documenta ninguna capacidad multimodal específica del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen3.8-27B-pi-Nullspace
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Harness pi: https://github.com/earendil-works/pi
- Adaptador de referencia: harness-hub/Qwen3.8-27B-pi-adapted (referenciado en la model card; sin URL directa en la información disponible)
- Datasets: harness-hub/scale800-harbor, harness-hub/termgrade-train-harbor, harness-hub/UltraTerminal (referenciados en la model card; sin URL directa en la información disponible)
- Writeup técnico completo: la model card incluye un marcador `<BLOG_URL>` sin URL resuelta; no disponible
