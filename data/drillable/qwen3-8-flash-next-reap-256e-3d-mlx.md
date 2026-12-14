# drillable/Qwen3.8-Flash-Next-REAP-256E-3D-MLX

## Resumen

Qwen3.8-Flash-Next-REAP-256E-3D-MLX es una versión comprimida y cuantizada del modelo Qwen3.8-Flash-Next-FP8 de Qwen, redistribuida por el usuario drillable bajo licencia Apache-2.0. El modelo original es un transformer híbrido de tipo MoE (mixture of experts) con 48 capas que combina Gated DeltaNet, QSA y atención MoE con 10 expertos activos; esta versión aplica la técnica REAP (expert carving) para reducir los expertos enrutados de 512 a 256 por capa, y una cuantización mixta "Floor-Protected" de 3 y 4 bits para ejecutarse en Apple Silicon mediante MLX. El resultado son 29,57 GiB de pesos residentes en GPU (59,38 GiB en disco, incluyendo una tabla PLE respaldada en disco de 29,80 GiB), lo que permite ejecutarlo en un Mac de 48-64 GB de RAM (o 36 GB con PLE respaldado en disco).

El modelo está orientado específicamente a programación agéntica y tareas de resolución de issues reales (SWE-bench). La model card reporta 19/40 (47,5%) en SWE-bench_Verified, estadísticamente empatado con el modelo padre de 118 GiB en 2× H200 (22/40, p = 0,375), y una velocidad de decodificación 2,78× superior a la del modelo denso Qwen3.8-27B-FP8 a 24K de contexto (98,0 frente a 35,2 tok/s en 1× H100). Es relevante para desarrolladores que quieran ejecutar localmente un modelo de código de gran contexto en hardware de consumo Apple sin kernels personalizados, usando mlx-lm estándar (>= 0.32.3).

La propuesta de valor principal es el equilibrio entre contexto largo, velocidad y huella de memoria: mantiene las 48 capas intactas (el autor documenta que el podado de profundidad degrada el razonamiento en SymPy), conserva el 97,03% de la masa de activación de los expertos y ofrece una caché KV de solo 0,75 GiB a 32K de contexto, frente a los ~4,0 GiB del modelo denso de 27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 3:1 Gated DeltaNet + QSA + MoE con 10 expertos activos; 48 capas |
| Parametros totales | no disponible (el recuento del repo no está verificado; no se debe inferir el tamaño de los pesos a partir de él) |
| Parametros activos | 10 expertos activos por token (no se especifica el número total de parámetros activos) |
| Longitud de contexto | 32K (caché KV de 0,75 GiB a 32K); benchmarks a 4K y 24K |
| Tipos de cuantizacion | Mixta "Floor-Protected" g=64: 4-bit en L0-L7, L40-L47, atención/GDN/QSA, expertos compartidos, embeddings y lm_head; 3-bit en expertos enrutados de L8-L39; routers, norms, conv1d, A_log y dt_bias en precisión completa nativa; tabla PLE a 4-bit (g=32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.8-Flash-Next-FP8) |
| Formato de pesos | safetensors (MLX); PLE con ple-store.json (version 2, safetensors_ranges) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer híbrido que intercala capas de Gated DeltaNet con capas de atención QSA en una proporción 3:1, sobre un backbone MoE con 512 expertos enrutados por capa en el modelo original. Esta versión aplica REAP-Sum con calibración en código (repositorios Python reales y casos límite de programación) para reducir de 512 a 256 expertos enrutados por capa, reteniendo el 97,03% de la masa de activación y un 92,60% de acuerdo en Top-1, con una divergencia KL de validación de 0,1449. El autor documenta que se conservan las 48 capas porque el podado de profundidad sin curar en capas con hyper_connection de 4 flujos degrada el razonamiento en SymPy (de 7/16 a 3/16).

La cuantización aplica precisión mixta con grupo de 64: las capas de entrada (L0-L7) y de salida (L40-L47), la atención, los expertos compartidos, los embeddings y el lm_head se mantienen a 4 bits; los expertos enrutados de la zona media (L8-L39) se reducen a 3 bits; y los componentes sensibles (routers, norms, conv1d, A_log, dt_bias) permanecen en precisión completa nativa. La tabla PLE (probablemente "positional lookup embeddings" o similar) se cuantiza a 4 bits con grupo de 32 y se acompaña de un archivo ple-store.json que permite la carga respaldada en disco. No se especifican en la información disponible el número de tokens de entrenamiento ni si hubo RLHF/DPO en el modelo original.

## Capacidades

- Generación de texto y código, con foco declarado en programación agéntica y resolución de issues reales (SWE-bench_Verified).
- Razonamiento multi-paso en contextos largos (hasta 32K), con caché KV reducida.
- Capacidad de aplicar parches a repositorios (patch apply 37/40 en la versión FP8 de origen).
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Modo "thinking": los benchmarks se ejecutaron en modo no-think (no-think, max_tokens=2048); no se detalla el comportamiento en modo think.
- Capacidades multilingües: no disponible.
- Visión: no disponible (el modelo base es de texto; se menciona mlx-vlm para la carga de PLE, pero no se declaran capacidades de visión).
- Ejecución en Apple Silicon mediante MLX y mlx-lm estándar (>= 0.32.3), sin kernels personalizados.

## Casos de uso

- Resolución automática de issues en repositorios Python: el modelo está calibrado con REAP-Sum sobre código Python real y obtiene 19/40 en SWE-bench_Verified; se usaría como agente que recibe un issue, navega el repositorio y genera un parche aplicable.
- Asistente de programación interactivo en Mac de 48-64 GB: con 29,57 GiB residentes y 0,75 GiB de caché KV a 32K, permite bucles agénticos multi-archivo con contexto de repositorio sin degradación severa de velocidad (98,0 tok/s a 24K en 1× H100).
- Revisión de código en pipelines de CI/CD: la capacidad de aplicar parches (37/40 en la versión FP8 de origen) y el contexto de 32K permiten integrarlo en flujos de revisión automatizada de pull requests.
- Generación de tests y corrección de edge cases: la calibración del carving incluye casos límite de programación, lo que lo hace adecuado para tareas de refactorización y cobertura de pruebas.
- Desarrollo local sin GPU dedicada: al ejecutarse en mlx-lm estándar sobre Apple Silicon, sirve para prototipado y desarrollo en portátiles y estaciones Mac sin depender de H100/H200.
- Agentes de código de contexto largo en 36 GB de RAM: con la PLE respaldada en disco (29,80 GiB), el modelo cabe en Macs de 36 GB, habilitando asistentes de repositorio completos en hardware más modesto.
- Evaluación comparativa de técnicas de compresión: útil para investigadores que quieran medir el impacto de REAP y cuantización mixta frente al modelo padre FP8.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 40 issues reales de SWE-bench_Verified (Django + SymPy), modo no-think, max_tokens=2048:

| Modelo | GPU / pesos residentes | KV a 32K | B=1 @ 4K (1× H100) | B=1 @ 24K (1× H100) | Patch apply | SWE-bench_Verified (40) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.8-Flash-Next-FP8 (512E × 48L, padre) | 118,0 GiB (2× H200) | 0,75 GiB | 167,9 tok/s | 120,9 tok/s | 36/40 (90,0%) | 22/40 (55,0%) |
| Qwen/Qwen3.8-27B-FP8 (denso) | 28,75 GiB (1× H100) | ~4,0 GiB | 84,4 tok/s | 35,2 tok/s | 40/40 (100%) | 21/40 (52,5%) |
| REAP-Sum 256E × 48L FP8 (origen de esta build) | 65,7 GiB (1× H100) | 0,75 GiB | 143,7 tok/s | 98,0 tok/s (2,78× vs 27B) | 37/40 (92,5%) | 19/40 (47,5%, p=0,375 vs padre) |
| Este repo (256E × 48L Floor-Protected 3/4-bit MLX) | 29,57 GiB residentes (+ 29,80 GiB PLE = 59,38 GiB disco) | 0,75 GiB | Apple Silicon MLX | Apple Silicon MLX | no disponible | Verificado strict=True en mlx-lm estándar |

No se han publicado resultados de benchmarks de generación general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 29,57 GiB de pesos residentes en GPU; 59,38 GiB totales en disco (incluye 29,80 GiB de PLE respaldada en disco).
- Mac recomendados: 48-64 GB de RAM unificada para ejecución completamente residente; 36 GB es posible con PLE respaldada en disco.
- GPU dedicadas: los benchmarks de velocidad se realizaron en 1× H100 (versión FP8 de origen) y 2× H200 (modelo padre); esta build MLX está pensada para Apple Silicon.
- ¿Cabe en GPU de consumo? No se indica compatibilidad con GPU NVIDIA de consumo; el objetivo declarado es Apple Silicon.
- Opciones de despliegue: mlx-lm >= 0.32.3 (soporte qwen4_exp), mlx-vlm y LM Studio para la PLE respaldada en disco. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en la versión FP8 de origen, 143,7 tok/s a 4K y 98,0 tok/s a 24K en 1× H100; para esta build MLX no se publican cifras de tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench_Verified (40) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (REAP 256E 3/4-bit MLX) | no disponible (256 expertos enrutados, 10 activos) | 32K | 19/40 (47,5%) en la fuente FP8; build MLX verificada strict=True | Apache-2.0 | Hugging Face, MLX |
| Qwen3.8-Flash-Next-FP8 (padre) | 512 expertos enrutados, 10 activos | 32K | 22/40 (55,0%) | Apache-2.0 | Hugging Face, 118 GiB en 2× H200 |
| Qwen3.8-27B-FP8 (denso) | 27B densos | 32K | 21/40 (52,5%) | Apache-2.0 | Hugging Face, 28,75 GiB en 1× H100 |
| drillable/Kimi-K2.7-Code-REAP-160E-INT4 | 160 expertos enrutados | no disponible | 25/40 (62,5%) | no disponible | Hugging Face, requiere 2× H200 o Mac Studio de 256 GB |

## Limitaciones y advertencias

- El carving de expertos se calibró con REAP-Sum sobre código; el autor advierte que el conocimiento general no relacionado con programación puede degradarse más que el de código.
- Pérdida de precisión por la cuantización mixta 3/4-bit: los expertos enrutados de las capas medias (L8-L39) están a 3 bits, lo que puede afectar a tareas que dependan de esos expertos.
- Menor precisión en single-shot que el denso 27B (19/40 frente a 21/40) y que el padre (22/40), aunque el autor la considera estadísticamente empatada con el padre (p=0,375).
- Riesgo de alucinación: no se documenta explícitamente, pero es inherente a los modelos generativos; no hay datos de evaluación de fidelidad.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar las condiciones del modelo original Qwen3.8-Flash-Next-FP8.
- Requiere mlx-lm >= 0.32.3 con soporte qwen4_exp; versiones anteriores no cargarán el modelo.
- Solo 146 descargas y 0 likes en el momento de la ficha: es una build de terceros, no oficial de Qwen; la reproducibilidad y el mantenimiento no están garantizados.
- El recuento de parámetros del repo no está verificado; no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- No hay cifras de rendimiento publicadas para esta build MLX concreta (solo para la fuente FP8).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drillable/Qwen3.8-Flash-Next-REAP-256E-3D-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Modelo alternativo de mayor precisión (Kimi-K2.7-Code-REAP-160E-INT4): https://huggingface.co/drillable/Kimi-K2.7-Code-REAP-160E-INT4
- Modelo alternativo Kimi-K2.7-Code-REAP-160E-3D-MLX: https://huggingface.co/drillable/Kimi-K2.7-Code-REAP-160E-3D-MLX
- Sitio del autor: https://drillable.com
- Repositorio mlx-lm (requerido, >= 0.32.3): https://github.com/ml-explore/mlx-lm
- PR de mlx-lm para soporte de PLE (PR #1788): https://github.com/ml-explore/mlx-lm/pull/1788
