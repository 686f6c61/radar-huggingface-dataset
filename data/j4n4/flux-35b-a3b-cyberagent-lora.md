# j4n4/Flux-35B-A3B-CyberAgent-lora

## Resumen

Flux-35B-A3B-CyberAgent es un adaptador LoRA (PEFT, BF16, rango 32) publicado por el usuario j4n4 sobre el modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez derivado de Qwen/Qwen4-35B-A3B. El objetivo declarado es especializar el modelo en ciberseguridad (red team, blue team, pentesting y auditoría de seguridad) y en uso agéntico con tool calling nativo, manteniendo el soporte de visión y el modo de razonamiento híbrido del modelo base.

El modelo base es un MoE de arquitectura híbrida: 40 capas que combinan Gated DeltaNet y Qwen Sparse Attention, 256 expertos enrutados con top-8, 1M de contexto nativo y 20,5B de parámetros adicionales de tipo Engram (embeddings `ple_embedding`). El adaptador LoRA ocupa unos 154 MB y se entrenó sobre 31.827 muestras (46,87M de tokens) de cinco datasets, con una mezcla del 74,5 % en modo `off` y 25,5 % en modo `high` (etiquetas think).

La relevancia actual reside en que el adaptador no modifica los pesos de visión, Engram, expertos enrutados ni los tensores de Multi-Token Prediction (MTP), de modo que puede fusionarse sobre el modelo base para conservar decodificación especulativa y capacidades multimodales, mientras añade comportamiento agéntico y de seguridad. El repositorio LoRA tiene 0 descargas y 3 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (Gated DeltaNet + Qwen Sparse Attention), 256 expertos enrutados top-8, Engram (`ple_embedding`), MTP; clase `Qwen4MoeForConditionalGeneration` |
| Parámetros totales | 56,82B en el modelo fusionado (35B MoE + 20,5B Engram + 0,86B MTP); el adaptador LoRA tiene 38,34M de parámetros entrenables |
| Parámetros activos | 3B (modelo base) |
| Longitud de contexto | 1M nativo (el ejemplo de vLLM usa `--max-model-len 131072`); entrenamiento con `max_seq_len=8192` |
| Tipos de cuantización | No disponible en la información proporcionada (el repo LoRA es BF16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT LoRA en safetensors (BF16); el modelo fusionado se distribuye en BF16, 33 shards, 1.466 tensores |

## Arquitectura y entrenamiento

El adaptador se entrena en BF16 puro con LoRA (`r=32`, `lora_alpha=64`, `lora_dropout=0`) sobre 250 módulos lineales que cubren, en las 40 capas, `linear_attn.{in_proj_qkv,in_proj_z,out_proj}`, `self_attn.{q,k,v,o}_proj` y `mlp.shared_expert.{gate,up,down}_proj`. Quedan congelados al 100 % la torre de visión, los Engram, los 256 expertos enrutados y la recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`). El entrenamiento se realizó en 1× NVIDIA H200 NVL (141 GB HBM3e) con PyTorch 2.15.0+cu132, Transformers 5.27.0.dev0, PEFT 0.22.0 y `flash-linear-attention`; una época de 1.990 pasos, batch efectivo 16, LR coseno 4e-5 con 5 % de warmup y `adamw_8bit`. El pico de VRAM fue de 113,47 GiB y el tiempo total de 361,4 minutos (6,02 h).

El dataset combina cinco fuentes: `oyildirim/cyberstrike-sft-120k` (7.500 muestras, modo `off`, 16,53M tokens), `pyromind/agentic-tool-call-dataset-12k` (4.073 muestras, modo `high` con etiquetas think, 11,97M tokens), `NousResearch/hermes-function-calling-v1` (8.084 muestras, modo `off`, 8,31M tokens), `Vyber07/cyber-security` (11.500 muestras, modo `off`, 7,42M tokens) y `cx-cmu/agent_trajectories` (670 muestras, modo `off`, 2,63M tokens, con trayectorias filtradas por recompensa de SWE-bench, Terminal-Bench y MCP-Bench, sobremuestreadas 2×). La tokenización usa `Qwen4ChatEncoder.render_tokens_and_labels()` con segmentación antiinyección y máscara de pérdida solo sobre el asistente. El `eval_loss` decrece de forma monótona en las 5 evaluaciones: 0,6653 → 0,6426 → 0,6288 → 0,6248 → 0,6236. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento en dos modos: `reasoning_effort="off"` (respuesta directa) y `reasoning_effort="high"` (etiquetas think, modo profundo).
- Tool calling / function calling nativo con formato XML `<tool_call>` de Qwen4, con encadenamiento multi-turno.
- Comportamiento agéntico y razonamiento multi-paso, entrenado con trayectorias de SWE-bench, Terminal-Bench y MCP-Bench.
- Ciberseguridad ofensiva y defensiva: cadenas de ataque red team, triaje de CVE, auditoría de código y reglas de detección.
- Capacidades multimodales de imagen-texto a texto (pipeline `image-text-to-text`), ya que la torre de visión se conserva intacta.
- Decodificación especulativa mediante los 31 tensores MTP (`858,6M` parámetros) preservados en el modelo fusionado.
- Multilingüe: limitado a inglés según la model card.
- Modelo "abliterated"/uncensored: los pesos del modelo base están direccionalmente ablacionados en rango 2 para eliminar rechazos.

## Casos de uso

- Auditoría de seguridad automatizada: el modelo puede analizar código y configuraciones en busca de vulnerabilidades y proponer reglas de detección, aprovechando el entrenamiento sobre `Vyber07/cyber-security` y el modo `high` para razonamiento profundo.
- Pentesting asistido con agentes: con tool calling XML nativo y trayectorias agénticas de MCP-Bench, puede orquestar llamadas a herramientas de reconocimiento y explotación paso a paso.
- Triaje de CVE y respuesta a incidentes: el modo directo (`off`) permite respuestas rápidas sobre clasificación de vulnerabilidades y mitigaciones con baja latencia.
- Automatización de pipelines CI/CD de seguridad: integrado vía vLLM con `--reasoning-parser qwen4`, puede revisar pull requests y ejecutar comprobaciones de seguridad con tool calling.
- Análisis de capturas o diagramas de red: al conservar la torre de visión, puede recibir imágenes (pantallas, topologías) y combinarlas con texto para diagnóstico.
- Generación de informes de red team: con 1M de contexto nativo puede consolidar transcripciones largas de sesiones y producir resúmenes estructurados.
- Asistente de desarrollo con razonamiento multi-paso: las trayectorias de SWE-bench y Terminal-Bench lo hacen adecuado para tareas de depuración y uso de terminal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la curva de `eval_loss` del entrenamiento (0,6653 en el paso 400 hasta 0,6236 en el paso 1990).

## Requisitos de hardware

- El adaptador LoRA ocupa ~154 MB y puede cargarse sobre el modelo base en BF16; el modelo fusionado en BF16 pesa ~113,7 GB (33 shards).
- Entrenamiento realizado en 1× NVIDIA H200 NVL (141 GB HBM3e) con pico de 113,47 GiB.
- Inferencia en BF16 requiere aproximadamente 114 GB de VRAM, por lo que no cabe en GPUs de consumo (RTX 4090 de 24 GB) sin cuantización.
- Con cuantización (no especificada en la información) podría reducirse el requisito, pero no se dan cifras concretas.
- Despliegue recomendado: vLLM (`vllm serve j4n4/Flux-35B-A3B-CyberAgent --trust-remote-code --max-model-len 131072 --enable-prefix-caching --reasoning-parser qwen4`), SGLang, Transformers con `Qwen4MoeForConditionalGeneration` y MLX para decodificación especulativa con MTP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: los rechazos de seguridad han sido eliminados deliberadamente, lo que aumenta el riesgo de generar contenido dañino o instrucciones de ataque; requiere salvaguardas externas en producción.
- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se reportan métricas de fidelidad; el entrenamiento en dominios de seguridad puede inducir afirmaciones incorrectas sobre vulnerabilidades.
- Idioma: solo inglés según la model card; el rendimiento en castellano no está garantizado.
- Contexto: aunque el modelo base soporta 1M, el entrenamiento se hizo con `max_seq_len=8192`, por lo que el comportamiento agéntico más allá de esa longitud no está validado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `OpenUncensored/Qwen4-35B-A3B-Uncensored` debe verificarse por separado.
- El repositorio LoRA tiene 0 descargas y 3 likes, y fue creado el 2026-12-05: es un artefacto muy reciente y sin validación comunitaria.
- El uso en ciberseguridad ofensiva puede entrar en conflicto con legislación local; el despliegue debe limitarse a entornos autorizados.

## Enlaces

- Adaptador LoRA: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-lora
- Modelo fusionado: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset `oyildirim/cyberstrike-sft-120k`: https://huggingface.co/datasets/oyildirim/cyberstrike-sft-120k
- Dataset `pyromind/agentic-tool-call-dataset-12k`: https://huggingface.co/datasets/pyromind/agentic-tool-call-dataset-12k
- Dataset `NousResearch/hermes-function-calling-v1`: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset `Vyber07/cyber-security`: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset `cx-cmu/agent_trajectories`: https://huggingface.co/datasets/cx-cmu/agent_trajectories
