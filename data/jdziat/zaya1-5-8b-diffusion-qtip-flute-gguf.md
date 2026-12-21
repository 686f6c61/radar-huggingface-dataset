# jdziat/ZAYA1.5-8B-Diffusion-QTIP-FLUTE-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-QTIP-FLUTE-GGUF es una coleccion de doce builds GGUF cuantizados del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por el usuario jdziat. El modelo base es un transformer hibrido con arquitectura CCA+MoE de 9.511.905.784 parametros totales (unos 1.7B activos) y tres cabezas de borrador de difusion autoespeculativa alineadas, orientado a generacion de texto, razonamiento, codigo y tool calling en ingles.

La aportacion principal de esta ficha no es el modelo base, sino el pipeline de postentrenamiento y cuantizacion aplicado: WiSE-FT, RLVR con DAPO verificado por ejecucion, y tecnicas de cuantizacion de muy bajo bit (QTIP, FLUTE, FlatQuant/OSTQuant, SpQR, KBVQ, Super-Expert, Tucker, WinQ). Segun la model card, el build de 4 bits QTIP4-SE2-RLVR ocupa 6.47 GiB y supera al F16 original de 17.72 GiB en HumanEval (82.3% frente a 81.1%), GSM8K (91.0% frente a 86.5%) y tool calling nativo (64.0% frente a 42.0%).

Es relevante ahora porque demuestra que la cuantizacion agresiva con tecnicas avanzadas puede mejorar, y no solo degradar, el rendimiento de un modelo de 9.5B con solo 1.3B parametros activos, acercandolo a modelos densos de 15-16 GiB en tareas de codigo y razonamiento. La contrapartida es una dependencia estricta de un runtime especifico (Newt) y de kernels no soportados por llama.cpp upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido CCA+MoE con 3 cabezas de borrador de difusion autoespeculativa alineadas |
| Parametros totales | 9.511.905.784 (9.5B) |
| Parametros activos | ~1.7B (segun model card; 1.3B citados en la comparativa de LiveCodeBench) |
| Longitud de contexto | No disponible (la model card estima VRAM para 16K de contexto, pero no declara la ventana maxima) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q4_K_M, AllPQ4_1 (PolarQuant 4-bit), QTIP 4-bit, QTIP 2-bit, FLUTE 4-bit, combinaciones con FlatQuant/OSTQuant, SpQR, KBVQ, Super-Expert y 4D-Tucker |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (12 variantes; repo de 116.0 GB) |

## Arquitectura y entrenamiento

El modelo base combina mecanismos de atencion CCA (probablemente atencion con estado compacto) con capas MoE, de modo que solo se activan unos 1.7B parametros de los 9.5B totales por token. Ademas incorpora tres cabezas de borrador de difusion (`diff_output`, `diff_markov_w1`, `diff_markov_w2`) alineadas con el modelo principal para decodificacion especulativa auto-generada, una innovacion que acelera la generacion sin necesidad de un modelo draft externo.

El postentrenamiento aplicado por jdziat incluye WiSE-FT (weight-space ensembling de fine-tuning) y RLVR con DAPO de 60 pasos en BF16 verificado por ejecucion, seguido de destilacion auto-generada de 50 a 250 pasos (WinQ healing) para recuperar calidad tras la cuantizacion. Los builds de muy bajo bit mantienen las capas densas en Q8_0, los routers en Q8_0 y `attn_conv` en F16, y aplican SpQR al 0.1% de pesos mas sensibles mas Top-2 Super-Expert y KBVQ. La model card no detalla el numero de tokens de entrenamiento del modelo base ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento (etiquetas think).
- Razonamiento matematico: GSM8K de hasta 92.0% en F16 y 91.0% en el build QTIP4-SE2-RLVR.
- Generacion de codigo: HumanEval hasta 84.8%, HumanEval+ hasta 77.4%, MBPP+ hasta 66.1% y LiveCodeBench v5 hasta 41.5%.
- Tool calling / function calling nativo: Tool-50 hasta 68.0% en FLUTE4-SE2-RLVR (frente a 42.0% del F16).
- Decodificacion especulativa auto-generada mediante las tres cabezas de difusion, sin modelo draft separado.
- Razonamiento multi-paso y agentes: el RLVR con DAPO verificado por ejecucion esta orientado a tareas de codigo y uso de herramientas encadenadas.
- Capacidades multilingues limitadas al ingles; no se declaran otros idiomas.
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Generacion de codigo en produccion: el build QTIP4-SE2-RLVR (6.47 GiB, 41.5% en LiveCodeBench v5, 76.8% HumanEval+) es adecuado para autocompletado y generacion de funciones en pipelines de CI/CD, con tool calling nativo para integrarse en flujos de ejecucion y test.
- Asistentes de programacion con tool calling: el build FLUTE4-SE2-RLVR alcanza 68.0% en Tool-50, lo que permite agentes que invocan funciones externas (busqueda, ejecucion de codigo, APIs) con una tasa de exito superior al F16 original.
- Razonamiento matematico y resolucion de problemas: GSM8K de 91.0% con 6.47 GiB permite desplegar tutoria o resolucion de problemas en GPUs de 8 GB, donde un modelo denso de 8B en F16 no cabria.
- Despliegue en edge o GPU de consumo: los builds QTIP2 de 4.72-4.99 GiB (~5.7-6.0 GiB de VRAM estimada) caben en GPUs de 8 GB y permiten inferencia local de un modelo MoE de 9.5B con calidad de codigo razonable (74.4-79.9% HumanEval).
- Servicio de chat conversacional en ingles: el formato GGUF con plantilla conversacional y modo think permite desplegar un asistente en un servidor con una sola GPU de 8-12 GB usando Newt como runtime.
- Evaluacion e investigacion en cuantizacion: las doce variantes con distintas tecnicas (QTIP, FLUTE, AllPQ4_1, Tucker, WinQ) sirven como banco de pruebas para comparar metodos de cuantizacion de muy bajo bit sobre un mismo modelo base.
- Generacion de codigo con presupuesto de VRAM estricto: el build QTIP2-FQ-Fast (4.91 GiB, 5,278 pp512 / 154.6 tg128 en H100 NVL) es el mas rapido en la categoria sub-5 GiB y sirve para entornos con latencia critica.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y comparan variantes del modelo entre si y con modelos externos. No se han verificado de forma independiente.

| Modelo / build | Tamano | HumanEval | HumanEval+ | GSM8K | Tool-50 | LiveCodeBench v5 |
|---|---:|---:|---:|---:|---:|---:|
| F16-RLVR | 17.73 GiB | 84.8% | no disponible | 92.0% | 42.0% | no disponible |
| QTIP4-SE2-RLVR | 6.47 GiB | 82.3% | 76.8% | 91.0% | 64.0% | 41.5% |
| FLUTE4-SE2-RLVR | 6.71 GiB | 84.8% | 77.4% | no disponible | 68.0% | 36.0% |
| QTIP4-FQ-WinQ-RLVR | 6.59 GiB | no disponible | no disponible | 89.0% | no disponible | 37.5% |
| QTIP2-FQ-4DTucker-RLVR | 4.99 GiB | 74.4% | 68.3% | 80.0% | no disponible | 20.0% |
| QTIP2-FQ-Fast-RLVR | 4.91 GiB | no disponible | no disponible | 77.0% | 62.0% | no disponible |
| QTIP2-SE2-RLVR | 4.72 GiB | no disponible | no disponible | no disponible | 50.0% | no disponible |
| QTIP2-SE2-SFT | 4.72 GiB | 79.9% | no disponible | 90.0% | no disponible | no disponible |

Comparativas externas citadas en la model card:

| Modelo | Parametros | LiveCodeBench v5 | HumanEval+ | MBPP+ |
|---|---:|---:|---:|---:|
| ZAYA1.5-8B-Diffusion QTIP4-SE2-RLVR | 1.3B activos | 41.5% | 76.8% | 64.6% |
| DeepSeek-R1-Distill-Llama-8B | 8B densos | 39.6% | no disponible | no disponible |
| DeepSeek-R1-Distill-Qwen-7B | 7B densos | 37.6% | no disponible | no disponible |
| Llama-3.1-8B-Instruct | 8B densos | no disponible | 62.8% (inferido por diferencia de +14.0 pp) | 61.6% (inferido por diferencia de +3.0 pp) |

Throughput medido por el autor en H100: FLUTE4-SE2-RLVR alcanza 5,172 pp512 y 151.4 tg128; QTIP2-FQ-Fast-RLVR alcanza 5,278 pp512 y 154.6 tg128 en H100 NVL. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, MMLU-Pro ni otras tareas de conocimiento general.

## Requisitos de hardware

- VRAM estimada para inferencia con 16K de contexto: de ~5.6 GiB (AllPQ4_1) a ~19.8 GiB (F16), segun la variante. Los builds de 4 bits se situan entre 5.6 y 7.9 GiB; los de 2 bits entre 5.7 y 6.0 GiB.
- GPU recomendadas: H100 y H100 NVL para los datos de throughput publicados (5,172-5,278 pp512, 151-155 tg128). CUDA, ROCm (GFX11) y Vulkan estan soportados por Newt; tambien hay soporte de CPU y Metal en macOS arm64.
- Cabe en GPU de consumo: si, los builds de 4 y 2 bits (5.6-7.9 GiB de VRAM) caben en GPUs de 8 GB como RTX 4060/4070; los builds Q6_K (8.4 GiB) y Q8_0 (10.6 GiB) requieren 10-12 GB (RTX 4070 Ti, 4080, 3080 12 GB). El F16 (~19.8 GiB) no cabe en GPUs de consumo de gama alta.
- Opciones de despliegue: exclusivamente Newt (github.com/jdziat/newt, releases para Linux x86_64/aarch64 CPU/CUDA/ROCm/Vulkan, macOS arm64 Metal y Windows x64 Vulkan). La model card indica explicitamente que llama.cpp upstream no soporta estos formatos ni la arquitectura zaya con kernels QTIP, FLUTE+SVDQuant, SpQR, KBVQ y Super-Expert.
- Latencia y throughput estimados: 151.4-154.6 tokens/s de generacion (tg128) y 5,172-5,278 tokens/s de prefill (pp512) en H100/H100 NVL para los builds de 4 y 2 bits mas rapidos. No hay datos para GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion (QTIP4-SE2-RLVR) | 9.5B totales / ~1.3-1.7B activos | no disponible | Apache 2.0 | GGUF via Newt | 41.5% LCB v5, 91.0% GSM8K, 64.0% Tool-50 |
| DeepSeek-R1-Distill-Llama-8B | 8B densos | no disponible | MIT (según modelo base) | amplia (llama.cpp, vLLM) | 39.6% LCB v5 |
| DeepSeek-R1-Distill-Qwen-7B | 7B densos | no disponible | Apache 2.0 | amplia (llama.cpp, vLLM) | 37.6% LCB v5 |
| Llama-3.1-8B-Instruct | 8B densos | 128K | Llama 3.1 Community | amplia (llama.cpp, vLLM) | ~62.8% HumanEval+, ~61.6% MBPP+ |

La ventaja de ZAYA1.5-8B-Diffusion es el rendimiento por parametro activo y por byte de VRAM: con 6.47 GiB supera a modelos densos de 15-16 GiB en LiveCodeBench v5 y en tool calling. La desventaja es la dependencia exclusiva de Newt y la ausencia de soporte en el ecosistema estandar (llama.cpp, vLLM, Ollama, TGI), lo que limita su adopcion en produccion. Los datos de contexto de los modelos comparados provienen de conocimiento general y no de la informacion proporcionada en esta busqueda.

## Limitaciones y advertencias

- Dependencia de runtime: los builds requieren Newt en su ultima version; llama.cpp upstream no soporta la arquitectura zaya ni los kernels QTIP, FLUTE+SVDQuant, SpQR, KBVQ o Super-Expert. Esto excluye vLLM, Ollama y TGI sin trabajo de portabilidad.
- Solo ingles: el modelo declara unicamente el idioma en; no hay soporte multilingue verificado.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion; el modo think puede derivar en respuestas extensas (la model card recomienda `--think-branch-penalty 1.5` para limitar el parloteo).
- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos del modelo base ni de los builds cuantizados.
- Longitud de contexto: no declarada explicitamente; las estimaciones de VRAM asumen 16K, pero la ventana maxima real no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Zyphra/ZAYA1.5-8B-Diffusion debe verificarse por separado; la model card no detalla obligaciones adicionales.
- Los benchmarks son autoinformados por el autor de la ficha y no han sido verificados de forma independiente; las comparativas con Llama-3.1-8B-Instruct incluyen valores inferidos por diferencias porcentuales.
- Las variantes de 2 bits (QTIP2) muestran caidas notables en LiveCodeBench v5 (20.0% en 4DTucker frente a 41.5% en QTIP4), por lo que no son adecuadas para tareas de codigo complejo.
- El repo ocupa 116.0 GB en total; descargar todas las variantes requiere espacio considerable.

## Enlaces

- Hugging Face: https://huggingface.co/jdziat/ZAYA1.5-8B-Diffusion-QTIP-FLUTE-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Runtime Newt (repositorio): https://github.com/jdziat/newt
- Runtime Newt (releases): https://github.com/jdziat/newt/releases
