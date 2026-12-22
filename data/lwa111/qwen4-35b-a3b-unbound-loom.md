# lwa111/Qwen4-35B-A3B-Unbound-loom

## Resumen

Qwen4-35B-A3B-Unbound-loom es un paquete de despliegue (port) para el runtime Loom (hrx-loom) del modelo Qwen4-35B-A3B-Unbound, un modelo Mixture of Experts de 35B parámetros totales con 3B activos, publicado por el usuario lwa111. El paquete no reempaqueta los pesos: referencia mediante `model.json.lock` los dos shards GGUF en cuantización Q4_K_M-Paired (35,45 GiB en total) del repositorio nokeepai/Qwen4-35B-A3B-Unbound-GGUF, en la revisión `5602bf05badf05ff423cefbda65ce652deeab713`.

El objetivo del port es ejecutar el modelo sobre hardware AMD Strix Halo (APU con memoria unificada) con el runtime Loom, que según las mediciones del autor alcanza 48,5 tok/s en decodificación frente a 26,3 tok/s con llama.cpp ROCm (una mejora de ~1,84×) y ~178 tok/s en prefill frente a 153,7 tok/s (~1,16×). El modelo base es un modelo de razonamiento con modo thinking habilitado, contexto nativo de 1.048.576 tokens, 41 bloques y decodificación especulativa MTP con `draft_depth: 2`.

Su relevancia radica en que demuestra la viabilidad de servir un MoE de 35B en cuantización Q4_K_M sobre una APU Strix Halo con kernels nativos, incluyendo correcciones específicas para tensores f32 (`ssm_beta_alpha` y relacionados) y para la capa MTP (`blk.40`), que el starter original `qwen4exp` no soportaba.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con componentes SSM/GDN y atención; modelo de razonamiento con modo thinking |
| Parámetros totales | 35B (denominación del modelo; no se detalla el desglose exacto) |
| Parámetros activos | 3B (según la denominación A3B) |
| Longitud de contexto | 1.048.576 tokens (contexto nativo) |
| Tipos de cuantización | Q4_K_M-Paired (2 shards GGUF, 35,45 GiB); tensores f32 (`ssm_beta_alpha` y relacionados) copiados byte a byte sin recuantizar; pesos HC Q4_0 preparados en tiempo de carga |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (2 shards: 22,9 GB + 13,4 GB), referenciados vía `model.json.lock`; runtime hrx-loom |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-Unbound es un Mixture of Experts de 35B parámetros totales con 3B activos por token, con 41 bloques y 911 tensores en el GGUF. La presencia de tensores `ssm_beta_alpha` y la referencia a `hybrid.gdn.chunk11_opt` en las palancas de catálogo indican componentes de tipo SSM/Gated Delta Network combinados con atención en una arquitectura híbrida. El modelo está configurado como modelo de razonamiento con modo thinking activado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. Respecto a innovaciones técnicas del port, destacan: la decodificación especulativa mediante MTP (Multi-Token Prediction) con `draft_depth: 2` y capa borrador `blk.40`; la preparación en tiempo de carga de pesos HC en Q4_0 (formas `down`/`up`/`nextn hc_out` → `q8_0`, `inject` → `f32_32`) sin escribir checkpoints convertidos; y un conjunto de palancas de catálogo activadas en `llm_config.json` (por ejemplo `decode.q4_0.act_q8`, `moe.decode.rows_per_wg=4`, `prefill.attn.flash2_kt256`, `prefill.gdn.qkvz_split`, `prefill.gemm.q4_0_native`).

## Capacidades

- Generación de texto y razonamiento con modo thinking habilitado (el ejemplo de la model card devuelve `reasoning_content` junto a la respuesta).
- Soporte de tool calling / function calling, validado en el smoke test del port (chat + tool call).
- Decodificación especulativa MTP con profundidad de borrador 2, verificada con salida coherente a través de Lemonade.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Capacidad de visión: no soportada en este port (es un port solo de texto; mmproj no está incluido).
- Contexto largo de hasta 1.048.576 tokens nativos.

## Casos de uso

- Inferencia local en APU Strix Halo: el paquete está diseñado específicamente para ejecutar el MoE de 35B en cuantización Q4_K_M sobre memoria unificada de Strix Halo con el runtime Loom, logrando 48,5 tok/s de decodificación, adecuado para asistentes interactivos en local sin GPU dedicada.
- Servidor OpenAI-compatible en local: el port expone un endpoint `/v1/chat/completions` en el puerto 13305 vía Lemonade, lo que permite integrarlo como backend de aplicaciones existentes que consuman la API de chat completions.
- Procesamiento de documentos largos: con 1.048.576 tokens de contexto nativo, el modelo puede analizar repositorios completos, contratos extensos o transcripciones largas en una sola pasada sin troceado.
- Agentes con tool calling: el soporte validado de function calling permite construir flujos de agente que invoquen herramientas externas (búsqueda, cálculo, APIs) en pipelines de automatización.
- Razonamiento multi-paso con modo thinking: tareas de análisis técnico o depuración donde el modelo genera una traza de razonamiento (`reasoning_content`) antes de la respuesta final, útil para auditoría de decisiones.
- Evaluación de runtimes alternativos: el paquete sirve como referencia reproducible para comparar Loom frente a llama.cpp ROCm en el mismo hardware y cuantización (48,5 vs 26,3 tok/s en decode).
- Experimentación con decodificación especulativa MTP: los parches documentados permiten estudiar el impacto de `draft_depth: 2` en latencia y throughput sobre modelos MoE híbridos.

## Benchmarks y rendimiento

Datos de rendimiento medidos por el autor en Strix Halo con Q4_K_M-Paired:

| Métrica | Loom | llama.cpp ROCm | Mejora |
|---|---|---|---|
| Decode | 48,5 tok/s | 26,3 tok/s | ~1,84× |
| Prefill | ~178 tok/s | 153,7 tok/s | ~1,16× |

El objetivo de roofline (0,9×) era 52,8 tok/s en decode; los 48,5 tok/s medidos representan el 92% de ese objetivo. Estas cifras se midieron antes de habilitar MTP (`draft_depth: 2`), que añade decodificación especulativa y no ha sido re-benchmarkeado.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: los pesos Q4_K_M-Paired ocupan 35,45 GiB (22,9 GB + 13,4 GB en dos shards); se requiere memoria unificada o VRAM suficiente para alojar los pesos más el contexto y buffers de inferencia.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada); el build usa `--devices strix-halo` y evita errores de capacidad del sub-build R9700.
- GPU consumer: no está pensado para GPUs consumer discretas; el port está validado exclusivamente en Strix Halo.
- Despliegue: runtime Loom (hrx-loom) gestionado mediante Lemonade (`lemonade pull` / `lemonade load`, receta `loom`), con servidor en el puerto 13305. No se menciona soporte para vLLM, Ollama o TGI en este paquete.
- Throughput: 48,5 tok/s en decode y ~178 tok/s en prefill en Strix Halo (medidos sin MTP); la latencia no se reporta.
- Nota de build: requiere `GEMM_XPAD=0` por una aserción de vista simbólica del MoE agrupado en `gen_xpad.py`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-loom (este) | 35B totales / 3B activos | 1.048.576 | 48,5 tok/s decode en Strix Halo (Loom) | MIT | Hugging Face (paquete Loom) |
| Qwen4-35B-A3B-Unbound-GGUF (nokeepai) | 35B totales / 3B activos | 1.048.576 | 26,3 tok/s decode en Strix Halo (llama.cpp ROCm) | no disponible en la información | Hugging Face (GGUF) |
| Qwen4-35B-A3B-Unbound (base) | 35B totales / 3B activos | 1.048.576 | no disponible | no disponible en la información | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base presentes en la información; no se dispone de datos de modelos alternativos de otros desarrolladores con los que comparar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Solo texto: la entrada de imágenes (mmproj) no está soportada en este port.
- Hardware restringido: validado únicamente en AMD Strix Halo con el runtime Loom; no hay evidencia de funcionamiento en otras GPUs o backends.
- Las cifras de rendimiento se midieron antes de habilitar MTP; el efecto de la decodificación especulativa sobre el throughput no está cuantificado.
- El paquete no incluye los pesos: depende de la disponibilidad del repositorio nokeepai/Qwen4-35B-A3B-Unbound-GGUF en la revisión fijada; si ese repositorio cambia o desaparece, el paquete deja de ser reproducible.
- El port requirió parches en tres archivos del starter (`prep_weights.py`, `gen_llm.py`, `make_kernel_tests.py`) y en el camino MTP; builds sin esos parches o sin `GEMM_XPAD=0` fallan.
- No se especifican idiomas soportados ni datos de sesgo o alucinación en la información disponible.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base no está confirmada en la información proporcionada; conviene verificar antes de uso comercial.
- El modelo tiene modo thinking activado, lo que incrementa el consumo de tokens de salida (`reasoning_content`) y puede afectar la latencia percibida.

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/lwa111/Qwen4-35B-A3B-Unbound-loom
- Repositorio GGUF del modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
