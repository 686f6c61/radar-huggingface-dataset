# Chris0105/Qwen4-35B-A3B-Loop

## Resumen

Qwen4-35B-A3B-Loop es un sidecar de pesos (no un modelo completo desde cero) desarrollado por el usuario Chris0105 sobre el checkpoint base `Qwen/Qwen4-35B-A3B`. Su objetivo es mejorar el razonamiento multi-paso, la generacion de codigo, el seguimiento de instrucciones y el uso agentico de herramientas, reduciendo ademas el consumo de tokens de razonamiento entre un 15% y un 31%. La innovacion principal es una topologia de transformer con bucle latente recurrente ("looped transformer") que reejecuta el nucleo central del modelo una segunda vez (`T=2`) mediante un mecanismo de mezcla entre pasadas, sin degradar la salida original.

El diseno es quirurgico: las capas `L0..11` (prelude) y `L28..39` (coda) permanecen practicamente intactas, y solo el nucleo `L12..27` se reejecuta con modulos adicionales de bajo rango (`GroupedCrossPassMixer` de rango 128, `HorizonLoRA` condicionada por pasada y `Router LoRA`). El checkpoint se inicializa a cero, de modo que en el paso 0 la salida con `T=1` es bit-identica a la del modelo base, eliminando el "impuesto SFT" habitual en los fine-tunes.

El modelo base es un transformer MoE con 40 capas (30 GDN + 10 QSA), 256 expertos con top-8, conexiones Hyper-Connections de 4 flujos, 20B de embeddings PLE y contexto nativo de 1M tokens. El sidecar se distribuye en BF16 (56 MB) junto con un checkpoint PyTorch completo (101 MB), un parche de kernel HIP/ROCm para RDNA4 y configuraciones de despliegue para 1M de contexto con KV en `i8`. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle latente recurrente quirurgico (`T=2`); base con 30 capas GDN + 10 QSA, Hyper-Connections de 4 flujos |
| Parametros totales | No disponible (el sidecar pesa 56 MB en BF16; el modelo base se referencia como 35B-A3B) |
| Parametros activos | Top-8 sobre 256 expertos MoE (modelo base) |
| Longitud de contexto | 1M tokens nativo (verificado con Needle 32K/64K al 100%) |
| Tipos de cuantizacion | BF16 para el sidecar; KV cache en `i8` (configuraciones de produccion) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fused Radiance y checkpoint PyTorch completo) |

## Arquitectura y entrenamiento

El sidecar implementa una topologia de bucle `T=2` sobre el modelo base. El prelude (`L0..11`) se ejecuta sin modificar y guarda un ancla de 4 flujos de 8192 dimensiones en la frontera 12. La pasada 0 del nucleo (`L12..27`) es la del modelo base original y guarda taps de 4 flujos en `L15`, `L19`, `L23` y `L27`. Una entrada de workspace (`FourStreamWorkspaceEntry`) con inicializacion a cero combina el ancla y el estado de salida de la pasada 0 mediante una mezcla residual con puerta y un puente de bajo rango de rango 128. La pasada 1 reejecuta las 16 capas del nucleo con cuatro bloques `GroupedCrossPassMixer` (rango 128) en las mismas posiciones, `HorizonLoRA` condicionada por pasada (`r=16/32`) y `Router LoRA` (`r=16`), usando slots KV virtuales `41..56`. La coda (`L28..39`) aplica LoRA y Router LoRA solo en `L28..35`, dejando `L36..39` y el mezclador final de hyper-conexiones sin tocar.

La inicializacion a cero garantiza que en el paso 0 las salidas con `T=1`, `T=2` y `T=3` sean bit-identicas (`max_lp_diff = 0.000000`). El autor no detalla en la model card el volumen de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO. El checkpoint publicado corresponde al paso 72 (`ckpt_step_072_v3.safetensors`). Se incluye ademas un drafter especulativo on-policy Dual-Block (`4+8`) en el repositorio companero `Chris0105/Qwen4-35B-A3B-Loop-Dflash2`, y un parche de kernel HIP/C++ para RDNA4/ROCm (`radiance_qwen4_loop_t2_perf3.patch`) validado con `255/255` CTest y `chain_scalar_audit`.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con mejoras medidas en AIME 24+25, MATH-500 y HumanEval+.
- Generacion de codigo con soporte para esfuerzo configurable (`low`/`high`).
- Seguimiento estricto de instrucciones (IFEval Strict).
- Uso agentico de herramientas multi-turno, con recuperacion anti-bucle (Tool Loops con casos negativos 5/5).
- Razonamiento en espacio de agente (FluidBench-Agent v1.0, modos Online e In-Space).
- Contexto largo de hasta 1M tokens con KV en `i8` sin perdida verificada en pruebas Needle.
- Decodificacion especulativa mediante drafter companero DFlash2 y soporte nativo de MTP-4.
- Modo de esfuerzo de razonamiento (`off`/`low`/`high`) y modo `T=0` para evaluacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento matematico de competicion: el modelo mejora AIME 24+25 hasta el 93,33% (100% en AIME 25) con esfuerzo `high`, reduciendo la longitud media de respuesta un 15,5%. Adecuado para pipelines de evaluacion automatica y tutoria matematica avanzada.
- Generacion de codigo en produccion: con HumanEval+ al 90,24% en `high` y reduccion del 22,2% en tokens generados, encaja en asistentes de codigo donde el coste por token importa.
- Agentes con tool calling multi-turno: la recuperacion anti-bucle (74,2% en Tool Loops, 5/5 negativos) lo hace util para orquestadores que encadenan llamadas a APIs y necesitan evitar ciclos infinitos.
- Atencion al cliente automatizada con contexto largo: la ventana de 1M tokens con KV `i8` permite mantener historiales extensos de conversacion sin truncar, util para soporte tecnico de productos complejos.
- Analisis de documentos largos y codigo base extenso: la verificacion Needle 32K/64K al 100% respalda tareas de recuperacion de informacion en repositorios o contratos de gran tamano.
- Evaluacion de agentes en entornos simulados: FluidBench-Agent v1.0 con 94,44% In-Space y abstencion fatal del 100% lo hace apto para benchmarks de agentes que penalizan respuestas inventadas.
- Despliegue en hardware AMD RDNA4: el parche HIP/ROCm incluido permite servir el modelo en GPUs Radeon AI PRO R9700 con throughput de hasta 748,7 tok/s agregados en `C=16`.

## Benchmarks y rendimiento

Evaluacion ciega contra el modelo base `T=1` en 2× AMD Radeon AI PRO R9700 32GB:

| Benchmark | Esfuerzo | Base `T=1` | Loop `T=2` | Delta |
|---|---|---:|---:|---:|
| AIME 24+25 (60) | `high` | 90,00% | 93,33% (AIME 25: 100%) | +3,33% |
| MATH-500 (500) | `high` | 98,20% | 99,00% | +0,80% |
| HumanEval+ (164) | `high` | 87,20% | 90,24% | +3,04% |
| HumanEval+ (164) | `low` | 90,85% | 90,85% | 0,00% |
| Tool Loops (36, 5 NEG) | `low`/`high` | 58,1% / 71,0% | 74,2% / 74,2% | +16,1% / +3,2% |
| IFEval Strict (541) | `off` | 78,00% / 84,41% | 80,04% / 86,21% | +2,04% / +1,80% |
| FluidBench-Agent v1.0 (150) | `high` | 86,67% / 90,00% | 88,33% / 94,44% | +1,66% / +4,44% |
| QSA 32K/64K Needle | `off` | 100% | 100% | — |

Rendimiento de inferencia (2× R9700 32GB, TP2, KV `i8` de 1M):

| Configuracion | Throughput |
|---|---|
| DFlash2, `C=1` razonamiento | 261–284 tok/s |
| DFlash2, AIME `C=16` | 748,7 tok/s (900,7 s) |
| MTP-4, `C=1`/`C=4`/`C=8`/`C=16` | 191,5 / 420,7 / 605,2 / 845,6 tok/s |
| Prefill 31K | 9.663 tok/s |

## Requisitos de hardware

- VRAM: no disponible de forma explicita; el modelo base se referencia como 35B-A3B, lo que sugiere decenas de GB en BF16 y reduccion significativa con cuantizacion.
- GPU validadas: 2× AMD Radeon AI PRO R9700 32GB en TP2 (RDNA4, ROCm/HIP).
- Consumer GPU: no confirmado; el despliegue documentado usa GPUs profesionales AMD. No se mencionan RTX 4090 ni otras consumer.
- Motor de despliegue: Radiance con el parche `radiance_qwen4_loop_t2_perf3.patch` (build Docker `gfx1201`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- KV cache: configuraciones de produccion `radiance-loop-1m-dflash2.yaml` (1.162.980 tokens KV, expertos 100% en VRAM) y `radiance-loop-1m-mtp.yaml` (1.099.080 tokens KV con MTP-4 nativo).
- Latencia/throughput: ver tabla de benchmarks; el parche reduce lanzamientos extra del bucle un 76,7% (476 → 111).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Loop (este) | 35B-A3B (base) | 1M | Apache 2.0 | Sidecar `T=2` con bucle latente; requiere motor Radiance |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | 1M | Apache 2.0 | Sin bucle; sirve de referencia `T=1` |
| Qwen4-35B-A3B-Loop-Dflash2 | 35B-A3B (base) | 1M | Apache 2.0 | Drafter especulativo companero del mismo autor |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada. La comparativa con alternativas de la misma categoria (por ejemplo, otros MoE de ~35B con contexto largo) no esta disponible.

## Limitaciones y advertencias

- El sidecar no es un modelo autonomo: requiere el checkpoint base `Qwen/Qwen4-35B-A3B` y el motor Radiance con el parche HIP incluido.
- El despliegue documentado esta limitado a GPUs AMD RDNA4 (R9700) con ROCm; no hay evidencia de funcionamiento en CUDA, vLLM o llama.cpp.
- No se detallan los datos de entrenamiento (tokens, composicion, RLHF/DPO), lo que dificulta evaluar sesgos y generalizacion.
- Los benchmarks se han realizado con un unico evaluador y hardware especifico (2× R9700); la reproducibilidad en otras configuraciones no esta garantizada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- Riesgo de alucinacion no cuantificado; la metrica de "Fatal Abstention" del 100% en FluidBench-Agent sugiere mitigacion en ese benchmark concreto, pero no es extrapolable.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingue.
- Aunque la licencia es Apache 2.0, el uso comercial del sidecar depende tambien de la licencia del modelo base y del motor Radiance.
- El checkpoint publicado corresponde al paso 72; no se documenta estabilidad mas alla de ese punto.

## Enlaces

- Hugging Face: https://huggingface.co/Chris0105/Qwen4-35B-A3B-Loop
- Drafter companero: https://huggingface.co/Chris0105/Qwen4-35B-A3B-Loop-Dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
