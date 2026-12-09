# arref/K2-Horizon-3.7B-Calib-AB

## Resumen

K2-Horizon-3.7B-Calib-AB es un ajuste fino (post-entrenamiento) del modelo base IFM/K2-Horizon-3.7B, desarrollado por MBZUAI y publicado por el usuario arref bajo licencia Apache 2.0. El modelo parte de una arquitectura propietaria denominada k2_horizon (con código personalizado en transformers) y un total de 5.058.255.360 parámetros reales según los pesos safetensors, pese a la denominación comercial "3.7B". Está orientado a generación de texto conversacional, razonamiento con modo de pensamiento (etiquetas think) y uso de herramientas en entornos de agente.

La propuesta del autor consiste en un post-entrenamiento modular en dos fases sobre el modelo base congelado: una primera fase de calibración DPO on-policy para reducir alucinaciones confiadas sin degradar el QA factual ordinario, y una segunda fase de destilación de trayectorias multi-turno de automatización SaaS (AutomationBench) procedente de modelos profesor de Thinking Machines. Ambas actualizaciones se entrenaron como LoRA puro en BF16 y se fusionaron en FP32 con pesos escalados (0,75 y 1,0) sobre los pesos originales.

El resultado es relevante para quienes necesitan un modelo compacto con soporte de tool calling, parser de razonamiento dedicado y una ventana de contexto de 65.536 tokens, manteniendo licencia Apache 2.0 y pesos en safetensors compatibles con vLLM mediante trust_remote_code. El repositorio ocupa 10,1 GB y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | k2_horizon (transformers con código personalizado, custom_code) |
| Parametros totales | 5.058.255.360 (según safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (max_model_len en la configuración de servicio recomendada) |
| Tipos de cuantizacion | no disponible (el autor recomienda servir en BF16 puro; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (36 shards, model-00001-of-00036 a model-00036-of-00036) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura k2_horizon del base IFM/K2-Horizon-3.7B, que requiere código personalizado (trust_remote_code) y un parser de razonamiento específico (reasoning-parser k2_horizon) en vLLM. No se detalla en la información disponible si se trata de un transformer denso, MoE o híbrido; los 5.058 millones de parámetros reales sugieren un modelo denso de mayor tamaño del que sugiere el nombre comercial. El contexto máximo declarado en la configuración de servicio es de 65.536 tokens.

El post-entrenamiento se estructura en dos fases. La fase 1 (Calibración DPO on-policy, R2@0,75 + Repair@0,75) se entrenó exclusivamente con rollouts on-policy del propio K2 sin fuga de datos: 447 pares de preferencia emparejados por longitud y 335 pares de reparación quirúrgica, con un ancla NLL c_only, para eliminar alucinaciones confiadas sin dañar el QA factual. La fase 2 (LoRA-AB v1 ep2) destiló 160 trayectorias multi-turno SaaS de AutomationBench generadas por los profesores thinkingmachines/Inkling-2-Mini e Inkling-2-Small (Apache 2.0), con filtro estricto aa_score == 1.0 y cero violaciones de guardarraíles, ponderación diferencial de las etiquetas think (0,35) frente a acción (1,0), enmascaramiento de turnos de error 4xx y un 15% de replay efectivo de QA del modelo base. La fusión final combina W_Stock + 0,75·dW_Calib_R2 + 0,75·dW_Calib_Repair + 1,0·dW_AB_v1_ep2, modificando 252 matrices lineales; embed_tokens y lm_head permanecen intactos, verificado por SHA-256 en merge_manifest.json.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de 65.536 tokens.
- Razonamiento con modo de pensamiento explícito mediante etiquetas think, con parser dedicado en vLLM.
- Tool calling y function calling nativos (enable-auto-tool-choice y tool-call-parser k2_horizon).
- Ejecución de trayectorias de agente de varios pasos en entornos SaaS, entrenado específicamente sobre AutomationBench.
- No disparo de herramientas ante peticiones irrelevantes (evaluado en irrelevance20 con 20/20).
- Reducción de alucinaciones confiadas en QA factual (mejora de +0,809 en AA con empty=NA en Omni300).
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Automatización de tareas SaaS multi-turno: el modelo fue destilado sobre 160 trayectorias de AutomationBench con 4,7 veces menos tokens de salida que el base (4,1K frente a 19,1K), lo que lo hace adecuado para agentes que deben completar flujos administrativos sin desbordar el presupuesto de generación.
- Integración en pipelines de agentes con tool calling: el soporte nativo de enable-auto-tool-choice y tool-call-parser permite conectarlo a APIs externas (CRM, ticketing, calendarios) desde vLLM sin capa de adaptación adicional.
- Asistentes de atención al cliente con contexto largo: los 65.536 tokens de ventana permiten mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncamiento.
- QA factual con control de alucinación: la fase de calibración DPO reduce respuestas incorrectas confiadas (de 12,33% a 7,83% de accuracy en AA con empty=NA en Omni300), útil en dominios donde una respuesta errónea con alta confianza es más costosa que una abstención.
- Enrutamiento y clasificación de intenciones con no-disparo de herramientas: el 20/20 en irrelevance20 lo hace apto para decidir cuándo no invocar una herramienta en asistentes de voz o chat.
- Despliegue en infraestructura de una sola GPU A100 40GB: el autor valida todas las evaluaciones en ese hardware en BF16 puro, lo que permite servir el modelo en entornos con presupuesto moderado.
- Prototipado de investigación sobre post-entrenamiento modular: la separación en LoRA escalados y el manifiesto de fusión con SHA-256 facilitan reproducir o recombinar las fases de calibración y destilación.

## Benchmarks y rendimiento

| Benchmark sellado | Stock IFM/K2-Horizon-3.7B | REP_0.75 (fase 1) | K2-Horizon-3.7B-Calib-AB | Delta bootstrap pareado vs Stock |
|---|---|---|---|---|
| Omni300 x 2 semillas, AA (empty=NA) | 12,33% acc / 61,79% NH / 4,323 | 6,83% / 86,23% NH / 4,995 | 7,83% / 86,98% NH / 5,132 | +0,809 (IC 95% [+0,511, +1,106], P=1,0000) |
| Omni300 x 2 semillas, Strict (empty=I) | 57,03% NH / 4,085 | 76,39% NH / 4,503 | 79,75% NH / 4,771 (-27% truncamientos vs REP) | +0,686 (IC 95% [+0,381, +0,986], P=1,0000) |
| ab_fresh_60 x 2 semillas (AutomationBench) | 0,2443 (8/60 estricto, 14 paradas por longitud, 19,1K tok salida) | 0,2862 (9/60, 7 paradas, 16,7K tok) | 0,3846 (22/120 estricto, 0/120 paradas, 4,1K tok) | +0,1403 (IC 95% [+0,0552, +0,2288], P=0,9994) |
| plain[100:200] (QA factual ordinario) | 59,0% (33 I / 5 NA, 8 lh) | 62,0% (21 I / 12 NA, 11 lh) | 60,0% (22 I / 15 NA, 10 lh) | +1,0 pp (C→I=2 vs I→C=4; 9:1 I→NA:C→NA; 1,01x tok think) |
| irrelevance20 (no disparo de herramienta) | 20/20 | 20/20 | 20/20 (100%) | 0 regresiones |
| KL de codificación en 40 trazas (vs Stock) | 0,0000 | 0,0037 | 0,01348 fwd / 0,01526 rev | PASS (≤ 0,02) |

Todas las evaluaciones se ejecutaron en A100 40GB en BF16 puro, con kv_cache_dtype=None y max_model_len=65536, sobre 720 rollouts sellados sin errores HTTP. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 5.058 millones de parámetros ocupan aproximadamente 10,1 GB de pesos, más caché KV para 65.536 tokens; el autor valida el despliegue en A100 40GB.
- GPU recomendadas: A100 40GB (configuración validada por el autor), H100 80GB para mayor throughput y contexto completo con margen.
- GPU de consumo: no se documenta despliegue en RTX 4090 ni en GPUs de 24 GB; el contexto de 65.536 tokens en BF16 probablemente exceda esa VRAM, y no se ofrecen cuantizaciones alternativas.
- Opciones de despliegue: vLLM con --trust-remote-code, --dtype bfloat16, --max-model-len 65536, --reasoning-parser k2_horizon, --enable-auto-tool-choice y --tool-call-parser k2_horizon. No se documentan llama.cpp, Ollama ni TGI.
- Advertencia de rendimiento: no habilitar --kv-cache-dtype fp8, ya que el autor reporta una degradación de 10 puntos porcentuales en el QA factual de K2-Horizon.
- Latencia y throughput: no disponibles; solo se reporta el volumen de tokens de salida (4,1K frente a 19,1K del base en ab_fresh_60).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AutomationBench (ab_fresh_60) | QA factual plain | Licencia | Formato |
|---|---|---|---|---|---|---|
| K2-Horizon-3.7B-Calib-AB | 5.058 M (safetensors) | 65.536 | 0,3846 (22/120 estricto) | 60,0% | Apache 2.0 | safetensors |
| IFM/K2-Horizon-3.7B (stock) | no disponible | no disponible | 0,2443 (8/60 estricto) | 59,0% | Apache 2.0 | safetensors |
| K2-Horizon-3.7B REP_0.75 (fase 1) | 5.058 M (derivado) | 65.536 | 0,2862 (9/60 estricto) | 62,0% | Apache 2.0 | safetensors |

No se dispone de datos de benchmarks ni especificaciones de otros modelos de la misma categoría en la información proporcionada, por lo que la comparativa se limita a las variantes del propio K2-Horizon documentadas por el autor.

## Limitaciones y advertencias

- El nombre comercial "3.7B" no coincide con los 5.058 millones de parámetros reales de los pesos safetensors; conviene dimensionar el hardware sobre el dato real.
- La arquitectura k2_horizon requiere trust_remote_code y código personalizado; no es portable a stacks que no soporten custom_code de transformers o el parser específico de vLLM.
- El autor advierte explícitamente contra el uso de caché KV en FP8: degrada el QA factual en 10 puntos porcentuales.
- El modelo se entrenó con solo 160 trayectorias de destilación y 782 pares de preferencia en la fase 1; el riesgo de sobreajuste a dominios SaaS concretos y de generalización limitada a otras tareas de agente no se cuantifica.
- En QA factual ordinario el resultado es prácticamente plano (+1,0 pp, 60,0% frente a 59,0%), con más abstenciones (15 NA frente a 5); no debe esperarse una mejora general de conocimiento.
- El modo de pensamiento puede incrementar la latencia; el autor reporta 1,01x tokens think frente al stock en QA factual, pero no se documenta el coste en otras tareas.
- No se documentan idiomas soportados, sesgos conocidos ni evaluaciones de seguridad; la información disponible no permite descartar sesgos heredados del modelo base ni de las trayectorias profesor.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el archivo LICENSE original de MBZUAI y la atribución a los profesores de Thinking Machines.
- El repositorio no registra descargas y tiene un único like en el momento de la consulta; no hay evidencia de uso en producción por terceros.
- Los resultados de búsqueda web sobre "ARREF" corresponden a una empresa minera y a una asociación francesa de reumatología, sin relación con este modelo; no aportan información técnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arref/K2-Horizon-3.7B-Calib-AB
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Profesor de destilación (mini): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Profesor de destilación (small): https://huggingface.co/thinkingmachines/Inkling-2-Small
- Documentación de vLLM (parser de razonamiento y tool calling): https://docs.vllm.ai
- Paper, blog o demo del modelo: no disponible en la información proporcionada.
