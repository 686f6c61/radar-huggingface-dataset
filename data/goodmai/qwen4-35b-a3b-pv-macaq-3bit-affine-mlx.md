# goodmai/Qwen4-35B-A3B-PV-MACaQ-3bit-Affine-MLX

## Resumen

`goodmai/Qwen4-35B-A3B-PV-MACaQ-3bit-Affine-MLX` es una cuantización de 3 bits en formato affine MLX del modelo `Qwen/Qwen4-35B-A3B`, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos. La cuantización la ha publicado el usuario `goodmai` y está optimizada para Apple Silicon, empleando el formato MACaQ (quantization-aware con rotación Walsh-Hadamard de 64 elementos, escalado por experto y refinado PV flip-refine) junto con el runtime Basalt para streaming de tablas N-Gram desde SSD.

El interés de esta ficha radica en que permite ejecutar un modelo MoE de 35B en un Mac con 24 GB de memoria unificada: los pesos residentes ocupan 14,97 GiB, mientras que las tablas PLE N-Gram (11,92 GiB) se transmiten desde disco bajo demanda. El checkpoint completo ocupa 26,89 GiB repartidos en 13 shards. La licencia heredada del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, `qwen4_moe`), con capas de atención densa, GDN, expertos compartidos, HC y PLE |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MACaQ 3-bit affine (g=64, WHT-64, pre_scale por experto, PV flip-refine) para MoE enrutado; MACaQ 4-bit affine (g=64) para proyecciones densas; 6-bit affine (g=64) para `embed_tokens` y `lm_head`; 4-bit affine (g=32) para tablas PLE N-Gram; BF16 para normas y routers |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 13 shards, 26,89 GiB totales; 14,97 GiB residentes en RAM |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen4-35B-A3B`, un transformer MoE con 40 capas y 256 expertos enrutados por capa, más expertos compartidos, capas de atención densa, capas GDN (probablemente *Gated DeltaNet* u operador lineal equivalente), proyecciones HC y PLE (tablas N-Gram de 16 tablas de tamaño primo, 160.003.086 × 128). El checkpoint publicado elimina la torre visual (`model.visual.*`) y la cabeza MTP (`mtp.*`), dejando únicamente el modelo de lenguaje (`language_model_only: true`).

La cuantización aplica rotación Walsh-Hadamard de 64 elementos (WHT-64) antes del redondeo affine, un `pre_scale` por experto y refinado PV flip-refine sobre los pesos. Según las métricas del autor, el SQNR en espacio de pesos mejora respecto a RTN base: +1,17 dB en el MoE enrutado (de 14,37 a 15,53 dB) y +0,97 dB en proyecciones densas (de 21,22 a 22,19 dB). Las normas `w` crudas de HF se conservan sin plegar `+1.0`, y los pesos `*_hyper_connection.block_inject_weight` se mantienen en BF16 separados. El `conv1d.weight` se almacena en layout MLX canónico `[C, K, 1]`.

No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens, ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y matemáticas: capacidades esperables del modelo base Qwen4, no verificadas en la información disponible.
- Generación de código: no verificada en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el runtime Basalt expone endpoints MCP (`basalt serve --mcp`) y APIs compatibles con OpenAI y Anthropic, lo que sugiere integración con flujos de agentes, aunque no se detalla el soporte nativo del modelo.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: modo texto únicamente (torre visual eliminada); tablas PLE N-Gram para memoria de contexto largo transmitidas desde SSD.

## Casos de uso

- Asistente local en Mac con 24 GB de RAM: el modelo cabe con 14,97 GiB residentes, permitiendo ejecución completamente local sin GPU dedicada, útil para prototipado y privacidad de datos.
- Servidor de inferencia local compatible con OpenAI y Anthropic: mediante `basalt serve --model ... --rest`, se puede exponer una API `/v1/*` y `/v1/messages` para sustituir llamadas a la nube en entornos de desarrollo.
- Agentes con herramientas vía MCP: `basalt serve --mcp` permite conectar el modelo a servidores MCP, adecuado para flujos de automatización de escritorio o asistentes personales en macOS.
- Evaluación de cuantización MoE de bajo bit: investigadores pueden comparar SQNR y calidad de salida frente a RTN u otras técnicas (AWQ, GPTQ) usando el checkpoint como referencia reproducible.
- Chat conversacional de contexto largo con streaming de tablas N-Gram: el diseño `NGramRowStore` permite almacenar 11,92 GiB de embeddings PLE en SSD y cargarlos por filas, útil para aplicaciones que requieren memoria de n-gramas extensa sin inflar la RAM.
- Experimentación con formatos MLX y `swift-transformers`: el repositorio incluye `tokenizer.json` y `chat_template.jinja` en la raíz, facilitando su carga directa en pipelines Swift/MLX para investigación en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor únicamente reporta métricas de reconstrucción en espacio de pesos (SQNR):

| Grupo | Baseline RTN | PV-MACaQ Final | Ganancia |
|---|---:|---:|---:|
| MoE enrutado (3-bit MACaQ g64, 120 tensores SwitchLinear) | 14,37 dB | 15,53 dB | +1,17 dB |
| Proyecciones densas (4-bit MACaQ g64, 424 tensores Linear) | 21,22 dB | 22,19 dB | +0,97 dB |
| `embed_tokens` y `lm_head` (6-bit affine g64) | — | 33,35 dB | — |
| Embeddings PLE N-Gram (4-bit affine g32, 16 tablas primas) | — | 22,40 dB | — |

## Requisitos de hardware

- RAM residente: 14,97 GiB de pesos en memoria unificada; el autor indica que cabe en un Mac de 24 GB.
- Almacenamiento: 26,89 GiB para el checkpoint completo en 13 shards; las tablas PLE (11,92 GiB) se transmiten desde SSD.
- GPU/SoC: optimizado para Apple Silicon (tag `apple-silicon`). No se mencionan GPU NVIDIA (A100, H100, RTX 4090) en la información disponible; el formato MLX no es directamente compatible con CUDA.
- Despliegue: runtime Basalt (`basalt serve --model goodmai/Qwen4-35B-A3B-PV-MACaQ-3bit-Affine-MLX --rest`), con APIs OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`--mcp`). Compatibilidad con `mlx-lm` y `swift-transformers` indicada por la promoción de tokenizadores a la raíz.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `Qwen/Qwen4-35B-A3B` (base) | 35B totales / 3B activos | no disponible | safetensors BF16 (HF) | Apache 2.0 | Modelo original sin cuantizar; requiere mucha más RAM |
| `goodmai/Qwen4-35B-A3B-PV-MACaQ-3bit-Affine-MLX` | 35B / 3B | no disponible | MLX safetensors, 3-bit MACaQ | Apache 2.0 | Cuantizado para Apple Silicon; 14,97 GiB residentes |
| Alternativas cuantizadas de Qwen4-35B-A3B (GGUF, AWQ, etc.) | 35B / 3B | no disponible | GGUF / AWQ | Apache 2.0 | No se dispone de referencias concretas en la información proporcionada |

No se dispone de datos comparativos de rendimiento de tarea frente a estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación: no evaluado en la información disponible; la cuantización de 3 bits en el MoE enrutado puede degradar la calidad respecto al modelo BF16 (SQNR de 15,53 dB es bajo en términos absolutos).
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 (permite uso comercial con atribución). El autor advierte que cada repositorio de modelo lleva su propia licencia de pesos.
- Caveats para producción:
  - El recuento de parámetros del nombre (35B-A3B) no está verificado.
  - El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA sin reconversión.
  - El streaming de tablas PLE desde SSD introduce dependencia de la latencia y el ancho de banda del disco.
  - La torre visual y la cabeza MTP están eliminadas: no hay capacidades de visión ni de decodificación especulativa MTP.
  - Solo se han publicado métricas de SQNR, no de calidad de generación; se recomienda validación propia antes de uso en producción.
  - El repositorio tiene 376 descargas y 0 likes en el momento de la consulta; es un artefacto de comunidad sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen4-35B-A3B-PV-MACaQ-3bit-Affine-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Basalt v0.23.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (`llms.txt`): https://bas-alt.vercel.app/llms.txt
- ModelScope Index (`goodmai/Basalt`): https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
