# LeereNix/Qwen4-35B-A3B-Unbound-v1.4-W4A16

## Resumen

Qwen4-35B-A3B-Unbound-v1.4-W4A16 es una cuantización GPTQ INT4 W4A16 del modelo sin censura nokeepai/Qwen4-35B-A3B-Unbound (v1.4), a su vez derivado del modelo base Qwen/Qwen4-35B-A3B. La publica el usuario LeereNix en Hugging Face y está empaquetada específicamente para vLLM mediante compressed-tensors, con un tamaño total en disco de aproximadamente 42,3 GiB.

El modelo conserva la arquitectura MoE de Qwen4-35B-A3B: 40 capas con 256 expertos enrutados por capa (30.720 proyecciones lineales de expertos), atención con indexer y capas Gated DeltaNet, además de una torre de visión y una tabla PLE de n-gramas por capa. La cuantización comprime únicamente los expertos enrutados a INT4 simétrico con escalas BF16 (group_size=128), mientras que atención, Gated DeltaNet, routers, shared_expert, embeddings, lm_head, torre visual y la cabeza MTP permanecen en BF16. La tabla PLE de 38 GiB se distribuye en FP8-E4M3 (~19,1 GiB).

Su relevancia radica en que permite desplegar un modelo multimodal MoE de gran tamaño con decodificación especulativa DFlash2 y adaptadores LoRA dinámicos en configuraciones de 2×24 GB con tensor parallelism o en una sola GPU de 48+ GB, manteniendo las capas sensibles en precisión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención QSA + indexer, capas Gated DeltaNet, hyper-connection mixers, torre de visión y tabla PLE de n-gramas por capa |
| Parametros totales | No disponible (el ID indica 35B-A3B; el recuento de parámetros no está verificado) |
| Parametros activos | No disponible (el ID indica A3B, es decir, ~3B activos, sin verificar) |
| Longitud de contexto | Hasta 262.144 tokens en el ejemplo de despliegue con vLLM (`--max-model-len 262144`) |
| Tipos de cuantizacion | GPTQ INT4 W4A16 simétrico (group_size=128) en expertos enrutados; BF16 en capas densas/atención/GDN; FP8-E4M3 en tabla PLE; KV cache FP8 opcional |
| Idiomas soportados | Inglés, chino, ruso y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`compressed-tensors` / `pack-quantized`), con shards PLE FP8 (`model-ple-fp8-00001..00005.safetensors`) y `model_mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y 256 expertos enrutados por capa, combinando atención con QSA e indexer, capas de atención lineal Gated DeltaNet y hyper-connection mixers. Incluye una torre de visión para entrada image-text-to-text, una tabla PLE (per-layer embedding) de n-gramas de 38 GiB en BF16 en el modelo original y una cabeza MTP (multi-token prediction) propia de la versión Unbound v1.4.

La cuantización se realizó con LLM Compressor mediante `GPTQModifier` con `moe_calibrate_all_experts=True` y `dampening_frac=0.01`, calibrada sobre 256 prompts barajados de `mlabonne/harmless_alpaca` renderizados con la plantilla de chat del modelo (`enable_thinking=False`). Solo los 30.720 expertos enrutados se comprimen a INT4 con escalas BF16 y `group_size=128`, sin `g_idx` ni ordenación de activaciones, para compatibilidad con el kernel MoE de vLLM. La tabla PLE se toma byte a byte de Qwen/Qwen4-35B-A3B-FP8 con `text_config.ple_embedding_dtype: "float8_e4m3fn"`. No se detalla en la información disponible el proceso de entrenamiento del modelo base ni del ajuste Unbound (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text, con torre de visión en BF16).
- Soporte de modo de razonamiento mediante etiquetas think, con parser `qwen3` en vLLM.
- Tool calling / function calling mediante el parser `qwen3_coder`.
- Decodificación especulativa DFlash2 con el draft model W4A16 oficial (`k=7`), verificado sin regresión en tasa de aceptación.
- Cabeza MTP (multi-token prediction) incluida en `model_mtp.safetensors` (31 tensores).
- Soporte de adaptadores LoRA dinámicos en vLLM sobre proyecciones de atención y Gated DeltaNet (`q_proj k_proj v_proj o_proj in_proj_qkv in_proj_z in_proj_b in_proj_a out_proj`).
- Capacidades multilingües en inglés, chino, ruso y otros idiomas.
- Modelo sin censura (Unbound), orientado a respuestas sin filtros editoriales.

## Casos de uso

- Atención al cliente automatizada: con hasta 262.144 tokens de contexto y tool calling vía `qwen3_coder`, puede gestionar conversaciones multi-turno largas e invocar APIs internas de pedidos o soporte.
- Generación de código en producción: el soporte de function calling y el parser de razonamiento permiten integrarlo en pipelines de CI/CD para revisión de código, generación de tests o agentes de reparación.
- Análisis de documentos e imágenes: la torre de visión en BF16 permite extraer información de capturas, diagramas o PDFs renderizados combinados con contexto textual extenso.
- Asistentes de investigación multilingües: cubre inglés, chino y ruso con contexto largo, útil para resumen y síntesis de corpus técnicos.
- Agentes multi-paso: la cabeza MTP y la decodificación especulativa DFlash2 reducen latencia en bucles de razonamiento con múltiples llamadas a herramientas.
- Despliegue con adaptadores LoRA por cliente: al mantener atención y Gated DeltaNet en BF16, se pueden cargar LoRA dinámicos en vLLM sin recuantizar el modelo.
- Evaluación de modelos sin censura: útil para investigación sobre comportamiento de modelos sin filtros editoriales en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño en disco: ~42,3 GiB totales (repo de 45,4 GB), con tabla PLE FP8 de ~19,1 GiB.
- GPU recomendadas: 2×24 GB (por ejemplo, 2×RTX 3090) con `--tensor-parallel-size 2`, o una sola GPU de 48+ GB (A6000, A100 80 GB, H100).
- No cabe en una GPU consumer de 24 GB en solitario; sí en configuraciones dual-GPU de 24 GB con TP=2.
- Despliegue: vLLM con compressed-tensors; ejemplo oficial con `--kv-cache-dtype fp8`, `--engram-config '{"disk_offload":true}'`, `--reasoning-parser qwen3` y `--tool-call-parser qwen3_coder`.
- Offload de PLE a disco disponible mediante `disk_offload` para reducir huella de VRAM.
- Latencia y throughput: no disponibles en la información proporcionada; se menciona compatibilidad con DFlash2 (`k=7`) para decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| LeereNix/Qwen4-35B-A3B-Unbound-v1.4-W4A16 | 35B-A3B (sin verificar) | 262.144 tokens | INT4 W4A16 en expertos, BF16 en resto, PLE FP8 | Apache-2.0 | Cuantización del Unbound v1.4 para vLLM |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B-A3B (sin verificar) | No disponible | BF16 | Apache-2.0 | Modelo sin censura original, sin cuantizar |
| Qwen/Qwen4-35B-A3B-FP8 | 35B-A3B (sin verificar) | No disponible | FP8 | Apache-2.0 | Versión FP8 oficial; fuente de la tabla PLE |
| darrellbest/Qwen4-35B-A3B-Heretic-W4A16 | 35B-A3B (sin verificar) | No disponible | INT4 W4A16 + PLE FP8 | No disponible | Receta de cuantización de referencia, variante Heretic |

## Limitaciones y advertencias

- Modelo sin censura (Unbound): puede generar contenido sensible o inapropiado; requiere filtros y políticas de uso en producción.
- La cuantización INT4 en expertos puede degradar ligeramente la calidad frente al modelo BF16 original; no se han publicado benchmarks que lo cuantifiquen.
- El tamaño de parámetros del ID (35B-A3B) no está verificado en la información disponible.
- La tabla PLE FP8 (~19,1 GiB) y el offload a disco añaden complejidad operativa y latencia de E/S.
- El soporte de LoRA dinámico requiere pasar `--lora-target-modules` para evitar asignar slots a los 256×40 expertos enrutados.
- Se incluye `tokenizer-compat/` para versiones antiguas de vLLM/Transformers; sin él puede fallar la carga de la plantilla de chat.
- Licencia Apache-2.0 heredada de Qwen4 y Unbound; verificar obligaciones de atribución en uso comercial.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/LeereNix/Qwen4-35B-A3B-Unbound-v1.4-W4A16
- Modelo base sin censura: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo fundacional: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Receta de cuantización de referencia: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-W4A16
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
