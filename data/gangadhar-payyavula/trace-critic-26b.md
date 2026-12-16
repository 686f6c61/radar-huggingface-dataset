# gangadhar-payyavula/trace-critic-26b

## Resumen

Trace Critic 26B es un adaptador LoRA PEFT de 284 MiB (297,4 MB) en BF16 desarrollado por gangadhar-payyavula sobre el modelo base `google/gemma-4-26B-A4B-it`. Su propósito es evaluar trayectorias de agentes: lee una traza de agente y responde hasta 20 preguntas independientes de un solo token (tipo `Yes`/`No` o `A..P`) en un único forward pass, puntuando cada una de ellas.

El adaptador se entrenó con el framework Halo (v1.3.0) para la competición White Circle Halo, en la categoría `ft-gemma`. Utiliza un prefijo de evidencia de 6.144 tokens dentro de un presupuesto de 8.192 tokens y una taxonomía congelada de 249 tareas (1 de resultado, 9 cabezas de hook principales, 32 grupos padre, 32 cabezas de elección y 175 hojas). El modelo está pensado para ejecutarse en vLLM 0.32.0 sin capas de inferencia personalizadas.

Su relevancia actual radica en que aborda un problema específico y creciente: la evaluación automática y fiable de trazas de agentes en entornos de producción. En lugar de depender de APIs externas de modelos frontera, ofrece un evaluador local, ligero (adaptador de 284 MiB sobre un MoE de 4B parámetros activos) y con métricas de calibración documentadas (AUROC, Brier, márgenes únicos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA PEFT sobre transformer MoE (Gemma 4 26B-A4B); 25 capas locales de ventana deslizante W=1024 y 5 capas globales de atención completa |
| Parametros totales | 26B en el modelo base; adaptador LoRA de 284 MiB (r=64, alpha=128) |
| Parametros activos | 4B (modelo base MoE) |
| Longitud de contexto | 8.192 tokens de presupuesto; prefijo de evidencia de 6.144 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA, `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `google/gemma-4-26B-A4B-it`, un modelo MoE con 4B parámetros activos que combina 25 capas locales de atención con ventana deslizante de 1.024 posiciones lógicas y 5 capas globales de atención completa. El diseño de prefijo "evidence-last" coloca la evidencia en los primeros 6.144 tokens y las preguntas de verificación al final, de modo que las capas locales atienden a las 1.024 posiciones finales (incluidas las preguntas) mientras las globales mantienen acceso a todo el prefijo. En un solo forward pass se añaden hasta M ≤ 20 preguntas independientes de un token sobre la taxonomía congelada v1.4.3.

El entrenamiento por etapas incluyó: Stage-1 con fusión QR-SVD r=64 (checkpoints 600/750/900); Stage-2 con merges de múltiples semillas (2 y 3 semillas, 14k pasos); y Stage-3 con continuación KL-anclada (`ref_kl=0.05`, `lr=8e-6`, decaimiento WSD, `seed=3107`) sobre 32.000 filas balanceadas, fusionando los pasos 300/400/500 con pesos 0,25/0,35/0,40 mediante QR-SVD r=64. Se aplicaron mejoras de entrenamiento como FlexAttention de 2 intervalos compilado, matmul global recortado, empaquetado multi-traza (`pack_max_tokens=16384`) y `lm_head` en fp32 sin copia. Para corregir la deriva de logits en vLLM stock (el softcap `30·tanh(x/30)` de Gemma 4 colapsaba los márgenes en 21 bins), se añadieron una penalización de centrado de logits de opción (`option_z_loss_weight=0.0008–0.001`), una pérdida de ranking por pares y una pérdida Brier, lo que llevó de 21 a 446 márgenes únicos.

## Capacidades

- Evaluación de trayectorias de agentes: puntúa hasta 20 preguntas de un solo token (`Yes`/`No` o `A..P`) en un único forward pass.
- Clasificación de resultados y verificación de decisiones sobre una taxonomía de 249 tareas (1 outcome, 9 cabezas de hook, 32 grupos padre, 32 cabezas de elección, 175 hojas).
- Generación de texto conversacional (pipeline `text-generation`).
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: el modelo está diseñado para *evaluar* trazas de agentes, no para actuar como agente.
- Capacidades multilingües: no disponible.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.
- Visión y audio: no disponible.

## Casos de uso

- Evaluación automática de trazas de agentes en producción: el modelo lee una traza completa (hasta 6.144 tokens de prefijo) y responde en una sola pasada hasta 20 preguntas de verificación, lo que permite puntuar decisiones intermedias y resultados finales sin llamadas a APIs externas.
- Filtrado de datos de entrenamiento para agentes: dado un conjunto de trayectorias, el evaluador clasifica cada una según la taxonomía de 249 tareas y descarta las de baja calidad antes de reutilizarlas en fine-tuning.
- Monitorización de calidad en pipelines de CI/CD: integrado en vLLM 0.32.0 sin capas personalizadas, puede ejecutarse como servicio local que puntúa trazas generadas por agentes de código y dispara alertas cuando el AUROC o las puntuaciones caen por debajo de umbrales.
- Comparación de políticas de agentes: al evaluar trazas de dos políticas distintas con las mismas preguntas de la taxonomía, se obtiene una señal cuantitativa (márgenes, Brier) para seleccionar la mejor política.
- Detección de fallos en cadenas de razonamiento multi-paso: las preguntas de elección (`A..P`) sobre cabezas de hook permiten localizar en qué paso concreto la trayectoria se desvía del comportamiento esperado.
- Investigación en evaluación de agentes: el adaptador y su taxonomía congelada sirven como línea base reproducible para comparar nuevos métodos de evaluación de trayectorias, con splits de validación y test documentados (`val_union1269`, `test512_v3`, `test512_v6`, `fresh_s3`, `test_stop1024`).
- Despliegue en hardware limitado: al ser un adaptador de 284 MiB sobre un MoE de 4B activos, puede servirse en GPUs de gama profesional (el autor reporta 6.426 tok/s en 2× A6000 con vLLM stock), lo que lo hace viable en entornos con presupuesto de cómputo restringido.

## Benchmarks y rendimiento

Resultados de AUROC de outcome en splits held-out (datos parciales de la model card):

| Split | Runner | n | Base 26B | Stage-1 `w2a_svd_679` | Trace Critic 26B | vs Stage-1 |
|---|---|---:|---:|---:|---:|---|
| `test512_v3` | `eval.sh` (1× RTX 6000 PRO, 3 reps, 12,8 min) | 512 | 0,6953 ± 0,0164 | no disponible (dato truncado) | no disponible (dato truncado) | no disponible |

Datos adicionales reportados en la model card:

| Métrica | Valor |
|---|---|
| `val_union1269` (Stage-2 → Stage-3) | 0,8124 → 0,8311 (+1,87 pp) |
| `val_union1269` 7-domain macro | 0,8021 |
| Brier de `v3-soup345` | 0,1568 (vs 0,1593 del candidato alternativo) |
| Paridad HF vs vLLM stock | 0,8598 vs 0,8610 (0 imputados) |
| Márgenes únicos | 21 → 446 (0,06% empates) |
| `test512_v6` vs Stage-1 | +1,01 pp |
| `fresh.py` vs Stage-1 | +1,21 pp |
| `test_stop1024` vs Stage-1 | +0,24 pp |
| `general_check.py` vs base | −3/60 |
| Throughput de entrenamiento | 11,0k → 16,3–17,0k tok/s (1× B200) |
| Throughput Stage-1 | 35,3k tok/s (B200) |
| Throughput de serving | 6.426 tok/s (2× A6000, vLLM stock) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 284 MiB en BF16 y debe sumarse al modelo base `gemma-4-26B-A4B-it` (26B totales, 4B activos).
- GPU recomendadas: el autor reporta entrenamiento en 1× B200 y serving en 2× A6000; evaluación en 1× RTX 6000 PRO.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; con cuantización del modelo base podría ser viable en GPUs de gama alta, pero no hay datos confirmados.
- Opciones de despliegue: vLLM 0.32.0 (stock, sin capas personalizadas); el autor menciona paridad verificada entre Hugging Face y vLLM stock. Otras opciones (llama.cpp, Ollama, TGI) no están documentadas.
- Latencia y throughput: 6.426 tok/s en 2× A6000 con vLLM stock; 35,3k tok/s en Stage-1 con B200 (entrenamiento).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trace Critic 26B (adaptador LoRA) | 26B totales / 4B activos (base) | 8.192 tokens | AUROC 0,8311 en `val_union1269` | apache-2.0 | Hugging Face (PEFT) |
| Base `google/gemma-4-26B-A4B-it` | 26B totales / 4B activos | no disponible | AUROC 0,6953 en `test512_v3` | no disponible | Hugging Face |
| Stage-1 `w2a_svd_679` (mismo autor) | 26B totales / 4B activos (base) | 8.192 tokens | Estadísticamente empatado con Trace Critic 26B en `test512_v3` y `fresh_s3` | apache-2.0 | Hugging Face |
| APIs frontera zero-shot (baselines) | no disponible | no disponible | Publicados en `trace-critic-eval-baselines` (16 JSONLs) | no disponible | Hugging Face Datasets |

No se dispone de datos de otros modelos comparables de la misma categoría (evaluadores de trazas de agentes) en la información proporcionada.

## Limitaciones y advertencias

- El adaptador depende completamente del modelo base `google/gemma-4-26B-A4B-it`; no es un modelo autónomo y requiere cargar el base junto con el LoRA.
- El contexto está limitado a un presupuesto de 8.192 tokens, con 6.144 tokens reservados para el prefijo de evidencia; trazas más largas deben truncarse o resumirse.
- Las respuestas están restringidas a preguntas de un solo token (`Yes`/`No` o `A..P`) sobre una taxonomía congelada de 249 tareas; no es un modelo generativo generalista.
- El rendimiento en `general_check.py` es ligeramente inferior al base (−3/60), lo que sugiere una posible regresión en capacidades generales tras el ajuste.
- Los datos de benchmarks en `test512_v3` están truncados en la información disponible; no se pueden verificar los valores finales de ese split.
- No hay información sobre sesgos, riesgos de alucinación en idiomas distintos del inglés ni comportamiento multilingüe.
- La licencia apache-2.0 aplica al adaptador; las condiciones de uso del modelo base `gemma-4-26B-A4B-it` deben verificarse por separado.
- El modelo está orientado a evaluación de trazas; usarlo como generador conversacional general no está validado.
- La verificación de paridad se realizó con vLLM 0.32.0 stock; versiones distintas pueden alterar los márgenes de logits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gangadhar-payyavula/trace-critic-26b
- Dataset principal: https://huggingface.co/datasets/gangadhar-payyavula/trace-critic-data
- Trayectorias de agentes redactadas: https://huggingface.co/datasets/gangadhar-payyavula/trace-critic-trajectories
- Baselines zero-shot de APIs frontera: https://huggingface.co/datasets/gangadhar-payyavula/trace-critic-eval-baselines
- Informe interactivo: https://agent-trace-critic.lovable.app
- Framework Halo: https://github.com/whitecircle/halo
- Fork de código (rama `submit`): https://github.com/gangadhar-p/halo/tree/submit
