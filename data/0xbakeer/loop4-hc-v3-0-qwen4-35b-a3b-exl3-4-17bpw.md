# 0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-EXL3-4.17bpw

## Resumen

Loop4-HC v3.0 es una modificación del modelo Qwen4-35B-A3B (arquitectura MoE de Qwen) que introduce un mecanismo de recurrencia en profundidad denominado Depth-AttnRes: un "sidecar" de 76 tensores que actúa como puente de atención residual entre capas, permitiendo reutilizar el núcleo del transformer en múltiples pasadas (T=1, T=2, T=3). El autor es 0xBakeer y la ficha corresponde al bundle cuantizado en EXL3 a 4.17 bits por peso, pensado para ejecutarse con ExLlamaV3 v1.7.0 o superior.

El bundle preserva bit a bit los shards EXL3 originales de turboderp/Qwen4-35B-A3B-exl3 (`4.17bpw_h5_ng8`) y añade el sidecar sin cuantizar en `loop4hc/` (34,82 MB en BF16 y 69,64 MB en FP32), junto con un runner standalone (`loop4hc-exl3`) que implementa la recurrencia. El objetivo declarado es mejorar la eficiencia del razonamiento: según la model card, el modelo logra mayor precisión con menos tokens de "thinking" (compresión de tokens) en comparación con el Qwen4-35B-A3B original en FP8 con vLLM.

Es relevante porque propone una vía poco habitual para aumentar capacidad de razonamiento sin reentrenar el modelo base: reutilizar capas mediante un highway residual de cuatro flujos en FP32, con caches KV e indexer aislados por pasada en las capas L12..27. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la información pública es limitada más allá de la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-MoE) con recurrencia en profundidad Depth-AttnRes (looped-transformer) |
| Parámetros totales | 10.099.242.624 (según safetensors del repo; el nombre comercial indica 35B-A3B, dato no verificado en los pesos) |
| Parámetros activos | no disponible (el nombre sugiere ~3B activos, no confirmado) |
| Longitud de contexto | no disponible (el runner usa `max_num_tokens=8192` por defecto) |
| Tipos de cuantización | EXL3 4.17 bpw (`4.17bpw_h5_ng8`); sidecar en BF16 y FP32 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3) + sidecar safetensors BF16/FP32 |

## Arquitectura y entrenamiento

La base es un transformer MoE de la familia Qwen4 (Qwen4-35B-A3B), cuantizado a EXL3 por turboderp. Sobre esa base, el autor añade un sidecar Depth-AttnRes de 76 tensores que implementa un "highway" residual de cuatro flujos en FP32 con forma `(B, S, 4, 2048)`, gestionado nativamente por ExLlamaV3. Este sidecar actúa como puente de atención residual entre capas, permitiendo ejecutar el núcleo del modelo en varias pasadas (T=1, T=2, T=3) sin reentrenar los pesos base. En las capas L12..27 se aíslan las caches KV, el indexer QSA y las caches recurrentes GDN por cada pasada.

El autor no documenta el proceso de entrenamiento del sidecar (número de tokens, composición del dataset, uso de RLHF/DPO) más allá de referirse a él como "zero_lora" en los nombres de fichero, lo que sugiere una inicialización o adaptación de bajo rango. Tampoco se detalla si hubo ajuste fino supervisado. La innovación principal es la recurrencia en profundidad con dos modos de ejecución: Uniform T=3 (tres pasadas completas) y Prompt-Split T=3 (prefill a T=1, decodificación a T=3). El runner verifica paridad exacta con ExLlamaV3 estándar a T=1 (diferencia máxima de logits de 0,000000) en una RTX PRO 6000 (Blackwell).

## Capacidades

- Generación de texto conversacional con plantilla ChatML (`<|im_start|>` / `<|im_end|>`).
- Razonamiento multi-paso mediante recurrencia en profundidad (T=2, T=3), con modo de "thinking" (etiquetas think).
- Razonamiento matemático: los ejemplos de la model card incluyen aritmética y resolución de ecuaciones lineales.
- Procesamiento image-text-to-text (pipeline declarado en Hugging Face), aunque no se detallan las capacidades de visión en la model card.
- Ejecución con ExLlamaV3 v1.7.0+ mediante el runner incluido `loop4hc-exl3`.
- API Python (`Loop4HCExl3Runner`) con parámetros `num_passes`, `prompt_split` y `max_num_tokens`.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Razonamiento matemático con presupuesto de tokens controlado: usar `num_passes=3` para problemas aritméticos o algebraicos donde el modo T=3 mejora la precisión según la model card, ajustando `max_num_tokens` para limitar el coste.
- Despliegue en GPU Blackwell con ExLlamaV3: el bundle está verificado en RTX PRO 6000 con paridad exacta a T=1, adecuado para entornos que ya usan ExLlamaV3 y quieren probar la recurrencia sin cambiar de stack.
- Investigación sobre looped-transformers: el sidecar separado (BF16/FP32, checksums SHA256 publicados) permite estudiar el efecto de la recurrencia en profundidad sobre un modelo base fijo y comparar T=1 frente a T=3.
- Evaluación de eficiencia de "thinking": la model card incluye gráficas de compresión de tokens y "thinking budget frontier", útiles para experimentos que midan precisión por token generado frente al Qwen4-35B-A3B en FP8 con vLLM.
- Prototipado de asistentes conversacionales con contexto moderado: el runner acepta hasta 8192 tokens por defecto, suficiente para diálogos multi-turno acotados.
- Reproducibilidad de cuantizaciones EXL3: los shards se preservan bit a bit del original de turboderp, lo que permite auditar que la cuantización no altera los resultados a T=1.

## Benchmarks y rendimiento

La model card referencia cuatro imágenes de evaluación (benchmark_grid_t1_t2_t3, vllm_fp8_8suite_grid, vllm_fp8_thinking_efficiency, less_thinking_proof) que comparan Loop4-HC v3.0 con el Qwen4-35B-A3B original en FP8 con vLLM en ocho suites, pero los valores numéricos no están disponibles en el texto proporcionado.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 41,2 GB (shards EXL3 + sidecar BF16/FP32 + runner).
- VRAM estimada para inferencia: no disponible de forma explícita; a 4.17 bpw sobre los pesos del repo, el grueso de los pesos ocupa del orden de 5-6 GB, pero el nombre comercial (35B) y la falta de confirmación de parámetros impiden dar una cifra fiable.
- GPU verificada por el autor: NVIDIA RTX PRO 6000 (Blackwell) con ExLlamaV3 v1.7.0+.
- Compatibilidad con GPU de consumo: no confirmada; EXL3 requiere ExLlamaV3 y el autor solo documenta pruebas en Blackwell.
- Opciones de despliegue: ExLlamaV3 v1.7.0+ con el runner `loop4hc-exl3` (incluido en el repo). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este bundle.
- Latencia y throughput: no disponibles; el modo T=3 implica tres pasadas por token, por lo que el coste computacional se multiplica respecto a T=1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop4-HC v3.0 Qwen4-35B-A3B EXL3 4.17bpw | 10.099.242.624 (repo) | no disponible | EXL3 4.17 bpw | Apache-2.0 | Hugging Face, 0 descargas |
| turboderp/Qwen4-35B-A3B-exl3 | no disponible | no disponible | EXL3 4.17 bpw | Apache-2.0 (heredada) | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B (nombre) | no disponible | BF16 original | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo numérico entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Repositorio sin tracción: 0 descargas y 0 likes; sin validación independiente de la comunidad.
- Discrepancia entre el nombre comercial (35B-A3B) y los parámetros reales declarados en safetensors (10.099.242.624); conviene verificar antes de dimensionar hardware.
- Los benchmarks solo se presentan como imágenes sin valores numéricos en el texto; no hay tablas de resultados verificables.
- El modo T=3 triplica las pasadas por token, con el coste de latencia y cómputo asociado; el autor solo lo ha verificado en una GPU Blackwell.
- Dependencia estricta de ExLlamaV3 v1.7.0+ y del runner propietario; no hay soporte documentado para vLLM, llama.cpp u otros motores.
- Idiomas soportados no documentados; riesgo de comportamiento degradado fuera del inglés/chino habituales en Qwen.
- Riesgo de alucinación inherente al modelo base; sin datos de mitigación específicos.
- Sesgos: no documentados por el autor.
- Uso comercial permitido por Apache-2.0, pero la licencia del modelo base Qwen4 debe verificarse por separado.
- El sidecar "zero_lora" no documenta su proceso de entrenamiento, lo que dificulta evaluar su robustez fuera de los benchmarks del autor.

## Enlaces

- Hugging Face: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-EXL3-4.17bpw
- Modelo base cuantizado: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/4.17bpw_h5_ng8
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo predecesor: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B
