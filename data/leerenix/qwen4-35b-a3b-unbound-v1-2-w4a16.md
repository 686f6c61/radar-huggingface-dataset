# LeereNix/Qwen4-35B-A3B-Unbound-v1.2-W4A16

## Resumen

Qwen4-35B-A3B-Unbound-v1.2-W4A16 es una cuantizacion GPTQ INT4 W4A16 del modelo `nokeepai/Qwen4-35B-A3B-Unbound` (v1.2), una variante "uncensored" (sin los filtros de rechazo habituales) del modelo fundacional `Qwen/Qwen4-35B-A3B` de Alibaba Qwen. El autor de la cuantizacion es LeereNix, que publica el artefacto listo para servir con vLLM. Se trata de un modelo MoE multimodal (image-text-to-text) con 56.823.261.843 parametros totales almacenados en safetensors, aunque el nombre comercial indica 35B-A3B, es decir, 35 mil millones de parametros totales con 3 mil millones activos por token.

El problema que resuelve es el de desplegar un MoE multimodal de gran tamano en hardware asequible: la receta comprime unicamente los expertos enrutados a INT4, mantiene en BF16 las capas sensibles (atencion, Gated DeltaNet, routers, vision tower, MTP head) y almacena la tabla PLE n-gram de 38 GiB en FP8, reduciendo el repositorio a 45,4 GB y permitiendo ejecutarlo en 2x24 GB con tensor parallelism o en una unica GPU de 48+ GB.

Es relevante ahora porque combina varias tecnicas de 2026 (MoE con atencion hibrida QSA + Gated DeltaNet, decodificacion especulativa DFlash2, MTP head propio, soporte de LoRA dinamico en vLLM) en un unico artefacto cuantizado con licencia Apache-2.0. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de redactar esta ficha, y no se han publicado resultados de benchmarks propios de esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (QSA + Gated DeltaNet), multimodal image-text-to-text, con MTP head y tabla PLE n-gram |
| Parametros totales | 56.823.261.843 (safetensors); nombre comercial 35B-A3B |
| Parametros activos | aproximadamente 3B por token (segun denominacion A3B; no disponible el desglose exacto) |
| Longitud de contexto | hasta 262.144 tokens en el ejemplo de despliegue vLLM (`--max-model-len 262144`) |
| Tipos de cuantizacion | GPTQ INT4 W4A16 (group_size=128, escalas BF16) solo en expertos enrutados; BF16 en atencion, GDN, routers, shared expert, vision tower, embed_tokens, lm_head y MTP; FP8-E4M3 en tabla PLE |
| Idiomas soportados | en, zh, ru, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, compatible con vLLM); incluye `tokenizer-compat/` para builds antiguos |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer MoE con atencion hibrida: capas de self-attention con QSA e indexer, capas de atencion lineal basadas en Gated DeltaNet, y una capa MoE con 40 capas x 256 expertos enrutados (30.720 proyecciones lineales en total: gate_proj, up_proj y down_proj por experto). Incluye ademas un shared expert con su gate, routers `mlp.gate`, mixers de hyper-conexion, un vision tower (`model.visual`) para entrada de imagenes y una tabla PLE (per-layer embedding) n-gram de 38 GiB en BF16. El modelo Unbound v1.2 anade un MTP head propio (31 tensores en `model_mtp.safetensors`) para decodificacion multi-token.

Sobre el entrenamiento del modelo fundacional no se proporciona informacion en la model card disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO: no disponible). Lo que si se documenta es el proceso de cuantizacion: se aplico `GPTQModifier` de LLM Compressor con `moe_calibrate_all_experts=True` y `dampening_frac=0.01`, calibrado sobre 256 prompts barajados de `mlabonne/harmless_alpaca` renderizados con la plantilla de chat del modelo y `enable_thinking=False`. La innovacion tecnica clave es la receta selectiva: solo los expertos enrutados se comprimen a INT4 simetrico con escalas BF16 y `group_size=128` en formato `pack-quantized` de compressed-tensors, sin `g_idx` ni ordenacion de activaciones, para compatibilidad con el kernel MoE de vLLM. La tabla PLE se reutiliza byte a byte desde `Qwen/Qwen4-35B-A3B-FP8` en FP8-E4M3, con `text_config.ple_embedding_dtype: "float8_e4m3fn"`.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 262.144 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante vision tower en BF16.
- Generacion de codigo y soporte de tool calling: el ejemplo de despliegue usa `--tool-call-parser qwen3_coder`.
- Modo de razonamiento configurable mediante plantilla de chat (`enable_thinking`), con parser `qwen3` en vLLM.
- Decodificacion especulativa DFlash2: compatible con el draft model W4A16 oficial de `Qwen4-35B-A3B` con `k=7`, sin regresion de acceptance rate frente a `Heretic-W4A16`.
- Decodificacion multi-token mediante MTP head propio del modelo Unbound v1.2.
- Soporte de LoRA dinamico en vLLM sobre las proyecciones de atencion y Gated DeltaNet (`q_proj k_proj v_proj o_proj in_proj_qkv in_proj_z in_proj_b in_proj_a out_proj`).
- Capacidades multilingues en ingles, chino, ruso y otros idiomas (multilingual).
- Variante "uncensored": el modelo base Unbound ha sido ajustado para reducir rechazos, lo que amplia el rango de respuestas pero incrementa el riesgo de contenido inapropiado.

## Casos de uso

- Atencion al cliente automatizada con contexto largo: la ventana de 262.144 tokens permite mantener historiales de conversacion extensos y documentos de referencia en el mismo contexto, con tool calling para consultar sistemas internos.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, formularios escaneados o graficos combinados con texto, usando el vision tower en BF16 sin perdida de precision.
- Generacion de codigo en produccion: el soporte de `qwen3_coder` como tool-call parser y de LoRA dinamico permite integrar el modelo en pipelines de CI/CD con adaptadores especificos por repositorio, ajustados sobre el modelo BF16 y cargados en caliente.
- Agentes multi-paso: la combinacion de modo thinking, tool calling y contexto largo lo hace adecuado para orquestacion de tareas con varias llamadas a herramientas y razonamiento intermedio.
- Despliegue en laboratorio con hardware limitado: con 2xRTX 3090 (2x24 GB) en TP=2, KV cache FP8 y offload de PLE a disco, un equipo de investigacion puede servir un MoE multimodal de 35B sin cluster dedicado.
- Investigacion sobre modelos sin censura: util para estudiar sesgos, comportamientos de rechazo y alineacion en entornos controlados, dado que el modelo base Unbound elimina parte de los filtros.
- Traduccion y procesamiento multilingue (en, zh, ru): adecuado para pipelines que combinan contenido en estos idiomas con contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente afirma que la compatibilidad con DFlash2 se verifico "sin regresion de acceptance rate comparado con Heretic-W4A16", pero no aporta cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 45,4 GB en disco; con KV cache FP8 y offload de PLE a disco, el autor indica que cabe en 2x24 GB con TP=2 o en una unica GPU de 48+ GB.
- GPU recomendadas: 2xRTX 3090 (24 GB cada una) en tensor parallelism, o una GPU unica de 48 GB o mas (A6000, L40S, A100 80 GB, H100).
- Cabe en GPU consumer: si, en configuracion de 2x24 GB (por ejemplo, 2xRTX 3090) con `--tensor-parallel-size 2`, `--kv-cache-dtype fp8` y `--engram-config '{"disk_offload":true}'`. No cabe en una unica GPU consumer de 24 GB.
- Opciones de despliegue: vLLM es el motor objetivo documentado (compressed-tensors, parser `qwen3`, tool-call parser `qwen3_coder`, LoRA dinamico, DFlash2). No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El uso de decodificacion especulativa DFlash2 (k=7) y MTP head sugiere mejoras de throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| LeereNix/Qwen4-35B-A3B-Unbound-v1.2-W4A16 | 56,8B totales (3B activos) | 262.144 | INT4 W4A16 + FP8 PLE | Apache-2.0 | Objeto de esta ficha; 0 descargas |
| darrellbest/Qwen4-35B-A3B-Heretic-W4A16 | mismo base 35B-A3B | no disponible | INT4 W4A16 + FP8 PLE | Apache-2.0 | Receta original de cuantizacion; variante Heretic en lugar de Unbound |
| nokeepai/Qwen4-35B-A3B-Unbound | mismo base 35B-A3B | no disponible | BF16 | Apache-2.0 | Modelo base sin cuantizar del que deriva esta ficha |
| Qwen/Qwen4-35B-A3B-FP8 | mismo base 35B-A3B | no disponible | FP8 | Apache-2.0 | Version oficial FP8 de Qwen; fuente de la tabla PLE |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; al ser una variante "uncensored", la reduccion de rechazos puede aumentar la generacion de contenido no verificado o inapropiado.
- Sesgos conocidos: no disponibles; el calibrado de la cuantizacion uso `mlabonne/harmless_alpaca`, un dataset de prompts "harmless", lo que puede introducir sesgo en la distribucion de calibracion de los expertos.
- Limitaciones de idioma: solo se declaran en, zh, ru y "multilingual"; el rendimiento en castellano no esta verificado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Unbound elimina filtros de seguridad, por lo que el despliegue en produccion requiere moderacion externa y evaluacion legal.
- La cuantizacion INT4 solo afecta a los expertos enrutados; la calidad puede degradarse frente al BF16 en tareas que dependan fuertemente de esos expertos, sin que se hayan publicado metricas de la perdida.
- Compatibilidad limitada: solo se documenta vLLM; no hay soporte confirmado para llama.cpp, Ollama o TGI. Se incluye `tokenizer-compat/` para builds antiguos, lo que sugiere fricciones con versiones no actualizadas.
- El offload de PLE a disco anade latencia dependiente del almacenamiento; el rendimiento real en 2x24 GB puede variar segun el disco.
- Modelo con 0 descargas y 0 likes: sin validacion de la comunidad ni reportes independientes de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/LeereNix/Qwen4-35B-A3B-Unbound-v1.2-W4A16
- Modelo base sin cuantizar: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo fundacional: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 oficial (fuente de la tabla PLE): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Receta de cuantizacion de referencia: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-W4A16
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
