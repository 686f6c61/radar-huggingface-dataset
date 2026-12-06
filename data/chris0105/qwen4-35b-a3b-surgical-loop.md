# Chris0105/Qwen4-35B-A3B-Surgical-Loop

## Resumen

Qwen4-35B-A3B-Surgical-Loop es un sidecar de inferencia (no un modelo completo desde cero) construido sobre el checkpoint base Qwen/Qwen4-35B-A3B. Lo desarrolla el usuario Chris0105 y se publica bajo licencia Apache 2.0. Su objetivo es mejorar el razonamiento multi-paso, la generacion de codigo, el seguimiento de instrucciones y el uso de herramientas en agentes, reduciendo al mismo tiempo el consumo de tokens de razonamiento entre un 15% y un 31% sin degradar el comportamiento del modelo base.

La innovacion principal es una topologia de transformer recurrente con bucle latente («looped transformer») de dos pasadas (T=2) sobre el nucleo de 16 capas del modelo base. La primera pasada es identica al checkpoint original; la segunda reejecuta el nucleo con mezcladores entre pasadas, LoRA condicionados por pasada y LoRA en el router MoE. El diseno garantiza identidad bit a bit en el paso 0 (T=1, T=2 y T=3 producen la misma salida), lo que elimina el coste de ajuste fino supervisado (SFT) sobre el modelo base.

El modelo hereda la arquitectura del base: 40 capas (30 GDN y 10 QSA), 256 expertos MoE con top-8, 4 flujos de Hyper-Connections, 20B de PLE y contexto nativo de 1M tokens. Se distribuye como safetensors BF16 fusionados para el motor Radiance, junto con un checkpoint PyTorch completo, un parche de kernels HIP/ROCm y configuraciones de KV i8 para 1M de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle latente recurrente (T=2) sobre nucleo de 16 capas; base con 30 capas GDN + 10 QSA, 4 flujos Hyper-Connections |
| Parametros totales | 35B (heredados del base Qwen4-35B-A3B) |
| Parametros activos | A3B (top-8 de 256 expertos MoE) |
| Longitud de contexto | 1M tokens nativo; verificado lossless con KV i8 (1.162.980 tokens KV) |
| Tipos de cuantizacion | BF16 en los pesos del sidecar; KV cache i8 lossless; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fusionado Radiance-native y checkpoint PyTorch completo) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B consta de 40 capas: 30 GDN (probablemente atencion lineal o de estado) y 10 QSA, con 256 expertos MoE y enrutamiento top-8, 4 flujos Hyper-Connections (hc_count=4), 20B de PLE y contexto nativo de 1M tokens. El sidecar Surgical Loop divide el modelo en tres tramos: prelude (L0-L11, sin modificar, que guarda un ancla de 4 flujos de 8192 dimensiones en el limite 12), nucleo (L12-L27, reejecutado en dos pasadas) y coda (L28-L39, con LoRA en L28-L35 y sin modificar en L36-L39).

La pasada 0 del nucleo es identica al base y guarda taps de 4 flujos en L15, L19, L23 y L27. Entre pasadas se inserta un `FourStreamWorkspaceEntry` con inicializacion a cero: una mezcla residual con puerta ajustada por RMS y un puente de bajo rango (rank-128) que fusiona el ancla y el estado de salida de la pasada 0. La pasada 1 reejecuta las 16 capas del nucleo con slots KV virtuales 41-56, cuatro bloques `GroupedCrossPassMixer` (rank-128) en L15/19/23/27, HorizonLoRA condicionado por pasada (r=16/32) y LoRA en el router MoE (r=16). La inicializacion a cero garantiza que en el paso 0 las salidas de T=1, T=2 y T=3 sean identicas bit a bit (`max_lp_diff = 0.000000`), de modo que el ajuste no impone ninguna penalizacion sobre el comportamiento del base.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El checkpoint publicado corresponde al paso 72 (`ckpt_step_072_v3.safetensors`). El sidecar incluye un drafter especulativo on-policy Dual-Block (4+8) en el modelo companero `Qwen4-35B-A3B-Loop-DFlash2`, y un parche de kernels HIP/C++ para ROCm/RDNA4 que reduce los lanzamientos extra del bucle en un 76,7% (de 476 a 111), con WMMA sin LDS para `lora_b_add`/`b2`/`b3`, `lora_ab_add` en un solo lanzamiento para M<=16, `router_gemm_lora_topk_scatter` fusionado y `qsa_defer`.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con mejoras medidas en AIME 24+25, MATH-500 y HumanEval+.
- Generacion de codigo: HumanEval+ sube de 87,20% a 90,24% en esfuerzo alto, con reduccion del 22,2% en tokens de finalizacion.
- Seguimiento de instrucciones estricto: IFEval Strict mejora de 78,00%/84,41% a 80,04%/86,21%.
- Uso de herramientas y agentes: Tool Loops sube de 58,1%/71,0% a 74,2%/74,2%, con recuperacion anti-bucle y 5/5 en casos negativos.
- Razonamiento agéntico en linea y en espacio: FluidBench-Agent v1.0 mejora de 86,67%/90,00% a 88,33%/94,44%, con abstencion fatal del 75% al 100%.
- Contexto largo: recuperacion de aguja en 32K/64K al 100% y contexto de 1M verificado sin perdida con KV i8.
- Modo de razonamiento configurable por esfuerzo (off, low, high) y decodificacion especulativa con el drafter DFlash2 o con MTP-4 nativo.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico en produccion: el modelo resuelve problemas de competicion (AIME) con esfuerzo alto y reduce los tokens de finalizacion un 15,5% de media y un 25,3% en P50, lo que abarata el coste por consulta en servicios de tutoria o evaluacion automatica.
- Generacion de codigo en pipelines de CI/CD: con HumanEval+ al 90,24% y tool calling, puede integrarse como agente que propone parches, ejecuta tests y corrige errores en varios pasos, con un 31,6% menos de tokens de razonamiento.
- Agentes con uso de herramientas: los Tool Loops al 74,2% y la recuperacion anti-bucle lo hacen adecuado para orquestadores que encadenan llamadas a APIs, con deteccion de bucles y abstencion controlada.
- Atencion al cliente automatizada multi-turno: el contexto de 1M tokens permite mantener historiales largos y documentos de referencia en la misma ventana, con KV i8 para contener la VRAM.
- Analisis de documentos extensos: la recuperacion de aguja al 100% en 32K/64K y el contexto de 1M verificado permiten resumir o extraer datos de contratos, informes o bases de codigo completas.
- Razonamiento agéntico en entornos simulados: FluidBench-Agent al 94,44% en espacio y abstencion fatal al 100% lo hacen util para agentes que deben decidir cuando no actuar.
- Despliegue en hardware AMD consumer/prosumer: con dos Radeon AI PRO R9700 de 32 GB en TP2 alcanza 261-284 tok/s en C=1 y 748,7 tok/s en C=16, lo que permite servir cargas de razonamiento en estaciones de trabajo ROCm.

## Benchmarks y rendimiento

Evaluacion ciega frente al base T=1 en 2x R9700 32 GB:

| Benchmark | Esfuerzo | Base T=1 | Surgical Loop T=2 | Delta | Eficiencia de tokens |
|---|---|---:|---:|---|---|
| AIME 24+25 (60) | high | 90,00% (54/60) | 93,33% (56/60); AIME 25: 100,0% (30/30) | +3,33% | media -15,5%, P50 -25,3%, P75 -37,1% |
| MATH-500 (500) | high | 98,20% (491) | 99,00% (495) | +0,80% | media -4,9%, razonamiento -6,4% |
| HumanEval+ (164) | high | 87,20% (143) | 90,24% (148) | +3,04% | finalizacion -22,2%, razonamiento -31,6% |
| HumanEval+ (164) | low | 90,85% (149) | 90,85% (149) | 0,00% | sin regresion |
| Tool Loops (36, 5 NEG) | low/high | 58,1% / 71,0% | 74,2% / 74,2% (NEG 5/5) | +16,1% / +3,2% | recuperacion anti-bucle |
| IFEval Strict (541) | off | 78,00% / 84,41% | 80,04% / 86,21% | +2,04% / +1,80% | finalizacion -2,1% |
| FluidBench-Agent v1.0 (150) | high | 86,67% / 90,00% | 88,33% / 94,44% | +1,66% / +4,44% | TPC -11,4%, abstencion fatal 75% a 100% |
| QSA 32K/64K Needle | off | 100% | 100% | — | contexto 1M i8 sin perdida |

Rendimiento de inferencia con DFlash2 (2x R9700 32 GB, TP2, KV i8 de 1M):

| Escenario | Throughput |
|---|---|
| C=1 razonamiento matematico/codigo | 261-284 tok/s (AL 4,16-4,43; +15% a +24% frente a MTP-4 nativo) |
| AIME 24+25 high, C=16 | 748,7 tok/s (900,7 s frente a 961,6 s de MTP-4, +9,4%) |
| C=4 / C=8 decodificacion mixta | 392-401 / 525-560 tok/s (115 / 84 tok/s por flujo) |
| Prefill 31K | 9.663 tok/s |
| MTP-4 nativo C=1/C=4/C=8/C=16 | 191,5 / 420,7 / 605,2 / 845,6 tok/s |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor reporta ejecucion en 2x AMD Radeon AI PRO R9700 de 32 GB (64 GB totales en TP2) con KV i8 de 1M tokens y el 100% de los expertos residentes en VRAM.
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201, RDNA4) con ROCm; el parche de kernels esta orientado a HIP/C++ y ROCm, no a CUDA.
- GPU consumer: cabe en dos R9700 de 32 GB; no se documenta ejecucion en una sola GPU consumer.
- Opciones de despliegue: motor Radiance con el parche `radiance_qwen4_loop_t2_perf3.patch` y contenedor Docker `radiance:qwen4-loop-t2-perf3`; configuraciones de KV i8 de 1M con DFlash2 o MTP-4. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 261-284 tok/s en C=1, 748,7 tok/s en C=16, 9.663 tok/s de prefill a 31K; el parche reduce lanzamientos extra del bucle un 76,7% (476 a 111).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Surgical-Loop (T=2) | 35B totales, A3B activos | 1M | AIME 24+25 93,33%; HumanEval+ 90,24% | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base, T=1) | 35B totales, A3B activos | 1M | AIME 24+25 90,00%; HumanEval+ 87,20% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Loop-DFlash2 (drafter companero) | no disponible | no disponible | drafter especulativo, no comparable directamente | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El sidecar no es un modelo autonomo: requiere el checkpoint base Qwen/Qwen4-35B-A3B y el motor Radiance con el parche de kernels para funcionar.
- El soporte de hardware esta limitado a ROCm/RDNA4 (gfx1201); no se documenta funcionamiento en CUDA ni en GPUs NVIDIA.
- El rendimiento reportado procede de una evaluacion ciega del propio autor, con 60 problemas en AIME y 164 en HumanEval+; las muestras son pequenas y no hay validacion independiente.
- No se detalla la composicion del dataset de entrenamiento ni si hubo RLHF/DPO, lo que limita la evaluacion de sesgos y alucinacion.
- Los idiomas soportados no estan documentados; el comportamiento multilingue no esta verificado.
- El checkpoint publicado es el paso 72 y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el drafter deben cumplir sus propias licencias.
- El contexto de 1M requiere KV i8 y el 100% de expertos en VRAM; en configuraciones menores el contexto efectivo puede reducirse.
- Riesgo de alucinacion y sesgos: no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chris0105/Qwen4-35B-A3B-Surgical-Loop
- Drafter companero: https://huggingface.co/Chris0105/Qwen4-35B-A3B-Loop-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
