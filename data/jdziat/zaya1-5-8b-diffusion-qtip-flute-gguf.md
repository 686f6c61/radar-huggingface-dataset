# jdziat/ZAYA1.5-8B-Diffusion-QTIP-FLUTE-GGUF

## Resumen

ZAYA1.5-8B-Diffusion es un modelo de lenguaje de arquitectura CCA+MoE (atención con estado compacto combinada con mezcla de expertos) desarrollado por Zyphra, con 9,5 mil millones de parámetros totales y aproximadamente 1,7 mil millones activos por token. Incorpora tres cabezas de borrador de difusión autoespeculativas alineadas que permiten decodificación especulativa nativa. Esta ficha corresponde a la reedición GGUF publicada por el usuario jdziat, que aplica post-entrenamiento (WiSE-FT y RLVR con DAPO verificado por ejecución) y un conjunto de técnicas de cuantización agresivas (QTIP, FLUTE, FlatQuant, SpQR, KBVQ, Super-Experts) para reducir el peso de 17,73 GiB en F16 hasta 4,72 GiB en 2 bits.

El interés de esta reedición radica en que las variantes cuantizadas de 4 bits igualan o superan al modelo F16 original en tareas de código, matemáticas y uso de herramientas, según los datos de la model card. La variante QTIP4-SE2-RLVR (6,47 GiB) reporta 82,3 % en HumanEval, 91,0 % en GSM8K y 41,5 % en LiveCodeBench v5, por encima del F16 de referencia en esas métricas. Todo ello con licencia Apache 2.0 y soporte únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CCA + MoE (mezcla de expertos) con 3 cabezas de borrador de difusión autoespeculativas |
| Parametros totales | 9.511.905.784 (9,5B) |
| Parametros activos | ~1,7B |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de servidor; el contexto nativo del modelo base no se detalla) |
| Tipos de cuantizacion | F16, QTIP 4-bit, FLUTE 4-bit, QTIP 2-bit (con variantes FlatQuant, 4D-Tucker, SpQR, KBVQ, Super-Experts) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (8 variantes) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida CCA+MoE con 9,5B parámetros totales y ~1,7B activos, a la que se añaden tres cabezas de borrador de difusión alineadas (`diff_output`, `diff_markov_w1`, `diff_markov_w2`) para decodificación especulativa auto-generada. El post-entrenamiento de esta reedición combina dos fases: primero un SFT completo en BF16 sobre un corpus anti-contaminado multilingüe de código (Python, Rust, Go, SQL, Bash, JSON, UI/Node) y llamadas a herramientas en 6 modos con etiquetas `zyphra_tool_call`, fusionado mediante WiSE-FT (weight-space merge); después, RLVR con DAPO de 60 pasos en BF16 con verificación por ejecución.

La cuantización aplica varias técnicas combinadas: QTIP (quantization with trellis-coded integer programming) en 4 y 2 bits con distintos rangos R y L, FLUTE con FlatQuant/OSTQuant, SpQR al 0,1 %, KBVQ, Super-Experts top-2 y curación por auto-destilación (50 pasos para QTIP4, 250 pasos WinQ para FLUTE4 y QTIP2). Las capas densas se mantienen en Q8_0 en todas las variantes cuantizadas. Las cabezas de difusión se preservan alineadas en los ocho GGUF.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento con modo de pensamiento (etiquetas think); la model card recomienda `--think-branch-penalty 1.5` para limitar la verbosidad.
- Generación de código en Python, Rust, Go, SQL, Bash, JSON y UI/Node.
- Razonamiento matemático (GSM8K hasta 92,0 % en F16).
- Tool calling / function calling nativo con formato `zyphra_tool_call` en 6 modos.
- Decodificación especulativa auto-generada mediante cabezas de difusión (`--spec-type zaya_diff`), recomendada en formatos de mayor prefill (F16, FLUTE4).
- Capacidades multilingües limitadas al inglés.
- No se mencionan capacidades de visión ni audio.

## Casos de uso

- Asistente de código en producción: la variante QTIP4-SE2-RLVR (6,47 GiB) alcanza 82,3 % en HumanEval y 76,8 % en HumanEval+, por lo que puede integrarse en pipelines de revisión o generación de código con un coste de VRAM inferior a 8 GiB.
- Agente con tool calling: el formato nativo `zyphra_tool_call` y los 64–68 % en Tool-50 permiten construir agentes que invoquen APIs externas en flujos multi-paso.
- Razonamiento matemático en entornos con recursos limitados: las variantes 2-bit (4,72–4,99 GiB) mantienen 77–80 % en GSM8K, adecuadas para despliegue en GPU de consumo.
- Servidor OpenAI-compatible: el ejemplo de la model card con `llama-server` y contexto de 32.768 tokens permite exponer el modelo como endpoint compatible con la API de OpenAI.
- Evaluación de técnicas de cuantización: las ocho variantes con distintos esquemas (QTIP, FLUTE, FlatQuant, Tucker, SpQR) sirven como banco de pruebas reproducible para investigar el impacto de la cuantización en modelos MoE.
- Despliegue en hardware modesto: la variante QTIP2-SE2-SFT de 4,72 GiB cabe en GPU de 6–8 GiB de VRAM, útil para prototipado local o entornos edge con Vulkan/Metal.
- Decodificación especulativa experimental: las cabezas de difusión permiten estudiar el rendimiento de la decodificación especulativa auto-generada en formatos de alta precisión.

## Benchmarks y rendimiento

Datos reportados en la model card (porcentajes; F16 como referencia):

| Metrica | F16-RLVR | QTIP4-SE2-RLVR | FLUTE4-SE2-RLVR | QTIP4-FQ-WinQ | QTIP2-FQ-4DTucker | QTIP2-SE2-RLVR | QTIP2-SE2-SFT |
|---|---|---|---|---|---|---|---|
| HumanEval | 84,8 | 82,3 | 84,8 | no disponible | 74,4 | no disponible | 79,9 |
| HumanEval+ | no disponible | 76,8 | 77,4 | no disponible | 68,3 | no disponible | no disponible |
| MBPP+ | no disponible | 64,6 | 65,9 | 66,1 | no disponible | no disponible | no disponible |
| GSM8K | 92,0 | 91,0 | no disponible | 89,0 | 80,0 | no disponible | 90,0 |
| LiveCodeBench v5 | no disponible | 41,5 | 36,0 | 37,5 | 20,0 | no disponible | no disponible |
| Practical-12 | 100 | 91,7 | no disponible | 91,7 | no disponible | 91,7 | no disponible |
| Tool-50 | 42,0 | 64,0 | 68,0 | no disponible | no disponible | 50,0 | no disponible |

Comparaciones citadas en la model card: QTIP4-SE2-RLVR (41,5 % LCB v5) supera a DeepSeek-R1-Distill-Llama-8B (39,6 %) y DeepSeek-R1-Distill-Qwen-7B (37,6 %); HumanEval+ de 76,8 % y MBPP+ de 64,6 % superan a Llama-3.1-8B-Instruct en +14,0 pp y +3,0 pp respectivamente. Rendimiento en H100: FLUTE4-SE2-RLVR reporta 5.172 pp512 y 151,4 tg128; QTIP2-FQ-Fast reporta 5.278 pp512 y 154,6 tg128 en H100 NVL.

## Requisitos de hardware

- VRAM estimada a 16K de contexto: ~19,8 GiB (F16), ~7,6 GiB (QTIP4-SE2), ~7,89 GiB (FLUTE4-SE2), ~7,77 GiB (QTIP4-FQ-WinQ), ~6,03 GiB (QTIP2-FQ-4DTucker), ~5,94 GiB (QTIP2-FQ-Fast), ~5,7 GiB (QTIP2-SE2).
- GPU recomendadas: H100 / H100 NVL para máximo throughput (datos de pp512/tg128 reportados); A100 adecuada para las variantes 4-bit.
- GPU de consumo: las variantes 2-bit (4,72–4,99 GiB) caben en RTX 4090, RTX 4080 y tarjetas de 8 GiB; las 4-bit (~6–8 GiB) caben en RTX 4090 y similares con margen.
- Opciones de despliegue: exclusivamente Newt (fork de llama.cpp con soporte para arquitectura `zaya`, QTIP, FLUTE+SVDQuant, SpQR, KBVQ y Super-Experts). Binarios para Linux x86_64/aarch64 (CPU/CUDA/ROCm/Vulkan), macOS arm64 (Metal) y Windows x64 (Vulkan). `llama.cpp` upstream no soporta estos formatos.
- Latencia y throughput: 5.172–5.278 pp512 y 151,4–154,6 tg128 en H100 NVL para las variantes FLUTE4 y QTIP2-FQ-Fast.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion QTIP4-SE2 | 9,5B totales / ~1,7B activos | 32K (configurado) | 82,3 | 91,0 | Apache 2.0 | GGUF (Newt) |
| DeepSeek-R1-Distill-Llama-8B | 8B | no disponible | no disponible | no disponible | MIT | GGUF estándar |
| DeepSeek-R1-Distill-Qwen-7B | 7B | no disponible | no disponible | no disponible | Apache 2.0 | GGUF estándar |
| Llama-3.1-8B-Instruct | 8B | 128K | no disponible | no disponible | Llama 3.1 Community | GGUF estándar |

Según la model card, ZAYA1.5-8B-Diffusion QTIP4-SE2 supera a DeepSeek-R1-Distill-Llama-8B en LiveCodeBench v5 (41,5 % vs 39,6 %) y a DeepSeek-R1-Distill-Qwen-7B (37,6 %), y a Llama-3.1-8B-Instruct en HumanEval+ (+14,0 pp) y MBPP+ (+3,0 pp). La contrapartida es que estos competidores funcionan con `llama.cpp` estándar, mientras que ZAYA requiere el runtime Newt.

## Limitaciones y advertencias

- Requiere el runtime Newt específico; no es compatible con `llama.cpp` upstream ni con Ollama, vLLM o TGI en sus versiones estándar.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- La decodificación especulativa con `--spec-type zaya_diff` solo rinde en formatos de alto prefill (F16, FLUTE4); en QTIP2/QTIP4 la decodificación autorregresiva estándar suele ser más rápida.
- El modo de pensamiento puede divagar; la model card recomienda `--think-branch-penalty 1.5`.
- Los modelos cuantizados a 2 bits muestran caídas notables en LiveCodeBench v5 (20,0 % en la variante 4D-Tucker frente a 41,5 % en QTIP4-SE2).
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks de código y matemáticas no miden factualidad.
- El repo ocupa 82,3 GB por contener las ocho variantes; descargar solo el archivo deseado.
- Sin descargas ni likes registrados en el momento de la consulta; el soporte de la comunidad es inexistente.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un runtime de terceros (Newt) debe evaluarse para producción.

## Enlaces

- Hugging Face: https://huggingface.co/jdziat/ZAYA1.5-8B-Diffusion-QTIP-FLUTE-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Runtime Newt: https://github.com/jdziat/newt
- Releases de Newt: https://github.com/jdziat/newt/releases
