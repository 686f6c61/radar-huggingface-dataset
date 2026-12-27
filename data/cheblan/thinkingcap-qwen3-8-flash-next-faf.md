# Cheblan/ThinkingCap-Qwen3.8-Flash-Next-faf

## Resumen

ThinkingCap-Qwen3.8-Flash-Next-faf es una cuantización calibrada con GPTQ del modelo ThinkingCap-Qwen3.8-Flash-Next (desarrollado por bottlecapai), publicada por el usuario Cheblan en formato propietario `.faf`. El modelo base es un transformer híbrido MoE de 125.000 millones de parámetros totales y aproximadamente 6.000 millones activos, con 48 capas híbridas (36 GDN y 12 QSA), 512 expertos enrutados con top-10 más un experto compartido, y soporte multimodal de entrada imagen-texto.

La relevancia de esta release radica en que sustituye la cuantización Round-to-Nearest (RTN) sin calibrar por un GPTQ ActOrder en precisión FP64 sobre un corpus de calibración de 61.440 tokens, lo que reduce la divergencia KL frente al modelo BF16 sin cuantizar en un 30,7 % (de 0,031249 a 0,021643) manteniendo exactamente el mismo tamaño de archivo (70.337.409.024 bytes, 65,51 GiB) y sin penalización de velocidad en decodificación ni prefill. Está optimizado específicamente para el motor de inferencia `faf` sobre memoria unificada AMD Strix Halo (gfx1151, Ryzen AI Max+ 395, 128 GB LPDDR5X-8533).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (48 capas: 36 GDN + 12 QSA; 512 expertos enrutados top-10 + 1 experto compartido; capa MTP `mtp.layers.0`) |
| Parámetros totales | 125.000 millones (125B) |
| Parámetros activos | Aproximadamente 6.000 millones (~6B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GPTQ ActOrder calibrado (q4g128 para exp_gu, exp_down, gdn_in); RTN Q6_G64 (gdn_out, attn_qkv, attn_o, sh_gu, sh_down, ple_kv); RTN Q8_G64 (hc_down, hc_up, lm_head); Q4_G64 (mtp_fc); BF16 (embed) |
| Idiomas soportados | No disponibles (el corpus de calibración incluye inglés y ruso) |
| Licencia | qwen-community-license-1.0 |
| Formato de pesos | `.faf` (formato binario propietario del motor faf; `weights.faf` de 70.337.409.024 bytes / 65,51 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido con dos tipos de capa: 36 capas GDN (probablemente un mecanismo de atención lineal o de estado recurrente) y 12 capas QSA (atención cuadrática o de ventana), combinadas con una arquitectura MoE de 512 expertos enrutados con selección top-10 más un experto compartido. Incluye una capa de predicción multi-token (`mtp.layers.0`), lo que sugiere soporte para decodificación especulativa por múltiples tokens. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La innovación destacable de esta release es el proceso de cuantización GPTQ con acumulación de Hessian en FP64 estricto (`.double()`), necesario porque los canales atípicos alcanzan un RMS de aproximadamente 266 (diag(X^T X) ~ 71.000) y la acumulación en FP32 degrada el condicionamiento de Cholesky. Para `exp_gu` se comparte el Hessian de entrada de capa entre los 512 expertos (rango completo, 61.440 ≫ 2.560 dimensiones); para `exp_down` se aplica shrinkage de Bayes empírico normalizado combinando la covarianza por experto con la covarianza media de la capa (tau = 384, damp = 0,05). Con `static_groups=True` se mantienen rejillas de cuantización contiguas sin `g_idx`, de modo que los kernels `linear_q4.hip` y `linear_wmma.hip` se ejecutan sin sobrecarga de gather. Se probaron y descartaron AWQ/Imatrix (empeoraban la KLD entre un 7,1 % y un 31,6 %), descenso por coordenadas con refit BF16 (sobreajuste en evaluación held-out) y calibrar `mtp.layers.0` (innecesario).

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada multimodal imagen-texto (`image-text-to-text`).
- Razonamiento eficiente en tokens (etiquetas `token-efficient`, `efficient-thinking`).
- Arquitectura MoE con 6B parámetros activos, lo que permite throughput elevado con huella de memoria de 125B.
- Decodificación especulativa mediante capa MTP (`mtp.layers.0`).
- Capacidades multilingües: no disponibles explícitamente, aunque el corpus de calibración incluye inglés y ruso.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en hardware AMD Strix Halo: el modelo está empaquetado para el motor `faf` sobre memoria unificada de 128 GB (Ryzen AI Max+ 395), permitiendo ejecutar un MoE de 125B en un equipo de escritorio con GPU integrada RDNA 3.5 (gfx1151).
- Asistente multimodal de escritorio: al aceptar entrada imagen-texto, puede integrarse en aplicaciones de análisis de capturas, documentos escaneados o diagramas con conversación posterior.
- Servicio de chat con razonamiento eficiente en tokens: las etiquetas `token-efficient` y `efficient-thinking` indican un modo de razonamiento optimizado para reducir el consumo de tokens en producción.
- Despliegue con decodificación especulativa: la capa MTP integrada permite acelerar la generación en el motor `faf` sin modelo draft externo.
- Evaluación de cuantizaciones GPTQ: el repositorio incluye telemetría JSON y scripts de calibración (`calibration/`, `tools/quantize_qwen_gptq.py`) útiles para investigadores que quieran reproducir o comparar métodos de cuantización en MoE.
- Pipeline de código y documentación técnica: el corpus de calibración cubre issues de ingeniería de software, código multi-lenguaje y documentación de sistemas, lo que sugiere uso en tareas de asistencia a programadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos publicados son de calidad de cuantización:

| Métrica | RTN (base) | GPTQ ActOrder calibrado | Variación |
|---|---|---|---|
| Divergencia KL held-out vs BF16 | 0,031249 | 0,021643 | -30,7 % |
| MSE de salida ponderado por Hessian, `gdn_in` (q4g128) | 1,0× | 0,505× | -49,5 % (hasta -69,5 % en capa 0) |
| MSE de salida ponderado por Hessian, `exp_gu` (q4g128) | 1,0× | 0,513× | -48,7 % |
| MSE de salida ponderado por Hessian, `exp_down` (q4g128) | 1,0× | 0,585× | -41,5 % |
| Tamaño de archivo | 70.337.409.024 B | 70.337.409.024 B | Paridad exacta |
| Velocidad decode/prefill | — | — | Sin penalización |

## Requisitos de hardware

- VRAM/memoria: el archivo `weights.faf` ocupa 65,51 GiB (70.337.409.024 bytes), por lo que se necesita al menos ~66 GiB de memoria disponible para los pesos, más overhead de caché KV y activaciones.
- GPU recomendada: AMD Ryzen AI Max+ 395 con memoria unificada de 128 GB LPDDR5X-8533 (gfx1151, RDNA 3.5). Es el objetivo de diseño explícito del release.
- GPU consumer: no cabe en GPUs consumer de 24 GB (RTX 4090) ni en 48 GB; requiere memoria unificada de gran capacidad o configuraciones multi-GPU de 80 GB o más.
- Opciones de despliegue: motor `faf` (único soportado por el formato `.faf`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor afirma cero penalización de velocidad en decode/prefill frente a la build RTN, pero no publica cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen3.8-Flash-Next-faf (este) | 125B totales / ~6B activos | No disponible | qwen-community-license-1.0 | `.faf` (65,51 GiB) | Hugging Face, 189 descargas |
| bottlecapai/ThinkingCap-Qwen3.8-Flash-Next (base) | 125B totales / ~6B activos | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa de benchmarks.

## Limitaciones y advertencias

- Restricción de licencia: qwen-community-license-1.0 es una licencia comunitaria con condiciones específicas; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Formato propietario: los pesos solo se cargan en el motor `faf`; no hay conversión publicada a GGUF, safetensors estándar ni compatibilidad con ecosistemas como llama.cpp o vLLM.
- Hardware específico: optimizado para AMD Strix Halo (gfx1151); los kernels `linear_q4.hip` y `linear_wmma.hip` dependen de esa arquitectura.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo de gran escala, existe riesgo.
- Sesgos conocidos: no disponibles.
- Idiomas: no se declara una lista oficial de idiomas soportados; el corpus de calibración solo cubre inglés y ruso, lo que puede implicar un rendimiento desigual en otros idiomas.
- Longitud de contexto: no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- La evaluación de calidad se limita a divergencia KL frente a BF16; no hay benchmarks de tareas downstream que validen el rendimiento real tras la cuantización.
- El modelo tiene muy poca tracción (189 descargas, 1 like) y fue creado en noviembre de 2026, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Cheblan/ThinkingCap-Qwen3.8-Flash-Next-faf
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-Flash-Next
- Repositorio del motor faf: https://github.com/Cheblan/faf
- Colección de cuantizaciones faf: https://huggingface.co/collections/Cheblan/faf-quantizations
