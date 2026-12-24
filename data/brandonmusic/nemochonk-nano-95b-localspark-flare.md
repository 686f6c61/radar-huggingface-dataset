# brandonmusic/NemoChonk-Nano-95B-LocalSpark-FLARE

## Resumen

LocalSpark-FLARE es un paquete de ejecución preparado y firmado para el runtime Hyperflare (Flare) v0.7.7 sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral AI (revisión `9cd610c3`). Lo publica el usuario `brandonmusic` y su propósito no es entrenar un modelo nuevo, sino aplicar un adaptador de decodificación especulativa («LocalSpark Mode B») sobre el predictor multi-token (`mtp_layers.0`) del checkpoint original, dejando los 40 bloques del transformer objetivo, el codificador de visión Pixtral, el tokenizador y la `lm_head` completamente congelados.

El modelo base es un transformer híbrido MoE de 95 B de parámetros totales con ~7 B activos, que combina 32 bloques Gated DeltaProduct y 8 bloques NoPE Sparse MQA, con 28 bloques Shortcut Latent MoE (512 expertos enrutados en MXFP4 y 1 experto compartido en MXFP8) y 4 FFN densas MXFP8 con ReLU al cuadrado. Es relevante ahora porque demuestra decodificación especulativa exacta (sin sesgo en la distribución del objetivo) en GPUs Blackwell SM120 con paralelismo tensorial de 2 vías, ampliando la capacidad de KV viva un 22,15 % respecto a la profundidad nativa 7.

El paquete incluye pesos preparados, kernels CUDA/Triton compilados para SM120 y grafos de ejecución capturados (59 por rango, 118 en total). No es cargable por Transformers, vLLM, SGLang ni llama.cpp: requiere exclusivamente el runtime nativo en Rust de NVIDIA Hyperflare.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 bloques (32 Gated DeltaProduct + 8 NoPE Sparse MQA), 28 Shortcut Latent MoE + 4 FFN densas; codificador de visión Pixtral |
| Parametros totales | 95 B (modelo base NemoChonk-Nano-95B-A7B-Preview) |
| Parametros activos | ~7 B (A7B) |
| Longitud de contexto | No disponible de forma explícita; la tabla KV viva en TP2 SM120 soporta 12.468.224 tokens agregados (194.816 páginas) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (experto compartido, FFN densas, cabeza draft, GDP), FP8 E4M3 block-128 (KV del bloque 22), BF16 (ring buffer local del MTP) |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`) |
| Formato de pesos | Paquete propietario de Hyperflare/Flare (no safetensors ni GGUF estándar); repo de 63,4 GB |
| Contexto local del MTP | Ventana local `W=256` con ring buffer NoPE en BF16 |
| Tokens draft por ronda | 7 (`--mtp-draft-tokens 7`) |
| Hardware objetivo | 2x NVIDIA RTX PRO 6000 Blackwell (`gb202`, SM120, 96 GiB), TP2 |
| Runtime | NVIDIA Hyperflare v0.7.7 (Rust), commit `7ed1f90e` |

## Arquitectura y entrenamiento

El modelo base mantiene íntegros los 40 bloques fusionados del transformer objetivo: 32 bloques Gated DeltaProduct (capa híbrida de atención lineal/SSM) y 8 bloques NoPE Sparse MQA (atención dispersa con indexado DSA), repartidos en 28 bloques Shortcut Latent MoE con 512 expertos enrutados empaquetados en MXFP4 más 1 experto compartido en MXFP8, y 4 FFN densas MXFP8 con ReLU al cuadrado. En ramificación MoE, los 512 expertos deciden sobre el residuo del shortcut antes de la atención, detalle que condiciona la colocación del adaptador.

LocalSpark Mode B añade dos mecanismos al predictor multi-token de una sola capa (`mtp_layers.0`). Primero, `GlobalKVTap`, un puente de atención cruzada de solo lectura con 7 tensores y 3.673.360 parámetros (7,01 MiB por rango), 16 cabezas de consulta NoPE, cuellos de botella de rango 256 y un sumidero virtual aprendido, inyectado tras `mtp_linear` y antes de `attention_norm` y `shortcut_moe_pre_norm`. Lee la KV NoPE congelada del bloque 22 (`layers.39`, 57,5 % de profundidad) desde los índices top-2048 DSA del bloque 36 (`layers.64`, 92,5 %), persistidos en almacenamiento de continuación (+8.192 B por fila), sin añadir VRAM de KV paginada ni tráfico AllReduce extra. Segundo, un ring buffer local de 256 tokens con búfer de borrador seguro (`draft_lag=1`), que sustituye las cachés KV BF16 paginadas y las 7 exploraciones del indexador DSA por ronda, elimina 2,38 MiB por rango de pesos del indexador y reduce la página KV especulativa de 411.904 B a 337.920 B (-17,96 %).

Los tokens propuestos se verifican en paralelo por el modelo objetivo sin modificar mediante muestreo de rechazo con paralelismo de vocabulario, preservando la distribución exacta del objetivo con los valores por defecto de Mistral (`temperature=1.0`, `top_p=1.0`, `top_k=-1`, `min_p=0.005`). El cómputo de entrenamiento y evaluación (8x NVIDIA H100 80GB SXM5) fue donado por Lambda Inc.; la captura de rollouts on-policy abarcó 31.605 prompts y ~131 M tokens. No se indica recuento total de tokens de preentrenamiento ni detalles de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta `conversational`).
- Entrada de imagen y texto (`pipeline_tag: image-text-to-text`) mediante el codificador de visión Pixtral.
- Razonamiento y atención de contexto largo apoyados en el indexado DSA disperso y el puente `GlobalKVTap`.
- Decodificación especulativa exacta con 7 tokens draft por ronda y verificación adaptativa (`--mtp-adaptive-verification`).
- Capacidad de contexto útil ampliada a 12.468.224 tokens agregados en TP2 sobre SM120.
- Ejecución sin Python y sin compilación en tiempo de ejecución (carga estimada de ~20,1 s desde NVMe).
- Soporte de `tool calling` / agentes: no disponible en la información proporcionada.
- Capacidad de audio: no disponible.
- Idiomas soportados: no disponibles.

## Casos de uso

- Atención al cliente automatizada con historiales largos: el modelo puede sostener conversaciones multi-turno sobre documentos extensos porque la tabla KV viva en TP2 alcanza 12,47 M de tokens, con la ventana local de 256 tokens del MTP evitando el coste de reescaneo del indexador en cada ronda.
- Asistente sobre documentación técnica con imágenes: al aceptar entrada image-text-to-text (Pixtral), permite consultar diagramas, capturas de pantalla o planos junto a texto en una misma conversación.
- Generación de código asistida en IDE: el paquete de decodificación especulativa está pensado para reducir la latencia por token en entornos interactivos de baja concurrencia, donde la ventaja del borrador de 7 tokens se maximiza.
- Procesamiento de informes regulatorios o financieros con contexto muy largo: el indexado DSA disperso y el puente `GlobalKVTap` que lee el bloque 22 en el 57,5 % de profundidad facilitan la recuperación de información lejana durante la generación.
- Despliegue on-premise en estaciones de trabajo Blackwell: con dos RTX PRO 6000 de 96 GiB a 450 W y TP2 se obtiene una configuración de inferencia autoalojada sin dependencia de APIs externas, con arranque de ~20 s y cero Python.
- Investigación en decodificación especulativa: el repositorio publica datasets JSON verificados, ablaciones de 8 brazos y datos de `lil-bench`, lo que sirve para reproducir y comparar técnicas de draft multi-token en MoE.
- Inferencia de baja latencia con requisitos de fidelidad: el muestreo de rechazo exacto garantiza la misma distribución que el modelo objetivo, adecuado cuando no se puede aceptar degradación estocástica por usar especulación.

## Benchmarks y rendimiento

El autor publica una comparación medida en vivo sobre `2x` NVIDIA RTX PRO 6000 Blackwell Workstation Edition a 450 W con Hyperflare v0.7.7, GDP MXFP8, cabeza draft MXFP8, `--mtp-adaptive-verification` y valores por defecto `T=1.0`, `min_p=0.005`:

| Comparación | Resultado declarado |
|---|---|
| LocalSpark Mode B (profundidad 7) vs profundidad nativa 7 | Victoria en 11/11 celdas de `lil-bench standard/1` |
| LocalSpark Mode B (profundidad 7) vs profundidad nativa 3 | Victoria en 10/11 celdas de `lil-bench standard/1` |
| Errores de servidor y bucles de repetición en las 4 ramas | 0 y 0 |
| Colocación `pre_attn` vs `post_ffn` (ablación H100) | Ganancia de aceptación en contexto largo de 5,66x |
| Capacidad KV viva TP2 SM120 | 10.207.232 tokens (159.488 páginas) nativa profundidad 7 -> 12.468.224 tokens (194.816 páginas) |
| Capacidad KV vs `jcartu/WARMIND` | +23,39 % (12,47 M frente a 10,10 M) |

No se han publicado en la información disponible cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia absolutos (tokens/s) para este paquete.

## Requisitos de hardware

- VRAM: el paquete está dimensionado para 2x NVIDIA RTX PRO 6000 Blackwell (gb202, SM120) de 96 GiB cada una, en configuración TP2. El repo pesa 63,4 GB, por lo que no cabe en una GPU de consumo.
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) ni en GPU de 24-48 GB; no hay cuantizaciones GGUF ni formato alternativo publicado.
- GPUs compatibles: exclusivamente familias con SM120 (Blackwell RTX PRO / gb202) según los kernels compilados del paquete. No se indica compatibilidad con H100/A100 en inferencia (estas solo se usaron para entrenamiento y ablaciones).
- Despliegue: solo runtime NVIDIA Hyperflare v0.7.7 (`NVIDIA/hyperflare-inference`). Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.
- Carga: ~20,1 segundos desde NVMe, sin Python ni compilación en tiempo de ejecución.
- Grafos capturados: 59 por rango, 118 en total.
- Latencia y throughput absolutos: no disponibles. Solo se informan mejoras relativas de aceptación y capacidad KV.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocalSpark-FLARE (este) | 95 B totales / ~7 B activos | Hasta 12,47 M tokens agregados en KV TP2 | 11/11 celdas vs nativo d7 en `lil-bench standard/1` | mistral-5-ecosystem-open-weight-license | Solo Hyperflare, SM120, TP2 |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95 B / ~7 B activos | No disponible | Línea base con profundidad especulativa nativa 3 y 7 | Misma licencia | Mismo formato base |
| `jcartu/WARMIND` | No disponible | ~10,10 M tokens en KV TP2 | -23,39 % de capacidad KV frente a este paquete | No disponible | No disponible |
| Alternativas fuera de Hyperflare (vLLM/llama.cpp) | No disponibles | No disponible | No aplicable: no cargan este formato | No disponible | No disponible |

La comparación cuantitativa disponible se limita al modelo base y a la variante `jcartu/WARMIND`; no se han encontrado alternativas de la misma categoría con datos publicados en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo se ejecuta en Hyperflare v0.7.7 sobre SM120 (gb202) con TP2; no hay ruta documentada para vLLM, SGLang, llama.cpp ni Transformers, lo que bloquearía gran parte de las infraestructuras estándar.
- El formato de pesos es propietario y está firmado con metadatos criptográficos (`core_sha256`, 90 compañeros verificados); cualquier manipulación rompe la validación.
- El paquete está verificado con un `commit` y una revisión concretos del modelo base (`9cd610c3`); cambios posteriores del upstream exigen regenerar el paquete.
- Licencia `mistral-5-ecosystem-open-weight-license` (campo `other`): hay que revisar `LICENSE.md` antes de uso comercial, ya que no es una licencia abierta estándar.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe sin validación propia.
- Todas las métricas de aceptación se han medido en un único hardware (2x RTX PRO 6000 a 450 W); en otras configuraciones SM120 el comportamiento puede variar.
- Los datos publicados no incluyen evaluación de seguridad, sesgos ni tasas de alucinación; esta ficha no puede confirmarlos.
- Con cero descargas y un único «like» en el momento de la consulta, el paquete carece de validación comunitaria amplia: conviene probarlo en staging antes de producción.
- Los resultados de `lil-bench` provienen del propio autor; no hay replicación independiente publicada en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/brandonmusic/NemoChonk-Nano-95B-LocalSpark-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Documentación técnica y datasets: https://github.com/brandonmmusic-max/LocalSpark
- Pull request de recetas: https://github.com/local-inference-lab/hyperflare-recipes/pull/582
- Runtime Hyperflare (referencia): https://github.com/NVIDIA/hyperflare-inference
- Cómputo donado: https://lambda.ai
