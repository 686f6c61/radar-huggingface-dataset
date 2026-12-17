# Chris0105/Qwen4-35B-A3B-Surgical-Loop

## Resumen

Qwen4-35B-A3B-Surgical-Loop es un sidecar de bucle latente recurrente ("looped transformer", con `T=2`) desarrollado por Chris0105 sobre el checkpoint base Qwen/Qwen4-35B-A3B. No es un modelo completo e independiente: es un conjunto de pesos adicionales (sidecar) que se acopla al modelo base para reejecutar su núcleo de 16 capas (L12..27) una segunda vez, con mezcladores entre pasadas y LoRA condicionados por pasada, manteniendo el resto de la red (preludio L0..11 y coda L28..39) sin modificar en su comportamiento nominal.

El modelo base es un transformer MoE de 40 capas (30 GDN + 10 QSA), 256 expertos con top-8, Hyper-Connections de 4 flujos, 20B de parámetros PLE y contexto nativo de 1M tokens. La innovación del sidecar es que su inicialización es identidad exacta: con los pesos en paso 0, `T=1 == T=2 == T=3` de forma bit a bit (`max_lp_diff = 0.000000`), de modo que no hay "impuesto de SFT" sobre el comportamiento del base. El autor reporta mejoras de razonamiento multi-paso, código y uso de herramientas, junto con una reducción del 15–31% en tokens de razonamiento.

Es relevante ahora porque propone una vía de mejora de razonamiento sin reentrenar el modelo completo, con un coste de cómputo controlado (una pasada extra sobre 16 de 40 capas) y con artefactos de despliegue concretos para el motor Radiance sobre GPU AMD RDNA4/ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle latente quirúrgico (`T=2`) sobre Qwen4-35B-A3B; base con 40 capas (30 GDN + 10 QSA), 4-stream Hyper-Connections (`hc_count=4`) |
| Parametros totales | 35B (modelo base); el sidecar añade ~56 MB en BF16 fusionado y ~101 MB en checkpoint PyTorch completo |
| Parametros activos | 3B (denominación A3B del base); 256 expertos MoE con top-8 |
| Longitud de contexto | 1M tokens nativo (verificado con KV `i8` sin pérdida; 1.162.980 tokens KV en config DFlash2 y 1.099.080 en config MTP-4) |
| Tipos de cuantizacion | BF16 para el sidecar; KV cache en `i8` sin pérdida en las configs de producción |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`qwen4_loop_v2_s72_t2_bf16.safetensors`, `ckpt_step_072_v3.safetensors`) + parche de kernel HIP/C++ (`radiance_qwen4_loop_t2_perf3.patch`) y configs YAML |

## Arquitectura y entrenamiento

El sidecar implementa una topología de bucle "quirúrgica" en tres tramos. El preludio (L0..11) es el modelo base sin modificar, incluida la capa 1 con 20B de PLE, y guarda un ancla de 4 flujos de dimensión 8192 en la frontera 12. La pasada 0 del núcleo (L12..27) es el tallo `T=1` sin modificar y guarda taps de 4 flujos antes de las capas 15, 19, 23 y 27. Entre pasadas se inserta un `FourStreamWorkspaceEntry` con inicialización a cero: una mezcla residual con puerta ajustada por RMS más un puente de bajo rango de rango 128 que fusiona el ancla `a` y el estado de salida `s_0`. La pasada 1 reejecuta las 16 capas del núcleo con ranuras KV virtuales 41..56, añadiendo 4 bloques `GroupedCrossPassMixer` (rango 128) en L15/19/23/27, HorizonLoRA condicionado por pasada (`r=16/32`) y Router LoRA (`r=16`). La coda (L28..39) lleva Coda LoRA y Router LoRA en L28..35, con L36..39 y el `hyper_connection_mixer` final sin modificar.

La propiedad clave es la identidad en paso 0: los pesos iniciales hacen que `T=1`, `T=2` y `T=3` coincidan bit a bit (`max_lp_diff = 0.000000`). No se documenta en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El autor menciona un drafter especulativo on-policy Dual-Block (4+8) en `Chris0105/Qwen4-35B-A3B-Loop-Dflash2` y un parche de optimización de kernels HIP/ROCm para RDNA4 (`radiance_qwen4_loop_t2_perf3.patch`), que reduce los lanzamientos extra del bucle un 76,7% (476 → 111) mediante `lora_b_add`/`b2`/`b3` WMMA sin LDS, `lora_ab_add` en un solo lanzamiento para `M<=16`, `router_gemm_lora_topk_scatter` fusionado, `r4d_chain_wait_vec`, `step_pipelined` y `qsa_defer`.

## Capacidades

- Generación de texto, razonamiento matemático de competición y código, con ganancias medidas frente al base en AIME 24+25, MATH-500 y HumanEval+.
- Modo de razonamiento con niveles de esfuerzo (`off`, `low`, `high`) y reducción de tokens de cómputo de razonamiento (15–31% según el benchmark).
- Seguimiento de instrucciones estricto (IFEval Strict) y recuperación de bucles de herramienta en escenarios agénticos (Tool Loops, con 5/5 casos negativos resueltos).
- Uso de herramientas y agentes multi-paso: FluidBench-Agent v1.0 evalúa trayectorias con abstenciones fatales (del 75% al 100%).
- Contexto largo real de 1M tokens con KV `i8` sin pérdida, verificado con pruebas needle a 32K y 64K.
- Decodificación especulativa compatible con el drafter Dual-Block DFlash2 y con MTP-4 nativo.
- Capacidades multimodales, de audio o de visión: no disponibles en la información proporcionada.

## Casos de uso

- Razonamiento matemático de competición: en problemas AIME el modelo alcanza un 93,33% (56/60) con `T=2` frente al 90,00% del base, y un 100% en AIME 25 (30/30), con una reducción del 25,3% en la mediana de tokens de razonamiento. Adecuado para pipelines de evaluación o generación de soluciones verificadas donde el coste por problema importa.
- Generación de código en producción: HumanEval+ sube de 87,20% a 90,24% con `effort=high`, reduciendo la longitud media de la respuesta un 31,6%. Útil en asistentes de código que necesitan código correcto y conciso, integrables vía API compatible con Radiance.
- Agentes con uso de herramientas: los Tool Loops mejoran del 58,1%/71,0% al 74,2%/74,2% y resuelven los 5 casos negativos, lo que lo hace apto para orquestadores que encadenan llamadas a funciones y deben evitar bucles infinitos.
- Atención al cliente automatizada multi-turno: con 1M de contexto y KV `i8` sin pérdida, puede mantener conversaciones largas con historial extenso y documentos adjuntos sin truncar.
- Análisis de repositorios o documentos largos: la ventana de 1M tokens permite cargar ficheros completos o transcripciones extensas y hacer preguntas needle-in-a-haystack verificadas al 100% a 32K/64K.
- Inferencia de alto rendimiento en clústeres AMD: con el parche de kernels y DFlash2, el autor reporta 748,7 tok/s de pared en AIME high con `C=16` y 9.663 tok/s de prefill a 31K, adecuado para servir cargas concurrentes en GPU R9700.
- Evaluación comparativa de técnicas de bucle latente: al ser un sidecar con identidad exacta en paso 0, sirve como banco de pruebas controlado para medir el efecto de `T=2` frente a `T=1` sin cambiar el checkpoint base.

## Benchmarks y rendimiento

Evaluación ciega frente al base `T=1` en 2× AMD Radeon AI PRO R9700 32GB:

| Benchmark | Effort | Base `T=1` | Surgical Loop (`T=2`) | Delta | Eficiencia de tokens |
|---|---|---:|---:|---:|---|
| AIME 24+25 (`T=0`, 60) | high | 90,00% (54/60) | 93,33% (56/60); AIME 25: 100,0% (30/30) | +3,33% | mean_comp -15,5%, P50 -25,3%, P75 -37,1% |
| MATH-500 (500) | high | 98,20% (491) | 99,00% (495) | +0,80% | mean_comp -4,9%, mean_r -6,4% |
| HumanEval+ (164) | high | 87,20% (143) | 90,24% (148) | +3,04% | mean_comp -22,2%, mean_r -31,6% |
| HumanEval+ (164) | low | 90,85% (149) | 90,85% (149) | 0,00% | sin regresión |
| Tool Loops (36, 5 NEG) | low/high | 58,1% / 71,0% | 74,2% / 74,2% (NEG 5/5) | +16,1% / +3,2% | recuperación anti-bucle |
| IFEval Strict (541) | off | 78,00% / 84,41% | 80,04% / 86,21% | +2,04% / +1,80% | mean_comp -2,1% |
| FluidBench-Agent v1.0 (150) | high | Online 86,67% / In-Space 90,00% | Online 88,33% / In-Space 94,44% | +1,66% / +4,44% | TPC -11,4%, Fatal Abstention 75% → 100% |
| QSA 32K/64K Needle | off | 100% | 100% | — | contexto `i8` 1M sin pérdida verificado |

Rendimiento de inferencia (2× R9700 32GB, TP2, KV `i8` de 1M reales):

| Configuración | Escenario | Throughput |
|---|---|---|
| DFlash2 (`draft-short-from: 2`, 1.162.980 tokens KV) | `C=1` Math/Code, `AL=4,16–4,43` | 261–284 tok/s (+15% a +24% frente a MTP-4 nativo) |
| DFlash2 | AIME 24+25 high, `C=16` | 748,7 tok/s (900,7 s frente a 961,6 s / 684,2 tok/s de MTP-4, +9,4%) |
| DFlash2 | `C=4` / `C=8` decode mixto | 392–401 / 525–560 tok/s (115 / 84 tok/s por stream) |
| DFlash2 | Prefill 31K | 9.663 tok/s (límite de silicio a 300 W TDP) |
| MTP-4 nativo (1.099.080 tokens KV) | `C=1` / `C=4` / `C=8` / `C=16` high | 191,5 / 420,7 / 605,2 / 845,6 tok/s |

## Requisitos de hardware

- VRAM estimada: el modelo base es de 35B parámetros; en BF16 requiere del orden de 70 GB de pesos, por lo que la configuración de referencia usa 2× AMD Radeon AI PRO R9700 de 32 GB con tensor parallelism 2 (64 GB agregados). El sidecar añade solo ~56 MB en BF16 fusionado o ~101 MB en checkpoint PyTorch completo.
- GPU recomendadas: 2× AMD Radeon AI PRO R9700 32GB (gfx1201, RDNA4) es la configuración validada por el autor. No se han publicado resultados en NVIDIA (A100, H100) ni en RTX 4090 en la información disponible.
- Cabe en GPU de consumo: no con los datos disponibles; el checkpoint base de 35B en BF16 excede los 24 GB de una RTX 4090. No se documentan cuantizaciones GGUF/INT4 para reducir el footprint.
- Opciones de despliegue: motor Radiance con el parche `radiance_qwen4_loop_t2_perf3.patch` y build Docker `gfx1201`; configs YAML de producción `radiance-loop-1m-dflash2.yaml` y `radiance-loop-1m-mtp.yaml`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks; el parche reduce los lanzamientos extra del bucle un 76,7% (476 → 111) y el prefill a 31K alcanza 9.663 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Surgical-Loop (este) | 35B totales / 3B activos + sidecar | 1M | AIME 24+25 93,33%; HumanEval+ 90,24%; MATH-500 99,00% | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| Qwen/Qwen4-35B-A3B (base `T=1`) | 35B totales / 3B activos | 1M | AIME 24+25 90,00%; HumanEval+ 87,20%; MATH-500 98,20% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Loop-Dflash2 | drafter especulativo Dual-Block (4+8) | depende del base | no disponible (es drafter, no modelo evaluado por separado) | no disponible | Hugging Face |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no es autónomo: requiere el checkpoint base `Qwen/Qwen4-35B-A3B` y el motor Radiance con el parche de kernels; sin ellos los pesos del sidecar no son utilizables.
- El despliegue validado es exclusivamente AMD RDNA4/ROCm (gfx1201); no hay evidencia publicada de funcionamiento en CUDA ni en otras arquitecturas.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-06): no existe validación independiente de los resultados reportados.
- Los benchmarks son una evaluación ciega del propio autor frente al base; no hay comparación con modelos externos de la misma categoría.
- No se documentan sesgos conocidos, tasa de alucinación, idiomas soportados ni detalles del dataset de entrenamiento; todo ello queda como no disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los artefactos del ecosistema Radiance deben verificarse por separado antes de producción.
- El coste de cómputo de `T=2` es mayor que `T=1` (una pasada extra sobre 16 capas); la ganancia de eficiencia en tokens de razonamiento (15–31%) no implica necesariamente menor latencia total en todos los escenarios.
- Las cifras de throughput (748,7 tok/s, 9.663 tok/s de prefill) corresponden a una configuración concreta de 2× R9700 a 300 W TDP y no son extrapolables a otros hardware.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Chris0105/Qwen4-35B-A3B-Surgical-Loop
- Drafter especulativo Dual-Block DFlash2: https://huggingface.co/Chris0105/Qwen4-35B-A3B-Loop-Dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, repositorio del motor Radiance o demos: no disponibles en la información proporcionada.
