# aferrarelli/K2-Horizon-3.7B-Calib-AB

## Resumen

K2-Horizon-3.7B-Calib-AB es un ajuste fino por post-entrenamiento del modelo base IFM/K2-Horizon-3.7B, desarrollado por el autor independiente aferrarelli sobre la arquitectura K2-Horizon de MBZUAI. El modelo parte de un transformer de 5.058.255.360 parametros reales (etiquetado comercialmente como 3.7B) y aplica dos fases de post-entrenamiento mediante LoRA en BF16 puro, fusionadas en FP32 sobre los pesos originales. El objetivo declarado es doble: reducir las alucinaciones confiadas del modelo base en QA factual y mejorar el comportamiento agéntico multi-turno con tool calling en entornos SaaS.

La primera fase aplica DPO on-policy de calibracion sobre rollouts del propio K2 (447 pares de preferencia con longitud emparejada y 335 pares de reparacion quirurgica), mientras que la segunda fase destila trayectorias multi-turno de AutomationBench generadas por los modelos profesor Inkling-2-Mini e Inkling-2-Small. El resultado es un modelo con licencia Apache 2.0 que mantiene el rendimiento en QA factual ordinario (60,0% en `plain[100:200]`) mientras mejora sustancialmente las metricas de abstención y de ejecucion de tareas agénticas.

Es relevante ahora porque demuestra una via reproducible y modular de post-entrenamiento sobre un modelo base abierto: dos LoRA independientes, fusionadas con pesos explicitos (0,75 / 0,75 / 1,0), con evaluacion sellada en BF16 puro y manifiesto de hashes SHA-256 para verificar que solo se modificaron 252 matrices lineales (embed_tokens y lm_head intactos). La model card advierte explicitamente de no usar KV cache en FP8, que degrada el QA factual del modelo base en 10 puntos porcentuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer K2-Horizon (arquitectura custom, requiere `trust_remote_code`) |
| Parametros totales | 5.058.255.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (`max_model_len=65536` en la configuracion de serving recomendada) |
| Tipos de cuantizacion | no disponible (la model card recomienda servir en BF16 puro; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (36 shards, `model-00001-of-00036.safetensors` a `model-00036-of-00036.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia K2-Horizon, con codigo custom (`k2_horizon`) y un parser de razonamiento propio (`--reasoning-parser k2_horizon`) que separa el bloque de pensamiento (etiquetas think con prefijo `ifm`) de la accion. El post-entrenamiento se compone de dos LoRA entrenadas de forma independiente y fusionadas en FP32 segun la formula `W_final = W_Stock + 0.75 * dW_Calib_R2 + 0.75 * dW_Calib_Repair + 1.0 * dW_AB_v1_ep2`. Solo se modifican 252 matrices lineales; `embed_tokens` y `lm_head` quedan sin cambios, verificados por SHA-256 en `merge_manifest.json`.

La fase 1 (calibracion DPO on-policy) usa exclusivamente rollouts del propio K2 sin fuga de datos: 447 pares de preferencia con longitud emparejada y 335 pares de reparacion quirurgica, con un ancla NLL `c_only`. La fase 2 (destilacion modular de AutomationBench) entrena sobre 160 trayectorias SaaS multi-turno de licencia Apache 2.0 generadas por Inkling-2-Mini e Inkling-2-Small, filtradas con `aa_score == 1.0` estricto y cero violaciones de guardarrail. Emplea ponderacion diferencial de tokens de pensamiento (0,35) frente a accion (1,0), enmascaramiento de turnos de error 4xx y un 15% de replay efectivo de QA del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de 65.536 tokens.
- Razonamiento explicito con modo de pensamiento (etiquetas think) separado de la accion mediante parser dedicado.
- Tool calling y function calling nativos, con `--enable-auto-tool-choice` y `--tool-call-parser k2_horizon`.
- Comportamiento agéntico multi-paso en entornos SaaS (trayectorias de AutomationBench).
- Abstención calibrada: capacidad mejorada de responder "no disponible" en lugar de alucinar (86,98% de no-alucinacion en Omni300 con `empty=NA`, frente a 61,79% del stock).
- No disparo de herramientas en consultas irrelevantes (20/20 en `irrelevance20`).
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 65.536 tokens de contexto y, gracias a la calibracion DPO, tiende a abstenerse ("no disponible") en lugar de inventar respuestas cuando la informacion no esta en el contexto, lo que reduce el riesgo de respuestas erroneas en produccion.
- Agentes de automatizacion SaaS: la fase 2 lo entrena especificamente sobre trayectorias multi-turno de AutomationBench con tool calling, por lo que es adecuado para orquestar acciones sobre APIs de terceros (creacion de tickets, consultas a CRM, envio de correos) con menos turnos de longitud y sin paradas por limite de longitud (0/120 en la evaluacion sellada).
- Asistentes con tool calling en pipelines de CI/CD: el soporte nativo de function calling y el parser `k2_horizon` permiten integrarlo en flujos donde el modelo debe decidir que herramienta invocar y con que argumentos, con enmascaramiento de errores 4xx aprendido durante el entrenamiento.
- Sistemas de QA documental con abstención: para dominios donde una respuesta incorrecta es costosa (legal, sanitario, financiero), la mejora de +25 puntos porcentuales en no-alucinacion estricta (79,75% frente a 57,03% del stock) lo hace mas adecuado que el modelo base para responder solo cuando hay evidencia.
- Razonamiento con trazas auditables: el modo de pensamiento separado (etiquetas think) permite registrar la cadena de razonamiento antes de la accion, util para auditoria y depuracion de agentes en produccion.
- Despliegue en infraestructura propia con vLLM: al ser Apache 2.0 y requerir solo BF16 en una A100 40GB con `max_model_len=65536`, encaja en entornos on-premise donde no se puede enviar datos a APIs externas.

## Benchmarks y rendimiento

Evaluacion sellada en A100 40GB, BF16 puro, `kv_cache_dtype=None`, `max_model_len=65536`, 720 rollouts sin errores HTTP.

| Benchmark | Stock IFM/K2-Horizon-3.7B | REP_0.75 (fase 1) | Calib-AB | Delta pareado vs stock |
|---|---:|---:|---:|---|
| Omni300 x2 seeds, AA (`empty=NA`) | 12,33% acc / 61,79% NH / 4,323 | 6,83% / 86,23% NH / 4,995 | 7,83% / 86,98% NH / 5,132 | +0,809 (IC95% [+0,511, +1,106], P=1,0000) |
| Omni300 x2 seeds, estricto (`empty=I`) | 57,03% NH / 4,085 | 76,39% NH / 4,503 | 79,75% NH / 4,771 | +0,686 (IC95% [+0,381, +0,986], P=1,0000) |
| ab_fresh_60 x2 seeds (AutomationBench) | 0,2443 (8/60 estricto, 14 paradas por longitud) | 0,2862 (9/60, 7 paradas) | 0,3846 (22/120, 0/120 paradas, 4,1K tokens de salida) | +0,1403 (IC95% [+0,0552, +0,2288], P=0,9994) |
| plain[100:200] (QA factual ordinario) | 59,0% (33 I / 5 NA) | 62,0% (21 I / 12 NA) | 60,0% (22 I / 15 NA) | +1,0 pp |
| irrelevance20 (no disparo de herramienta) | 20/20 | 20/20 | 20/20 | 0 regresiones |
| KL de codificacion en 40 trazas vs stock | 0,0000 | 0,0037 | 0,01348 fwd / 0,01526 rev | PASS (<= 0,02) |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 10,1 GB solo para pesos (5,058B parametros x 2 bytes); con KV cache a 65.536 tokens el consumo total sube de forma significativa, por lo que la evaluacion se realizo en A100 40GB.
- GPU recomendadas: A100 40GB (configuracion usada en la evaluacion sellada), H100 para mayor throughput, L40S o A6000 para contextos mas cortos.
- GPU de consumo: los pesos en BF16 caben en una RTX 4090 (24 GB), pero la ventana completa de 65.536 tokens puede agotar la VRAM; con cuantizacion a 8 bits o 4 bits (no documentada oficialmente) cabria con contextos reducidos. No se publican pesos GGUF.
- Opciones de despliegue: vLLM es la via recomendada por el autor, con `--trust-remote-code --dtype bfloat16 --max-model-len 65536 --reasoning-parser k2_horizon --enable-auto-tool-choice --tool-call-parser k2_horizon`. No se documentan llama.cpp, Ollama ni TGI.
- Advertencia de serving: no habilitar `--kv-cache-dtype fp8`, que degrada el QA factual del modelo base en 10 puntos porcentuales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-3.7B-Calib-AB | 5,058B | 65.536 | Post-entrenamiento DPO + destilacion agentica | Apache 2.0 | Hugging Face (este repo) |
| IFM/K2-Horizon-3.7B (stock) | 5,058B | 65.536 (segun config de serving) | Modelo base sin calibrar | Apache 2.0 | Hugging Face (IFM) |
| Modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de terceros (MMLU, HumanEval, GSM8K) para establecer una comparativa cuantitativa con alternativas de la misma categoria. La unica comparacion disponible es contra el modelo base stock, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- El modelo base conserva sesgos no documentados; la model card no incluye analisis de sesgo.
- Riesgo de alucinacion residual: aunque la calibracion mejora la abstención (79,75% de no-alucinacion estricta frente a 57,03%), sigue habiendo un 20,25% de casos con alucinacion en Omni300 estricto.
- Precision agéntica limitada: en AutomationBench solo 22 de 120 rollouts fueron estrictos (18,3%), aunque sin paradas por longitud.
- Idiomas soportados no documentados; no se garantiza calidad fuera del ingles.
- Requiere `trust_remote_code=True` por arquitectura custom, lo que implica ejecutar codigo del repositorio.
- No usar KV cache en FP8: degrada el QA factual del modelo base en 10 pp segun la model card.
- La formula de fusion depende de pesos explicitos (0,75 / 0,75 / 1,0); cambios en estos coeficientes alteran el comportamiento calibrado.
- Licencia Apache 2.0 permite uso comercial, pero se debe preservar el archivo LICENSE original de MBZUAI y la atribucion a los profesores Inkling-2.
- El autor es independiente (aferrarelli), no MBZUAI; el soporte y mantenimiento no estan garantizados por la institucion original.
- Fecha de creacion del repo: 2026-12-09; solo 106 descargas y 1 like, lo que indica validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/aferrarelli/K2-Horizon-3.7B-Calib-AB
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Profesor Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Profesor Inkling-2-Small: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Repositorio vLLM (serving recomendado): https://github.com/vllm-project/vllm
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
