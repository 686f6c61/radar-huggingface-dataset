# bmswheart/SleepyInkling-Qwen3-4B

## Resumen

SleepyInkling-Qwen3-4B es un retrofit experimental del modelo Qwen3-4B de Alibaba Cloud que implementa la técnica Wake-Sleep KV-Cache Refinement propuesta por Lee et al. (arXiv:2611.32802), combinada con un puente de recurrencia MessageGate inspirado en Inkling-2-Mini de Thinking Machines Lab. Lo desarrollan Brian Wasielewski y Jeff Bander como release personal, y su tesis central es que se puede mejorar la adaptación en contexto sin tocar los pesos del backbone: los 4.020 millones de parámetros de Qwen3-4B permanecen congelados durante la fase Wake (N=1), y la consolidación ocurre únicamente en pasadas periódicas de Sleep que refinan los Values del KV cache.

La innovación clave es el modo Value-Only Sleep, activado por defecto, que mantiene las Keys de atención 100% bit-exact respecto al modelo base (preservando el direccionamiento posicional RoPE) mientras consolida los Values mediante compuertas GRU por cabeza KV. El modelo se distribuye tanto en formato completo como en un adaptador enchufable de 163,46 MiB (85,66M parámetros, el 2,13% del base) que solo se activa durante las pasadas de Sleep.

Es relevante porque propone una vía de adaptación en contexto con evidencia estadística de mejora (McNemar p=0,0045 en CUDA, p=0,0266 en MLX) sin reentrenar el backbone, además de soportar múltiples runtimes (PyTorch/CUDA, MLX, Metal nativo vía ASOR). Su alcance es de investigación: 387 descargas y 0 likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con retrofit Wake-Sleep KV-Cache Refinement, Sleep-only LoRA (r=32) y Layer-0 MessageGateSleepBridge (rank=64) |
| Parametros totales | 4.108.131.840 (4,02B base congelados; adaptador Sleep de 85,66M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explicitamente; se reportan pruebas de recuperación needle a ~21K tokens (RULER) |
| Tipos de cuantizacion | no disponible (pesos en BF16/FP16; el adaptador se distribuye en FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers, custom_code); adaptador separado de 163,46 MiB con 651 tensores FP16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B (transformer decoder-only, Apache-2.0, arXiv:2505.09388) y le superpone un mecanismo de refinamiento del KV cache. En la fase Wake (l=1) se ejecutan los pesos originales sin modificar; en las pasadas de Sleep (l=2..N) el motor recorre la ventana no comprometida con atención bidireccional intra-ventana (W=256) y visibilidad causal sobre ventanas ya consolidadas, aplicando compuertas de escritura GRU por cabeza KV. Con Value-Only Sleep las Keys quedan bit-exactas y solo se consolidan los Values. El puente MessageGateSleepBridge de la capa 0 añade una recurrencia acotada con RMSNorm y compuerta tanh de rango 64, y se emplea un ancla de consolidación Wake-KL con λ=0,50. La extracción del adaptador enchufable y los wrappers de inferencia multi-runtime son aportaciones de esta release.

No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset de las pasadas de Sleep; el método se apoya en adaptación en contexto sobre ventanas, no en un preentrenamiento adicional del backbone. Se reporta que en Wake el desvío de NLL es ≤0,00111 nats en las cuatro suites evaluadas y un 97,7% de acuerdo exacto por ítem con el Qwen3-4B original (n=344, p=0,727).

## Capacidades

- Generación de texto conversacional y razonamiento general, heredados de Qwen3-4B.
- Adaptación en contexto mejorada mediante consolidación periódica del KV cache (Sleep).
- Recuperación de aguja en contexto largo: 24/24 (100%) en RULER a ~21K tokens en CUDA y 12/12 en MLX.
- Síntesis multi-documento con ventanas cruzadas: mejora destacada de +19,44 pp en la suite de Multi-Window Cross-Document Synthesis QA.
- Razonamiento matemático de tipo GSM8K 8-shot sin regresión respecto al base.
- Ejecución Wake-only compatible con `model()` y `model.generate()` estándar; Sleep vía `forward_sleep()` / `generate_sleep()`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales: modo Sleep con Value-Only por defecto, opción `v_only=False`, `sleep_now()` oportunista en MLX y decodificación LoopCD vía `--loopcd-omega`.

## Casos de uso

- Investigación sobre adaptación en contexto sin reentrenamiento: usar el adaptador Sleep para experimentar con consolidación de KV cache manteniendo el backbone congelado, comparando N=1 frente a N=2 con métricas reproducibles.
- QA sobre documentos largos con múltiples ventanas: el modo Value-Only Sleep mejora la síntesis entre documentos (+19,44 pp en la suite reportada), adecuado para pipelines de resumen y preguntas sobre corpus extensos.
- Recuperación de información en contexto largo: los resultados RULER a ~21K tokens (100% en CUDA) lo hacen apto para tareas de needle retrieval en documentos extensos.
- Despliegue en Apple Silicon: los wrappers MLX y Metal nativo (ASOR) permiten ejecutar el modelo y las pasadas de Sleep en hardware de Apple, con replicación independiente de resultados.
- Evaluación comparativa de métodos de consolidación: útil como banco de pruebas para medir el efecto de refinar solo Values frente a Keys+Values en tareas de generación greedy.
- Razonamiento matemático de referencia: GSM8K 8-shot sin regresión permite usarlo como baseline estable en experimentos donde se varía la configuración de Sleep.

## Benchmarks y rendimiento

Resultados reportados en la model card (generación greedy, n=344 en CUDA; n=136 en MLX):

| Benchmark | SleepyInkling N=2 | Qwen3-4B base | Diferencia |
|---|---|---|---|
| Suite global (CUDA, n=344) | 261/344 (75,9%) | 241/344 (70,1%) | +5,81 pp (p=0,0045) |
| Multi-Window Cross-Document Synthesis QA | 56/72 (77,8%) | 42/72 (58,3%) | +19,44 pp (p=0,0066) |
| GSM8K 8-shot | 100/120 (83,3%) | 99/120 (82,5%) | +0,8 pp (sin regresión) |
| RULER ~21K needle retrieval | 24/24 (100%) | no disponible | — |
| Suite global (MLX M3 Ultra, n=136) | 101/136 (74,3%) | +8,09 pp vs Wake (p=0,0266) | — |
| RULER ~21K (MLX) | 12/12 (100%) | no disponible | — |

Intervalo de confianza bootstrap al 95% para la mejora global en CUDA: [+2,03, +9,59] pp. Acuerdo Wake vs base: 336/344 (97,7%, p=0,727).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo completo ocupa 8,2 GB en safetensors (BF16), por lo que se requiere al menos ese orden de magnitud para pesos completos.
- El adaptador Sleep aislado ocupa 163,46 MiB (651 tensores FP16, 85,66M parámetros), ligero frente al backbone.
- GPU validadas: NVIDIA CUDA GB10 (BF16) y Apple Silicon M3 Ultra (MLX); Metal nativo vía ASOR.
- GPU consumer (RTX 4090, etc.): no se reportan pruebas; por tamaño del base (4B) cabría en GPUs consumer de gama alta, pero no está confirmado en la información disponible.
- Opciones de despliegue: PyTorch/CUDA con transformers (custom_code), MLX en Apple Silicon, Metal nativo (ASOR) y serving compatible con OpenAI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| SleepyInkling-Qwen3-4B | 4,02B (+85,66M adaptador) | ~21K probado | Wake-Sleep KV refinement, Value-Only | Apache-2.0 |
| Qwen/Qwen3-4B (base) | 4,02B | no disponible | Transformer estándar | Apache-2.0 |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Recurrencia MessageGate / LoopCD (inspiración) | Apache-2.0 |

La comparación directa de rendimiento con alternativas de la misma categoría no está disponible más allá del propio base Qwen3-4B, frente al que se reportan las mejoras de la tabla de benchmarks.

## Limitaciones y advertencias

- Modelo de investigación con adopción mínima (387 descargas, 0 likes); no hay evidencia de uso en producción.
- Las mejoras se miden sobre generación greedy y conjuntos de tamaño moderado (n=344 y n=136); la generalización a otras tareas no está validada.
- El modo Sleep requiere llamadas específicas (`forward_sleep()` / `generate_sleep()`); el uso estándar ejecuta solo Wake (N=1).
- Idiomas soportados no documentados; el comportamiento multilingüe hereda del base sin evaluación reportada.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible; se heredan los del Qwen3-4B original.
- Algunas diferencias mínimas frente al base en Wake (0,00111 nats, 2,3% de ítems) provienen del kernel SDPA con máscara explícita frente al kernel causal estándar.
- Licencia Apache-2.0 permite uso comercial, pero la model card no ofrece garantías ni evaluación de robustez en producción.
- Dependencia de código personalizado (`custom_code`) y de wrappers propios para MLX/ASOR, lo que puede complicar el despliegue estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bmswheart/SleepyInkling-Qwen3-4B
- Adaptador Sleep: https://huggingface.co/bmswheart/SleepyInkling-Qwen3-4B-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper Wake-Sleep KV refinement: https://arxiv.org/abs/2611.32802
- Paper Qwen3: https://arxiv.org/abs/2505.09388
- Inkling-2-Mini (inspiración): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio ASOR: https://github.com/MSWlabAI/asor
- Perfil del autor: https://github.com/brianmswheart
- Perfil del coautor: https://github.com/jeffbander
