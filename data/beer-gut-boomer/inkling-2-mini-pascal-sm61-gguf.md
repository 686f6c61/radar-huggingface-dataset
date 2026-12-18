# Beer-Gut-Boomer/Inkling-2-Mini-Pascal-sm61-GGUF

## Resumen

Inkling-2-Mini-Pascal-sm61-GGUF es un paquete de cuantizaciones GGUF del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario Beer-Gut-Boomer. El modelo base es un transformer de arquitectura MoE (mixture of experts) con 26.070.385.152 parámetros totales, y este repositorio proporciona versiones cuantizadas específicamente optimizadas para GPUs NVIDIA Pascal (`sm_61`, GP102 y GP104), como la GTX 1080 Ti y la Quadro P6000, que carecen de Tensor Cores FP16/BF16.

El paquete incluye cinco cuantizaciones del modelo principal (Q4_1, Q4_0, P6000-Optimum, Q8_0 y una variante con drafter DSpark) más un drafter de difusión por bloques de 3 capas (`DSpark`) que acelera la decodificación especulativa. La propuesta es relevante porque permite ejecutar un modelo MoE de 26.000 millones de parámetros en hardware Pascal de consumo y de gama profesional antigua, un nicho que las cuantizaciones estándar orientadas a Tensor Cores no cubren bien.

La licencia es Apache 2.0, lo que permite uso comercial. El repositorio ocupa 81,0 GB y acumula 1.339 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con decodificacion especulativa mediante drafter DSpark de difusion por bloques |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor menciona configuraciones con KV8 64K en sus pruebas, pero no se especifica la ventana nativa del modelo) |
| Tipos de cuantizacion | Q4_1, Q4_0, Q8_0, P6000-Optimum (Q8_0 en atencion/embeddings + Q4_K/Q6_K en expertos enrutados + F32 en normas/routers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` es un transformer de arquitectura MoE con 26.070.385.152 parámetros totales. La model card del repositorio cuantizado no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo base y no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable de este paquete es la cuantizacion especifica para Pascal. Las GPUs GP104 y GP102 no tienen Tensor Cores FP16/BF16, por lo que el autor audita los 704 tensores de cada archivo para eliminar tipos prohibidos (`BF16`, `F16`, `IQ*`, `Q3_K`, `Q5_K`) y maximizar el rendimiento mediante `INT8×4 __dp4a` sobre cuantizaciones K lineales alineadas a 128 bytes (`Q4_K`, `Q4_1`, `Q4_0`, `Q6_K`, `Q8_0`) con normas y routers en `F32`. Ademas, se incluye un drafter `DSpark` de 3 capas en `Q8_0` + `F32` (386 MiB) que el autor declara obligatorio para todas las configuraciones y que acelera la especulacion 3,0 veces.

El autor justifica el uso de `Q4_1` en `ffn_down_exps` porque la dimension de feed-forward es `FF = 1152 = 36 × 32`, no divisible por 256, lo que impide aplicar `Q4_K` en esa capa; `Q4_1` (escala mas offset minimo por bloque) supera a `Q4_0` en 20,0 puntos porcentuales en coding sin thinking (11/20 frente a 7/20).

## Capacidades

- Generacion de texto conversacional y de codigo, con modo de razonamiento (thinking) segun la model card del modelo base.
- Razonamiento multi-paso con cadena de pensamiento (CoT): el autor reporta evaluaciones con `T_think=0.6` y `T_ans=0.0`.
- Generacion de codigo con reparacion iterativa: se reportan resultados de `pass@1` y de reparacion con hasta 1 intento.
- Decodificacion especulativa mediante el drafter `DSpark` incluido en el repositorio.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Inferencia de un modelo MoE de 26.000 millones de parametros en GPUs Pascal de consumo: con la cuantizacion `GP104-Q4_1` (14,98 GiB) el modelo cabe al 100% en VRAM en dos GTX 1080 Ti de 11 GB, permitiendo ejecutar un modelo de esta escala en hardware que no soporta Tensor Cores FP16.
- Estaciones de trabajo con Quadro P6000 o Tesla P40: la cuantizacion `P6000-Optimum` (19,62 GiB) y la `Pure Q8_0` (25,91 GiB) estan disenadas para una o dos GPUs de 24 GB, con `Q8_0` en atencion y embeddings para preservar calidad.
- Generacion de codigo asistida en entornos con hardware antiguo: el autor reporta `pass@1` de 19/20 (95,0%) y reparacion de 20/20 (100%) con la cuantizacion `GP104-Q4_1` mas `DSpark`, lo que la hace adecuada para tareas de autocompletado y correccion de codigo en pipelines locales.
- Servidores de inferencia multi-GPU con `nvdriver`: en configuraciones de dos GTX 1080 Ti con BAR1 Peer-to-Peer se alcanzan 106,28 tok/s medianos (109,38 de pico), un 15,9% mas que con `HOST_UVA`, lo que permite servir cargas conversacionales de forma local.
- Prototipado e investigacion de decodificacion especulativa: el repositorio incluye el drafter `DSpark` y el motor `sFNX`, lo que facilita experimentar con difusion por bloques como alternativa a la decodificacion autoregresiva.
- Despliegue en entornos con restricciones de licencia: al ser Apache 2.0, el modelo y sus cuantizaciones pueden integrarse en productos comerciales sin restricciones de uso.
- Evaluacion comparativa de cuantizaciones en hardware legacy: el repositorio documenta composicion de tensores, SHA-256 y rendimiento por cuantizacion, util para estudiar el impacto de `Q4_1` frente a `Q4_0` en capas MoE.

## Benchmarks y rendimiento

El autor publica resultados de `coding_eval_v1` (N=20, CoT con `T_think=0.6`, `T_ans=0.0`, `pen=0.0`, `DRY=0.0`) medidos en un HP Z420 con Intel Xeon E5-2697 v2, 128 GiB DDR3-1866 ECC, dos Quadro P6000 de 24 GB, driver 580.196.07 y CUDA 12.8.93:

| Cuantizacion (+ DSpark) | Tamano | pass@1 (1-shot) | repair <= 1 | Med pp (t/s) | Med tg (pico) |
|---|---|---|---|---|---|
| GP104-Q4_1 | 14,98 GiB | 19/20 (95,0%) | 20/20 (100%) | 407,15 | 103,70 (145,90 pk) |
| P6000-Optimum | 19,62 GiB | 19/20 (95,0%) | 20/20 (100%) | 348,10 | 97,50 (117,80 pk) |
| Pure Q8_0 | 25,91 GiB | 20/20 (100,0%) | 20/20 (100%) | 343,35 | 96,25 (120,30 pk) |

Pruebas de residencia en VRAM (`bin/vram_balloon`, N=3, prompt de codigo real):

| Hardware | Cuantizacion y config | Transporte | Med tg (pico) | Residencia |
|---|---|---|---|---|
| 2× GTX 1080 Ti (11 GB) | GP104-Q4_1 + KV8 64K + VRAM w1 | BAR1_P2P (`nvdriver`) | 106,28 (109,38 pk) | 100% VRAM, +15,9% frente a HOST_UVA, 256/256 exacto |
| 2× GTX 1080 Ti (driver de fabrica) | GP104-Q4_1 + KV8 64K + VRAM w1 | HOST_UVA | 91,68 | 100% VRAM, 256/256 exacto |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - `GP104-Q4_0`: 14,52 GiB (2× 8 GB GP104, 1× P5000 16 GB).
  - `GP104-Q4_1`: 14,98 GiB (2× GTX 1080 Ti con `nvdriver`, 4× 8 GB GP104, 2× P6000).
  - `P6000-Optimum`: 19,62 GiB (1× o 2× Quadro P6000 / Tesla P40, 24-48 GB).
  - `Pure Q8_0`: 25,91 GiB (2× Quadro P6000 / P40, 2× Quadro P5000, 32-48 GB).
  - Drafter `DSpark`: 386 MiB, obligatorio en todas las configuraciones.
- GPUs recomendadas: GTX 1080 Ti, GTX 1070, GTX 1080, Quadro P4000, P5000, P6000, Tesla P40 y Titan Xp. No se mencionan A100, H100 ni RTX 4090 porque el paquete esta orientado a Pascal.
- Cabe en GPU de consumo: si, en dos GTX 1080 Ti de 11 GB con la cuantizacion `GP104-Q4_1` y en configuraciones de 4× 8 GB GP104 con `Q4_0`.
- Opciones de despliegue: el autor indica que el paquete esta construido para el motor `sFNX` + `DSpark` multi-GPU y su suite de GUI Studio (repositorio en GitHub). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Requisitos de driver y CUDA: Pascal `sm_61` requiere CUDA 12.8 o 12.9 (inferior a 13.0); los drivers 590+/R595+ y CUDA 13.0+ no funcionan. Las GTX/Titan multi-GPU deben usar `nvdriver` para habilitar BAR1 P2P; los drivers de fabrica 580 LTS solo se soportan en Quadro/Tesla o en configuraciones de una sola GPU.
- Latencia y throughput: segun los datos anteriores, entre 91,68 y 106,28 tok/s medianos en dos GTX 1080 Ti y entre 96,25 y 103,70 tok/s medianos en dos Quadro P6000, con picos de hasta 145,90 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Pascal-sm61-GGUF | 26.070.385.152 | no disponible | Apache 2.0 | GGUF en Hugging Face | Cuantizaciones auditadas para Pascal `sm_61` |
| thinkingmachines/Inkling-2-Mini | 26.070.385.152 | no disponible | no disponible | Modelo base en Hugging Face | Modelo original sin cuantizar |
| Qwen4-35B-A3B (proyecto hermano del autor) | no disponible | no disponible | no disponible | Repositorio GitHub | Proyecto paralelo del mismo autor para Pascal GP102 |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria; los unicos datos de rendimiento publicados son los del propio paquete en hardware Pascal.

## Limitaciones y advertencias

- El paquete esta disenado exclusivamente para GPUs NVIDIA Pascal (`sm_61`, GP102 y GP104). No funciona con drivers 590+/R595+ ni con CUDA 13.0 o superior; requiere CUDA 12.8 o 12.9.
- Las configuraciones multi-GPU con GTX o Titan necesitan `nvdriver` para habilitar BAR1 P2P; con drivers de fabrica se pierde entre un 13,7% y un 15,9% de throughput.
- El drafter `DSpark` es obligatorio segun el autor; sin el, la decodificacion especulativa no esta disponible.
- Los benchmarks publicados son del autor, con N=20 en `coding_eval_v1` y N=3 en las pruebas de VRAM, por lo que la muestra es pequena y no equivale a una evaluacion independiente.
- No hay datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni comportamiento fuera de tareas de codigo.
- La cuantizacion `Q4_0` en `ffn_down_exps` rinde 20,0 puntos porcentuales menos que `Q4_1` en coding sin thinking, por lo que conviene preferir `Q4_1` cuando la VRAM lo permita.
- El repositorio ocupa 81,0 GB, lo que exige espacio en disco considerable aunque solo se descargue una cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Inkling-2-Mini-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor, instalador y GUIs Studio (GitHub): https://github.com/Hypo30285/Inkling-2-Mini-Pascal-sFNX
- Proyecto hermano Qwen4-35B-A3B en Pascal GP102: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- `nvdriver` para Linux: https://github.com/nvdriver/nvdriver
- `nvdriver` para Windows: https://github.com/nvdriver/nvdriver-windows
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
