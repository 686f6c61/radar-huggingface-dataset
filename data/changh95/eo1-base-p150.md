# changh95/eo1-base-p150

## Resumen

eo1-base-p150 es un paquete de megakernel persistente para el modelo EO-1 (lerobot/eo1-base), un VLA (vision-language-action) de 3.800 millones de parametros basado en Qwen2.5-VL-3B con cabezal de flow matching. Lo desarrolla el usuario changh95 y esta orientado a la ejecucion del modelo sobre hardware Tenstorrent Blackhole (chips p150 y QuietBox 2 p300c, con una malla escalable de Tensix de 11x10).

El paquete resuelve el problema de ejecutar un VLA completo de forma persistente en aceleradores Blackhole sin recaptura de kernels entre pasos: tres etapas persistentes mediante `ttnn.generic_op` (vision, prefijo y bucle de denoising) comparten una unica arena de backbone de 3,01 GB en bfp8 con 36 capas. Esto permite ejecutar inferencia en bucle cerrado con latencias de 118,90 ms por paso en simulacion y 118,61 ms sobre dataset real, con paridad numerica de PCC 0,999964 frente a FP32.

Es relevante ahora porque demuestra inferencia VLA en bucle cerrado sobre silicio no-GPU con decodificacion de 10 pasos Euler y hasta 16 pasos configurables en tiempo de ejecucion sin recompilacion, y publica resultados medidos tanto en SimplerEnv Bridge WidowX como en BridgeDataV2 con el robot WidowX de 7 grados de libertad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA unificado: backbone Qwen2.5-VL-3B (transformer, 36 capas) + cabezal de flow matching con integracion Euler |
| Parametros totales | 3.800 millones (3,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; buckets de prompt compilados de 256, 384 y 512 tokens |
| Tipos de cuantizacion | bfp8 de 8 bancos en la arena del backbone (3,01 GB); resto no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (paquete de kernel y pesos referenciados desde lerobot/eo1-base en Hugging Face Hub) |

## Arquitectura y entrenamiento

El modelo subyacente es EO-1, un VLA de 3,8B que combina un backbone Qwen2.5-VL-3B con un cabezal de flow matching para generar acciones continuas. Sobre ese modelo, este repositorio aporta la implementacion de inferencia en Tenstorrent Blackhole: tres etapas persistentes de `ttnn.generic_op` (`EO1_VISION`, `EO1_PREFIX` y `EO1_DENOISE_LOOP`) que comparten una unica arena de backbone de 3,01 GB en bfp8, distribuida en 8 bancos y 36 capas. El denoising alcanza 8,47 ms por paso a 355,9 GB/s, con `num_steps` configurable en tiempo de ejecucion entre 1 y 16 pasos Euler mediante `ctrl_buf` en DRAM, sin recaptura de kernels.

El paquete se compila para una malla Tensix de 11x10 y tres buckets de prompt (256, 384 y 512). Los anillos ELF de 5 RISC ocupan 98,3, 75,5 y 73,2 KiB, por debajo del limite de 128 KiB, con digest de fuente de kernel `5dad4f853b31704d`. El autor indica que los pesos provienen de lerobot/eo1-base y que el checkpoint de bucle cerrado usado en SimplerEnv es IPEC-COMMUNITY/eo1-qwen25_vl-bridge. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas continuas en tareas de manipulacion (VLA) a partir de observaciones visuales e instrucciones en lenguaje natural.
- Inferencia en bucle cerrado en simulador (SimplerEnv Bridge WidowX sobre SAPIEN 2.2) con 13/20 aciertos (65,0%) y 4/4 tareas resueltas.
- Rollout abierto sobre el dataset real BridgeDataV2 con el robot WidowX de 7 grados de libertad: 148 de 148 frames procesados en Blackhole, MAE XYZ zero-shot de 8,18 mm frente a ground truth.
- Control de pasos de denoising en tiempo de ejecucion (`num_steps` de 1 a 16, por defecto 10) sin recompilacion.
- Soporte de tres buckets de prompt precompilados (256, 384, 512) y malla Tensix de 11x10.
- Servidor HTTP FastAPI con endpoints `/health`, `/info` y `/predict` para integracion externa.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de texto general en la informacion disponible.

## Casos de uso

- Evaluacion de politicas VLA en simulacion: ejecutar el checkpoint de bucle cerrado IPEC-COMMUNITY/eo1-qwen25_vl-bridge sobre SimplerEnv Bridge WidowX para medir tasa de exito en tareas como `spoon_on_towel`, `carrot_on_plate`, `stack_cube` y `put_eggplant_in_basket` con latencia de 118,90 ms por paso.
- Validacion offline sobre datasets reales de robotica: reproducir el rollout abierto sobre `IPEC-COMMUNITY/bridge_orig_lerobot` (WidowX 7-DoF) para comprobar el error XYZ frente a ground truth (8,18 mm MAE) antes de desplegar una politica.
- Prototipado de control en tiempo real sobre hardware Tenstorrent: usar el servidor HTTP con `/predict` para integrar el modelo en un bucle de control que requiera respuestas por debajo de 120 ms por paso, con la ventaja de no depender de GPU.
- Benchmarking de paridad numerica: comparar las salidas del kernel bfp8 con la referencia FP32 usando el PCC publicado (0,999964 en simulacion y 0,999988 en dataset real) para validar puertos o cambios de kernel.
- Investigacion en megakernels persistentes: reutilizar la arquitectura de tres etapas con arena compartida de 3,01 GB como plantilla para portar otros modelos VLA o transformers de tamano similar a Blackhole.
- Servicio de inferencia robotica en borde: desplegar el paquete en un QuietBox 2 p300c para ejecutar la politica EO-1 en local, sin servidores GPU externos, con la configuracion `b256_n10` por defecto a 118,61-118,75 ms por replay.
- Ajuste de latencia por caso de uso: seleccionar presets como `b256_n1` (42,50 ms), `b256_n5` (76,34 ms) o `b512_n10` (139,2 ms) segun el presupuesto de tiempo y el tamano de prompt del entorno.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Benchmark | Modo | Checkpoint / dataset | Resultado | Latencia | Paridad PCC vs FP32 |
|---|---|---|---|---|---|
| SimplerEnv Bridge WidowX (SAPIEN 2.2) | Bucle cerrado en simulacion | IPEC-COMMUNITY/eo1-qwen25_vl-bridge | 13/20 (65,0%), 4/4 tareas | 118,90 ms dispositivo (125,81 ms HTTP) | 0,999964 (1,000 fisico) |
| BridgeDataV2 WidowX (4 tareas reales, 148 frames) | Rollout abierto sobre dataset real | lerobot/eo1-base sobre bridge_orig_lerobot | 8,18 mm MAE XYZ zero-shot | 118,61 ms (68,8x frente a CPU) | 0,999988 (0,32 mm de diferencia) |

Rendimiento por preset en un chip Blackhole con malla 11x10:

| Preset | Mediana de replay | p10 | p90 | Ancho de banda efectivo DRAM |
|---|---|---|---|---|
| b256_n1 | 42,50 ms | 42,44 ms | 42,62 ms | 157,8 GB/s |
| b256_n5 | 76,34 ms | 76,28 ms | 76,48 ms | 245,7 GB/s |
| b256_n10 (por defecto) | 118,61-118,75 ms | 118,67 ms | 118,83 ms | 284,8 GB/s (355,9 en denoise) |
| b384_n1 / b384_n10 | 57,49 ms / 134,8 ms | - | - | - |
| b512_n10 | 139,2 ms | - | - | - |

Desglose de la tarea SimplerEnv: `spoon_on_towel` 3/5, `carrot_on_plate` 4/5, `stack_cube` 4/5 y `put_eggplant_in_basket` 2/5, con intervalo de confianza de Wilson al 95% de [43,3%, 81,9%].

## Requisitos de hardware

- Hardware objetivo: chip Tenstorrent Blackhole p150 o QuietBox 2 p300c, con malla Tensix de 11x10. No se ejecuta en GPU ni en CPU como destino principal (la comparativa con CPU se usa solo como referencia de latencia).
- Memoria: la arena de backbone ocupa 3,01 GB en bfp8 (8 bancos, 36 capas) compartida entre prefijo y bucle de denoising.
- Compatibilidad con GPU de consumo: no disponible; el paquete esta compilado para el kernel y la malla Tensix de Blackhole.
- Despliegue: servidor FastAPI incluido en el repositorio `tt-lerobot` (`python code/server/app.py --weights lerobot/eo1-base --port 20000`), con configuracion de entorno mediante `scripts/tt_env.sh 1chip 0`.
- Latencia: 42,50 ms (b256_n1) a 139,2 ms (b512_n10); 118,61-118,75 ms en la configuracion por defecto b256_n10; 8,47 ms por paso de denoising a 355,9 GB/s.
- Throughput: no disponible de forma explicita; la latencia por replay y el ancho de banda efectivo son los indicadores publicados.
- No se documentan requisitos para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eo1-base-p150 (este) | 3,8B | Buckets 256/384/512 | SimplerEnv 13/20 (65,0%), 118,90 ms; BridgeDataV2 8,18 mm MAE, 118,61 ms | MIT | Hugging Face (repo de 0,0 GB, dependiente de lerobot/eo1-base); port en GitHub |
| lerobot/eo1-base | 3,8B | no disponible | No disponible en la informacion proporcionada | no disponible | Hugging Face |
| IPEC-COMMUNITY/eo1-qwen25_vl-bridge | 3,8B (base EO-1) | no disponible | Usado como checkpoint del resultado SimplerEnv 13/20 | no disponible | Hugging Face |

No se dispone de datos de benchmarks de otros VLA comparables (por ejemplo, modelos basados en Qwen2.5-VL o politicas de BridgeDataV2 de terceros) en la informacion proporcionada, por lo que no se incluye una comparativa numerica adicional.

## Limitaciones y advertencias

- El paquete esta ligado a una arquitectura concreta: chip Blackhole, malla Tensix 11x10 y buckets de prompt fijos (256, 384, 512). Cambiar la malla o el bucket requiere recompilacion.
- La cuantizacion bfp8 introduce diferencias frente a FP32 (PCC 0,999964 en simulacion, 0,999988 en dataset real, 0,32 mm de diferencia en XYZ); en tareas con tolerancias muy estrictas conviene verificar la paridad.
- El resultado en SimplerEnv es de 13/20 con un intervalo de confianza amplio [43,3%, 81,9%]; el tamano de muestra es pequeno (5 intentos por tarea) y la tarea `put_eggplant_in_basket` solo logra 2/5.
- `num_steps` por defecto es 10; reducir pasos acelera la inferencia pero puede degradar la calidad de la trayectoria de accion, y la informacion disponible no cuantifica esa degradacion.
- No se documentan sesgos, comportamiento multilingue ni riesgos de alucinacion especificos; el modelo es un VLA y no un asistente de texto general, por lo que no debe usarse como tal.
- La licencia MIT aplica a este paquete; no se especifica en la informacion disponible la licencia de los pesos base lerobot/eo1-base ni del checkpoint bridge, por lo que conviene verificarla antes de uso comercial.
- Riesgo operativo: el entorno de ejecucion depende de `ttnn`/`tt-metal` y del digest de kernel `5dad4f853b31704d`; cambios de version del stack pueden invalidar los kernels compilados.
- La cuantizacion en bfp8 y la arena compartida de 3,01 GB implican restricciones de memoria si se intenta anadir etapas adicionales o aumentar el bucket de prompt mas alla de 512.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/eo1-base-p150
- Modelo base: https://huggingface.co/lerobot/eo1-base
- Checkpoint de bucle cerrado Bridge: https://huggingface.co/IPEC-COMMUNITY/eo1-qwen25_vl-bridge
- Repositorio del port: https://github.com/changh95/tt-lerobot
- Dataset BridgeDataV2 en formato LeRobot: https://huggingface.co/datasets/IPEC-COMMUNITY/bridge_orig_lerobot
- Detalles de la demo SimplerEnv: demo/simplerenv/README.md y demo/simplerenv/manifest.json (en el repositorio del modelo)
- Detalles de la demo BridgeDataV2: demo/README.md y demo/manifest.json (en el repositorio del modelo)
- Servicio HTTP y contrato `/predict`: SERVING.md (en el repositorio del modelo)
- Presets de rendimiento: PERF_PRESETS.md (en el repositorio del modelo)
