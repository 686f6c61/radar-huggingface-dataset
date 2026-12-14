# Beer-Gut-Boomer/Inkling-2-Mini-Pascal-sm61-GGUF

## Resumen

Inkling-2-Mini-Pascal-sm61-GGUF es un paquete de cuantizaciones GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario Beer-Gut-Boomer. El modelo base es un transformer de arquitectura MoE (mixture of experts) con 26.070.385.152 parámetros totales según los metadatos del Hub. La particularidad de este repositorio es que sus cuantizaciones están auditadas y optimizadas específicamente para GPUs NVIDIA Pascal (sm_61, GP104 y GP102), es decir, tarjetas como la GTX 1080 Ti, GTX 1070, Quadro P6000 o Tesla P40, que carecen de Tensor Cores FP16/BF16 y rinden mejor con cuantizaciones INT8/K-quant sobre instrucciones `__dp4a`.

El paquete incluye cinco archivos GGUF con distintos niveles de cuantización (Q4_0, Q4_1, P6000-Optimum, Q8_0) más un drafter auxiliar DSpark en Q8_0 para decodificación especulativa por bloques de difusión. El autor proporciona un motor de inferencia propio (sFNX) y benchmarks medidos en hardware Pascal concreto. Es relevante para quienes quieren ejecutar un modelo MoE de ~26B parámetros en GPUs de gama consumer antiguas (Pascal) sin acceso a Tensor Cores, algo que las herramientas estándar de cuantización no cubren bien.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer; tags: `inkling2_loop`, `moe` |
| Parámetros totales | 26.070.385.152 (~26B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks mencionan KV8 64K como configuración de prueba) |
| Tipos de cuantización | Q4_0, Q4_1, Q4_K, Q6_K, Q8_0, F32 (normas/routers); sin BF16/F16/IQ*/Q3_K/Q5_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Tamaños de los archivos incluidos:

| Archivo | Tamaño | Composición |
|---|---|---|
| dspark-Inkling-2-Mini-Z420-Q8_0.gguf | 386 MiB | Drafter DSpark de 3 capas (Q8_0 + F32) |
| Inkling-2-Mini-Pascal-GP104-Q4_1.gguf | 14,98 GiB | 24 Q4_K gate/up + 24 Q4_1 down + 178 Q8_0 + 478 F32 |
| Inkling-2-Mini-Pascal-GP104-Q4_0.gguf | 14,52 GiB | 24 Q4_K gate/up + 24 Q4_0 down + 178 Q8_0 + 478 F32 |
| Inkling-2-Mini-P6000-Optimum.gguf | 19,62 GiB | Q8_0 attn/embd + Q4_K/Q6_K routed experts + F32 |
| Inkling-2-Mini-Q8_0.gguf | 25,91 GiB | 100% Q8_0 + F32 norms |

## Arquitectura y entrenamiento

El modelo base es un MoE con 26B parámetros totales. La model card del repositorio de cuantización no detalla la arquitectura interna del modelo base (número de capas, número de expertos, dimensión de atención ni proceso de entrenamiento, tokens vistos o si hubo RLHF/DPO); esos datos no están disponibles en la información proporcionada. Sí se menciona que la dimensión de feed-forward es FF = 1152 = 36 × 32, no divisible por 256, lo que impide cuantizar `ffn_down_exps` con Q4_K y obliga a usar Q4_1 o Q4_0 en esa proyección.

La innovación técnica destacable de este repositorio es el drafter DSpark, un modelo auxiliar de 3 capas en Q8_0 que implementa decodificación especulativa por bloques de difusión ("block-diffusion drafter"), con una aceleración reportada de 3,0× en la especulación. El autor audita los 704 tensores de cada archivo para garantizar que no haya tipos prohibidos en Pascal (BF16, F16, IQ*, Q3_K, Q5_K). También se documenta el uso de `nvdriver` para habilitar BAR1 Peer-to-Peer entre GPUs GeForce GTX/Titan, lo que según el autor aporta entre un 13,7% y un 15,9% de throughput adicional frente a HOST_UVA.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo thinking (la model card menciona CoT y "zero-thinking coding"; se usan etiquetas think).
- Generación de código: el benchmark `coding_eval_v1` evalúa tareas de programación con y sin CoT.
- Decodificación especulativa mediante el drafter DSpark (3,0× según el autor).
- Soporte de cuantización mixta optimizada para GPUs Pascal sm_61.
- Capacidades multilingües: no disponibles.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Inferencia de un MoE de ~26B en GPUs Pascal consumer: el paquete Q4_1 (14,98 GiB) cabe en 2× GTX 1080 Ti (11 GB cada una) con el motor sFNX y `nvdriver`, permitiendo ejecutar un modelo de 26B en hardware de 2016-2017 que no soporta BF16.
- Estaciones de trabajo con Quadro P6000 o Tesla P40: el archivo P6000-Optimum (19,62 GiB) está pensado para 1× o 2× P6000/P40 (24-48 GB), ofreciendo 95% de pass@1 en el benchmark de código del autor.
- Generación de código asistida en entornos con GPUs antiguas: con Q4_1 + DSpark el autor reporta 19/20 (95%) en 1-shot y 20/20 (100%) con una reparación, a 103,7 tok/s medianos, adecuado para asistentes de código locales sin GPU moderna.
- Servidores de bajo coste con múltiples GPUs de segunda mano: el paquete Q4_0 (14,52 GiB) permite repartir el modelo en 4 GPUs GP104 de 8 GB o en 2× 8 GB, reduciendo el coste de hardware frente a soluciones con Tensor Cores.
- Despliegue con decodificación especulativa: el drafter DSpark (386 MiB) se carga junto al modelo principal para acelerar la generación en escenarios interactivos de baja latencia.
- Evaluación e investigación de cuantización en arquitecturas legacy: los archivos auditados y los benchmarks publicados sirven para estudiar el impacto de Q4_0 vs Q4_1 en proyecciones MoE no divisibles por 256.
- Integración en pipelines de texto con API compatible con endpoints: el tag `endpoints_compatible` sugiere compatibilidad con el servidor de Hugging Face Endpoints, aunque no hay detalles de tool calling.

## Benchmarks y rendimiento

Datos del autor medidos en HP Z420 (Xeon E5-2697 v2, 128 GiB DDR3-1866 ECC, 2× Quadro P6000 24 GB, driver 580.196.07, CUDA 12.8.93), benchmark `coding_eval_v1` (N=20, CoT, T_think=0.6, T_ans=0.0):

| Cuantización (+ DSpark) | Tamaño | pass@1 (1-shot) | repair <= 1 | Med pp (t/s) | Med tg (t/s) | Peak tg (t/s) |
|---|---|---|---|---|---|---|
| GP104-Q4_1 | 14,98 GiB | 19/20 (95,0%) | 20/20 (100%) | 407,15 | 103,70 | 145,90 |
| P6000-Optimum | 19,62 GiB | 19/20 (95,0%) | 20/20 (100%) | 348,10 | 97,50 | 117,80 |
| Pure Q8_0 | 25,91 GiB | 20/20 (100,0%) | 20/20 (100%) | 343,35 | 96,25 | 120,30 |

Pruebas de residencia en VRAM (`bin/vram_balloon`, N=3, prompt de código real):

| Hardware | Configuración | Transporte | Med tg (t/s) | Peak (t/s) | Residencia |
|---|---|---|---|---|---|
| 2× 11 GB GTX 1080 Ti | GP104-Q4_1 + KV8 64K + VRAM w1 | BAR1_P2P (nvdriver) | 106,28 | 109,38 | 100% VRAM, +15,9% vs HOST_UVA |
| 2× 11 GB GTX 1080 Ti | GP104-Q4_1 + KV8 64K + VRAM w1 | HOST_UVA (driver de fábrica) | 91,68 | no disponible | 100% VRAM |

El autor reporta además que Q4_1 en `ffn_down_exps` supera a Q4_0 en +20,0 puntos porcentuales en coding zero-thinking (11/20 vs 7/20).

No hay benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los únicos datos son los del benchmark propio del autor.

## Requisitos de hardware

- VRAM estimada: 14,5-15 GiB para Q4_0/Q4_1; 19,6 GiB para P6000-Optimum; 25,9 GiB para Q8_0; más 386 MiB para el drafter DSpark.
- GPUs recomendadas por el autor: 2× GTX 1080 Ti (11 GB), 4× GP104 de 8 GB (GTX 1070/1080/P4000), 1× Quadro P5000 16 GB, 1× o 2× Quadro P6000 / Tesla P40 (24-48 GB).
- Cabe en GPU consumer: sí, en 2× GTX 1080 Ti con Q4_1 y en 2× 8 GB GP104 con Q4_0. No cabe en una sola GPU consumer de 8-12 GB.
- Opciones de despliegue: motor propio sFNX (GitHub del autor) con GUI Studio; el formato GGUF es compatible con llama.cpp/Ollama en principio, pero el autor solo documenta sFNX + DSpark. Tag `endpoints_compatible`.
- Requisitos de software: CUDA 12.8 o 12.9 (no 13.0+), driver NVIDIA 580 LTS solo para Quadro/Tesla o single-GPU, y `nvdriver` para multi-GPU GeForce GTX/Titan.
- Latencia y throughput: 103,7 tok/s medianos (145,9 pico) con Q4_1 en 2× P6000; 106,28 tok/s en 2× GTX 1080 Ti con BAR1_P2P; 91,68 tok/s con driver de fábrica.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar con modelos de la misma categoría (MoE de ~26B). El autor menciona un proyecto hermano, Qwen4-35B-A3B en Pascal GP102, pero sin datos comparativos de rendimiento. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados; el contexto no se especifica (los benchmarks usan KV8 64K como configuración de prueba, no como límite confirmado).
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y avisos de licencia.
- Caveats de producción: requiere CUDA < 13.0 y drivers específicos; los drivers modernos (590+/R595+) y CUDA 13.0+ no funcionan con Pascal sm_61. El multi-GPU en GeForce GTX/Titan requiere `nvdriver` para P2P. El motor sFNX es un proyecto de autor único con 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.
- Los benchmarks son del propio autor, con N=20 y N=3, muestras pequeñas y sin replicación independiente.
- El repositorio ocupa 81,0 GB en total; el despliegue exige descargar solo el archivo de cuantización deseado.
- El modelo base thinkingmachines/Inkling-2-Mini no está documentado en esta ficha; sus limitaciones heredadas no se conocen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Inkling-2-Mini-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor sFNX (GitHub): https://github.com/Hypo30285/Inkling-2-Mini-Pascal-sFNX
- Proyecto hermano Qwen4-35B-A3B Pascal GP102: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- nvdriver (Linux): https://github.com/nvdriver/nvdriver
- nvdriver (Windows): https://github.com/nvdriver/nvdriver-windows
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
