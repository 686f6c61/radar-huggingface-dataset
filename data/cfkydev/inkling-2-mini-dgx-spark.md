# cfkydev/Inkling-2-Mini-DGX-Spark

## Resumen

Inkling-2-Mini-DGX-Spark es un paquete de despliegue (receta de serving) publicado por el usuario cfkydev para servir el modelo base thinkingmachines/Inkling-2-Mini sobre hardware NVIDIA DGX Spark (GB10, arquitectura Blackwell sm_120/sm_121). No es un modelo nuevo: redistribuye los pesos oficiales sin modificar y añade parches, scripts de arranque y pesos auxiliares (un drafter DFlash2 en FP8/MXFP8) para ejecutar el modelo con SGLang en configuraciones de 1 o 2 nodos DGX Spark mediante tensor/pipeline y expert parallelism (TP=1/EP=1 o TP=2/EP=2 sobre RoCE v2 de 200 GbE).

El modelo base es un transformer tipo Qwen3 con mezcla de expertos (MoE), según indican los tags del repositorio (qwen3, inkling2-loop, 1m-context). El repositorio declara 494.983.424 parámetros en los metadatos del Hub y un tamaño de 1,5 GB, lo que sugiere pesos cuantizados (NVFP4/MXFP8/FP8) y no el modelo completo en BF16. La relevancia de esta receta radica en que habilita decodificación especulativa sin pérdida (verificación exacta sobre los 200.058 tokens del vocabulario), caché KV en BF16 exacta hasta 1M de contexto y kernels nativos SM120 para MoE, con mejoras de throughput frente a la línea base Marlin.

El repositorio está orientado a un caso de uso muy concreto: servir un modelo de razonamiento y generación de código con contexto ultralargo en estaciones DGX Spark, con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen3, segun tags; "inkling2-loop" como variante) |
| Parametros totales | 494.983.424 (metadatos del Hub, pesos cuantizados; el modelo base completo no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens (verificado con 969.111 tokens y caché KV BF16 exacta) |
| Tipos de cuantizacion | NVFP4, MXFP8, FP8 (pesos y drafter); BF16 para caché KV |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (modelo base y drafter); integracion via SGLang |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini, desarrollado por Thinking Machines, sigue una arquitectura transformer con mezcla de expertos (MoE) de la familia Qwen3, con un modo de razonamiento configurable en seis niveles de esfuerzo (none, minimal, low, medium, high, xhigh) expuesto mediante chat_template_kwargs.reasoning_effort. El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; esa información no está disponible en la model card.

La aportación técnica del repositorio cfkydev es de infraestructura de inferencia, no de entrenamiento. Incluye cuatro componentes destacables: (1) un parche (patches/inkling2_sm121_sitecustomize.py) que rota los IDs locales de expertos al rango [0, 64) y añade un AllReduce de expert parallelism para habilitar kernels nativos SM120 NVFP4/MXFP8, ya que SGLang de serie restringe native_sm120 a ep_size == 1 y obliga a usar GEMMs Marlin en EP=2; (2) RoCEnante, un AllReduce de un solo disparo sobre RoCE v2 para decodificación (≤ 2 MB) con fallback automático a NCCL (21,4 GB/s) para prefill; (3) una generalización de DFlash2 a TP=2 con cabecera drafter FP8 de 49.152 tokens (52,6 MB, 8,8 veces menor que el lm_head en BF16) y verificación exacta sobre los 200.058 tokens del vocabulario; y (4) SAM, un emparejamiento de sufijos de 3/4-gramas por petición para cargas de edición de repositorios en modo greedy.

## Capacidades

- Generación de texto en inglés con modo de razonamiento ajustable en seis niveles de esfuerzo (none a xhigh).
- Razonamiento multi-paso y matemáticas: la model card reporta perplejidad de 1,71 en el dominio de matemáticas y 1,42 en código con teacher forcing.
- Generación de código y edición de repositorios (repo-edit): el caso de uso principal de la receta, con decodificación especulativa verificada exactamente.
- Contexto ultralargo de hasta 1M tokens con recuperación verificada de información al inicio del contexto (recall PASS a 969.111 tokens).
- Decodificación especulativa sin pérdida mediante DFlash2 y SAM, con aceptación media de 3,13 a 4,80 tokens por paso según nivel de esfuerzo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: el modo de razonamiento de seis niveles y el contexto de 1M son compatibles con flujos agénticos, aunque la model card no documenta explícitamente un protocolo de agentes.
- Capacidades multilingües: solo inglés declarado.
- Visión y audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Edición de repositorios de código a gran escala: con 1M de contexto y decodificación especulativa SAM + DFlash2 (181,4 tok/s de media, 228,4 tok/s de pico), el modelo puede cargar un repositorio completo y aplicar ediciones verbatim verificadas token a token.
- Asistentes de programación en IDE con contexto de proyecto: la caché KV BF16 exacta hasta 969.111 tokens permite mantener el historial completo de un proyecto sin truncar, con prefill de 1.402,7 tok/s a ~1M y decodificación posterior de 16,3 tok/s.
- Razonamiento matemático con esfuerzo configurable: los seis niveles de reasoning_effort permiten ajustar el coste computacional entre 423 y 899 tokens de finalización según la dificultad de la tarea.
- Servicio concurrente de generación de código: escala de 108,8 tok/s con C=1 a 509,9 tok/s con C=16 en decodificación, adecuado para endpoints compartidos por varios desarrolladores.
- Análisis de trazas SWE y depuración de fallos: la receta está validada con trazas SWE de hasta ~1M de tokens, con recall PASS en 62K, 341K y 969K, útil para diagnosticar fallos en pipelines largos.
- Despliegue en estaciones de trabajo DGX Spark: la receta incluye scripts serve_1x.sh y serve_2x.sh para arrancar en 1 o 2 nodos GB10 con RoCE v2, pensado para equipos que quieren inferencia local sin depender de la nube.
- Evaluación de fidelidad de modelos: la tabla de teacher-forced fidelity (NLL 0,83204, PPL 2,2980, 0 valores no finitos) permite usar la receta como referencia de reproducibilidad numérica en Blackwell.

## Benchmarks y rendimiento

Los datos provienen de la model card del repositorio y comparan la línea base (EP=2 Marlin) con la receta nativa SM120 en 2× DGX Spark.

| Carga de trabajo | Baseline (EP=2 Marlin) | Receta (EP=2 Native SM120) |
|---|---|---|
| Decodificación mono-flujo (código / matemáticas / JSON / prosa) | 89,0 / 150,7 / 86,0 / 74,3 tok/s | 104,1 / 189,4 / 103,3 / 85,9 tok/s |
| Repo-edit verbatim (SAM + DFlash2) | ~89 tok/s | 181,4 media / 228,4 pico tok/s (α = 7,42 / 8,0) |
| Concurrencia código C=1 / C=4 / C=8 / C=16 | 87,6 / 192,7 / 287,2 / — | 108,8 / 241,5 / 359,7 / 509,9 tok/s |
| Prefill en frío 32K / 63K / 342K / ~1M | 3.592 / 3.451 / 2.324 / 1.217 tok/s | 5.759 / 5.347 / 3.023 / 1.403 tok/s |
| Fidelidad teacher-forced (echo=True) | NLL 0,84313, 0 no finitos | NLL 0,83204, PPL 2,2980, 0 no finitos |

Escalado de contexto completo (32K a ~1M, caché KV BF16 exacta):

| Tokens de prompt | Prefill en frío | TTFT en frío | Decodificación post-TTFT | Recall |
|---:|---:|---:|---:|:---:|
| 31.635 | 5.759,0 tok/s | 5,5 s | — | — |
| 62.774 | 5.249,7 tok/s (5.347 en sonda) | 12,0 s | 81,6 tok/s | PASS |
| 341.651 | 3.023,2 tok/s | 113,0 s | 34,8 tok/s | PASS |
| 969.111 | 1.402,7 tok/s | 690,9 s | 16,3 tok/s | PASS |

Niveles de esfuerzo de razonamiento (todos completados, 6/6):

| Esfuerzo | Decode tok/s | Longitud de aceptación (α) | Tokens de finalización |
|---|---:|---:|---:|
| none (0,0) | 126,89 | 3,13 | 634 |
| minimal (0,1) | 139,82 | 4,78 | 423 |
| low (0,2) | 143,66 | 4,53 | 432 |
| medium (0,7) | 128,50 | 4,15 | 604 |
| high (0,9) | 130,41 | 4,05 | 805 |
| xhigh (0,99) | 124,81 | 4,80 | 899 |

Fidelidad teacher-forced por dominio (echo=True, 404 tokens totales):

| Dominio | Tokens | NLL medio | Perplejidad | No finitos |
|---|---:|---:|---:|---:|
| Código | 206 | 0,34969 | 1,4186 | 0 |
| Prosa | 89 | 2,30821 | 10,0564 | 0 |
| Matemáticas | 109 | 0,53832 | 1,7131 | 0 |
| Total | 404 | 0,83204 | 2,2980 | 0 |

## Requisitos de hardware

- 1× o 2× NVIDIA DGX Spark (GB10, sm_121, 128 GB de memoria unificada por nodo); para 2× se requiere 2×200GbE RoCE v2.
- Driver NVIDIA 580.178.04 y contenedor docker lmsysorg/sglang:qwen4.
- VRAM/memoria: la receta está diseñada para la memoria unificada de 128 GB por nodo; el repositorio de pesos ocupa 1,5 GB (modelo cuantizado + drafter).
- No está pensada para GPU de consumo (RTX 4090, etc.); los kernels nativos NVFP4/MXFP8 se dirigen a sm_120/sm_121 (Blackwell GB10).
- Despliegue mediante SGLang con scripts serve_1x.sh (TP=1, EP=1) y serve_2x.sh (TP=2, EP=2, RoCEnante, contexto de 1M).
- Rendimiento: supera el 99% del límite de ancho de banda de memoria del GB10 (~25,5-26,3 ms/paso en verify+draft con M=8); prefill de hasta 5.759 tok/s a 32K y 1.403 tok/s a ~1M.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. La única comparación documentada es frente a la línea base de SGLang con EP=2 Marlin (ver sección de benchmarks). Como referencia de categoría, el modelo base pertenece a la familia Qwen3 MoE con contexto de 1M, pero no se dispone de datos de parámetros activos, licencia del modelo base ni benchmarks estándar (MMLU, HumanEval, GSM8K) en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-DGX-Spark | 494.983.424 (pesos cuantizados) | 1M | Apache-2.0 | Hugging Face, SGLang |
| Línea base EP=2 Marlin (mismo modelo) | igual | 1M | Apache-2.0 | SGLang estándar |
| Alternativas Qwen3 MoE | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo inglés declarado; no hay soporte multilingüe documentado.
- El repositorio es una receta de serving dependiente de hardware muy específico (DGX Spark GB10, sm_121, driver 580.178.04); no es portable a otras GPU sin adaptar los parches.
- Los parches de SGLang (sitecustomize.py, b12x_roce_ar.py) modifican el comportamiento del runtime; pueden romperse con actualizaciones de SGLang o del contenedor.
- Los benchmarks reportados son del autor del repositorio y no han sido replicados de forma independiente; las cifras de fidelidad se basan en solo 404 tokens.
- Riesgo de alucinación: no se documenta en la model card; al ser un modelo de generación de texto con modo de razonamiento, debe verificarse la salida en producción.
- La licencia Apache-2.0 se hereda del modelo base; no se detallan restricciones adicionales, pero conviene verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini antes de uso comercial.
- El contexto de 1M implica TTFT de 690,9 s en frío a 969.111 tokens y decodificación de 16,3 tok/s, lo que limita su viabilidad interactiva en ese régimen.
- La decodificación especulativa SAM solo aplica a modo greedy con bs ≤ 4; en otros regímenes no hay ganancia.
- No se dispone de información sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cfkydev/Inkling-2-Mini-DGX-Spark
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Contenedor SGLang: docker pull lmsysorg/sglang:qwen4 (referenciado en la model card)
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
