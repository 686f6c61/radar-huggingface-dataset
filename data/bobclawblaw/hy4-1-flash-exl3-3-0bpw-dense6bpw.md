# BobClawblaw/Hy4.1-flash-EXL3-3.0bpw-dense6bpw

## Resumen

Hy4.1-flash-EXL3-3.0bpw-dense6bpw es una cuantización de tercera generación del modelo multimodal tencent/Hy4.1-flash (revisión `e08355106a42`), publicada por el usuario BobClawblaw. Se trata de un checkpoint universal de 111,76 GiB diseñado para ejecutarse tanto en Apple Silicon (Metal 4 NAX) como en NVIDIA CUDA SM12.1 sin necesidad de descargar dos artefactos distintos: los expertos MoE enrutados se cuantizan a EXL3 3.0 bpw con trellis `mul1`, mientras que el backbone denso, la atención MLA dispersa, los expertos compartidos, los embeddings y el drafter especulativo DFly2.1 se mantienen en 6 bits MLX afín.

El modelo base tiene 220,26B de parámetros totales organizados en 42 capas híbridas de atención MLA deslizante/dispersa con LatentMoE (512 expertos, top-16), cuatro capas de tablas Engram, un drafter DFly2.1 de 5 capas y una torre de visión SigLIP2 de 27 capas en BF16 sin pérdida. La ventana de contexto es de 131.072 tokens. El interés inmediato de esta ficha es que demuestra que un modelo MoE de más de 200B parámetros puede servirse en un único Apple M5 Ultra de 512 GB con ~65 GiB cableados, o en dos DGX Spark de 128 GB con tensor parallel 2 sobre RoCE, manteniendo una calidad de razonamiento verificada en MMLU-57 (89,5%) y GSM8K-50 (100%).

La licencia es `tencent-hy-1.0`, lo que impone obligaciones adicionales frente a licencias puramente abiertas. El repo se actualizó el 29 de diciembre de 2026 y presenta 0 descargas registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (42 capas MLA deslizante/dispersa, LatentMoE 512 expertos top-16) + 4 capas Engram + drafter DFly2.1 (5 capas) + torre de visión SigLIP2 (27 capas) |
| Parametros totales | 220,26B (modelo base) |
| Parametros activos | No disponible en la información proporcionada (MoE top-16 sobre 512 expertos por capa, 41 capas MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | EXL3 3.0 bpw con trellis `mul1` en expertos MoE enrutados; 6-bit MLX affine (group_size=64) en backbone denso, MLA, expertos compartidos, `embed_tokens`, `lm_head` y drafter; 6-bit MLX affine (group_size=32) en tablas Engram; BF16 íntegro en torre de visión SigLIP2 |
| Idiomas soportados | No disponibles (la metadata del repo indica "no disponibles") |
| Licencia | tencent-hy-1.0 (`license: other`) |
| Formato de pesos | safetensors (90 shards, 98 archivos, 111,76 GiB totales) |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4.1-flash` emplea una arquitectura híbrida con 42 capas. En cada capa se combinan mecanismos de atención MLA deslizante y dispersa, y las capas MoE emplean LatentMoE con 512 expertos y top-16 activos, lo que da lugar a 41 capas MoE sobre las 42 totales. Adicionalmente, el modelo incorpora cuatro capas de tablas Engram, un drafter especulativo DFly2.1 de cinco capas integrado en el checkpoint, y una torre de visión SigLIP2 de 27 capas que en esta cuantización permanece en BF16 sin pérdida. El peso total cifra el modelo en 220,26B parámetros.

La innovación de esta versión concreta no está en el entrenamiento (el autor redistribuye pesos ya entrenados de Tencent), sino en el esquema de cuantización mixta `dense6bpw`: en lugar de aplicar EXL3 de 3 bpw a todo el modelo, se reserva para los expertos MoE enrutados (que dominan el conteo de parámetros pero se activan de forma dispersa), mientras que los componentes más sensibles a la precisión se mantienen en 6 bits. En Metal se ejecuta de forma nativa el backbone de 6 bits y el drafter con `TF_HY4_DRAFT_BITS=6`; en CUDA SM12.1, TensorFold empaqueta los lineales de 6 bits g64 en `fp8g` nativo por cada 64 elementos al cargar y sirve la mitad de la tabla Engram en modo `resident` desde RAM unificada (25,8 GiB por rango). El modelo soporta decodificación especulativa, con un multiplicador de 1,56x frente a la decodificación no especulativa en el hardware M5 Ultra. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens vistos, ni si hubo RLHF, DPO o RL.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento ("thinking") que se puede activar o desactivar.
- Comprensión de imagen y texto (pipeline `image-text-to-text`) mediante la torre de visión SigLIP2 de 27 capas en BF16.
- Razonamiento matemático: GSM8K-50 con 50/50 (100%) en el baseline y 50/50 en el checkpoint cuantizado en 2x DGX Spark.
- Evaluaciones de conocimiento general: MMLU-57 con 51/57 (89,5%) en 1x M5 Ultra y 49/57 (86,0%) en 2x DGX Spark.
- Decodificación especulativa mediante el drafter DFly2.1 integrado en el checkpoint.
- Uso de gramáticas de herramientas: el tag del repo hace referencia a Hy4 Tool Grammar y a la PR #12519 de TensorFold.
- Razonamiento lógico verificable: la "Logic Gate" de 10 preguntas alcanza 10/10 con y sin modo de razonamiento en M5 Ultra, y 9/10 (off) y 10/10 (on) en 2x DGX Spark, sin fugas de etiquetas think.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en estación de trabajo Apple Silicon: un único M5 Ultra de 512 GB ejecuta el modelo completo con ~65 GiB cableados, ~33,0 s de carga en frío y 70,1 tok/s de decodificación especulativa; permite flujos de inferencia local con contexto de 128K para análisis de documentos largos sin coste de API.
- Inferencia distribuida en dos DGX Spark por RoCE: 38,90 GiB de modelo más 25,8 GiB de Engram residente por rango, con 29,9 tok/s en modo thinking y 30,0 tok/s en GSM8K, adecuado para prototipos en clúster pequeño con enlace de baja latencia.
- Procesamiento de documentos con imagen y texto: la torre SigLIP2 en BF16 procesa entrada `image-text-to-text` y la ventana de 131.072 tokens permite razonar sobre informes extensos con figuras, tablas e imágenes.
- Tareas de razonamiento matemático verificable: los resultados GSM8K-50 al 100% y el modo thinking con 10/10 en Logic Gate hacen del modelo un candidato para pipelines de resolución de problemas paso a paso con validación posterior.
- Generación de código y texto estructurado con decodificación especulativa: 77,5 tok/s en código y 81,6 tok/s en salida estructurada en M5 Ultra, con 4/4 coincidencia exacta en la validación de decodificación especulativa, útil para asistentes de código de baja latencia.
- Preselección y prellenado de prompts largos: el prefill en frío alcanza 1.461,0 / 1.569,5 / 1.588,8 tok/s para entradas de 4,7K / 18,6K / 37,2K tokens en M5 Ultra, lo que favorece escenarios de lectura de repositorios o corpus para preguntas y respuestas.
- Servicio multimodal conversacional: la combinación de visión, razonamiento con etiquetas think y contexto de 128K permite conversaciones multi-turno sobre material visual durante sesiones extensas.

## Benchmarks y rendimiento

Los datos proceden de los informes de cualificación del autor (`recipe-harness`) y de los baselines oficiales lossless BF16 publicados en el mismo repositorio. No se dispone de benchmarks adicionales comparativos frente a modelos de terceros.

| Metrica | 1x Apple M5 Ultra 512 GB (Metal 4 NAX + DFly2.1) | 2x NVIDIA DGX Spark 128 GB (CUDA SM12.1 TP=2 RoCE) | Lossless BF16 (1x M5 Ultra 512 GB) | Lossless BF16 (4x DGX Spark TP=4 RoCE) |
|---|---|---|---|---|
| Memoria y contexto | 65,2 GiB cableados, 33,0 s de carga, 131.072 de contexto | 38,90 GiB de modelo + 25,8 GiB Engram residente por rango, 141,9 s de carga, 131.072 de contexto | ~246 GiB cableados, 131.072 de contexto | TP=4 RoCE, 131.072 de contexto |
| Decodificación / especulativa | 70,1 tok/s (1,56x frente a 44,9 sin especulativa; 77,5 en código, 81,6 en salida estructurada; 4/4 exacto, 2,23 tok/ronda) | 29,9 tok/s thinking / 30,0 tok/s GSM8K / 28,6 tok/s MMLU | 37,5 tok/s (2,68x frente a 14,0 sin especulativa; 4/4 exacto) | 20,6 MMLU / 24,2 GSM8K tok/s |
| Prefill en frío (4,7K / 18,6K / 37,2K) | 1.461,0 / 1.569,5 / 1.588,8 tok/s | 1.257,1 / 1.270,7 / 1.143,3 tok/s | 968,3 / 1.028,1 / 1.041,2 tok/s | 255,0 / 1.134,7 / 1.305,1 tok/s |
| Logic Gate (off / on) | 10/10 (90,0 tok/s) / 10/10 (82,5 tok/s, 0 fugas) | 9/10 (32,5 tok/s) / 10/10 (29,9 tok/s, 0 fugas) | 10/10 / 10/10 (0 fugas) | 10/10 / 10/10 (0 fugas) |
| MMLU-57 / GSM8K-50 (off) | 51/57 (89,5%) @ 61,7 / 50/50 (100,0%) @ 93,8 tok/s | 49/57 (86,0%) @ 28,6 / 50/50 (100,0%) | No disponible en la información proporcionada | No disponible en la información proporcionada |

## Requisitos de hardware

- Un único Apple M5 Ultra con 512 GB de memoria unificada: ~65,2 GiB cableados, 33,0 s de carga en frío, 70,1 tok/s en decodificación especulativa y ventana de 131.072 tokens. Requiere Metal 4 NAX y el motor TensorFold con soporte DFly2.1 de 6 bits (`TF_HY4_DRAFT_BITS=6`).
- Dos NVIDIA DGX Spark de 128 GB conectadas por RoCE, tensor parallel 2: 38,90 GiB de modelo por rango más 25,8 GiB de Engram residente desde RAM unificada (`TF_HY4_ENGRAM_MODE=resident`), 141,9 s de carga, 29,9-30,0 tok/s. Se usa CUDA SM12.1 con empaquetado `fp8g` por cada 64 elementos para los lineales de 6 bits g64.
- Baseline sin cuantizar en BF16: ~246 GiB cableados en M5 Ultra 512 GB, o cuatro DGX Spark en TP=4 por RoCE.
- GPU de consumo: no disponible en la información proporcionada. El repositorio apunta exclusivamente a Apple Silicon M5 Ultra y DGX Spark; no se declara compatibilidad con RTX 4090 ni con GPUs de VRAM convencional.
- Opciones de despliegue: motor TensorFold (rama `feat/hy41-quant-3bpw-dense6bpw`, commit `edf5219c05`) con los scripts en `cantkow/hy41-flash-exl3-3bpw-m5-ultra` y `cantkow/hy41-flash-exl3-3bpw-2x-dgx-sparks`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 33,0 s de carga en frío en M5 Ultra; 141,9 s en 2x DGX Spark; 70,1 tok/s en decodificación especulativa en M5 Ultra; 1.461,0-1.588,8 tok/s de prefill en frío en M5 Ultra; 1.257,1-1.270,7 tok/s de prefill en DGX Spark.

## Comparativa con modelos similares

No se dispone de benchmarks comparativos frente a modelos de terceros en la información proporcionada. La comparativa disponible se limita a las variantes del mismo modelo:

| Modelo | Parametros | Contexto | Cuantizacion | Plataforma objetivo | Licencia |
|---|---|---|---|---|---|
| Hy4.1-flash-EXL3-3.0bpw-dense6bpw (esta ficha) | 220,26B (base) | 131.072 | EXL3 3.0 bpw `mul1` en MoE + 6-bit MLX affine en backbone y Engram | Apple Silicon M5 Ultra y 2x DGX Spark RoCE | tencent-hy-1.0 |
| Hy4.1-flash-FITQ2-3.0bpw-dense6bpw | 220,26B (base) | No disponible | FITQ 2.0 3.0 bpw `fq3`, `dense6bpw` | No disponible | tencent-hy-1.0 |
| tencent/Hy4.1-flash BF16 (lossless) | 220,26B | 131.072 | BF16 sin pérdida | 1x M5 Ultra 512 GB o 4x DGX Spark TP=4 | tencent-hy-1.0 |

## Limitaciones y advertencias

- La licencia `tencent-hy-1.0` no es una licencia open source estándar: el uso comercial está sujeto a los términos del fichero LICENSE del modelo base y del repositorio, no disponible en la información proporcionada.
- La cuantización EXL3 3.0 bpw introduce pérdida de calidad frente al BF16 lossless, observable en MMLU-57 (51/57 frente a los valores del baseline M5, que no se detallan en la información) y en la Logic Gate de 2x DGX Spark (9/10 en modo off frente a 10/10 en BF16).
- El modelo solo se ha validado en dos configuraciones concretas (M5 Ultra 512 GB y 2x DGX Spark con RoCE) y con el motor TensorFold; no hay instrucciones de despliegue en GPUs convencionales, vLLM, llama.cpp u Ollama.
- En 2x DGX Spark el rendimiento de decodificación es menos de la mitad que en M5 Ultra (~29,9 frente a 70,1 tok/s), y el tiempo de carga en frío sube hasta 141,9 s.
- Los idiomas soportados no están declarados en el repositorio; no se puede asumir buen rendimiento multilingüe sin evaluación adicional.
- Riesgo de alucinación inherente a un modelo de 220B: no se documentan medidas específicas de mitigación en la cuantización.
- Los resultados de Logic Gate y MMLU/GSM8K corresponden a evaluaciones del propio autor (harness interno y dossiers alojados en `recipes.c21r.com`), no a publicaciones sometidas a revisión por pares.
- El repositorio tiene 0 descargas y 0 likes registrados en el momento de la consulta, lo que implica ausencia de validación independiente por la comunidad.
- El estado de los pesos está fijado al SHA `c948a916f81252b30decfbe60ad7a14ca41e2925`; conviene verificar este hash antes del despliegue para reproducibilidad.
- El formato `exl3` con `mul1` y `dense6bpw` es específico del ecosistema TensorFold; no es portable a otros runtimes sin conversión adicional.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Hy4.1-flash-EXL3-3.0bpw-dense6bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Hermano FITQ 2.0 3.0 bpw `dense6bpw`: https://huggingface.co/BobClawblaw/Hy4.1-flash-FITQ2-3.0bpw-dense6bpw
- Motor TensorFold (rama `feat/hy41-quant-3bpw-dense6bpw`): https://github.com/cantkow/TensorFold/tree/feat/hy41-quant-3bpw-dense6bpw
- Recipe M5 Ultra: https://github.com/cantkow/hy41-flash-exl3-3bpw-m5-ultra
- Recipe 2x DGX Spark: https://github.com/cantkow/hy41-flash-exl3-3bpw-2x-dgx-sparks
- Live Dossier M5 Ultra: https://recipes.c21r.com/target/hy41-flash-exl3-3bpw-dense6bpw-m5-ultra-512/20261229-142933-logic/
- Live Dossier 2x DGX Spark: https://recipes.c21r.com/target/hy41-flash-exl3-3bpw-dense6bpw-2x-dgx-spark-roce/20261229-145314-logic/
- Logic Gate M5 Ultra: https://recipes.c21r.com/logic/hy41-flash-exl3-3bpw-dense6bpw-m5-ultra-512/
- Logic Gate 2x DGX Spark: https://recipes.c21r.com/logic/hy41-flash-exl3-3bpw-dense6bpw-2x-dgx-spark-roce/
- Baseline lossless BF16 M5 Ultra: https://recipes.c21r.com/target/hy41-flash-bf16-m5-ultra-512/
- Baseline lossless BF16 4x DGX Spark: https://recipes.c21r.com/target/hy41-flash-bf16-4x-dgx-spark-roce/
- TensorFold PR #12519 (Hy4 Tool Grammar): https://github.com/ashhart/TensorFold/pull/12519
- TensorFold PR #12520 (Lossless BF16 Metal): https://github.com/ashhart/TensorFold/pull/12520
- TensorFold PR #12521 (Lossless BF16 CUDA): https://github.com/ashhart/TensorFold/pull/12521
