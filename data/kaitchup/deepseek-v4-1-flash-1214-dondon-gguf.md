# kaitchup/DeepSeek-V4.1-Flash-1214-dondon-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-dondon-GGUF es una cuantización de baja precisión en formato GGUF del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario kaitchup. Está pensada para su uso con llama.cpp y kaiLLM, e implementa una cuantización de precisión mixta por capas (formato GGML) ajustada para un presupuesto de 120 GB en GPU. El checkpoint principal es IQ1_S, con 119,87 GB de pesos en GPU (excluyendo el embedding de tokens en BF16 y la tabla Engram), empaquetado en el diseño de GGUF dividido en 4 shards de Unsloth.

El modelo base es un modelo de lenguaje de tipo MoE (mixture of experts) con aproximadamente 748.494 millones de parámetros totales según los metadatos del Hub. La cuantización protege las capas tardías de MoE, mantiene la atención densa en Q6_K/Q8_0 y los 40 expertos compartidos en Q8_0, y conserva el embedding de tokens sin cuantizar en BF16 (1,32 GB). La tabla Engram (n-gram por capas) se almacena aparte en IQ4_NL (110,60 GB), lo que da un total de descarga de 231,79 GB.

Su relevancia radica en que permite ejecutar un modelo de ~748B parámetros en un presupuesto de VRAM de ~120 GB (por ejemplo, un nodo con múltiples GPUs de 80 GB), algo inviable con pesos en FP8/FP4 completos. La evaluación publicada muestra una degradación contenida frente al modelo original: en GPQA Diamond obtiene 91,4 % frente a 92,9 % del FP8/FP4 original, diferencia dentro del ruido estadístico (±1,8 puntos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atención densa y tabla Engram (n-gram por capas); detalles completos no disponibles |
| Parametros totales | 748.494.643.824 (~748,5B) |
| Parametros activos | no disponible |
| Longitud de contexto | 393.216 tokens (usado en evaluación GPQA); máximo generado 262.144 tokens |
| Tipos de cuantizacion | IQ1_S (checkpoint principal); precisión mixta por capas: atención densa Q6_K/Q8_0, expertos compartidos Q8_0, Engram IQ4_NL, token_embd BF16 |
| Idiomas soportados | no disponible (el modelo base se evaluó en inglés y texto web multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4 shards, layout de Unsloth) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer de tipo MoE con aproximadamente 748,5B parámetros totales. La cuantización dondon aplica un esquema de precisión mixta por capas en formato GGML: las capas tardías de MoE reciben protección adicional, la atención densa se mantiene en Q6_K/Q8_0, los 40 expertos compartidos en Q8_0, y el embedding de tokens (token_embd.weight, 1,32 GB) se conserva sin cuantizar en BF16. La tabla Engram (n-gram por capas) se cuantiza a IQ4_NL y se empaqueta en un shard separado de 110,60 GB.

La cuantización se ajustó de extremo a extremo contra el modelo original en FP8/FP4. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. La model card menciona un modo de razonamiento configurable mediante `reasoning_effort` y un contexto de hasta 393.216 tokens en las evaluaciones.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento avanzado: evaluado en GPQA Diamond con `reasoning_effort=50` y contexto de 393.216 tokens.
- Generación de código, incluyendo código de generación de vóxeles 3D (dominio voxel-dev en la evaluación).
- Razonamiento matemático y seguimiento de instrucciones (dominios incluidos en la evaluación held-out hc2).
- Razonamiento agéntico y codificación agéntica (dominio hc2-L).
- Capacidades multilingües en texto web (según la descripción de la evaluación).
- Modo de razonamiento con esfuerzo configurable (`reasoning_effort`).
- Compatible con endpoints y con llama.cpp / kaiLLM.

## Casos de uso

- Razonamiento complejo en producción con presupuesto de VRAM limitado: el checkpoint IQ1_S permite desplegar un modelo de ~748B parámetros en ~120 GB de VRAM, adecuado para tareas de razonamiento matemático y científico donde se necesita alta capacidad pero no hay acceso a un clúster de FP8/FP4.
- Evaluación de modelos en nodos multi-GPU: con 119,87 GB de pesos en GPU, se puede ejecutar en un nodo con 2×80 GB o 4×40 GB, útil para laboratorios que quieren probar DeepSeek-V4.1 sin infraestructura de gran escala.
- Generación de código en pipelines de desarrollo: el modelo mantiene capacidades de codificación agéntica (hc2-L EAR@10 de 84,10 %) y puede integrarse en flujos de generación y revisión de código.
- Investigación en cuantización de baja precisión: el checkpoint sirve como referencia reproducible para estudiar el impacto de IQ1_S en modelos MoE de gran tamaño, con métricas KL@10 y EAR@10 publicadas frente a alternativas de Unsloth.
- Aplicaciones de razonamiento con contexto largo: el soporte de 393.216 tokens permite analizar documentos extensos, informes técnicos o bases de código completas en una sola pasada.
- Prototipado de agentes multi-paso: el modo de razonamiento configurable y las capacidades agénticas lo hacen adecuado para experimentar con agentes que requieren planificación y ejecución de múltiples pasos.
- Generación de código 3D/vóxel: el dominio voxel-dev evaluado (EAR@10 de 88,05 %) indica utilidad para herramientas de generación de geometría voxelizada.

## Benchmarks y rendimiento

| Checkpoint | On-GPU GB | Shards 1–3 GB | hc2 KL@10 ↓ | hc2 EAR@10 ↑ | hc2-L EAR@10 ↑ | voxel-dev EAR@10 ↑ | GPQA Diamond (%) ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| dondon IQ1_S | 119,87 | 121,20 | 0,2381 | 84,25 % | 84,10 % | 88,05 % | 91,4 |
| chimachima IQ1_S (preview) | 89,87 | 91,20 | 0,1904 | 85,58 % | 85,82 % | 87,96 % | 84,3 |
| unsloth UD-IQ1_S | 121,84 | 122,14 | 0,2124 | 85,18 % | 84,91 % | 89,04 % | 90,9 |
| unsloth UD-IQ1_M | 139,10 | 139,40 | 0,1822 | 86,85 % | 86,69 % | 90,25 % | 90,9 |
| DeepSeek-V4.1-Flash-1214 (FP8/FP4) | — | — | — | — | — | — | 92,9 |

Diferencias emparejadas en GPQA Diamond (198 preguntas, ±1 SE) frente al original FP8/FP4: dondon IQ1_S −1,5 ± 1,8 puntos (dentro del ruido estadístico); unsloth UD-IQ1_M −2,0 ± 1,8; unsloth UD-IQ1_S −2,0 ± 1,4; chimachima IQ1_S −8,6 ± 2,4 (por debajo del original).

## Requisitos de hardware

- VRAM estimada para inferencia: ~119,87 GB en GPU para los pesos de texto en IQ1_S (excluyendo token_embd en BF16, 1,32 GB, y la tabla Engram IQ4_NL de 110,60 GB, que puede residir en CPU o en un shard externo).
- GPU recomendadas: nodos con 2×80 GB (A100/H100) o 4×40 GB; el presupuesto objetivo de la cuantización es de 120 GB en GPU.
- Cabe en GPU consumer: no de forma completa; requeriría múltiples GPUs de gama alta o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (build upstream con parches CLI de reasoning-effort para DeepSeek-V4.1) y kaiLLM (rama main). El modelo base original se evaluó con vLLM TP8.
- Latencia y throughput: no disponibles. La model card indica que la carga y generación de los 4 shards se probó en llama.cpp y kaiLLM, sin cifras de rendimiento.
- Comando de ejemplo en llama.cpp: `llama-server -m .../00001-of-00004.gguf -ngl 999 -fa on --jinja -c 32768 -ot token_embd.weight=CPU -ot per_layer_token_embd=CPU --temp 1.0 --top-p 0.95 --port 8080`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dondon IQ1_S (este) | ~748,5B totales | 393.216 tokens (evaluación) | 91,4 % | Apache 2.0 | GGUF, 4 shards, 231,79 GB |
| chimachima IQ1_S (preview) | ~748,5B totales | 393.216 tokens (evaluación) | 84,3 % | Apache 2.0 | kaiLLM-only, 89,87 GB On-GPU |
| unsloth UD-IQ1_S | ~748,5B totales | 393.216 tokens (evaluación) | 90,9 % | Apache 2.0 | GGUF, 121,84 GB On-GPU |
| unsloth UD-IQ1_M | ~748,5B totales | 393.216 tokens (evaluación) | 90,9 % | Apache 2.0 | GGUF, 139,10 GB On-GPU |
| DeepSeek-V4.1-Flash-1214 (FP8/FP4) | ~748,5B totales | 393.216 tokens (evaluación) | 92,9 % | Apache 2.0 | Pesos originales FP8/FP4 |

## Limitaciones y advertencias

- La cuantización IQ1_S introduce degradación frente al modelo original: en GPQA Diamond pierde 1,5 puntos (±1,8), y en métricas de fidelidad (KL@10 de 0,2381, EAR@10 de 84,25 %) queda por detrás de variantes como unsloth UD-IQ1_M (KL@10 de 0,1822, EAR@10 de 86,85 %).
- El checkpoint requiere descargar 231,79 GB en total, de los cuales 110,60 GB corresponden a la tabla Engram IQ4_NL; el almacenamiento y la gestión de shards son un requisito práctico importante.
- La tabla Engram y el embedding de tokens pueden requerir offload a CPU según la configuración, lo que afecta a la latencia.
- El modelo base se evaluó principalmente en inglés y texto web multilingüe; no hay lista explícita de idiomas soportados.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos en la información disponible; aplican los riesgos habituales de modelos de lenguaje de gran escala.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de atribución.
- El autor advierte explícitamente: "try the model yourself before trusting my numbers"; las métricas publicadas son del propio autor de la cuantización.
- El modelo base original se evaluó con vLLM TP8; el checkpoint cuantizado se probó en kaiLLM TP4 y llama.cpp, por lo que el rendimiento puede variar según el backend.

## Enlaces

- Hugging Face: https://huggingface.co/kaitchup/DeepSeek-V4.1-Flash-1214-dondon-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint chimachima: https://huggingface.co/kaitchup/DeepSeek-V4.1-Flash-1214-chimachima-kaiPTQ
- llama.cpp: https://github.com/ggml-org/llama.cpp
- kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
- Referencias arXiv citadas en tags: arxiv:2605.02404, arxiv:2505.22988, arxiv:2406.11235
