# aferrarelli/K2-Horizon-3.7B-Calib-AB

## Resumen

K2-Horizon-3.7B-Calib-AB es un ajuste fino posterior al entrenamiento (post-training) del modelo base IFM/K2-Horizon-3.7B, desarrollado por el usuario aferrarelli y publicado bajo licencia Apache 2.0. El modelo parte del checkpoint original de MBZUAI y aplica una combinación de dos LoRA entrenadas de forma independiente y fusionadas en FP32 sobre pesos en BF16 puro, dando como resultado un total de 5.058.255.360 parámetros reales en safetensors. Su objetivo declarado es doble: reducir las alucinaciones confiadas en preguntas factuales y mejorar el comportamiento agéntico multi-turno en entornos tipo SaaS.

La primera fase aplica calibración on-policy mediante DPO sobre rollouts del propio modelo (447 pares de preferencia y 335 pares de reparación), con anclaje NLL. La segunda fase destila trayectorias multi-turno de AutomationBench procedentes de modelos profesor de Thinking Machines, con ponderación diferencial entre tokens de razonamiento (etiquetas think) y tokens de acción, enmascaramiento de turnos con error 4xx y una repetición del 15% de QA del modelo original. El resultado es un modelo orientado a agentes y tool-use, con 65.536 tokens de contexto máximo en servicio.

La relevancia de esta ficha radica en que documenta un caso de post-training modular sobre un modelo pequeño (3.7B nominales, 5.06B reales) con evaluaciones selladas en BF16 puro sobre A100 40GB. El autor reporta mejoras medibles en AutomationBench y en QA factual ordinario, además de una reducción drástica de la verbosidad en tareas agénticas (4,1K frente a 19,1K tokens de salida). No obstante, el modelo tiene cero descargas y un solo like en el momento de la consulta, por lo que debe tratarse como un artefacto de investigación más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia K2-Horizon, `k2_horizon` en transformers con `trust_remote_code`) |
| Parametros totales | 5.058.255.360 (dato real de safetensors; el nombre comercial indica 3.7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (`max_model_len=65536` en la configuración de servicio recomendada) |
| Tipos de cuantizacion | no disponible explícitamente; el autor recomienda servir en BF16 puro y advierte contra `--kv-cache-dtype fp8` sin calibrar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (licencia original de MBZUAI preservada literalmente) |
| Formato de pesos | safetensors (36 shards, `model-00001-of-00036.safetensors` a `model-00036-of-00036.safetensors`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base IFM/K2-Horizon-3.7B, un transformer decoder-only con soporte nativo de razonamiento (etiquetas think) y tool calling, que requiere `trust_remote_code` en transformers. El ajuste se realiza mediante dos LoRA independientes entrenadas y fusionadas en FP32 con la fórmula `W_final = W_Stock + 0.75 * dW_Calib_R2 + 0.75 * dW_Calib_Repair + 1.0 * dW_AB_v1_ep2`. Se modifican 252 matrices lineales, mientras que `embed_tokens` y `lm_head` permanecen intactos, verificado mediante SHA-256 en `merge_manifest.json`.

La fase 1 (Calibración DPO on-policy) usa exclusivamente rollouts zero-leak del propio K2: 447 pares de preferencia emparejados por longitud y 335 pares de reparación quirúrgica, con anclaje NLL `c_only`, para eliminar alucinaciones confiadas sin degradar el QA factual ordinario. La fase 2 (destilación modular de AutomationBench) entrena sobre 160 trayectorias multi-turno SaaS con licencia Apache 2.0 generadas por `thinkingmachines/Inkling-2-Mini` e `Inkling-2-Small`, filtradas con `aa_score == 1.0` estricto y cero violaciones de guardarraíles. Se aplica ponderación diferencial de 0.35 para tokens de razonamiento (etiquetas think) frente a 1.0 para tokens de acción, enmascaramiento de turnos con error 4xx y un 15% efectivo de repetición de QA del modelo original. El resultado es un modelo que prioriza respuestas concisas y accionables sobre cadenas de pensamiento largas.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 65.536 tokens.
- Razonamiento explícito mediante etiquetas think, con parser dedicado (`--reasoning-parser k2_horizon`).
- Tool calling y function calling nativo (`--enable-auto-tool-choice`, `--tool-call-parser k2_horizon`).
- Comportamiento agéntico multi-paso orientado a tareas SaaS y automatización de flujos.
- Calibración anti-alucinación: el autor reporta una reducción de respuestas incorrectas confiadas en QA factual (Omni300 strict: 79,75% NH frente a 57,03% del stock).
- No disparo de herramientas ante consultas irrelevantes (`irrelevance20`: 20/20, sin regresiones).
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Automatización de flujos SaaS multi-turno: el modelo puede encadenar llamadas a herramientas en entornos tipo AutomationBench, con 22/120 ejecuciones estrictas correctas y cero paradas por longitud, lo que lo hace adecuado para pipelines de agentes donde la verbosidad es un coste.
- Agentes de atención al cliente con tool calling: la ventana de 65.536 tokens permite mantener historiales largos y decidir cuándo invocar una herramienta, con un comportamiento calibrado para no disparar herramientas ante consultas irrelevantes (20/20 en `irrelevance20`).
- QA factual con control de alucinaciones: la fase de calibración DPO reduce las respuestas incorrectas confiadas (de 33 a 22 respuestas incorrectas en `plain[100:200]`), útil en asistentes documentales donde una respuesta "no sé" es preferible a una invención.
- Orquestación de agentes con razonamiento acotado: la ponderación diferencial de tokens think (0.35 frente a 1.0 en acciones) produce salidas más concisas (4,7× menos tokens en AutomationBench), lo que abarata el coste por tarea en producción.
- Integración en pipelines de CI/CD para tareas de automatización de repositorios: el soporte de tool calling y el parser dedicado permiten conectarlo a vLLM con `--enable-auto-tool-choice` y definir herramientas de sistema de ficheros o de ejecución de comandos.
- Investigación en post-training modular: la receta documentada (LoRA fusionadas en FP32, DPO on-policy, destilación con enmascaramiento de errores) sirve como plantilla reproducible para ajustar modelos pequeños con presupuesto limitado en una sola A100 40GB.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0 con procedencia documentada (MBZUAI y Thinking Machines), puede integrarse en productos comerciales sin restricciones de copyleft.

## Benchmarks y rendimiento

Evaluaciones selladas en BF16 puro sobre A100 40GB, `kv_cache_dtype=None`, `max_model_len=65536`, 720 rollouts sin errores HTTP. Se comparan el modelo stock, la fase 1 (`REP_0.75`) y el modelo final.

| Benchmark | Stock IFM/K2-Horizon-3.7B | REP_0.75 (fase 1) | K2-Horizon-3.7B-Calib-AB | Delta pareado vs stock |
|---|---:|---:|---:|---|
| Omni300 × 2 seeds, AA (`empty=NA`) | 12,33% acc / 61,79% NH / 4,323 | 6,83% / 86,23% NH / 4,995 | 7,83% / 86,98% NH / 5,132 | +0,809 (IC 95% [+0,511, +1,106], P=1,0000) |
| Omni300 × 2 seeds, strict (`empty=I`) | 57,03% NH / 4,085 | 76,39% NH / 4,503 | 79,75% NH / 4,771 | +0,686 (IC 95% [+0,381, +0,986], P=1,0000) |
| ab_fresh_60 × 2 seeds (AutomationBench) | 0,2443 (8/60 strict, 14 len stops, 19,1K tok) | 0,2862 (9/60, 7 len stops, 16,7K tok) | 0,3846 (22/120 strict, 0/120 len stops, 4,1K tok) | +0,1403 (IC 95% [+0,0552, +0,2288], P=0,9994) |
| plain[100:200] (QA factual) | 59,0% (33 I / 5 NA) | 62,0% (21 I / 12 NA) | 60,0% (22 I / 15 NA) | +1,0 pp |
| irrelevance20 (tool non-trigger) | 20/20 | 20/20 | 20/20 | 0 regresiones |
| 40-Trace Coding KL vs stock | 0,0000 | 0,0037 | 0,01348 fwd / 0,01526 rev | PASS (≤ 0,02) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 10,1 GB solo para pesos (5,06B × 2 bytes), más caché KV y overhead de serving; con 65.536 tokens de contexto el consumo real puede superar los 20-30 GB según el lote y la longitud efectiva.
- GPU recomendadas: A100 40GB (configuración usada por el autor para las evaluaciones), H100, L40S. En consumer, una RTX 4090 (24 GB) puede alojar los pesos en BF16 con contexto moderado, pero probablemente no a 65.536 tokens sin cuantización.
- Cabe en GPU consumer: sí en RTX 4090/3090 para pesos BF16 con contexto reducido; en GPUs de 16 GB requeriría cuantización (no documentada por el autor).
- Opciones de despliegue: vLLM es la vía recomendada y documentada (`vllm serve ... --trust-remote-code --dtype bfloat16 --max-model-len 65536 --reasoning-parser k2_horizon --enable-auto-tool-choice --tool-call-parser k2_horizon`). Otros backends (llama.cpp, Ollama, TGI) no están documentados ni se proporcionan GGUF.
- Advertencia de serving: no activar `--kv-cache-dtype fp8` sin calibrar, ya que el autor reporta una degradación de 10 puntos porcentuales en QA factual del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-3.7B-Calib-AB | 5,06B | 65.536 | Agentes, tool-use, calibración anti-alucinación | Apache 2.0 | Hugging Face (0 descargas) |
| IFM/K2-Horizon-3.7B (stock) | 3,7B nominales | no disponible | Base conversacional con razonamiento | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Profesor de trayectorias agénticas | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Small | no disponible | no disponible | Profesor de trayectorias agénticas | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo tiene cero descargas y un solo like en el momento de la consulta: no hay validación independiente de los resultados reportados por el autor.
- Los benchmarks son autoinformados y se ejecutan sobre un conjunto sellado propio (`Omni300`, `ab_fresh_60`, `plain[100:200]`, `irrelevance20`), no sobre suites estándar como MMLU, HumanEval o GSM8K.
- Riesgo de alucinación: aunque la calibración reduce respuestas incorrectas confiadas, el modelo sigue produciendo un 22% de respuestas incorrectas en QA factual (`plain[100:200]`) y un 7,83% de acierto en Omni300 AA.
- Idiomas soportados no documentados: no se garantiza un comportamiento multilingüe adecuado fuera del inglés.
- La cuantización no está documentada ni validada; el autor solo recomienda BF16 puro y advierte contra FP8 en la caché KV sin calibrar.
- El contexto de 65.536 tokens requiere hardware significativo; en consumer puede no ser alcanzable sin cuantización, que a su vez no está validada.
- Requiere `trust_remote_code` y un parser de razonamiento y de tool calling específicos (`k2_horizon`), lo que limita la portabilidad a backends distintos de vLLM.
- Licencia Apache 2.0 permisiva para uso comercial, pero la procedencia de las trayectorias de destilación (Thinking Machines) debe verificarse por el usuario final.
- El nombre comercial "3.7B" no coincide con los 5,06B reales de safetensors; conviene dimensionar el hardware según el dato real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aferrarelli/K2-Horizon-3.7B-Calib-AB
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Profesor de trayectorias: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Profesor de trayectorias: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
