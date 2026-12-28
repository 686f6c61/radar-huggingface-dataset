# asf0/Raon-1-mini-GSQ-W4A16

## Resumen

Raon-1-mini-GSQ-W4A16 es una cuantización de precisión mixta del modelo KRAFTON/Raon-1-mini, publicada por el usuario asf0 en Hugging Face. El modelo base es un transformer híbrido de tipo MoE con 25 capas, 128 expertos enrutados más un experto compartido, 18 capas de atención recurrente (RDA), 7 capas de atención completa (MLA) y conexiones residuales mHC de 4 flujos. La cuantización reduce el checkpoint nativo en MXFP8 de 33 GB a 19,0 GB (17,91 GiB en vLLM estándar), lo que permite ejecutarlo en una única GPU de 24 GB.

La relevancia de esta ficha radica en que la cuantización emplea el formato estándar compressed-tensors (pack-quantized), compatible con vLLM sin kernels personalizados, y aplica una metodología en tres etapas: backbone denso a W8A16-g128 y BF16, expertos enrutados a W4A16-g32 mediante GPTQ dinámico y ajuste final con KL-QAD sobre un bin residual de cola. El resultado mantiene el rendimiento en GSM8K emparejado (233/250, 93,2 %) frente al modelo nativo MXFP8 (234/250, 93,6 %), con una KLD en BOS de 0,08223 frente a 0,15814 de la versión v2 anterior.

La licencia es Apache-2.0, heredada del modelo base, y el pipeline declarado es text-generation con soporte conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 25 capas (18 RDA + 7 MLA), 128 expertos enrutados + experto compartido, residuales mHC de 4 flujos |
| Parametros totales | No disponible (la model card no declara el recuento; el repo ocupa 37,3 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens (según el ejemplo de despliegue con --max-model-len) |
| Tipos de cuantizacion | W4A16-g32 (expertos enrutados), W8A16-g128 (176 proyecciones densas alineadas), BF16 (31 proyecciones no alineadas y capas sin cuantizar), FP32 (buffers de estado) |
| Idiomas soportados | No disponible (los datos de calibración incluyen inglés, código Python, GSM8K y Wikipedia en francés y español) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini combina capas de Recurrent Delta Attention (RDA) con capas de Multi-head Latent Attention (MLA) en una proporción de 18 a 7 sobre 25 capas totales. La capa MoE dispone de 128 expertos enrutados más un experto compartido, y las conexiones residuales emplean mHC de 4 flujos. La cuantización conserva en FP32 los parámetros de estado y control (A_log, dt_bias, raon_mhc, e_score_correction_bias, reasoning_effort_steering) de forma bit-exacta.

El proceso de cuantización se estructura en tres etapas. Primero se promocionan las 176 proyecciones densas alineadas a 128 a W8A16-g128 y se dejan 31 proyecciones no alineadas en BF16. Segundo, los 24 × 128 expertos enrutados se calibran con GPTQ dinámico sobre 256 secuencias de 1024 tokens de múltiples dominios (WikiText-103, código Python, GSM8K, Wikipedia en francés y español), usando un solver WY RDA por chunks, Hessians con contracción de Empirical Bayes y escalas dinámicas ponderadas por Hessian. Tercero, se aplica KL-QAD de extremo a extremo sobre los 87,5 millones de escalas densas, pesos RMSNorm y escalas factorizadas de rango 4 de los 3.072 expertos enrutados, con un bin explícito de probabilidad residual de cola para evitar el sobre-enfoque de la versión v2.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de contexto de hasta 262.144 tokens.
- Razonamiento matemático verificable (GSM8K emparejado: 233/250).
- Generación y comprensión de código Python (incluido en el corpus de calibración).
- Capacidad de razonamiento con esfuerzo configurable mediante el parámetro reasoning_effort_steering.
- Decodificación especulativa mediante el método dflash con el modelo KRAFTON/Raon-1-mini-dflash2 (3 tokens especulativos).
- Soporte en vLLM estándar y en la variante libstrix para AMD Strix Halo.
- Capacidades multilingües: no confirmadas explícitamente más allá de la presencia de Wikipedia en francés y español en la calibración.

## Casos de uso

- Atención al cliente automatizada: la ventana de 262.144 tokens permite mantener conversaciones multi-turno con historial extenso sin truncar el contexto, y el ajuste de reasoning_effort_steering permite calibrar el esfuerzo de razonamiento según la complejidad de la consulta.
- Generación de código en producción: el modelo se sirve en vLLM estándar con compressed-tensors, por lo que puede integrarse en pipelines de CI/CD o en asistentes de código sin kernels personalizados; el corpus de calibración incluye Python.
- Razonamiento matemático en entornos educativos o de evaluación: el rendimiento en GSM8K (93,2 %) lo hace adecuado para resolver problemas aritméticos de varios pasos con verificación.
- Despliegue en estaciones de trabajo con una sola GPU de 24 GB: el checkpoint de 17,91 GiB en vLLM cabe en tarjetas como RTX 4090 o similares, lo que permite servir el modelo localmente sin infraestructura de múltiples GPU.
- Inferencia en AMD Strix Halo (Radeon 8060S): con libstrix se miden 46,1 tok/s en decodificación y 2.410 tok/s en prefill a profundidad 2048, útil para prototipado en equipos portátiles con memoria unificada.
- Evaluación de calidad de cuantizaciones: el checkpoint sirve como referencia reproducible para comparar metodologías de cuantización MoE mediante KLD en BOS, masa top-20 y GSM8K emparejado.
- Decodificación especulativa de baja latencia: combinado con KRAFTON/Raon-1-mini-dflash2 y 3 tokens especulativos, reduce la latencia en generación interactiva.

## Benchmarks y rendimiento

| Checkpoint | Disco | VRAM (vLLM) | BOS-KLD @ 2k (↓) | p95 KLD (↓) | Top-1 (↑) | Masa Top-20 Δ | GSM8K emparejado (n=250) |
|---|---:|---:|---:|---:|---:|---:|---:|
| KRAFTON/Raon-1-mini (MXFP8 ref) | 33 GB | 32,7 GiB | 0,00000 | 0,0000 | 100,0 % | 0,0000 | 234/250 (93,6 %) |
| GSQ-W4A16 (MoE v2) | 18 GB | 17,02 GiB | 0,15814 | 0,7009 | 84,77 % | +0,0190 | 236/250 (94,4 %) |
| GSQ-W4A16 (MoE v4, este) | 19,0 GB | 17,91 GiB (stock) / 18,03 GiB (strix) | 0,08223 (0,08586 stock) | 0,3230 | 88,48 % | -0,0048 | 233/250 (93,2 %) |

- GSM8K emparejado: 233/250 (93,2 %) frente a 234/250 (93,6 %) del MXFP8 nativo; solo MXFP8 acierta 3 y solo GSQ acierta 2, con McNemar exacto bilateral p = 1,0000 y 245/250 respuestas idénticas.
- Frente a v2: BOS-KLD se reduce un 48,0 % (0,15814 → 0,08223), p95 cae un 53,9 % (0,7009 → 0,3230), top-1 sube 3,71 puntos y se elimina el sesgo de sobre-enfoque (+0,0190 → -0,0048).
- Ablación: promover 4 capas MoE a W8A16-g64 (19,89 GiB, KLD 0,08251, GSM8K 232/250) no mejora el resultado y consume 1,86 GiB más de VRAM.

## Requisitos de hardware

- VRAM estimada en inferencia: 17,91 GiB con vLLM estándar y 18,03 GiB con libstrix, según la model card; el checkpoint en disco ocupa 19,0 GB.
- GPU recomendadas: una única GPU de 24 GB (por ejemplo RTX 4090) es suficiente; no se especifican requisitos para A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 24 GB de VRAM.
- Opciones de despliegue: vLLM estándar (con --trust-remote-code) y strix-vllm (imagen ghcr.io/asf0/strix-vllm:latest) sobre AMD Strix Halo; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos en AMD Strix Halo (Radeon 8060S, depth=2048): 46,1 tok/s en decodificación (2,14× frente a los 21,5 tok/s de vLLM estándar) y 2.410 tok/s en prefill (2,78× frente a 868 tok/s). No se publican cifras para NVIDIA.
- Decodificación especulativa adicional: --speculative-config '{"method": "dflash", "model": "KRAFTON/Raon-1-mini-dflash2", "num_speculative_tokens": 3}'.

## Comparativa con modelos similares

| Modelo | Disco | VRAM (vLLM) | BOS-KLD @ 2k | GSM8K emparejado | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| KRAFTON/Raon-1-mini (MXFP8 nativo) | 33 GB | 32,7 GiB | 0,00000 | 234/250 (93,6 %) | Apache-2.0 | Hugging Face |
| asf0/Raon-1-mini-GSQ-W4A16 (v4) | 19,0 GB | 17,91 GiB | 0,08223 | 233/250 (93,2 %) | Apache-2.0 | Hugging Face |
| GSQ-W4A16 v2 | 18 GB | 17,02 GiB | 0,15814 | 236/250 (94,4 %) | Apache-2.0 (heredada) | No disponible como enlace específico |
| Ablación W8-MoE (4 capas) | 19,89 GiB | 19,89 GiB | 0,08251 | 232/250 (92,8 %) | Apache-2.0 (heredada) | No disponible |

Comparado con el modelo base MXFP8, esta cuantización reduce el espacio en disco un 42 % y permite ejecutarse en una GPU de 24 GB a cambio de una KLD de 0,08223 en BOS y una pérdida de 1 acierto en GSM8K emparejado. Frente a v2, mejora la fidelidad de distribución y elimina el sesgo de sobre-enfoque, con 1 GB más de disco.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos ni sobre alucinación específicos de esta cuantización.
- El rendimiento en idiomas distintos del inglés y los del corpus de calibración (francés y español) no está verificado.
- Los benchmarks publicados se limitan a WikiText-2 y GSM8K; no hay evaluación en MMLU, HumanEval ni otras tareas estándar.
- La cuantización introduce una KLD de 0,08223 frente al modelo nativo, lo que puede degradar tareas sensibles a la distribución de probabilidad (por ejemplo, muestreo con temperaturas bajas o evaluación de log-probabilidades).
- Algunas proyecciones (embed_tokens, lm_head, moe.gate, b_proj, rda_w_proj, f_a_proj, f_b_proj, conv1d, shared_experts.down_proj, q_b_proj) permanecen en BF16 o FP32 y consumen VRAM adicional; el margen frente a 24 GB es ajustado.
- El despliegue requiere --trust-remote-code, lo que implica ejecutar código personalizado del repositorio.
- La regex de ignorado (re:.*\.b_proj$) es necesaria para evitar que vLLM interprete mal las proyecciones MLA empaquetadas; versiones antiguas de vLLM pueden no manejarla correctamente.
- Los datos de rendimiento en AMD Strix Halo proceden de la imagen libstrix del mismo autor; no hay mediciones independientes en hardware NVIDIA.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base KRAFTON/Raon-1-mini.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/Raon-1-mini-GSQ-W4A16
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Modelo de decodificación especulativa: https://huggingface.co/KRAFTON/Raon-1-mini-dflash2
- Repositorio libstrix: https://github.com/asf0/libstrix
- Imagen Docker strix-vllm: ghcr.io/asf0/strix-vllm:latest
