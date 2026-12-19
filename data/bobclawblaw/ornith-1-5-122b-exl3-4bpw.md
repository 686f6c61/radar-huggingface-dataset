# BobClawblaw/Ornith-1.5-122B-EXL3-4bpw

## Resumen

Ornith-1.5-122B-EXL3-4bpw es una cuantización mixta de precisión del modelo ornith-ai/Ornith-1.5-122B, un transformer MoE de la familia Qwen3.5-MoE con 122B parámetros totales y 10B activos, publicado por el usuario BobClawblaw. El checkpoint combina tres componentes: los 48 capas de expertos enrutados (256 expertos, top-8) cuantizados a 4,00 bpw con EXL3 (54,30 GiB), el backbone de texto en cuantización afín MLX de 8 bits con grupo 64 (6,78 GiB) y la torre de visión en BF16 sin tocar (860,8 MiB), sumando 61,96 GiB (66,53 GB) en el repositorio.

El objetivo del modelo es servir el 122B-A10B multimodal en hardware Apple Silicon (Metal 4 NAX) mediante el motor TensorFold, con decodificación especulativa DFlash2 y extensión de contexto YaRN x4 hasta 1M tokens. La cuantización se ha diseñado para preservar la fidelidad frente a los pesos BF16: divergencia KL media de 0,02829 y un delta de perplejidad de -2,66 %. Es relevante porque demuestra que un MoE de 122B con visión puede ejecutarse en un único Apple M5 Ultra de 256 GB con velocidades de decodificación de 100-230 tok/s y prefill por encima de 3.000 tok/s en prompts cortos.

La licencia es MIT y el pipeline declarado es image-text-to-text. El modelo está pensado para uso conversacional, razonamiento con modo thinking, agentes multi-turno, salida estructurada y visión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.5-MoE) con vision encoder Qwen-VL de 27 capas y capas Gated DeltaNet |
| Parámetros totales | 122B (122B-A10B según la model card) |
| Parámetros activos | 10B (top-8 de 256 expertos enrutados por capa, 48 capas) |
| Longitud de contexto | 1M tokens con YaRN x4 (contexto nativo no disponible) |
| Tipos de cuantización | EXL3 4,00 bpw (expertos), MLX affine 8 bits g64 (backbone), BF16/F32 (visión) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 + MLX affine + BF16) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3.5-MoE de 122B parámetros totales con 10B activos, compuesto por 48 capas con 256 expertos enrutados y selección top-8, además de expertos compartidos, mecanismos de atención y capas Gated DeltaNet. Incluye una torre de visión Qwen-VL de 27 capas con merger, que en esta cuantización se mantiene en BF16/F32 verbatim para no degradar las capacidades visuales.

La cuantización aplicada por BobClawblaw es mixta: los expertos MoE se comprimen con EXL3 a 4,00 bpw (SNR medio de 22,85 dB en `gu_snr` y 23,74 dB en `dn_snr`), mientras que los 373 lineales del backbone (atención, Gated DeltaNet, expertos compartidos, embeddings y `lm_head`) pasan a MLX affine de 8 bits con grupo 64 tras fusionar un LoRA BF16 "KL-safe" (v2-a05) para minimizar la divergencia respecto al modelo original. El resultado es una divergencia KL media de 0,02829 y un delta de perplejidad de -2,66 % frente a BF16. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

Como innovación de despliegue, el checkpoint está optimizado para Metal 4 NAX en Apple Silicon con el motor TensorFold, soporta extensión de contexto YaRN x4 hasta 1M tokens y se acompaña de un drafter especulativo DFlash2 de 4 bits (incoai/Ornith-1.5-122B-DFlash2) que acelera la decodificación entre 1,78x y 3,37x según la carga.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens mediante YaRN x4.
- Razonamiento con modo thinking activable (etiquetas think) y modo directo sin razonamiento explícito.
- Capacidades de visión: descripción de imágenes, conteo de objetos, disposición espacial, comparación multi-imagen y lectura de gráficos de barras.
- Soporte de tool calling y function calling (4/5 en la batería de herramientas del harness).
- Agentes multi-turno con caché de prompt y seguimiento de estado (`agentic-hermes` PASS, `chain` 4/4).
- Salida estructurada con validación por regex (18/18 en formato obey, HTTP 400 ante regex inválida).
- Decodificación especulativa con DFlash2 4-bit manteniendo paridad greedy exacta (4/4).
- Capacidades multilingües: no disponible (no se declaran idiomas en la model card).

## Casos de uso

- Asistente conversacional de contexto largo en estación de trabajo Apple Silicon: con 1M tokens de ventana y caché de prompt de 12 GiB, el modelo puede mantener conversaciones con documentos extensos o historiales de proyecto completos, con TTFT de 38-74 ms en turnos calientes.
- Atención al cliente automatizada multi-turno: el harness `agentic-hermes` pasa con 4/4 módulos de seguimiento y 88,8 % de acierto en caché caliente, lo que permite gestionar conversaciones largas con estado persistente y latencia baja.
- Generación de código en pipelines de CI/CD: el modo drafted alcanza 163-232 tok/s en cargas de código, con paridad greedy exacta frente a decodificación plana, adecuado para autocompletado y revisión de código en local.
- Análisis de documentos con imágenes: la torre de visión BF16 pasa 5/6 pruebas (color-forma, conteo, layout espacial, comparación multi-imagen, gráfico de barras), útil para extracción de información de capturas, diagramas y gráficos.
- Razonamiento matemático y lógico offline: con thinking activado logra 10/10 en la batería de lógica a 204 tok/s medios (pico 317 tok/s), apto para resolución de problemas sin conexión a APIs externas.
- Salida estructurada para integración con APIs: 18/18 en formato obey y rechazo HTTP 400 ante regex inválida, lo que permite usarlo como generador de JSON validado en backends.
- Recuperación sobre corpus masivos (needle-in-a-haystack): recall exacto más allá de 262K tokens con prefill de 750 tok/s a 430K, útil para búsqueda semántica sobre bases documentales grandes.
- Agentes de automatización con tool calling: 4/5 en herramientas y soporte de ASM (3/4), permite orquestar llamadas a funciones en flujos de automatización local.

## Benchmarks y rendimiento

Resultados medidos con `recipe-harness` en 1x Apple M5 Ultra 256 GB, YaRN x4 1M, TensorFold `4ff5217de9`:

| Prueba | Resultado | Velocidad |
|---|---|---|
| Lógica (thinking on, max_tokens=50176) | 10/10 (100,0 %) | 204,0 tok/s medio, pico 317,2 tok/s |
| Lógica (thinking off, max_tokens=4096) | 8/10 (80,0 %) | 189,7 tok/s medio |
| Visión (torre BF16) | 5/6 (83,3 %) | 85,1 tok/s |
| Salida estructurada (obey) | 18/18 PASS | - |
| Herramientas | 4/5 | - |
| ASM | 3/4 | 157,4 tok/s |
| Muestreo y caché de prompt | 9/9 paridad con semilla | TTFT 0,068 s en caché |
| Decodificación especulativa DFlash2 4-bit | 4/4 paridad greedy exacta | 157,8 vs 62,1 tok/s (2,54x) |

Desglose de decodificación especulativa por carga:

| Carga | Drafted | Plain | Aceleración |
|---|---:|---:|---:|
| Prosa | 110,8 tok/s | 62,1 tok/s | 1,78x |
| Código | 163,3 tok/s | 62,0 tok/s | 2,63x |
| Estructurado | 209,4 tok/s | 62,1 tok/s | 3,37x |
| Lista | 147,5 tok/s | 62,1 tok/s | 2,38x |

Decode ruler (c=1, drafted):

| Carga | Velocidad | TTFT |
|---|---:|---:|
| Prosa | 107,7 tok/s | 0,05-0,08 s |
| Código | 232,3 tok/s | 0,05-0,08 s |
| Estructurado | 145,8 tok/s | 0,05-0,08 s |
| Lista | 137,6 tok/s | 0,05-0,08 s |

Prefill en frío (1M YaRN x4):

| Longitud de prompt | Thinking off | Thinking on | MLX-4bit previo | Mejora |
|---:|---:|---:|---:|---:|
| 2,2K | 3.323,4 tok/s (0,67 s) | 2.853,8 tok/s | 2.962,8 tok/s | +12,2 % |
| 8,8K | 3.406,8 tok/s (2,57 s) | 3.415,6 tok/s | 2.929,2 tok/s | +16,3 % |
| 35,0K | 2.904,7 tok/s (12,07 s) | 2.876,6 tok/s | 2.203,8 tok/s | +31,8 % |
| 139,7K | 1.645,7 tok/s (84,90 s) | 1.637,8 tok/s | 1.412,9 tok/s | +16,5 % |
| 430,9K (NIAH) | 750,4 tok/s (574,3 s) | - | - | Recall exacto más allá de 262K |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: 61,96 GiB (66,53 GB) en disco para el checkpoint completo en cuantización mixta EXL3 4bpw + MLX 8-bit + visión BF16.
- Hardware objetivo: Apple Silicon con Metal 4 NAX. El harness de referencia se ejecutó en 1x Apple M5 Ultra de 256 GB de memoria unificada.
- GPU recomendadas: Apple M5 Ultra 256 GB (configuración verificada). No hay datos de ejecución en A100, H100 ni RTX 4090 para este checkpoint concreto.
- Cabe en GPU de consumo: no disponible; el formato EXL3 + MLX affine está orientado a Metal y no se ha probado en GPUs NVIDIA consumer.
- Opciones de despliegue: motor TensorFold (rama `feat/ornith-exl3-metal4`), con receta macOS arm64 `BobClawblaw/ornith-15-122b-exl3-m5-ultra`. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 38-74 ms en turnos calientes, 0,05-0,08 s en decode ruler, 204-232 tok/s en decodificación drafted según carga, prefill de 3.323 tok/s a 2,2K y 750 tok/s a 430K.
- Memoria adicional: el harness usa `--prompt-cache-gib 12`, 1M de contexto con YaRN x4, `--parallel 1` y drafter DFlash2 de 4 bits.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-122B-EXL3-4bpw | 122B totales / 10B activos | 1M (YaRN x4) | 10/10 lógica, 5/6 visión, 204-232 tok/s drafted en M5 Ultra | MIT | Hugging Face (74 descargas, 0 likes) |
| ornith-ai/Ornith-1.5-122B (base) | 122B totales / 10B activos | no disponible | BF16 de referencia (dPPL -2,66 % frente a esta cuantización) | MIT | Hugging Face |
| incoai/Ornith-1.5-122B-DFlash2 | Drafter especulativo | no disponible | 2,54x de aceleración media sobre decodificación plana | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría (MoE multimodal de 122B) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. No se documentan sesgos específicos en la model card.
- Riesgo de alucinación: el modo thinking off obtiene 8/10 en lógica (falla `river-capacity` y `adversarial-pigeonhole`), por lo que el razonamiento sin thinking es menos fiable.
- Visión: falla la prueba `ocr-code`, por lo que la lectura de código en imágenes no es fiable.
- Herramientas: falla `named/thinking` en la batería de herramientas (4/5), lo que puede afectar a flujos con nombres de herramientas y modo thinking simultáneos.
- Contexto e idioma: no se declaran idiomas soportados; el contexto de 1M requiere YaRN x4 y consume memoria de caché de prompt (12 GiB en la configuración de referencia).
- Restricciones de licencia: MIT, permite uso comercial con atribución y sin garantías. El modelo base también declara MIT.
- Caveats de producción: el checkpoint está optimizado exclusivamente para Metal 4 NAX en Apple Silicon con TensorFold; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI. La cuantización EXL3 + MLX affine no es portable a GPUs NVIDIA sin reconversión. El recuento de parámetros no está verificado. La decodificación especulativa requiere el drafter DFlash2 4-bit como componente separado. El prefill a 430K tarda 574 s, lo que limita su uso interactivo con prompts muy largos.
- La caché de prompt y el drafter consumen memoria adicional más allá de los 61,96 GiB de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Ornith-1.5-122B-EXL3-4bpw
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Drafter especulativo: https://huggingface.co/incoai/Ornith-1.5-122B-DFlash2
- Motor TensorFold (rama): https://github.com/BobClawblaw/TensorFold/tree/feat/ornith-exl3-metal4
- Receta macOS: https://github.com/BobClawblaw/ornith-15-122b-exl3-m5-ultra
- Mirror de recetas: https://recipes.c21r.com/
- Dashboard de telemetría: https://recipes.c21r.com/target/ornith-15-122b-exl3-m5/
- Quick gate: https://recipes.c21r.com/target/ornith-15-122b-exl3-m5/20261212-232507-quick/
- Prefill: https://recipes.c21r.com/target/ornith-15-122b-exl3-m5/20261212-232938-prefill/
- Diffs de lógica: https://recipes.c21r.com/logic/ornith-15-122b-exl3-m5/
- Mirror de la receta: https://recipes.c21r.com/recipe/ornith-15-122b-exl3-m5-ultra/
