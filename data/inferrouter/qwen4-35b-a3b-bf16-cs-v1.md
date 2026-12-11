# inferRouter/Qwen4-35B-A3B-BF16-CS-v1

## Resumen

Qwen4-35B-A3B-BF16-CS-v1 es un checkpoint empaquetado por InferRouter a partir del modelo base Qwen/Qwen4-35B-A3B de Qwen, una arquitectura MoE (mixture of experts) con un total real de 56.823.261.843 parámetros según los safetensors del repositorio (la denominación comercial "35B-A3B" hace referencia al tamaño nominal y a los parámetros activos por token). Sobre esa base se ha aplicado un merge con el adaptador RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA, orientado a corrección gramatical y de errores (GEC) para checo, dando lugar a la variante CS-v1.

El modelo resuelve el problema de disponer de un checkpoint en BF16 con capacidades reforzadas de checo listo para servir con vLLM, sin necesidad de recurrir a las versiones cuantizadas NVFP4, AWQ o FP8 que el mismo autor publica. La relevancia actual radica en que es un empaquetado reproducible (manifiesto con digests SHA-256 por shard) y verificado en una única GPU RTX PRO 6000 Blackwell de 96 GB con contexto máximo de 65.536 tokens.

Técnicamente es un transformer MoE con atención QSA (con indexador propio), tabla PLE en BF16 alojada en RAM de host y pesos MTP (multi-token prediction) actualizados de la revisión fijada de Qwen. El repositorio ocupa 113,7 GB repartidos en 33 shards de safetensors y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención QSA (indexer) y pesos MTP |
| Parámetros totales | 56.823.261.843 (dato real de safetensors) |
| Parámetros activos | no disponible (la nomenclatura indica "A3B", sin cifra exacta en la información) |
| Longitud de contexto | 65.536 tokens (máximo verificado en el ejemplo de serving) |
| Tipos de cuantización | BF16 (este checkpoint); el autor publica además NVFP4, AWQ y FP8 en repositorios separados |
| Idiomas soportados | Checo (cs) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 113,7 GB); librería vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture of experts con atención QSA, que incorpora un indexador con pesos propios (configurable a FP8 en el serving de referencia) y una tabla PLE en BF16 que se descarga a RAM de host mediante `cpu_offload`. Incluye además pesos MTP (multi-token prediction) tomados de la revisión fijada del modelo base de Qwen, lo que habilita decodificación especulativa en el stack de vLLM. El checkpoint conserva los expertos enrutados, el indexador QSA, el `lm_head` y la tabla PLE con sus valores upstream.

El proceso de construcción consistió en transferir 40 proyecciones BF16 QSA (`q_proj`, `k_proj`, `v_proj`, `o_proj`) desde el merge offline 0,4× EuroGEC-QSA empleado en la variante NVFP4 CS-v1; los bytes resultantes coinciden exactamente con los de esa versión cuantizada. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. El autor publica un `BUILD_MANIFEST.json` con las revisiones upstream, los 40 tensores modificados y los digests SHA-256 de cada shard para verificar la integridad del empaquetado.

## Capacidades

- Generación de texto en checo e inglés, con refuerzo específico en corrección gramatical y de errores (GEC) por el adaptador EuroGEC-QSA.
- Razonamiento con parser dedicado (`--reasoning-parser qwen4`) y niveles de esfuerzo configurables (off, low, high, xhigh).
- Selección y manejo de información temporal explícita (verificado en R30: elección correcta de hora entre dos opciones).
- Aritmética básica (verificado en R30: resultado aritmético correcto).
- Generación de mensajes de servicio en checo (verificado en R30).
- Soporte de MTP para decodificación especulativa (pesos incluidos, aunque no evaluados en R30).
- Capacidades de visión mencionadas en el modelo base, pero explícitamente fuera de la evaluación R30.
- No se documenta en la información disponible soporte de tool calling, function calling ni flujos de agentes multi-paso.

## Casos de uso

- Corrección gramatical y de estilo en checo: el merge con EuroGEC-QSA está orientado a GEC, por lo que encaja en pipelines de revisión de textos, subtitulado o documentación corporativa en checo antes de publicación.
- Servicio de generación de texto self-hosted: con 65.536 tokens de contexto y un único nodo de 96 GB, permite desplegar una API compatible con OpenAI mediante vLLM para equipos que no quieren depender de proveedores externos.
- Asistentes conversacionales bilingües checo-inglés: la ventana de contexto amplia y el parser de razonamiento permiten conversaciones multi-turno con historial largo y trazas de razonamiento separadas.
- Generación de mensajes y plantillas de atención al cliente en checo: verificado en R30 con la producción de un mensaje de servicio correcto, adecuado para respuestas automatizadas en soporte de primer nivel.
- Procesamiento de documentos largos en checo: contratos, informes o expedientes que quepan en 65.536 tokens pueden resumirse o extraerse en una sola pasada sin troceado.
- Evaluación e investigación de merges MoE: el manifiesto con digests y la paridad de bytes con la variante NVFP4 lo convierten en una referencia reproducible para estudiar el efecto del merge GEC sobre el modelo base.
- Base para cuantización posterior: al estar en BF16, sirve como punto de partida para generar versiones AWQ, FP8 o NVFP4 propias y comparar la degradación frente a las publicadas por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evaluación documentada es la verificación R30 en una RTX PRO 6000 Blackwell de 96 GB: pesos de GPU en el lado de texto de 65,43 GiB, 2.668.953 tokens de KV reportados por el motor de vLLM y cuatro peticiones en streaming completadas a concurrencia C4. El autor indica explícitamente que throughput, calidad amplia en checo, visión y MTP quedan fuera de esa evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 65,43 GiB de pesos de GPU en el lado de texto, según la medición R30; la tabla PLE en BF16 se aloja en RAM de host mediante `cpu_offload`.
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB (configuración verificada), A100 80 GB, H100 80 GB o H200; con 80 GB el margen para KV cache es menor y puede requerir reducir `--max-model-len` o `--max-num-seqs`.
- Cabe en GPU de consumo: no en BF16 completo; para 24 GB o menos sería necesario recurrir a las variantes NVFP4, AWQ o FP8 publicadas por el autor o a una cuantización propia.
- Opciones de despliegue: vLLM con el build Qwen4 probado en R30 (`0.1.dev26393+gf247de72b`, imagen `vllm/vllm-openai@sha256:5db74326...`), con `--trust-remote-code`, `--kv-cache-dtype nvfp4`, indexer KV en FP8, chunked prefill y CUDA graphs en modo `FULL_AND_PIECEWISE`. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la verificación R30 solo confirma funcionamiento en streaming a C4, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BF16-CS-v1 (este) | 56,82 B (MoE) | 65.536 | cs, en | Apache 2.0 | safetensors BF16 |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | Apache 2.0 (según base del merge) | safetensors |
| Qwen4-35B-A3B-NVFP4-CS-v1 | mismo modelo, cuantizado | 65.536 (misma receta) | cs, en | Apache 2.0 | NVFP4 |
| Qwen4-35B-A3B-AWQ-CS-v1 | mismo modelo, cuantizado | no disponible | cs, en | Apache 2.0 | AWQ |
| Qwen4-35B-A3B-FP8-CS-v1 | mismo modelo, cuantizado | no disponible | cs, en | Apache 2.0 | FP8 |

Las tres variantes cuantizadas del mismo autor comparten el merge CS-v1 y difieren en formato y requisitos de VRAM; este checkpoint es el único en BF16 y el que sirve de referencia de bytes para las demás. No se dispone de datos de rendimiento comparado con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La evaluación R30 es muy reducida: cuatro peticiones en streaming y comprobaciones puntuales; no cubre throughput, calidad amplia en checo, visión ni MTP.
- En R30 el modelo añadió una interpretación no solicitada al pedírsele copiar un código literal, lo que indica riesgo de desviación en tareas de copia exacta y, por extensión, de alucinación en instrucciones estrictas.
- El soporte de idiomas declarado se limita a checo e inglés; el rendimiento en castellano u otras lenguas no está documentado.
- El despliegue depende de un build concreto de vLLM con flags específicos (`--engram-config`, `--attention-config.indexer_kv_dtype`, `--reasoning-effort-map`); versiones estándar de vLLM pueden no reconocerlos.
- El contexto máximo verificado es de 65.536 tokens en una GPU de 96 GB; con menos VRAM habrá que reducirlo y no se documenta el contexto nativo del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del merge GEC ni sobre sesgos heredados del modelo base, que no se documentan.
- El repositorio tiene 81 descargas y 0 likes en el momento de la consulta, con verificación comunitaria escasa; conviene validar el manifiesto de integridad antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inferRouter/Qwen4-35B-A3B-BF16-CS-v1
- Variante NVFP4: https://huggingface.co/inferRouter/Qwen4-35B-A3B-NVFP4-CS-v1
- Variante AWQ: https://huggingface.co/inferRouter/Qwen4-35B-A3B-AWQ-CS-v1
- Variante FP8: https://huggingface.co/inferRouter/Qwen4-35B-A3B-FP8-CS-v1
- Modelo base Qwen (revisión fijada): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Adaptador EuroGEC-QSA (revisión fijada): https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA/tree/a0701cc293c37a8ef9df51a8253b0cd0001ef351
- Release de pesos con manifiesto: https://huggingface.co/inferRouter/Qwen4-35B-A3B-BF16-CS-v1/tree/a087994dff8f8d3240888a1e57e6894510794189
- Historial de benchmarks del autor: https://inferrouter.com/blog/benchmarky-qwen4-35b-a3b-rtx-5090
- InferRouter: https://inferrouter.com/
