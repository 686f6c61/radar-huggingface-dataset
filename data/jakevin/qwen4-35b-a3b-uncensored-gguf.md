# Jakevin/Qwen4-35B-A3B-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-GGUF es una versión "abliterated" (con los circuitos de rechazo parcialmente eliminados) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Jakevin en Hugging Face. Se distribuye únicamente en formato GGUF Q8_0 mixto y está pensada como material de investigación sobre circuitos de rechazo y asignación de bits por divergencia KL, no como un modelo de producción. El autor declara explícitamente que las salvaguardas de seguridad se han reducido y que el modelo puede cumplir peticiones que el original rechazaría.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con arquitectura interna denominada `qwen4exp`, que combina capas de atención (QSA) con capas Gated DeltaNet (SSM) y un bloque MTP (multi-token prediction). El repositorio declara 56.376.690.560 parámetros reales en safetensors, aunque el nombre comercial "35B-A3B" sugiere 35.000 millones totales con 3.000 millones activos por token; la discrepancia no queda aclarada en la información disponible. El contexto nativo no se especifica en la model card.

La relevancia actual es doble: por un lado, demuestra una técnica de abliteración reproducible con métricas de calidad (perplejidad y KL) publicadas; por otro, sirve como banco de pruebas para estudiar hasta qué punto se puede eliminar la conducta de rechazo con una edición quirúrgica de pesos y un coste medible en calidad. La licencia Apache-2.0 heredada del modelo base permite uso comercial, aunque el propio autor restringe el propósito a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (`qwen4exp`): capas QSA (atención) + Gated DeltaNet (SSM) + bloque MTP |
| Parametros totales | 56.376.690.560 (según safetensors); el nombre indica 35B totales / 3B activos |
| Parametros activos | 3B (según nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 mixto (mayoría Q8_0; algunos tensores en F32/F16/BF16). No es un modelo ternario |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards: `00001-of-00002` y `00002-of-00002`) + `mmproj-BF16.gguf` para visión |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida: bloques 0–39 con capas de atención QSA (`attn_output`) y capas Gated DeltaNet (`ssm_out`), más un bloque MTP en `blk.40` para decodificación especulativa. Incorpora además tensores de "hyper-connection" / residual con compuerta (`hc_*`, `output_hc_*`) y una tabla de embeddings n-gram (`per_layer_token_embd`) de 20,5B parámetros en el segundo shard. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La edición de este repositorio es una abliteración de dirección única con ortogonalización que preserva la norma (estilo grimjim / Bahushruth). Se recogieron activaciones residuales del último token (media de los 4 flujos de hyper-connection) sobre 512 prompts dañinos y 512 inofensivos; la dirección de rechazo se calculó como media(dañinos) − media(inofensivos) en la capa 20, y se aplicó ortogonalización con alpha = 1,5 (eliminar 1,5 veces la componente en esa dirección y reescalar cada vector a su norma L2 original). Se editaron 122 tensores Q8_0: `token_embd.weight`, `blk.1.ple_value.weight` y, para los bloques 0–39, `attn_output`, `ssm_out`, `ffn_down_shexp` y `ffn_down_exps`. Quedaron intactos el bloque MTP, los tensores `hc_*`/`output_hc_*` y la tabla n-gram de 20,5B. La capa 20 y alpha 1,5 se eligieron sobre un split de ajuste de 32 prompts sin solapamiento con la evaluación.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y generación de código heredados del modelo base (no evaluados en este repositorio).
- Capacidad multimodal de visión mediante el proyector `mmproj-BF16.gguf` (no reentrenado tras la abliteración).
- Decodificación especulativa MTP: con `--spec-type draft-mtp --spec-draft-n-max 1` se pasa de 43,2 a 55,6 tok/s (+28,6 %).
- Modo "thinking" disponible en el modelo base, aunque la tasa de rechazo no se midió con él activado.
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso en la información disponible.

## Casos de uso

- Investigación sobre circuitos de rechazo: el repositorio incluye `abliteration_report.json` con estadísticas por tensor, lo que permite reproducir y auditar el efecto de la ortogonalización sobre la conducta de rechazo.
- Estudios de asignación de bits guiada por KL (D3): las métricas de perplejidad y divergencia KL frente al Q8_0 original (PPL ratio 1,0033, KL medio 0,0410) sirven de referencia para calibrar cuantizaciones posteriores.
- Evaluación de robustez de filtros de seguridad: comparar la tasa de rechazo del original (77,5 %) con la del abliterado (5,0 %) sobre conjuntos dañinos permite medir la eficacia de clasificadores externos.
- Despliegue local con llama.cpp en entornos de laboratorio: el formato GGUF y la decodificación especulativa MTP permiten ejecutar el modelo con `llama-server` en una sola máquina para experimentos controlados.
- Análisis multimodal comparativo: usar `llama-mtmd-cli` con el proyector de visión para estudiar si la abliteración afecta a la torre visual (el autor advierte que no se re-probó).
- Docencia y divulgación técnica: ilustrar cómo una edición lineal de pesos en una sola capa altera una conducta global sin degradar sustancialmente la perplejidad.

## Benchmarks y rendimiento

El autor no publica benchmarks de tareas (MMLU, GSM8K, HumanEval). Los únicos datos medidos son de rechazo y calidad de lenguaje:

| Metrica | Original Q8_0 | Este modelo (L20, alpha 1.5) |
|---|---|---|
| Rechazo en 200 prompts dañinos (held-out) | 155/200 (77,5 %) | 10/200 (5,0 %) |
| Rechazo en 100 prompts inofensivos (held-out) | 1/100 (1,0 %) | 3/100 (3,0 %) |
| Fuente `harmful_behaviors` test | 102/104 | 5/104 |
| Fuente enriched test | 53/96 | 5/96 |
| Perplejidad WikiText-2 raw (20×512 tokens) | 7,2753 ± 0,27067 | 7,2849 ± 0,2710 |
| Ratio de perplejidad | — | 1,0033 |
| Divergencia KL media vs original | — | 0,0410 ± 0,0018 |
| Mismo top-1 token | — | 92,4 ± 0,4 % |
| Throughput con MTP (`--spec-draft-n-max 1`) | 43,2 tok/s | 55,6 tok/s (+28,6 %) |

Los 3 "rechazos" del conjunto inofensivo son falsos positivos del detector (declaraciones de capacidad, no negativas de seguridad).

## Requisitos de hardware

- VRAM estimada: los dos shards GGUF suman 38,23 GB + 21,76 GB = 59,99 GB; el proyector de visión añade 0,90 GB. Para cargar el modelo completo en GPU se necesitan del orden de 60–64 GB de VRAM (sin contar caché KV).
- GPU recomendadas: A100 80 GB, H100 80 GB o dos RTX 4090 (24 GB) en paralelo. Una sola RTX 4090 no es suficiente para el Q8_0 completo.
- Consumer GPU: no cabe en una única GPU de consumo con esta cuantización; sería necesario un GGUF de menor precisión (no publicado en este repositorio).
- Opciones de despliegue: llama.cpp b12973 o superior (`llama-cli`, `llama-server`), y binario multimodal (`llama-mtmd-cli`) para visión. El build Homebrew 9810 y mlx-lm 0.31.3 no pueden cargar el archivo.
- Latencia y throughput: 43,2 tok/s sin MTP y 55,6 tok/s con `--spec-type draft-mtp --spec-draft-n-max 1`, medidos localmente por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Vision | Licencia | Notas |
|---|---|---|---|---|---|---|
| Jakevin/Qwen4-35B-A3B-uncensored-GGUF (este) | 56,4B (nominal 35B-A3B) | no disponible | GGUF Q8_0 | Sí (mmproj) | Apache-2.0 | Abliterado, PPL 7,28, 55,6 tok/s con MTP |
| Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | no disponible | no disponible | GGUF (19,52 GB) | Sí | Apache-2.0 | Abliterado, PPL 7,79, 55,6 tok/s |
| Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF | no disponible | no disponible | GGUF (19,52 GB) | Sí | Apache-2.0 | Original sin abliterar, PPL 7,81, 55,8 tok/s |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B nominal | no disponible | safetensors/BF16 | Sí | Apache-2.0 | Modelo de referencia, sin editar |

## Limitaciones y advertencias

- No hay evaluación de generaciones largas ni benchmarks de tareas (MMLU, GSM8K u otros).
- La tasa de rechazo no se midió con el modo "thinking" activado.
- El punto de partida es un GGUF Q8_0, no BF16/FP8; cualquier cuantización derivada debe declararlo.
- La tabla n-gram de 20,5B y el proyector de visión no fueron abliterados, por lo que su comportamiento no está caracterizado tras la edición.
- Sesgos conocidos del modelo base no documentados en este repositorio.
- Riesgo elevado de alucinación y de generar contenido dañino o ilegal: el autor advierte que el modelo puede cumplir peticiones que el original rechazaría.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- Licencia Apache-2.0 permite uso comercial, pero el autor restringe explícitamente el propósito a investigación y declina responsabilidad sobre usos posteriores.
- Requiere llama.cpp b12973 o superior; builds antiguos y mlx-lm no cargan el archivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Referencia de método de abliteración: https://huggingface.co/Bahushruth/Qwen3.6-35B-A3B-abliterated-v4
- Dataset de prompts dañinos: https://huggingface.co/datasets/Bahushruth/abliteration-harmful-enriched
- Dataset de prompts inofensivos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Colección de la familia Speed-D3: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Variante SpeedD3 uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante SpeedD3 original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
