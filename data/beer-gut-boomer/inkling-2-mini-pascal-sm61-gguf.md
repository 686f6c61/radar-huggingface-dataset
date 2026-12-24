# Beer-Gut-Boomer/Inkling-2-Mini-Pascal-sm61-GGUF

## Resumen

Inkling-2-Mini-Pascal-sm61-GGUF es un paquete de cuantizaciones GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario Beer-Gut-Boomer dentro de su proyecto "Pascal Factory". Su objetivo es permitir la ejecucion de un modelo de mezcla de expertos (MoE) de 26.070.385.152 parametros totales en tarjetas NVIDIA de arquitectura Pascal (compute capability sm_61), como la GTX 1080 Ti, la GTX 1070, la Quadro P4000/P5000/P6000 y la Tesla P40, hardware sin Tensor Cores de FP16/BF16.

El paquete incluye cinco cuantizaciones auditadas de los pesos (Q4_1, Q4_0, P6000-Optimum, Q8_0 y el borrador DSpark Q8_0) disenadas para el motor de inferencia propio sFNX, que aprovecha instrucciones INT8x4 __dp4a sobre cuantizaciones K-quant alineadas a 128 bytes. El repositorio ocupa 81,0 GB y acumula 3.359 descargas con 1 like.

Su relevancia radica en que ofrece una via practica para ejecutar modelos MoE grandes en GPU consumer de gama alta antiguas, actualmente fuera del soporte oficial de drivers NVIDIA 590+ y CUDA 13.0+, mediante el uso de drivers alternativos (nvdriver) y CUDA 12.8/12.9.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_1, Q4_0, Q8_0, Q4_K, Q6_K, F32 (norms/routers); sin BF16, F16, IQ*, Q3_K ni Q5_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini de thinkingmachines, una arquitectura de mezcla de expertos (MoE) con 26.070 millones de parametros totales. Esta ficha corresponde a las cuantizaciones GGUF, no al entrenamiento del modelo original. El autor clasifica el modelo con la etiqueta inkling2_loop, sugerente de una arquitectura con bucle iterativo, aunque no se detallan en la informacion disponibles los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se utilizaron tecnicas de RLHF o DPO.

La innovacion tecnica mas destacable del paquete reside en la cuantizacion especifica para Pascal: en Inkling-2-Mini, la dimension de las capas FF es 1152 = 36 x 32, no divisible por 256, por lo que Q4_K no puede cuantizar ffn_down_exps. El autor usa Q4_1 (escala y offset minimo por bloque) en esas capas, lo que segun sus mediciones supera a Q4_0 en +20,0 puntos porcentuales en evaluacion de codigo sin modo thinking (11/20 frente a 7/20). Ademas incluye un borrador DSpark de 3 capas (386 MiB, Q8_0 + F32) para decodificacion especulativa, marcado como REQUIRED para todas las configuraciones y que acelera la especulacion 3,0x.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Resolucion de tareas de codigo: la evaluacion del autor usa coding_eval_v1 con modo chain-of-thought (CoT).
- Modo thinking (etiquetas think) con temperatura diferenciada para razonamiento (T_think=0.6) y respuesta (T_ans=0.0).
- Decodificacion especulativa mediante el borrador DSpark.
- Razonamiento multi-paso orientado a reparacion de codigo (hasta 1 intento de repair en los benchmarks del autor).
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Ejecucion local de un MoE de 26B en GPU Pascal consumer: permite correr el modelo en 2x GTX 1080 Ti (22 GB combinados) con el archivo GP104-Q4_1 de 14,98 GiB, aprovechando BAR1 Peer-to-Peer con nvdriver para un throughput medido de 103,7 tok/s medianos (145,9 pico) en el benchmark del autor.
- Servidores de inferencia economicos con hardware de segunda mano: el archivo P6000-Optimum (19,62 GiB) esta pensado para 1x o 2x Quadro P6000 o Tesla P40 (24-48 GB), reduciendo coste frente a A100/H100 en despliegues experimentales.
- Evaluacion de codigo asistido con reparacion automatica: segun el autor, el quant GP104-Q4_1 alcanza 19/20 (95,0%) pass@1 en 1-shot y 20/20 (100%) con hasta 1 repair sobre coding_eval_v1 con CoT, util en entornos de generacion y depuracion de codigo.
- Aplicaciones conversacionales en estaciones de trabajo existentes: el modelo base esta marcado como conversational y el pack esta etiquetado como endpoints_compatible, lo que permite integrarlo en servicios compatibles con la API de endpoints de Hugging Face sobre hardware ya amortizado.
- Investigacion sobre cuantizacion en hardware antiguo: el repositorio sirve como caso de estudio reproducible (con SHA-256 por archivo y auditoria de 704/704 tensores) para comparar Q4_1 frente a Q4_0 y Q8_0 en Pascal.
- Despliegue multi-GPU con memoria heterogenea: los quants Q4_0 (14,52 GiB) y Q8_0 (25,91 GiB) cubren configuraciones desde 4x 8 GB GP104 hasta 2x Quadro P5000 (32-48 GB), facilitando pruebas de escalado en ensamblajes dispares.

## Benchmarks y rendimiento

Mediciones del autor en HP Z420 (Intel Xeon E5-2697 v2, 12C/24T, 128 GiB DDR3-1866 ECC, Dual Quadro P6000 24 GB, driver 580.196.07, CUDA 12.8.93) sobre coding_eval_v1 (N=20, CoT T_think=0.6 / T_ans=0.0, penalizacion 0.0, DRY 0.0):

| Cuantizacion (+ DSpark) | Tamano | pass@1 (1-shot) | repair <= 1 | Med pp (t/s) | Med tg (pico) |
|---|---|---|---|---|---|
| GP104-Q4_1 | 14,98 GiB | 19/20 (95,0%) | 20/20 (100%) | 407,15 | 103,7 (145,9) |
| GP104-Q4_1 (sin thinking, codigo) | no disponible | 11/20 (55,0%) | no disponible | no disponible | no disponible |
| GP104-Q4_0 (sin thinking, codigo) | 14,52 GiB | 7/20 (35,0%) | no disponible | no disponible | no disponible |
| Sobre 2x GTX 1080 Ti con nvdriver | no disponible | no disponible | no disponible | no disponible | 106,28 tok/s (frente a 91,68 con drivers de fabrica) |

Nota: los resultados de la tabla de evaluacion del autor estan truncados en la informacion disponible; no se han publicado datos para MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,52 GiB (Q4_0), 14,98 GiB (Q4_1), 19,62 GiB (P6000-Optimum), 25,91 GiB (Q8_0), mas 386 MiB para el borrador DSpark obligatorio.
- GPU recomendadas: 2x GTX 1080 Ti con nvdriver (Q4_1, la opcion mas rapida segun el autor); 4x GP104 de 8 GB o 2x P6000; 1x Quadro P5000 16 GB (Q4_0); 1x o 2x Quadro P6000 o Tesla P40 de 24-48 GB (P6000-Optimum y Q8_0).
- Cabe en GPU consumer: si, en GTX 1070/1080/P4000 de 8 GB (2 unidades para Q4_0/Q4_1), GTX 1080 Ti y en Titan Xp.
- Opciones de despliegue: motor sFNX + DSpark con GUI Studio del autor (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el repo solo indica compatibilidad con endpoints).
- Requisitos de software: CUDA 12.8 o 12.9 (< 13.0); los drivers NVIDIA 590+/R595+ y CUDA 13.0+ no funcionan en Pascal. Drivers de fabrica 580 LTS solo para Quadro/Tesla (P4000, P5000, P6000, P40) o configuraciones de una sola GPU. En Linux: nvdriver/nvdriver; en Windows: nvdriver/nvdriver-windows.
- Latencia y throughput: 103,7 tok/s medianos y 145,9 pico en 2x P6000 (Q4_1); 407,15 tok/s de prompt processing; 106,28 tok/s en 2x GTX 1080 Ti con nvdriver frente a 91,68 tok/s con drivers de fabrica (-13,7% a -15,9%).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Pascal-sm61-GGUF (este) | 26,07B MoE | no disponible | 19/20 pass@1 en coding_eval_v1 (Q4_1) | Apache 2.0 | GGUF en HF, motor sFNX |
| thinkingmachines/Inkling-2-Mini | 26,07B MoE | no disponible | no disponible | no disponible | pesos base en HF |
| Qwen4-35B-A3B-Pascal-GP102-sFNX-Race (proyecto hermano del autor) | 35B A3B MoE | no disponible | no disponible | no disponible | GGUF en HF, motor sFNX |
| Otros modelos de la misma categoria (tamano o tarea) | no disponible | no disponible | no disponible | no disponible | no disponible |

Existe un proyecto hermano del mismo autor orientado a GP102 (Qwen4-35B-A3B), pero la informacion proporcionada no incluye sus datos comparativos.

## Limitaciones y advertencias

- Requisito estricto de driver: los drivers NVIDIA 590+/R595+ y CUDA 13.0+ no funcionan en sm_61; con drivers de fabrica en GeForce GTX se pierde del 13,7% al 15,9% de throughput al no habilitar BAR1 P2P.
- El borrador DSpark (386 MiB) es obligatorio en todas las configuraciones segun el autor, no un componente opcional.
- Solo funciona con el motor sFNX propio del autor; no se documenta compatibilidad con llama.cpp, Ollama, vLLM o TGI.
- Riesgo de alucinacion: no disponible (no se publican evaluaciones de factualidad).
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma y contexto: no disponibles; el repositorio no lista idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card no aclara las condiciones del modelo base thinkingmachines/Inkling-2-Mini.
- Los benchmarks codificados dependen de un harness propio del autor (coding_eval_v1, N=20) y no de evaluaciones estandarizadas; el autor advierte que la informacion de la model card son sus propias mediciones.
- Los datos de la tabla de benchmarks estan parcialmente truncados en la informacion disponible.
- Para produccion, el ecosistema es reducido (un solo autor, una GPU arquitectura obsoleta) y el soporte futuro de CUDA en Pascal es incierto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Inkling-2-Mini-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor, instalador y GUIs (GitHub): https://github.com/Hypo30285/Inkling-2-Mini-Pascal-sFNX
- Proyecto hermano Qwen4-35B-A3B GP102: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Espacio guia de arquitectura sm_61: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Coleccion completa Pascal Factory: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Coleccion GP102 Flagship: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp102-flagship-tier-1148-gb-6b28a1b89c724b64abd44f31
- Estudio economico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Documento de filosofia: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor en la nube: https://hypo30285.github.io/pascal-factory-monitor/
- nvdriver (Linux): https://github.com/nvdriver/nvdriver
- nvdriver (Windows): https://github.com/nvdriver/nvdriver-windows
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
