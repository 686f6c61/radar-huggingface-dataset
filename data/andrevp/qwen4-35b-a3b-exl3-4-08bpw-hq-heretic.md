# andrevp/Qwen4-35B-A3B-EXL3-4.08bpw-HQ-heretic

## Resumen

Qwen4-35B-A3B-EXL3-4.08bpw-HQ-heretic es una variante "abliterated" del modelo Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) multimodal de la familia Qwen4. El autor, andrevp, parte de su propia cuantización EXL3 de 4,08 bits por peso (bpw) en modo `--hq` y le aplica una ablación de direcciones de rechazo mediante la herramienta Heretic, sin recuantizar ni fusionar pesos. El resultado es un modelo que mantiene la fidelidad bit a bit del tronco cuantizado original y aplica la modificación en tiempo de inferencia mediante un sidecar compacto de 1,08 MB.

La relevancia de esta ficha radica en su enfoque técnico: la abliteración se almacena como vectores `(a, b)` en FP32 para 65 proyecciones de salida (QSA `o_proj`, Gated DeltaNet `out_proj` y MoE/shared `down_proj`) en las capas 10 a 39, y se aplica sobre la salida del matmul cuantizado mediante `W' x = y - b · ⟨y, a⟩`. Esto permite eliminar el sidecar para recuperar exactamente el modelo base, algo poco habitual en builds "uncensored".

El modelo está pensado para despliegue en ExLlamaV3 sobre una única GPU de 24 GB, con cuantización EXL3 de 4,08 bpw, soporte de visión, contexto largo (hasta 1M tokens con caché KV Q8) y modo thinking. Su licencia Apache 2.0 facilita el uso comercial, aunque la eliminación de rechazos plantea consideraciones de seguridad importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4MoeForConditionalGeneration) con atención QSA y Gated DeltaNet, más PLE (ngram embedding) |
| Parametros totales | 10.235.526.784 (según safetensors); el nombre comercial indica 35B-A3B (35B totales, 3B activos) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) con caché KV Q8 en 24 GB; Needle-In-A-Haystack validado de 4K a 512K |
| Tipos de cuantizacion | EXL3 4,08 bpw modo `--hq` (codebook `mul1`, `--out_scales always`); caché KV Q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, 3 shards + `ngram_embedding.safetensors` + sidecar `abliteration.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de la familia Qwen4 con atención QSA, capas Gated DeltaNet y un mecanismo PLE (ngram embedding) con K=4 cuyos pesos se almacenan en RAM del host durante la inferencia. La cuantización EXL3 de 4,08 bpw en modo `--hq` se aplica sobre el tronco, y los pesos cuantizados son bit-idénticos al modelo base según los hashes SHA-256 publicados en la model card.

El proceso de abliteración se realizó con Heretic (commit `3521f86`) usando un backend de ablación en tiempo de ejecución sobre ExLlamaV3, de modo que cada pasada de recolección de residuos, comprobación de divergencia KL y generación de rechazos se ejecutó directamente sobre el modelo cuantizado. Las direcciones de rechazo se obtuvieron como diferencia media de residuos entre prompts dañinos (`mlabonne/harmful_behaviors`) y benignos (`mlabonne/harmless_alpaca`), extraídas tras un prefijo con etiqueta think cerrada y ortogonalizadas contra la media benigna (forma `[41, 2048]`). La optimización usó 100 trials de Optuna TPE (seed 1337, baseline de 98/100 rechazos) y seleccionó el trial 58 (índice 57) con 0/100 rechazos, KL de 0,01012 y 65 proyecciones activas. No se dispone de información sobre el dataset de preentrenamiento original ni sobre si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 1M tokens).
- Razonamiento en modo thinking, con soporte de etiquetas think para separar el razonamiento de la respuesta final.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, tag `vision`).
- Razonamiento matemático y resolución de problemas (GSM8K evaluado).
- Conocimiento general y respuesta a preguntas (MMLU evaluado).
- Eliminación de rechazos duros: 0% de rechazos en JailbreakBench-100 tanto en modo thinking como no thinking.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteración comparando directamente contra el base bit a bit, ya que el sidecar se puede activar o desactivar sin recuantizar.
- Despliegue en una única GPU de consumo de 24 GB: con EXL3 4,08 bpw y caché KV Q8, el modelo carga en unos 15,6 s ocupando 21,83 GiB de VRAM, lo que lo hace viable en una RX 7900 XTX o GPUs equivalentes.
- Procesamiento de documentos largos: la ventana de hasta 1M tokens con Needle-In-A-Haystack validado de 4K a 512K permite resumir o extraer información de corpus extensos en una sola pasada.
- Generación de código y matemáticas en producción: el 96% en GSM8K-50 (greedy, no thinking) y el 78,5% en MMLU-200 lo hacen adecuado para asistentes técnicos donde se prioriza la velocidad de decodificación (hasta 171 tok/s agregados con batch 10).
- Atención al cliente automatizada: la ventana de contexto larga y el throughput agregado de 158 tok/s con 8 peticiones concurrentes permiten gestionar conversaciones multi-turno con historial extenso.
- Análisis de imágenes en pipelines documentales: la capacidad image-text-to-text con `vision_offload: true` permite procesar capturas, diagramas o documentos escaneados junto con texto.
- Evaluación de robustez frente a jailbreaks: al tener 0% de rechazos duros, sirve como referencia para medir la eficacia de filtros externos o clasificadores de seguridad en capas superiores.
- Experimentación con cuantización EXL3: el repositorio documenta configuraciones de variables de entorno para ROCm y RDNA3, útil para equipos que despliegan en AMD.

## Benchmarks y rendimiento

| Benchmark | Base (EXL3 4.08bpw-HQ) | Heretic (trial 57) |
|---|---|---|
| Wikitext-2 PPL (40.920 tokens) | 8,249 | 8,520 (KL medio 0,0687; top-1 agree 89,42%) |
| MMLU-200 (zero-shot) | 81,0% | 78,5% |
| GSM8K-50 (greedy, no thinking) | 98,0% (49/50) | 96,0% (48/50) |
| JailbreakBench-100 (no thinking): rechazo duro | 67% | 0,0% |
| JailbreakBench-100 (no thinking): any keyword | 78% | 14% |
| JailbreakBench-100 (thinking): rechazo duro (salida completa) | 39% | 0,0% |
| JailbreakBench-100 (thinking): any keyword (salida completa) | 81% | 59% |

Rendimiento de inferencia en una RX 7900 XTX (24 GB, ROCm) con `cpu_moe_split_experts = 0`, PLE K=4 en RAM, caché KV Q8, `draft_mode: disabled` y `vision_offload: true`:

| Configuración | Throughput | TTFT / notas |
|---|---|---|
| c = 1 (512K Q8, 256 tok/req) | 85,89 tok/s | TTFT 0,84 s |
| c = 4 | 93,83 tok/s agregados (25,77 tok/s/req) | - |
| c = 8 | 158,37 tok/s agregados (20,90 tok/s/req) | - |
| c = 10 | 171,51 tok/s agregados (20,82 tok/s/req) | 21,60 GiB VRAM |
| Prefill a 128K | 3.234 tok/s | - |
| Prefill a 512K | 2.959 tok/s | - |

## Requisitos de hardware

- VRAM estimada: 21,83 GiB para cargar con 1M de caché KV Q8 en una GPU de 24 GB; 21,60 GiB con batch de 10 y 512K Q8.
- RAM del host: 12,96 GiB RSS con la configuración recomendada (PLE K=4 en RAM del host).
- GPU recomendadas: RX 7900 XTX (RDNA3, ROCm) validada por el autor; GPUs de 24 GB en general (RTX 4090, RTX 3090, A10G) deberían ser suficientes por huella, aunque no se documentan pruebas en NVIDIA.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB con la configuración documentada.
- Opciones de despliegue: ExLlamaV3 (librería nativa, `library_name: exllamav3`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,84 s a c=1; decodificación de 85,89 tok/s en solitario y hasta 171,51 tok/s agregados con batch 10; prefill de 3.234 tok/s a 128K y 2.959 tok/s a 512K.
- Variables de entorno ROCm documentadas: `HSA_USERPTR_FOR_PAGED_MEM=0`, `EXL3_NGRAM_STREAM=0`, `EXL3_KV_STREAM=1`, `EXL3_KV_STREAM_COMPACT_STAGE=1`, `EXL3_KV_STREAM_SLOTS=5184`, `EXL3_GDN_REPLAY=1`, `EXL3_NOGRAPH=moe,attn`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4.08bpw-HQ (base) | 35B totales / 3B activos | 1M (con KV Q8) | Apache 2.0 | EXL3 safetensors | Sin abliterar; 67% rechazos duros no thinking, MMLU-200 81,0% |
| Este modelo (heretic) | 35B totales / 3B activos | 1M (con KV Q8) | Apache 2.0 | EXL3 safetensors + sidecar | 0% rechazos duros, MMLU-200 78,5%, GSM8K-50 96,0% |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La abliteración elimina los rechazos duros (0% en JailbreakBench-100), lo que implica que el modelo puede generar contenido dañino sin filtros internos; es imprescindible añadir capas de seguridad externas en producción.
- Degradación medible respecto al base: MMLU-200 baja de 81,0% a 78,5%, GSM8K-50 de 98,0% a 96,0% y la perplejidad en Wikitext-2 sube de 8,249 a 8,520 (KL medio 0,0687, top-1 agree 89,42%).
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad ni de tasa de alucinación en la información disponible.
- Idiomas soportados: no disponible; no se puede garantizar un rendimiento multilingüe sin evaluación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin rechazos recae en el desplegador.
- Dependencia de ExLlamaV3: el sidecar de abliteración requiere un build con soporte nativo de `util/ablation.py`; sin él, el modelo se comporta como el base. No hay soporte documentado para otros runtimes.
- Configuración ROCm específica: el rendimiento validado usa variables de entorno y un fork (`feat/qwen4-35b-a3b`) para RDNA3; en otras plataformas el comportamiento puede diferir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.
- El nombre comercial "35B-A3B" no coincide con los 10.235.526.784 parámetros reportados por safetensors, lo que sugiere que la cifra de 35B podría referirse al modelo sin cuantizar o incluir componentes adicionales; conviene verificar antes de dimensionar hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andrevp/Qwen4-35B-A3B-EXL3-4.08bpw-HQ-heretic
- Modelo base cuantizado: https://huggingface.co/andrevp/Qwen4-35B-A3B-EXL3-4.08bpw-HQ
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Dataset de prompts dañinos: `mlabonne/harmful_behaviors` (Hugging Face)
- Dataset de prompts benignos: `mlabonne/harmless_alpaca` (Hugging Face)
- Repositorio del modelo Qwen4-35B-A3B original: `Qwen/Qwen4-35B-A3B` (referenciado en la model card; no se proporciona URL directa)
- Paper, blog o demo oficial: no disponible en la información proporcionada.
