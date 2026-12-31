# indiosingrasia/Muse-Spark-Open-816B-A42B-NVFP4

## Resumen

Muse-Spark-Open-SlimMoE-158B-A23.8B-v1 es una derivación "slim" del modelo multimodal Muse-Spark-Open-816B-A42B de meta-models, publicada por el usuario indiosingrasia. El objetivo declarado es comprimir un MoE de 816B parámetros para que pueda ejecutarse en hardware de consumo (workstation con memoria unificada de 128 GB o configuraciones híbridas GPU+RAM), manteniendo los 256 expertos enrutados y el router Top-8 nativos en las 62 capas.

La receta combina poda de anchura ("width-slimming") de cada experto a razón de 5,82:1 (de 4.096 a 704 dimensiones), compensación Ridge con Pre-RMSNorm en forma cerrada, empaquetado en MXFP4 nativo de 4 bits y una fase de "curación" mediante destilación de conocimiento KL@2048 contra los logits del profesor de 816B. Se eliminan las torres de visión y audio, resultando en un modelo solo de texto de 158,43B parámetros totales y ~23,8B activos por token.

La relevancia actual radica en que demuestra una metodología reproducible (scripts, kernels HIP para RDNA 3.5 y parches de llama.cpp publicados en GitHub) para llevar modelos frontera de escala masiva a GPUs de consumo, con cuantizaciones GGUF de ~85-89 GiB y decodificación especulativa Vulkan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GGUF `muse-spark` / `LLM_ARCH_MUSE_SPARK`), 62 capas todas MoE, 0 densas, 0 expertos compartidos |
| Parametros totales | 158,43B (texto); 5,18B densos + MoE |
| Parametros activos | ~23,8B por token (19,47B densos + 4,29B MoE), sin contar embeddings |
| Longitud de contexto | 1.048.576 tokens (NIAH 9/9 probado hasta 8K) |
| Tipos de cuantizacion | MXFP4_MOE + Q8_0 / Q5_K_M (GGUF); expertos en MXFP4 de 4 bits, `ffn_latent`/`attn_gate`/`output.weight` en Q8_0, `attn_q/k/v/o` y `token_embd` en Q5_K_M con imatrix bilingüe |
| Idiomas soportados | Inglés y español (bilingüe) |
| Licencia | muse-model-license (licencia "other") |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Muse-Spark-Open-816B-A42B (820,0B parámetros de texto, 256 expertos SwiGLU Top-8, 62 capas MoE). La derivación conserva intactos el patrón de atención GQA 128Q/16KV×64 con `attn_gate` (46 capas SWA de 2048 + 16 capas Full NoPE), las normas compartidas `InputScaledRMSNorm`, `residual_gate`, `output_multiplier`, `softcap=20`, el vocabulario de 202.048 tokens y el cuello de botella latente MoE `pre/post_expert_proj` 8192↔4096. Se eliminan las torres de visión (~1,8B) y audio, y se reduce la anchura de cada experto de 4.096 a 704 dimensiones.

El entrenamiento consiste en una única época de destilación de conocimiento (128 pasos) con pérdida KL@2048 "on-policy" contra los logits Top-64 del profesor exacto de 816B, incluyendo un 25% de trazas de razonamiento bilingües `to=self`/`to=user` con truncación cero. Los expertos se empaquetan en MXFP4 nativo sin pérdida de recuantización; el resto de proyecciones de atención y embeddings se cuantizan a Q5_K_M con una imatrix bilingüe de 141 fragmentos (72,3K tokens, 0% de solapamiento con canarios). El autor menciona optimizaciones de decodificación especulativa Vulkan (`DFlash2`) y kernels HIP para RDNA 3.5.

## Capacidades

- Generación de texto conversacional en inglés y español.
- Razonamiento multi-paso con trazas de razonamiento internas (etiquetas think) heredadas del profesor.
- Razonamiento matemático y de código (capacidades del modelo base, no cuantificadas en la ficha).
- Soporte de contexto largo (hasta 1.048.576 tokens nominales; probado NIAH 9/9 hasta 8K).
- Plantilla de chat `--jinja` (`muse-spark.jinja`) embebida en `tokenizer.chat_template`.
- Decodificación especulativa compatible con `DFlash2` en llama.cpp/Vulkan.
- Solo texto: sin visión ni audio (torres eliminadas).

## Casos de uso

- Asistente conversacional bilingüe en estación de trabajo local: el modelo gestiona diálogos multi-turno en inglés y español con la plantilla jinja integrada, apto para entornos con memoria unificada de 96-128 GB.
- Procesamiento de documentos largos: su ventana nominal de ~1M tokens permite resumir o consultar contratos, informes o bases de código extensas en una sola pasada, aunque el rendimiento fiable está validado hasta 8K.
- Investigación en compresión de MoE: el modelo y su metodología reproducible sirven como referencia para estudiar poda de anchura, destilación KL y cuantización MXFP4 en modelos de escala frontera.
- Despliegue en hardware de consumo con llama.cpp: las cuantizaciones GGUF de ~85-89 GiB y los parches Vulkan permiten ejecutar un MoE de 158B en un Strix Halo, Mac Studio de 128 GB o RTX PRO 6000 de 96 GB.
- Generación de código asistida en pipelines locales: el modelo hereda las capacidades de código del profesor y puede integrarse en flujos de desarrollo sin salida a la nube, con la salvedad de que no se han publicado benchmarks específicos de HumanEval.
- Experimentación con decodificación especulativa: los parches DFlash2 y RadixArk Q4_0 permiten medir ganancias de throughput en Vulkan, con tasas de decodificación de 8,35 t/s en modo solo y prefill de 356 t/s en pp2048.
- Evaluación de licencias y despliegue empresarial: la licencia muse-model-license exige revisión legal antes de uso comercial, por lo que encaja en proyectos de I+D internos.

## Benchmarks y rendimiento

La model card publica métricas de calidad de cuantización (perplejidad y cross-entropy) y de rendimiento de inferencia para la variante MXFP4_MOE-Q8_0:

| Metrica | Valor |
|---|---|
| Cross-entropy (512 / 2048) | 2,6908 / 2,5187 |
| Perplejidad (512 / 2048) | 14,74 / 12,41 |
| Prefill (pp2048, -ub 2048) | 356,0 t/s |
| Decode (solo) | 8,35 t/s |
| Memoria (GPU completa / +RadixArk / esqueleto) | 90,2 / 94,2 GiB (esqueleto 21,27 GiB) |
| Tamaño en disco | 89,22 GiB (4,84 bpw) |
| NIAH | 9/9 hasta 8K |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~85,40-89,22 GiB en disco según cuantización (4,63-4,84 bpw); ~90,2-94,2 GiB en memoria para la variante MXFP4_MOE-Q8_0 con RadixArk.
- GPU recomendadas: RTX PRO 6000 de 96 GB, configuraciones de 4×24 GB o 2×48 GB; también equipos con memoria unificada como Strix Halo (128 GB RAM / 96+ GiB GPU) o Mac Studio de 128 GB.
- No cabe en GPUs de consumo de 24 GB individuales; requiere configuraciones multi-GPU o memoria unificada.
- Opciones de despliegue: llama.cpp con backend Vulkan (parches DFlash2 y kernels HIP para RDNA 3.5); formato GGUF compatible con llama-cpp.
- Latencia y throughput: prefill 356 t/s (pp2048), decodificación 8,35 t/s en modo solo; el autor menciona mejoras con RadixArk Q4_0 aunque no se detallan cifras completas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Spark-Open-SlimMoE-158B-A23.8B-v1 | 158,43B (23,8B activos) | 1.048.576 | muse-model-license | Derivación GGUF solo texto, 85-89 GiB |
| Muse-Spark-Open-816B-A42B (original) | 820,0B texto (44,4B activos) | 1.048.576 | muse-model-license | Multimodal, 496 GiB en NVFP4 / 1.531 GiB BF16 |
| Ergo-158B-A27.5B-SlimMoE-v4.1 | 158B (27,5B activos) | no disponible | no disponible | Metodología predecesora citada por el autor |

## Limitaciones y advertencias

- Licencia muse-model-license ("other"): requiere revisión legal antes de uso comercial; no es una licencia abierta estándar.
- Solo texto: no soporta visión ni audio, lo que limita aplicaciones multimodales.
- Bilingüe limitado a inglés y español; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente a modelos destilados y cuantizados; la destilación KL puede introducir deriva respecto al profesor.
- La ventana nominal de 1M tokens solo está validada con NIAH hasta 8K; el rendimiento más allá de ese rango no está confirmado.
- La poda de anchura 5,82:1 puede degradar capacidades específicas no medidas en la ficha (código, matemáticas).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; la madurez y el soporte de la comunidad son limitados.
- Requiere parches específicos de llama.cpp (Vulkan/DFlash2) y kernels HIP para RDNA 3.5, lo que añade complejidad de despliegue.
- Los metadatos del Hub indican 4.887.479.552 parámetros de pesos completos, discrepantes con los 158,43B declarados en la model card; conviene verificar el contenido real del repositorio (2,8 GB).

## Enlaces

- Hugging Face: https://huggingface.co/indiosingrasia/Muse-Spark-Open-816B-A42B-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B-NVFP4
- Repositorio GitHub del proyecto: https://github.com/indiosingrasiaML/Muse-Spark-Open-158B-SlimMoE
- Metodología predecesora (Ergo-158B-SlimMoE): https://github.com/indiosingrasiaML/Ergo-158B-SlimMoE
