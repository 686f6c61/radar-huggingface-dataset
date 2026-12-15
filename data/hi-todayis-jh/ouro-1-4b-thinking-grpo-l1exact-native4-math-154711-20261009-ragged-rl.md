# hi-todayis-jh/ouro-1.4b-thinking-grpo-l1exact-native4-math-154711-20261009-ragged-rl

## Resumen

`ouro-1.4b-thinking-grpo-l1exact-native4-math-154711-20261009-ragged-rl` es un conjunto de checkpoints de un experimento de aprendizaje por refuerzo marginal (GRPO) sobre el modelo base `ByteDance/Ouro-1.4B-Thinking`, publicado por el usuario `hi-todayis-jh`. El entrenamiento se realizó con rollouts "Dense-Ragged", en los que se muestrea la profundidad de salida del modelo (con profundidad mínima 1) y se trunca el KV cache de forma real, en lugar de usar una decodificación fija de cuatro iteraciones.

El repositorio contiene 145 pasos de optimizador (job de Slurm 154711, nodo `orchard-flame-18`, etiqueta `20261009-ragged-rl`) y está orientado a experimentación en razonamiento matemático con modelos de salida temprana (*early exit*). El interés principal no es el modelo en sí —que es un derivado de 1.4B parámetros— sino la metodología de RL marginal con decodificación irregular y el pipeline de evaluación asociado (`dense_ragged`).

El repo ocupa 68.9 GB, lo que refleja que se almacenan checkpoints completos en FP32 junto con estado del optimizador AdamW, código de entrenamiento y manifiestos de ejecución. No tiene descargas ni likes en el momento de la consulta y no se declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con salida temprana (*early exit*) y puerta de salida (`early_exit_gate`), derivada de `ByteDance/Ouro-1.4B-Thinking` |
| Parametros totales | 1.4B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (shards FP32 por `global_step_N/`), más `training_state.pt` y `policy_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `ByteDance/Ouro-1.4B-Thinking`, un transformer de 1.4B parámetros con mecanismo de salida temprana: en lugar de ejecutar todas las capas en cada token, el modelo puede terminar el cálculo en una profundidad intermedia mediante una puerta (`early_exit_gate`) entrenada. El ajuste publicado se realizó con el algoritmo GRPO (Group Relative Policy Optimization) en un esquema que el autor denomina "marginal RL": se optimiza la política marginalizando sobre distintas profundidades de salida.

La innovación técnica destacable es el uso de rollouts "Dense-Ragged": durante el entrenamiento se muestrea la profundidad de salida (con mínimo 1) y se trunca el KV cache de forma real, en lugar de fijar cuatro iteraciones de decodificación. La configuración de política asociada se registra en `policy_config.json` con `cache_rule: full_depth_per_loop_v1`. El entrenamiento consta de 145 pasos de optimizador y el repositorio incluye el código del modelo (`modeling_ouro.py`, `configuration_ouro.py`), el snapshot del entrenador (`training_source.tar.gz`) y los scripts de lanzamiento y evaluación (`launch_code/`). No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO más allá del propio GRPO.

## Capacidades

- Generación de texto y razonamiento matemático (el nombre del run indica un entrenamiento orientado a matemáticas, con evaluación sobre AIME).
- Modo de razonamiento con etiquetas think, heredado del modelo base `Ouro-1.4B-Thinking`.
- Salida temprana configurable: la profundidad de salida se puede muestrear o fijar mediante la política registrada en `policy_config.json`.
- Decodificación "Dense-Ragged" con truncado real de KV cache, soportada por el motor `marginal_experiments.dense_ragged`.
- Evaluación integrada sobre suites matemáticas (AIME) mediante el script `evaluate_aime`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta explícitamente).
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en aprendizaje por refuerzo para modelos con salida temprana: el repositorio permite reproducir el entrenamiento GRPO marginal con rollouts Dense-Ragged, útil para estudiar cómo afecta el muestreo de profundidad a la calidad del razonamiento matemático.
- Evaluación de razonamiento matemático en AIME: el script `evaluate_aime` con `--mode ragged-sample --min-depth 1` permite medir el rendimiento del checkpoint en problemas de competición, comparando decodificación irregular frente a decodificación fija de cuatro iteraciones.
- Análisis de eficiencia de cómputo en inferencia: al muestrear la profundidad de salida, se puede medir el compromiso entre número de capas ejecutadas y precisión en tareas de matemáticas, un caso de uso directo para investigar *early exit*.
- Estudio de truncado de KV cache: la regla `full_depth_per_loop_v1` y el truncado real permiten analizar el impacto del tamaño efectivo de contexto en la calidad de las respuestas.
- Reproducción de experimentos de RL a escala de 1.4B: el repo incluye `run_manifest.json`, `run_config.json`, `launch_code/` y `training_source.tar.gz`, lo que facilita replicar el run en un clúster con Slurm.
- Punto de partida para fine-tuning posterior: los checkpoints en FP32 con estado de AdamW permiten reanudar el entrenamiento o aplicar nuevas fases de RL sobre el mismo modelo base.
- Comparación de metodologías de RL (GRPO marginal frente a GRPO estándar): el run está etiquetado y documentado con métricas en W&B, lo que permite contrastar curvas de entrenamiento con otros runs del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio referencia métricas de entrenamiento en W&B (`ouro-1.4b-grpo-rltt-math`, run `grpo-l1exact-native4-ragged-154711-20261009-ragged-rl`), pero no se incluyen valores numéricos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para un modelo de 1.4B parámetros en FP32 se requieren aproximadamente 5.6 GB solo para pesos, más KV cache y activaciones; en FP16/BF16 bajaría a unos 2.8 GB, pero el repo solo distribuye checkpoints en FP32.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 en FP16/BF16; en FP32 necesitaría al menos 8 GB de VRAM.
- Cabe en consumer GPU: previsiblemente sí, en GPUs con 8 GB o más en FP32 y 4 GB o más en FP16/BF16, aunque no se documenta.
- Opciones de despliegue: el autor indica carga mediante `transformers.AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)` y evaluación con `marginal_experiments.dense_ragged.evaluate_aime`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida temprana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hi-todayis-jh/ouro-1.4b-thinking-grpo-...-ragged-rl` | 1.4B | no disponible | Sí (early exit gate) | no disponible | Hugging Face (0 descargas) |
| `ByteDance/Ouro-1.4B-Thinking` | 1.4B | no disponible | Sí | no disponible | Hugging Face (modelo base) |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1.5B | 32K (según documentación pública) | No | Apache 2.0 (según documentación pública) | Hugging Face |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` | 1.5B | 32K (según documentación pública) | No | MIT (según documentación pública) | Hugging Face |

La comparativa con alternativas de 1.5B es aproximada: el modelo aquí descrito es un checkpoint de investigación derivado de Ouro con salida temprana, no un modelo instructivo generalista. Los datos de contexto y licencia de las alternativas provienen de documentación pública y no de la información proporcionada en esta búsqueda.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta análisis de sesgos.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 1.4B orientado a matemáticas, el riesgo en dominios abiertos es previsiblemente alto.
- Limitaciones de contexto o idioma: no se especifica longitud de contexto ni idiomas soportados; el entrenamiento se centra en matemáticas y el modelo base está orientado a razonamiento.
- Restricciones de licencia: la licencia no está declarada en el repositorio, por lo que no se puede asumir uso comercial sin consultar la licencia del modelo base `ByteDance/Ouro-1.4B-Thinking`.
- Checkpoints en FP32 con estado de AdamW: el repo ocupa 68.9 GB, lo que dificulta su descarga y despliegue en entornos con espacio limitado.
- Evaluación dependiente de la política de decodificación: el autor advierte explícitamente que el modelo debe evaluarse con el motor Dense-Ragged (muestreo de salidas, profundidad mínima 1) y no con decodificación fija de cuatro iteraciones; usar la configuración incorrecta invalida las comparativas.
- Código personalizado: la carga requiere `trust_remote_code=True` y archivos `modeling_ouro.py` / `configuration_ouro.py` propios, lo que implica revisar el código antes de ejecutarlo en producción.
- Repositorio de investigación: 0 descargas y 0 likes en el momento de la consulta; no hay garantía de mantenimiento ni de soporte.
- No se documentan datos de entrenamiento (tokens, composición del dataset), lo que impide auditar posibles contaminaciones en benchmarks matemáticos.

## Enlaces

- Hugging Face: https://huggingface.co/hi-todayis-jh/ouro-1.4b-thinking-grpo-l1exact-native4-math-154711-20261009-ragged-rl
- Modelo base: `ByteDance/Ouro-1.4B-Thinking` (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Métricas de entrenamiento en W&B: https://wandb.ai/jiahaozhangg-carnegie-mellon-university/ouro-1.4b-grpo-rltt-math/runs/grpo-l1exact-native4-ragged-154711-20261009-ragged-rl
