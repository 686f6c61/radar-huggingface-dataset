# Beer-Gut-Boomer/Inkling-2-Mini-Pascal-sm61-GGUF

## Resumen

Inkling-2-Mini-Pascal-sm61-GGUF es un paquete de cuantizaciones GGUF del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario Beer-Gut-Boomer. Su proposito no es entrenar un modelo nuevo, sino ofrecer pesos cuantizados y auditados para ejecutar un modelo de arquitectura Mixture-of-Experts (MoE) en GPUs NVIDIA de arquitectura Pascal (`sm_61`, GP104 y GP102), que carecen de Tensor Cores FP16/BF16 y dependen de instrucciones `INT8×4 __dp4a` para alcanzar rendimiento util.

El repositorio incluye cinco variantes de cuantizacion (Q4_1, Q4_0, P6000-Optimum, Q8_0 puro y un drafter DSpark Q8_0 de 3 capas para decodificacion especulativa) con 704 tensores auditados por archivo y sin tipos de tensor prohibidos (BF16, F16, IQ*, Q3_K, Q5_K). Los pesos completos del modelo base ocupan 26.070.385.152 parametros y el repositorio total pesa 81,0 GB.

Su relevancia actual esta en habilitar inferencia de un modelo MoE de ~26B en hardware Pascal de segunda mano (GTX 1080 Ti, Quadro P6000, Tesla P40), con un motor especifico (`sFNX` + `DSpark`) y requisitos estrictos de driver y CUDA. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun tags `moe` e `inkling2_loop`; detalles internos no disponibles |
| Parametros totales | 26.070.385.152 (~26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K referenciado en configuraciones de benchmark (`KV8 64K`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_1, Q4_0, Q4_K, Q6_K, Q8_0, F32 (normas/routers); drafter DSpark en Q8_0 + F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo base es un MoE de ~26B parametros con dimension de feed-forward `FF = 1152 = 36 × 32`, dato relevante porque 1152 no es divisible por 256 y por tanto `ffn_down_exps` no puede cuantizarse con `Q4_K`; el autor opta por `Q4_1` (escala + offset minimo por bloque) en esas capas, lo que segun sus mediciones mejora +20,0 puntos porcentuales en coding zero-thinking frente a `Q4_0` (11/20 vs 7/20). Los archivos auditados contienen 24 tensores `Q4_K` en gate/up, 24 tensores `Q4_1` o `Q4_0` en down, 178 tensores `Q8_0` y 478 tensores `F32` en la variante GP104-Q4_1.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable de este paquete es la inclusion de un drafter `DSpark` de 3 capas en Q8_0 (386 MiB) para decodificacion especulativa por difusion de bloques, que el autor declara obligatorio en todas las configuraciones y con una aceleracion de 3,0x en especulacion. El motor `sFNX` explota `BAR1_P2P` mediante el driver `nvdriver` para comunicacion directa entre GPUs consumer GTX.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo de pensamiento (CoT), referenciado en los benchmarks como `T_think=0.6` y "zero-thinking coding"; las etiquetas think no se detallan en la informacion disponible.
- Generacion de codigo: evaluado con `coding_eval_v1` (N=20) con reparacion de hasta 1 intento.
- Decodificacion especulativa mediante el drafter DSpark incluido.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible explicitamente, aunque el modo CoT y la reparacion de codigo sugieren capacidades de razonamiento iterativo.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia de un MoE de ~26B en GPUs Pascal de segunda mano: el paquete permite ejecutar el modelo en 2× GTX 1080 Ti (11 GB cada una) con la variante GP104-Q4_1 (14,98 GiB) y el drafter DSpark, alcanzando 106,28 tok/s medianos con `BAR1_P2P` segun las mediciones del autor. Es adecuado porque todas las cuantizaciones estan auditadas para `sm_61` sin tipos de tensor no soportados por Pascal.
- Despliegue en estaciones de trabajo con Quadro P6000 o Tesla P40: la variante P6000-Optimum (19,62 GiB) o la Q8_0 pura (25,91 GiB) caben en 24-48 GB de VRAM y ofrecen 97,50 y 96,25 tok/s medianos respectivamente en la configuracion medida.
- Generacion de codigo asistida en local: con `pass@1` de 19/20 (95,0%) en GP104-Q4_1 y 20/20 (100,0%) con Q8_0 puro en el benchmark `coding_eval_v1`, el modelo es adecuado para autocompletado y generacion de funciones en entornos sin acceso a la nube.
- Reparacion automatica de codigo: el flujo `repair <= 1` alcanza 20/20 (100%) en las tres variantes evaluadas, util en pipelines que detectan errores de compilacion o tests fallidos y reintentan con el modelo.
- Investigacion sobre cuantizacion en hardware legacy: el repositorio documenta el impacto de Q4_1 frente a Q4_0 en capas `ffn_down_exps` no divisibles por 256, lo que sirve como referencia para otros modelos MoE con dimensiones de FF similares.
- Evaluacion de decodificacion especulativa: el drafter DSpark de 3 capas permite estudiar el rendimiento de especulacion por difusion de bloques en GPUs sin Tensor Cores, con metricas de throughput y pico publicadas.
- Prototipado de asistentes conversacionales offline: el pipeline `text-generation` y el tag `conversational` permiten montar un asistente local con contexto de hasta 64K (configuracion KV8 referenciada) en hardware de bajo coste.

## Benchmarks y rendimiento

Los datos provienen de mediciones del autor en un HP Z420 (Xeon E5-2697 v2, 128 GiB DDR3-1866 ECC, 2× Quadro P6000 24 GB, driver 580.196.07, CUDA 12.8.93).

`coding_eval_v1` (N=20, CoT `T_think=0.6 / T_ans=0.0`, `pen=0.0`, `DRY=0.0`):

| Cuantizacion (+ DSpark) | Tamano | pass@1 (1-shot) | repair <= 1 | Med pp (t/s) | Med tg (pico) |
|---|---|---|---|---|---|
| GP104-Q4_1 | 14,98 GiB | 19/20 (95,0%) | 20/20 (100%) | 407,15 | 103,70 (145,90 pk) |
| P6000-Optimum | 19,62 GiB | 19/20 (95,0%) | 20/20 (100%) | 348,10 | 97,50 (117,80 pk) |
| Pure Q8_0 | 25,91 GiB | 20/20 (100,0%) | 20/20 (100%) | 343,35 | 96,25 (120,30 pk) |

Pruebas de residencia en VRAM (`bin/vram_balloon`, N=3):

| Hardware | Cuantizacion y config | Transporte | Med tg (pico) | Residencia |
|---|---|---|---|---|
| 2× GTX 1080 Ti 11 GB | GP104-Q4_1 + KV8 64K + VRAM w1 | BAR1_P2P (nvdriver) | 106,28 (109,38 pk) | 100% VRAM, +15,9% vs HOST_UVA |
| 2× GTX 1080 Ti 11 GB (driver stock) | GP104-Q4_1 + KV8 64K + VRAM w1 | HOST_UVA | 91,68 | 100% VRAM |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,52-14,98 GiB para Q4_0/Q4_1; 19,62 GiB para P6000-Optimum; 25,91 GiB para Q8_0 puro; 386 MiB adicionales para el drafter DSpark.
- GPUs recomendadas: 2× GTX 1080 Ti (11 GB, GP102) con `nvdriver` para Q4_1; 2× 8 GB GP104 (GTX 1070/1080/P4000) o 1× Quadro P5000 16 GB para Q4_0; 2× o 1× Quadro P6000 / Tesla P40 (24-48 GB) para P6000-Optimum y Q8_0.
- Cabe en consumer GPU Pascal (GTX 1070, 1080, 1080 Ti, Titan Xp) siempre que se use `nvdriver` en configuraciones multi-GPU; en single-GPU se admiten drivers 580 LTS.
- Opciones de despliegue: motor `sFNX` + `DSpark` del repositorio GitHub del autor; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de software: CUDA 12.8 o 12.9 (inferior a 13.0); los drivers 590+/R595+ y CUDA 13.0+ no funcionan con Pascal `sm_61`.
- Latencia y throughput: 106,28 tok/s medianos (109,38 pico) en 2× GTX 1080 Ti con BAR1_P2P; 91,68 tok/s con driver stock; 103,70 tok/s medianos en 2× P6000 con GP104-Q4_1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Pascal-sm61-GGUF | ~26,07B (MoE) | 64K referenciado | 19-20/20 en coding_eval_v1; 96-106 tok/s en Pascal | Apache-2.0 | Hugging Face (GGUF) |
| thinkingmachines/Inkling-2-Mini (base) | ~26,07B (MoE) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (proyecto hermano en Pascal GP102) | 35B (MoE, 3B activos segun nombre) | no disponible | no disponible en esta informacion | no disponible | GitHub del autor |

La comparativa con alternativas de la misma categoria (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada mas alla del modelo base y el proyecto hermano citado por el autor.

## Limitaciones y advertencias

- Requisitos de driver y CUDA muy restrictivos: los drivers 590+/R595+ y CUDA 13.0+ no funcionan con Pascal `sm_61`; en multi-GPU consumer es obligatorio `nvdriver` para obtener BAR1_P2P, con una perdida de 13,7-15,9% de throughput si se usa el driver de fabrica.
- Compatibilidad de motores limitada: el paquete esta construido para el motor `sFNX` + `DSpark` del autor; no se documenta soporte en llama.cpp, vLLM, Ollama o TGI.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de sesgos.
- Los benchmarks publicados son de un unico evaluador (el autor) con N=20 en coding_eval_v1 y N=3 en las pruebas de VRAM; son muestras pequenas y no comparables con suites estandar.
- La cuantizacion Q4_0 rinde peor que Q4_1 en `ffn_down_exps` (7/20 vs 11/20 en coding zero-thinking), por lo que Q4_0 solo se recomienda cuando la VRAM es el limite.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se deben cumplir las condiciones del modelo base `thinkingmachines/Inkling-2-Mini`, cuyos terminos adicionales no se detallan en la informacion disponible.
- El repositorio ocupa 81,0 GB, lo que exige espacio en disco considerable aunque solo se descargue una variante.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Inkling-2-Mini-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor, instalador y GUIs (GitHub): https://github.com/Hypo30285/Inkling-2-Mini-Pascal-sFNX
- Proyecto hermano Qwen4-35B-A3B en Pascal GP102: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Driver nvdriver (Linux): https://github.com/nvdriver/nvdriver
- Driver nvdriver (Windows): https://github.com/nvdriver/nvdriver-windows
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
