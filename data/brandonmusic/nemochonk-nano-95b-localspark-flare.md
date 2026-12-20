# brandonmusic/NemoChonk-Nano-95B-LocalSpark-FLARE

## Resumen

NemoChonk-Nano-95B-LocalSpark-FLARE es un paquete de runtime firmado para Hyperflare (Flare) v0.7.7 que acompaña al modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral AI (revisión `9cd610c3`) con la técnica LocalSpark Mode B: un predictor multi-token (MTP) de ventana local de 256 tokens y un puente de atención cruzada `GlobalKVTap` pre-atención. El modelo base es un transformer híbrido MoE de 95.000 millones de parámetros totales con 7.000 millones activos por token, que combina bloques Gated DeltaProduct, NoPE Sparse MQA y Shortcut Latent MoE con 512 expertos enrutados en MXFP4 y un experto compartido en MXFP8.

El paquete está pensado para decodificación especulativa con verificación exacta: todos los tokens borrador propuestos por `mtp_layers.0` se verifican en paralelo contra el modelo objetivo congelado mediante muestreo de rechazo con vocabulario paralelo entre rangos, preservando la distribución exacta del modelo objetivo en los valores por defecto de Mistral (`temperature=1.0`, `top_p=1.0`, `top_k=-1`, `min_p=0.005`). La innovación clave es que solo se modifica el predictor MTP de una capa, manteniendo el resto del modelo, el codificador de visión Pixtral, el tokenizador y el `lm_head` completamente congelados.

Su relevancia radica en que amplía la capacidad de contexto efectiva en GPUs SM120 (RTX PRO 6000 Blackwell, 96 GiB) en tensor-parallel de dos GPUs, pasando de 10,2 millones a 12,47 millones de tokens de KV viva, y reduce la latencia por grafo entre 59 y 318 microsegundos en los grafos dominantes de batch y anchura. No obstante, el formato es propietario de Flare: Transformers, vLLM, SGLang y llama.cpp no pueden cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (32 bloques Gated DeltaProduct + 8 NoPE Sparse MQA; 28 Shortcut Latent MoE con 512 expertos enrutados MXFP4 + 1 experto compartido MXFP8; 4 FFN densas MXFP8 con ReLU al cuadrado) |
| Parametros totales | 95B (modelo base NemoChonk-Nano-95B-A7B-Preview) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | Hasta 12.468.224 tokens de KV viva en TP2 SM120 (194.816 paginas), frente a 10.207.232 tokens nativos |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (experto compartido, FFN densas, cabecera draft), FP8 E4M3 block-128 (KV del objetivo), BF16 (ring buffer MTP) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Paquete de runtime Hyperflare/Flare firmado (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

El modelo base consta de 40 bloques de transformer fusionados: 32 bloques Gated DeltaProduct y 8 bloques NoPE Sparse MQA (atención dispersa sin codificación posicional). De ellos, 28 son Shortcut Latent MoE con 512 expertos enrutados cuantizados en MXFP4 más un experto compartido en MXFP8, y 4 son FFN densas MXFP8 con activación ReLU al cuadrado. El codificador de visión es Pixtral y el pipeline es `image-text-to-text`.

LocalSpark Mode B modifica únicamente `mtp_layers.0` con dos mecanismos. El primero es `GlobalKVTap` pre-atención: un puente de atención cruzada de solo lectura con 7 tensores, 3.673.360 parámetros y 7,01 MiB por rango, con 16 cabezas de consulta NoPE, cuellos de botella de rango 256 en consulta y salida, y un sumidero virtual aprendido. Se inyecta tras `mtp_linear` y antes de `attention_norm` y `shortcut_moe_pre_norm`, leyendo la KV NoPE FP8 E4M3 block-128 congelada del bloque 22 del objetivo (`layers.39`, 57,5 % de profundidad) en los índices DSA top-2048 del bloque 36 (`layers.64`, 92,5 % de profundidad), persistidos por secuencia en almacenamiento de continuación (+8.192 B por fila). La colocación pre-atención multiplica por 5,66 la ganancia de aceptación en contexto largo frente a la colocación `post_ffn` en ablaciones con H100.

El segundo mecanismo es un ring buffer MTP de ventana local `W=256`: sustituye las cachés KV MTP paginadas de contexto completo en BF16 y los 7 escaneos del indexador DSA por borrador por un buffer circular de continuación NoPE BF16 de 256 tokens por petición, invariante a permutaciones, con scratch de borrador seguro ante rollback (`draft_lag=1`). Elimina 2,38 MiB por rango de pesos del indexador de borrador y reduce el tamaño de página KV especulativa de 411.904 B a 337.920 B (−73.984 B por página, −17,96 %).

El entrenamiento del paquete incluyó captura de rollouts on-policy con 31.605 prompts y aproximadamente 131 millones de tokens, inicialización en caliente del decodificador de valores del bloque 22, ablaciones de colocación de 8 brazos y evaluación en retenido, todo ello con cómputo donado por Lambda Labs en 8 GPU NVIDIA H100 80GB SXM5.

## Capacidades

- Generación de texto conversacional y multimodal imagen-texto a texto mediante el codificador de visión Pixtral.
- Decodificación especulativa con verificación exacta de la distribución objetivo (hasta 7 tokens borrador por ronda con `--mtp-draft-tokens 7`).
- Razonamiento en contexto largo gracias a la ventana efectiva de más de 12 millones de tokens en TP2 SM120.
- Verificación adaptativa (`--mtp-adaptive-verification`) para ajustar el número de tokens borrador.
- Ejecución nativa en Rust sin Python y sin compilación en tiempo de ejecución, con carga desde NVMe en aproximadamente 20,1 segundos.
- Grafos de ejecución capturados: 59 grafos por rango y 118 grafos subidos en total.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o modo de razonamiento explícito.

## Casos de uso

- Atención al cliente automatizada con conversaciones multi-turno muy largas: el ring buffer de 256 tokens y la ventana efectiva de 12,47 millones de tokens permiten mantener historiales extensos sin reindexar el contexto completo en cada ronda.
- Servicio de inferencia especulativa de baja latencia en estaciones de trabajo Blackwell: el paquete está preparado para TP2 sobre dos RTX PRO 6000 con grafos capturados y carga directa en GPU, reduciendo la latencia por grafo entre 59 y 318 microsegundos.
- Procesamiento de documentos e imágenes a gran escala: el pipeline `image-text-to-text` con Pixtral permite extraer y razonar sobre contenido visual junto con texto largo en la misma ventana.
- Evaluación comparativa de técnicas de decodificación especulativa: el paquete incluye metadatos firmados y resultados medidos frente al checkpoint nativo, útil como referencia reproducible en experimentos de MTP.
- Despliegue en entornos con restricciones de memoria KV: la reducción de página KV del 17,96 % y el aumento del 22,15 % de capacidad viva permiten atender más secuencias concurrentes en el mismo hardware.
- Investigación sobre atención cruzada en modelos MoE: la colocación pre-atención del `GlobalKVTap` demuestra cómo inyectar contexto recuperado antes de que los 512 expertos enrutados decidan su rama.

## Benchmarks y rendimiento

Resultados medidos en hardware idéntico (2 GPU NVIDIA RTX PRO 6000 Blackwell Workstation Edition a 450 W, Hyperflare v0.7.7, MXFP8 GDP, cabecera draft MXFP8, `--mtp-adaptive-verification`, valores por defecto `T=1.0`, `min_p=0.005`):

| Comparativa | Resultado |
|---|---|
| LocalSpark Mode B (`mode_b_d7`) frente a nativo profundidad 7 (`stock_d7`) | Mejora en 11 de 11 celdas de `lil-bench standard/1` |
| LocalSpark Mode B frente a nativo profundidad 3 (`stock_d3`) | Mejora en 10 de 11 celdas |
| Reducción de latencia GPU SM120 por grafo | Entre 59 y 318 microsegundos en los grafos dominantes de batch y anchura |
| `b1_w2` | −59,2 microsegundos |
| `b1_w4` | −317,9 microsegundos |
| `b1_w8` | −15 microsegundos (dato truncado en la información disponible) |
| Capacidad KV viva TP2 SM120 | 12.468.224 tokens (194.816 páginas) frente a 10.207.232 tokens (159.488 páginas), +22,15 % |
| Comparación con `jcartu/WARMIND` | +23,39 % sobre 10,10 millones de tokens |
| Ganancia de aceptación en contexto largo de `pre_attn` frente a `post_ffn` | 5,66 veces en ablación con H100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el paquete está diseñado para dos GPU con 96 GiB cada una (NVIDIA RTX PRO 6000 Blackwell, `gb202`, SM120). No se especifica el consumo de VRAM para otras configuraciones.
- GPU recomendadas: 2x NVIDIA RTX PRO 6000 Blackwell Workstation Edition en tensor-parallel TP2. El entrenamiento y las ablaciones se realizaron en 8x NVIDIA H100 80GB SXM5.
- GPU de consumo: no cabe en GPU de consumo convencionales por el tamaño de 95B parámetros totales y la exigencia de kernels SM120 compilados.
- Opciones de despliegue: exclusivamente el runtime nativo Hyperflare/Flare (`NVIDIA/hyperflare-inference`). Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.
- Latencia y throughput: carga desde NVMe en aproximadamente 20,1 segundos; reducción de latencia por grafo de 59 a 318 microsegundos frente al checkpoint nativo en los grafos dominantes. No se proporcionan cifras absolutas de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-LocalSpark-FLARE | 95B totales / 7B activos | Hasta 12,47M tokens KV en TP2 SM120 | mistral-5-ecosystem-open-weight-license | Paquete Flare firmado en Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview (nativo) | 95B totales / 7B activos | 10,21M tokens KV en TP2 SM120 | mistral-5-ecosystem-open-weight-license | Checkpoint base de Mistral AI |
| `jcartu/WARMIND` | No disponible | 10,10M tokens | No disponible | No disponible |

## Limitaciones y advertencias

- El formato de pesos es propietario de Flare: no es compatible con Transformers, vLLM, SGLang ni llama.cpp, lo que limita su portabilidad.
- Requiere kernels CUDA/Triton compilados para SM120 y grafos de ejecución capturados; no funciona en arquitecturas GPU distintas sin reconstrucción.
- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones de uso comercial que deben revisarse en `LICENSE.md` antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,0 GB, lo que sugiere que los pesos pueden no estar publicados todavía (la model card indica que la firma y la subida a `gb202` estaban en progreso).
- No se documentan idiomas soportados ni evaluaciones de sesgo o alucinación.
- El contexto máximo de 12,47 millones de tokens está medido en una configuración concreta (TP2 SM120, 194.816 páginas); en otros entornos la capacidad será menor.
- La información disponible está parcialmente truncada (por ejemplo, el dato de latencia para `b1_w8`), por lo que algunas cifras de rendimiento pueden estar incompletas.

## Enlaces

- Hugging Face: https://huggingface.co/brandonmusic/NemoChonk-Nano-95B-LocalSpark-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio técnico: https://github.com/brandonmmusic-max/LocalSpark
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Recetas Hyperflare: https://github.com/local-inference-lab/hyperflare-recipes
- Pull request de integración: https://github.com/local-inference-lab/hyperflare-recipes/pull/582
- Lambda Labs: https://lambda.ai
