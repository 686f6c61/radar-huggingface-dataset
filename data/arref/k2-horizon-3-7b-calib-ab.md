# arref/K2-Horizon-3.7B-Calib-AB

## Resumen

`arref/K2-Horizon-3.7B-Calib-AB` es un ajuste fino posterior al entrenamiento (post-training) del modelo base `IFM/K2-Horizon-3.7B`, desarrollado por el usuario `arref`. Combina dos LoRA entrenadas de forma independiente y fusionadas en FP32 sobre los pesos originales en BF16: una fase de calibración DPO on-policy orientada a reducir alucinaciones confiadas, y una fase de destilación modular sobre trayectorias de automatización SaaS (AutomationBench). El objetivo declarado es mejorar la fiabilidad en tareas de agente y tool-use sin degradar el QA factual ordinario ni el rendimiento en código.

El modelo conserva la ventana de contexto nativa de 524.288 tokens del base y se distribuye con pesos safetensors (BF16) más un paquete verificado de GGUF en Q8_0, Q6_K y Q4_K_M, junto con presets para Ollama y `llama-server`. La licencia es Apache 2.0 tanto para el base (MBZUAI) como para el resultado fusionado.

Es relevante ahora porque ofrece un caso poco habitual de ficha con evaluación sellada y comparación pareada frente al modelo stock (intervalos de confianza bootstrap), además de cuantizaciones verificadas con pruebas de HumanEval, tool calling XML y NIAH a 32K, lo que facilita su despliegue en entornos de borde con menos de 8 GB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia `k2_horizon`, requiere `trust_remote_code`) |
| Parametros totales | 5.058.255.360 (según metadatos del Hub); el nombre comercial indica 3.7B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 524.288 tokens nativos; evaluación sellada a `max_model_len=65536` |
| Tipos de cuantizacion | BF16 (pesos fusionados), GGUF Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (36 shards, BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `IFM/K2-Horizon-3.7B` (rev `364e884e27fad049a325b9246902a28d25f2da11`), un transformer decoder-only con 524.288 tokens de contexto nativo. El ajuste se aplica como dos LoRA independientes entrenadas en BF16 puro y fusionadas en FP32 con la fórmula `W_final = W_Stock + 0.75 * dW_Calib_R2 + 0.75 * dW_Calib_Repair + 1.0 * dW_AB_v1_ep2`. Se modifican 252 matrices lineales en los 36 shards de safetensors; `embed_tokens` y `lm_head` permanecen sin cambios y se verifican mediante SHA-256 en `merge_manifest.json`.

La fase 1 (calibración DPO on-policy) se entrena exclusivamente con rollouts on-policy de K2 sin fuga de datos: 447 pares de preferencia emparejados por longitud y 335 pares de reparación quirúrgica, con ancla NLL `c_only`. La fase 2 (destilación AutomationBench) usa 160 trayectorias multi-turno de SaaS con licencia Apache 2.0 generadas por `thinkingmachines/Inkling-2-Mini` e `Inkling-2-Small`, filtradas con `aa_score == 1.0` y cero violaciones de guardarraíles, aplicando ponderación diferencial de las etiquetas think (`0.35`) frente a acción (`1.0`), enmascaramiento de turnos con error 4xx y un 15% de replay de QA stock. No se documenta el volumen total de tokens de preentrenamiento del base.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 524.288 tokens nativos).
- Razonamiento con modo thinking mediante etiquetas think diferenciadas y parser dedicado en vLLM (`--reasoning-parser k2_horizon`).
- Tool calling y function calling con parser nativo (`--tool-call-parser k2_horizon`, `--enable-auto-tool-choice`) y soporte de herramientas XML verificado en GGUF.
- Ejecución de agentes en escenarios de automatización SaaS (AutomationBench), con reducción drástica de paradas por longitud.
- Generación de código: 90,0% en HumanEval-40 con Q8_0 y 95,0% con Q6_K.
- Calibración de abstención: mejora la tasa de "no answer" correcta en preguntas sin respuesta (86,98% NH en Omni300 frente a 61,79% del stock).
- Capacidad multilingüe limitada al inglés según la model card.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Agentes de automatización de SaaS: el modelo está destilado sobre trayectorias multi-turno de AutomationBench y reduce las paradas por longitud a 0/120 con 4,1K tokens de salida, lo que abarata y acelera flujos de agente en producción.
- Asistentes con tool calling en local: los GGUF Q8_0 y Q4_K_M pasan las pruebas de herramientas XML y NIAH a 32K, por lo que se pueden desplegar con `llama-server --jinja` en estaciones de trabajo sin GPU dedicada.
- QA factual con abstención controlada: la fase de calibración DPO eleva la tasa de respuestas "no answer" correctas al 86,98% en Omni300, útil en dominios donde una alucinación confiada es más costosa que no responder.
- Generación de código en pipelines de CI/CD: con 90-95% en HumanEval-40 en cuantizaciones Q8_0/Q6_K y soporte de tool calling, puede integrarse en revisión automática o generación de parches con verificación posterior.
- Procesamiento de documentos largos: la ventana nativa de 524.288 tokens permite ingerir contratos, expedientes o bases de código completas en una sola pasada, aunque la evaluación sellada se limita a 65.536 tokens.
- Despliegue en portátiles de 8 GB: el GGUF Q4_K_M (2,94 GiB) con caché KV en q8_0 permite ejecutar el modelo en hardware de consumo con contexto de 32K.
- Servicio de inferencia con vLLM: el preset en BF16 puro con `max-model-len=65536` y parsers de razonamiento y herramientas encaja en un servidor A100 40GB para cargas de agente concurrentes.

## Benchmarks y rendimiento

Evaluación sellada en A100 40GB, BF16 puro, `kv_cache_dtype=None`, `max_model_len=65536`, 720 rollouts sin errores HTTP:

| Benchmark | Stock | REP_0.75 (fase 1) | Calib-AB | Delta pareado vs stock |
|---|---:|---:|---:|---|
| Omni300 x2 seeds, AA (`empty=NA`) | 12,33% acc / 61,79% NH / 4,323 | 6,83% / 86,23% NH / 4,995 | 7,83% / 86,98% NH / 5,132 | +0,809 (IC95% [+0,511, +1,106], P=1,0000) |
| Omni300 x2 seeds, estricto (`empty=I`) | 57,03% NH / 4,085 | 76,39% NH / 4,503 | 79,75% NH / 4,771 | +0,686 (IC95% [+0,381, +0,986], P=1,0000) |
| ab_fresh_60 x2 seeds (AutomationBench) | 0,2443 (8/60 estricto) | 0,2862 (9/60) | 0,3846 (22/120 estricto, 0/120 paradas por longitud) | +0,1403 (IC95% [+0,0552, +0,2288], P=0,9994) |
| plain[100:200] QA factual | 59,0% | 62,0% | 60,0% | +1,0 pp |
| irrelevance20 (no disparo de herramienta) | 20/20 | 20/20 | 20/20 | 0 regresiones |
| Coding KL vs stock (40 trazas) | 0,0000 | 0,0037 | 0,01348 fwd / 0,01526 rev | PASS (<= 0,02) |
| Briefcase-Lite (w1_t1, w1_t2) | 2/2 entregables (4/23 rúbrica) | — | 2/2 entregables (3/23 rúbrica, 2,7x más rápido) | Retención confirmada |

Rendimiento de las cuantizaciones GGUF:

| Cuantización | Tamano | HumanEval-40 | XML Tools | NIAH 32K greedy | Omni100 |
|---|---:|---:|---|---|---|
| Q8_0 (recomendada) | 5,02 GiB | 90,0% (36/40) | PASS | PASS | 82,35% AA NH / 15,0% acc (5,618 AA) |
| Q6_K | 3,88 GiB | 95,0% (38/40) | PASS | PASS | no disponible |
| Q4_K_M | 2,94 GiB | 82,5% (33/40) | PASS | PASS | no disponible |

## Requisitos de hardware

- Inferencia en BF16: los pesos completos (36 shards, repo de 22,8 GB) requieren aproximadamente 10-11 GB de VRAM solo para pesos, más caché KV; la evaluación oficial se hizo en A100 40GB con contexto de 65.536 tokens.
- GGUF Q8_0: 5,02 GiB de pesos; cabe en GPU de consumo de 8 GB con contexto moderado y en 12-16 GB con contexto largo.
- GGUF Q6_K: 3,88 GiB; adecuado para GPU de 6-8 GB.
- GGUF Q4_K_M: 2,94 GiB; el autor lo indica para portátiles de 8 GB de RAM con caché KV `q8_0` (`-ctk q8_0 -ctv q8_0`).
- GPU recomendadas: A100 40GB o H100 para BF16 con contexto completo; RTX 4090 (24 GB) para BF16 con contexto reducido o Q8_0 con contexto largo; RTX 3060/4060 (8-12 GB) para Q4_K_M o Q6_K.
- Opciones de despliegue: vLLM (BF16 puro, obligatorio evitar `--kv-cache-dtype fp8`), `llama-server` con `-ngl 999 -fa on -c 32768 --jinja`, Ollama mediante `edge/Modelfile`, y transformers con `trust_remote_code`.
- Latencia y throughput: no se publican cifras absolutas; el autor reporta que la variante Calib-AB completa Briefcase-Lite 2,7 veces más rápido que el stock y genera 4,7 veces menos tokens de salida en AutomationBench (4,1K frente a 19,1K).
- Advertencia de rendimiento: activar `--kv-cache-dtype fp8` sin calibrar degrada el QA factual de K2-Horizon en 10 puntos porcentuales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| `arref/K2-Horizon-3.7B-Calib-AB` | 5,06B (metadatos) | 524.288 | Apache 2.0 | Post-training DPO + destilación de agente | HF, GGUF, Ollama |
| `IFM/K2-Horizon-3.7B` (stock) | 3,7B nominal | 524.288 | Apache 2.0 | Base sin calibrar | HF |
| `thinkingmachines/Inkling-2-Mini` | no disponible | no disponible | Apache 2.0 | Profesor de trayectorias de agente | HF |
| `thinkingmachines/Inkling-2-Small` | no disponible | no disponible | Apache 2.0 | Profesor de trayectorias de agente | HF |

No se dispone de datos de benchmarks de los modelos Inkling en la información proporcionada, por lo que la comparación cuantitativa se limita al stock frente a las variantes calibradas.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Persisten alucinaciones: la tasa de acierto en Omni300 AA es del 7,83%, y la calibración prioriza la abstención (86,98% NH) sobre la respuesta correcta, lo que puede producir rechazos en preguntas que el modelo sí podría contestar.
- El QA factual ordinario mejora solo 1,0 pp frente al stock (60,0% frente a 59,0%), con un ligero aumento de respuestas "no answer" (15 frente a 5), por lo que no debe esperarse una mejora general de conocimiento.
- El contexto nativo es de 524.288 tokens, pero la evaluación sellada se limita a 65.536; el comportamiento más allá de esa longitud no está verificado.
- No usar `--kv-cache-dtype fp8` en vLLM: el autor documenta una pérdida de 10 pp en QA factual.
- Requiere `trust_remote_code` y código personalizado (`k2_horizon`), lo que implica revisar el código remoto antes de desplegar en producción.
- El número de parámetros de los metadatos del Hub (5,06B) no coincide con el tamaño nominal del nombre (3.7B); conviene verificar la configuración real antes de dimensionar hardware.
- El entrenamiento se basa en trayectorias sintéticas de un profesor (Inkling-2); los sesgos de ese profesor pueden transferirse al modelo destilado.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de copyright original de MBZUAI incluido en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arref/K2-Horizon-3.7B-Calib-AB
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Profesor de trayectorias (Mini): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Profesor de trayectorias (Small): https://huggingface.co/thinkingmachines/Inkling-2-Small
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
