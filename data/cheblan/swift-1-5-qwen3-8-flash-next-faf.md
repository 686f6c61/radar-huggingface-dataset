# Cheblan/Swift-1.5-Qwen3.8-Flash-Next-faf

## Resumen

Swift 1.5 Qwen3.8-Flash-Next (FastAsFuck `.faf`) es una release cuantizada precompilada del modelo base `ukisai/Swift1.5-Qwen3.8-Flash-Next`, publicada por el usuario Cheblan. Se trata de un modelo de arquitectura híbrida con mezcla de expertos (MoE) de 125B parámetros totales y aproximadamente 6B activos, con 48 capas híbridas (36 GDN y 12 QSA), 512 expertos enrutados con top-10 más un experto compartido, y una capa MTP (multi-token prediction). El modelo procesa entradas de imagen y texto (`image-text-to-text`) y está orientado a flujos agénticos y de terminal.

La particularidad de esta release no es el modelo en sí, sino el proceso de cuantización: se ha pasado de un esquema Round-to-Nearest (RTN) sin calibrar a un GPTQ ActOrder con acumulación de Hessianos en FP64 y shrinkage de Empirical Bayes sobre los 512 expertos, calibrado con un corpus disjunto de 61.440 tokens. Según la model card, esto reduce la divergencia KL frente al BF16 sin cuantizar un 42,5% (de 0,037388 a 0,021508) manteniendo exactamente el mismo tamaño de archivo y sin penalización de velocidad en decodificación ni prefill.

El modelo está empaquetado en formato binario `.faf` y diseñado específicamente para el motor de inferencia `fastasfuck` sobre memoria unificada AMD Strix Halo (gfx1151, Ryzen AI Max+ 395, 128 GB LPDDR5X-8533). No es, por tanto, un checkpoint portable a otros runtimes sin conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 48 capas (36 GDN + 12 QSA), 512 expertos enrutados top-10 + 1 experto compartido, capa MTP |
| Parámetros totales | 125B |
| Parámetros activos | ~6B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta por clase de tensor: q4g128 (exp_gu, exp_down, gdn_in, GPTQ ActOrder), q6g64 (gdn_out, attn_qkv, attn_o, sh_gu, sh_down, ple_kv), q8g64 (hc_down, hc_up, lm_head), q4g64 (mtp_fc), bf16 (embed) |
| Idiomas soportados | no disponible (el corpus de calibración incluye trazas en ruso de matemáticas y herramientas) |
| Licencia | swift-open-license-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.faf` (formato binario propio del motor fastasfuck); repo de 193,4 GB, `weights.faf` de 70.337.409.024 B / 65,51 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido con dos tipos de capa de atención: 36 capas GDN (atención lineal de estado) y 12 capas QSA, combinadas con un bloque MoE de 512 expertos enrutados top-10 más un experto compartido. Incorpora además una capa de multi-token prediction (`mtp.layers.0`), que permite decodificación especulativa nativa. El pipeline declarado es `image-text-to-text`, por lo que el modelo acepta entradas multimodales de imagen y texto. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

La innovación técnica de esta release está en la cuantización. Se aplicó GPTQ con reordenación ActOrder y acumulación de Hessianos en FP64 (necesaria porque los canales outlier alcanzan RMS ~266 y la diagonal de X^T X ~71.000, lo que degrada el condicionamiento de Cholesky en FP32). Para `exp_gu` se usó un Hessiano de capa compartido entre los 512 expertos (`H_mlp`) por deficiencia de rango en los conteos de enrutamiento individuales (mediana de 641,1 impactos por capa frente a 2.560 dimensiones de entrada). Para `exp_down` se aplicó shrinkage de Empirical Bayes normalizado combinando el covarianza SwiGLU por experto con la media de la capa (tau = 384, damp = 0,05). El corpus de calibración son 61.440 tokens (40 × 1.536) de issues de ingeniería de software, código multilingüe, documentación de sistemas y trazas de matemáticas y herramientas en ruso, verificado sin solapamiento de 50 caracteres con los conjuntos de evaluación. Se probaron y descartaron AWQ/Imatrix (empeoraba KLD entre un 7,1% y un 31,6%) y Coordinate Descent con refit BF16 (sobreajustaba en evaluación held-out).

## Capacidades

- Generación de texto y razonamiento multi-paso, orientado a tareas agénticas según los tags del modelo (`agentic`, `terminal-bench`).
- Procesamiento de imagen y texto combinados (`image-text-to-text`).
- Capacidad de tool calling y ejecución en entornos de terminal, inferida de los tags `agentic` y `terminal-bench`.
- Decodificación especulativa mediante la capa MTP integrada.
- Capacidades multilingües: no confirmadas explícitamente; el corpus de calibración incluye material en ruso, pero no se documenta la cobertura de idiomas del modelo.
- No se documenta modo thinking explícito ni capacidades de audio.

## Casos de uso

- Automatización de tareas de terminal y sistemas: el tag `terminal-bench` y la orientación agéntica sugieren uso en agentes que ejecutan comandos, interpretan salidas y encadenan pasos sobre entornos Linux; los ~6B parámetros activos mantienen el coste por token bajo para sesiones largas.
- Asistencia en ingeniería de software: el corpus de calibración incluye issues de SWE-bench y código multilingüe, lo que indica que el modelo está ajustado para resolver problemas de repositorios y generar parches; encaja en pipelines de revisión de código o generación de tests.
- Agentes multimodales sobre escritorio: al aceptar imagen y texto, puede interpretar capturas de pantalla junto con instrucciones textuales para automatizar flujos de interfaz gráfica.
- Despliegue en hardware AMD Strix Halo: es el caso de uso principal de la release, ya que el formato `.faf` y el motor `fastasfuck` están optimizados para memoria unificada de 128 GB en gfx1151; útil para estaciones de trabajo con Ryzen AI Max+ 395 sin GPU discreta.
- Investigación en cuantización: los scripts de calibración, telemetría JSON y ablaciones incluidas en el repo sirven como referencia reproducible para estudiar GPTQ ActOrder con Hessianos FP64 y shrinkage por experto en modelos MoE.
- Servicio de inferencia con caché de prompt aislada: el header `.faf` incluye `prebuilt_fingerprint` y metadatos de calibración que permiten a `fastasfuck_server` separar perfiles `.pcache` y `mtp_calib_cache.json` de builds RTN legacy, útil en despliegues con múltiples versiones del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas internas de cuantización: reducción de KL divergence frente a BF16 del 42,5% (0,037388 → 0,021508), reducción de MSE ponderado por Hessiano del 49,7% en `gdn_in` (hasta 69,5% en la capa 0), y del 48,7% / 41,5% en `exp_gu` / `exp_down`. No hay cifras de MMLU, HumanEval, GSM8K ni Terminal-Bench.

## Requisitos de hardware

- VRAM/unified memory: el archivo `weights.faf` ocupa 65,51 GiB; se necesita al menos esa cantidad más overhead de KV cache y buffers, por lo que 80 GB es el mínimo práctico y 128 GB el objetivo de diseño.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con memoria unificada de 128 GB LPDDR5X-8533 (gfx1151, RDNA 3.5) es el hardware de referencia. No se documenta soporte para A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en GPUs de consumo con 24 GB o menos. Solo es viable en plataformas de memoria unificada de gran capacidad.
- Despliegue: exclusivamente mediante el motor `fastasfuck` (`fastasfuck_server`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card afirma cero penalización de velocidad frente al build RTN, pero no publica cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8-Flash-Next (esta release) | 125B | ~6B | no disponible | swift-open-license-1.0 | `.faf` | Hugging Face, motor fastasfuck |
| Swift1.5-Qwen3.8-Flash-Next (base) | 125B | ~6B | no disponible | no disponible | safetensors (presumible) | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (MoE de ~125B con ~6B activos y capacidades multimodales) en la documentación proporcionada. La comparación más directa es con el modelo base sin cuantizar, del que esta release es una versión GPTQ.

## Limitaciones y advertencias

- Sesgos: no documentados. Al ser una cuantización del modelo base, hereda los sesgos de este, pero no se detallan.
- Alucinación: riesgo inherente a modelos generativos; no se han publicado evaluaciones de fidelidad factual.
- Idiomas: la cobertura no está documentada. El corpus de calibración incluye ruso, pero no hay garantía de rendimiento fuera de inglés y ruso.
- Contexto: la longitud de ventana no se especifica en la información disponible.
- Licencia: `swift-open-license-1.0` (etiquetada como `other`). No se detallan las restricciones de uso comercial; es necesario revisar el archivo `LICENSE` del repo antes de usarlo en producción.
- Portabilidad: el formato `.faf` es propietario del motor `fastasfuck` y está optimizado para AMD gfx1151. No hay rutas de conversión documentadas a GGUF, safetensors estándar ni otros runtimes, lo que limita su uso a ese hardware y software.
- Madurez: el repo tiene 80 descargas y 1 like en el momento de la consulta, lo que indica adopción muy baja y poca validación externa.
- Sobreajuste de calibración: la propia model card indica que algunas técnicas (Coordinate Descent con refit BF16) sobreajustaron en evaluación held-out; conviene validar el rendimiento real en el dominio de uso propio antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cheblan/Swift-1.5-Qwen3.8-Flash-Next-faf
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next
- Motor de inferencia fastasfuck: https://github.com/Cheblan/fastasfuck
- Colección de cuantizaciones fastasfuck: https://huggingface.co/collections/Cheblan/fastasfuck-quantizations
- Licencia: https://huggingface.co/Cheblan/Swift-1.5-Qwen3.8-Flash-Next-faf/blob/main/LICENSE
