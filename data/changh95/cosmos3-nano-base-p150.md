# changh95/cosmos3-nano-base-p150

## Resumen

`cosmos3-nano-base-p150` es un paquete de megakernel persistente y modular para ejecutar el modelo de robotica NVIDIA Cosmos3-Nano sobre hardware Tenstorrent Blackhole (chips `p150` y QuietBox 2 `p300c`). Lo publica el usuario `changh95` dentro del port `tt-lerobot`, y no contiene pesos: el repositorio apunta a `nvidia/Cosmos3-Nano` y a `lerobot/Cosmos3-Nano-Policy-LIBERO`, que se descargan en tiempo de ejecucion desde el Hugging Face Hub. El tamano del repositorio es de 0.0 GB precisamente por esa razon.

Tecnicamente es un World-Action Model (WAM) para robotica construido sobre un backbone Qwen3-VL de 36 capas con dimension oculta 4096 y 151936 tokens de vocabulario. El paquete implementa dos etapas persistentes en dispositivo: una etapa de comprension (`C3N_PREFIX`) con atencion FlashAttn causal GQA 4:1 y RoPE 3D M-RoPE, y una etapa de generacion (`C3N_GEN_DENOISE`) que ejecuta un bucle de denoising por flow-matching con sampler UniPC o Euler sobre 99 nucleos de computo. El objetivo es demostrar inferencia de politica robotica de bajo nivel en silicio Tenstorrent sin recompilacion ni recaptura de trazas al cambiar parametros de muestreo.

Su relevancia actual es de nicho pero concreta: ofrece una alternativa de despliegue en hardware no-GPU (Blackhole) para politicas de manipulacion, con latencias medidas y una evaluacion cerrada en el simulador LIBERO-Spatial con un 95.0% de exito (19/20).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3-VL de 36 capas (H=4096, I=12288, H_Q=32, H_KV=8, HD=128) con pathway de comprension y pathway de generacion por flow-matching; megakernel persistente `ttnn.generic_op` sobre Tenstorrent Blackhole |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana de texto; buckets de prompt de 128, 192 y 256 tokens para la ruta de comprension |
| Tipos de cuantizacion | bfp8 con bancos striping en QKV (ct=2), O (ct=4), GU (ct=4) y DOWN (ct=2, piece=48); residual add en fp32; paso ODE UniPC/Euler en fp32 |
| Idiomas soportados | no disponibles |
| Licencia | other |
| Formato de pesos | no disponible (el repo no incluye pesos; se descargan de `nvidia/Cosmos3-Nano` y `lerobot/Cosmos3-Nano-Policy-LIBERO` en runtime) |

## Arquitectura y entrenamiento

El modelo hereda el backbone de NVIDIA Cosmos3-Nano, basado en Qwen3-VL con 36 capas, `H=4096`, `I=12288`, 32 cabezas de query y 8 de key/value (GQA 4:1), dimension de cabeza 128, RMSNorm pre-norm con `eps=1e-6`, QK-Norm y M-RoPE 3D interleaved split-half con `theta=5e6`. Sobre ese backbone, el paquete separa dos rutas: la de comprension (`C3N_PREFIX`), que incluye embedding de tokens en dispositivo, atencion FlashAttn causal de un solo chunk con normalizacion DST fusionada y produce 36 caches consolidados `(K_ALL, V_ALL)`; y la de generacion (`C3N_GEN_DENOISE`), que ejecuta un bucle persistente de denoising por flow-matching con `vae2llm` y `action2llm` (dominio 5), embedding de timestep sinusoidal enmascarado, atencion bidireccional conjunta GQA 4:1 sobre `[PT, 9]` y proyecciones `llm2vae`/`llm2action`. El paso ODE (UniPC o Euler) se ejecuta en fp32 en dispositivo, controlado por `CTRL_SCHED` en tiempo de ejecucion sin recompilar.

El paquete incluye ademas un codificador de condicion congelado (Wan2.2 VAE Encoder, que reduce `192x320` a un latente de condicion `48x1x10x20`) y un postprocesador LIBERO que desnormaliza cuantiles de LeRobot sobre un vector 10D (`dpos(3)`, `rot6d(6)`, `gripper`) y convierte `rot6d` a eje-angulo mediante SVD en SO(3) para producir acciones de 7 grados de libertad con `chunk_size=16` y `n_action_steps=16`. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas de 7 DoF a partir de dos imagenes RGB (vista de agente y vista de muneca) y una descripcion de tarea en lenguaje natural en formato JSON.
- Comprension multimodal de la escena mediante el pathway Qwen3-VL de 36 capas con tokens de prompt en buckets de 128, 192 o 256.
- Generacion por flow-matching con denoising multi-paso configurable entre 1 y 32 pasos, con samplers UniPC y Euler intercambiables en runtime.
- Control de la trayectoria de muestreo mediante `sampling_shift` y `dt` opcional, sin recompilacion del kernel.
- Ejecucion de inferencia de bajo nivel sobre Tenstorrent Blackhole mediante megakernel persistente con reproductividad de trazas Metal.
- Soporte de rejilla de workers escalable (`11x10` en tensix o `12x10` en eth) y fidelidad de atencion/matmul configurable (HiFi2 o HiFi3).
- No se mencionan en la informacion disponible capacidades de tool calling, agentes multi-paso, audio ni thinking mode.

## Casos de uso

- Manipulacion robotica en simulacion LIBERO: el paquete ha sido evaluado en bucle cerrado sobre MuJoCo `libero_spatial` con un 95.0% de exito (19/20), lo que lo hace adecuado para validar politicas antes de trasladarlas a hardware fisico.
- Despliegue en hardware Tenstorrent Blackhole: sirve como referencia de implementacion de un WAM sobre `p150` o QuietBox 2 `p300c` con latencias medidas de 69.01 ms (1 paso, bucket 128) a 1302.54 ms (30 pasos, bucket 256) por chip.
- Servicio de inferencia de politica via API HTTP: el repositorio incluye un servidor FastAPI (`code/server/app.py`) con endpoints `/health` e `/info`, apto para integrarse en un bucle de control de robot que consulte predicciones a traves de `curl` o cliente HTTP.
- Investigacion en megakernels persistentes: al usar programas de dispositivo `ttnn.generic_op` reproducidos desde trazas Metal, es una base para estudiar recompilacion cero y recaptura cero al cambiar parametros de muestreo.
- Evaluacion comparativa de samplers ODE en robotica: la posibilidad de alternar UniPC y Euler en runtime permite medir el impacto de cada sampler en la tasa de exito sin recompilar.
- Prototipado de politicas con chunking de acciones: la salida de 16 pasos de accion (`chunk_size=16`, `n_action_steps=16`) encaja en esquemas de control por bloques donde el robot ejecuta una secuencia antes de volver a consultar al modelo.
- Conversion de representaciones de rotacion: el postprocesador `rot6d -> axis-angle` mediante SVD en SO(3) es reutilizable en cualquier pipeline que necesite traducir salidas de red a comandos de efector final de 7 DoF.

## Benchmarks y rendimiento

Evaluacion cerrada en LIBERO-Spatial (MuJoCo, `MUJOCO_GL=egl`, 1 chip Blackhole, rejilla `11x10`):

| Metrica | Valor |
|---|---|
| Tasa de exito | 19/20 (95.0%) |
| Intervalo de confianza Wilson al 95% | [76.4%, 99.1%] |
| Latencia mediana de politica | 1271.57 ms |
| Latencia p10 | 1269.36 ms |
| Latencia p90 | 1275.58 ms |
| Numero de llamadas en bucle cerrado | 149 |

Latencias por preset (1 chip Blackhole, rejilla `11x10`):

| Preset | Mediana | p10 | p90 |
|---|---|---|---|
| `p128_g288_n1_full` | 69.01 ms | 68.75 ms | 69.10 ms |
| `p192_g288_n1_full` | 74.04 ms | 73.91 ms | 74.24 ms |
| `p256_g288_n1_full` | 77.32 ms | 76.75 ms | 77.99 ms |
| `p192_g288_n1_gen` | 41.16 ms | 40.93 ms | 41.30 ms |
| `p128_g288_n10_full` | 434.18 ms | 433.35 ms | 435.01 ms |
| `p192_g288_n10_full` | 443.89 ms | 443.23 ms | 444.63 ms |
| `p256_g288_n10_full` | 455.63 ms | 454.22 ms | 457.93 ms |
| `p192_g288_n10_gen` | 411.00 ms | 410.46 ms | 412.72 ms |
| `p128_g288_n30_full` | 1246.07 ms | 1244.12 ms | 1247.58 ms |
| `p192_g288_n30_full` | 1271.81 ms | 1267.61 ms | 1273.78 ms |
| `p256_g288_n30_full` | 1302.54 ms | 1299.57 ms | 1305.34 ms |
| `p192_g288_n30_gen` | 1240.21 ms | 1239.32 ms | 1242.22 ms |

No se han publicado resultados de benchmarks estandar de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el destino es hardware Tenstorrent Blackhole (`p150` o QuietBox 2 `p300c`), no GPU NVIDIA.
- GPU recomendadas: no disponibles para este paquete; las latencias medidas corresponden a 1 chip Blackhole con rejilla de workers `11x10` (tensix) o `12x10` (eth).
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: servidor FastAPI incluido en el repo (`code/server/app.py`) sobre la pila `tt-lerobot`, con `ttnn` y `tt-metal`; el entorno se activa con `source scripts/tt_env.sh 1chip 0`.
- Latencia y throughput: mediana de 69.01 ms con 1 paso de denoising y bucket 128; 1271.81 ms con 30 pasos y bucket 192; la evaluacion en bucle cerrado registro 149 llamadas con mediana de 1271.57 ms.
- Memoria: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `changh95/cosmos3-nano-base-p150` | no disponible | buckets de prompt 128/192/256 | 95.0% en LIBERO-Spatial (19/20); 1271.57 ms de latencia mediana | other | Hugging Face (paquete de kernel, sin pesos) |
| `nvidia/Cosmos3-Nano` | no disponible | no disponible | no disponible en esta informacion | no disponible | Hugging Face (modelo base) |
| `lerobot/Cosmos3-Nano-Policy-LIBERO` | no disponible | no disponible | no disponible en esta informacion | no disponible | Hugging Face (pesos de politica para la demo) |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas externas de la misma categoria (por ejemplo, otras politicas VLA de tamano similar), por lo que la comparativa se limita a los tres artefactos relacionados del propio ecosistema Cosmos3-Nano.

## Limitaciones y advertencias

- El repositorio no contiene pesos: su tamano es de 0.0 GB y los pesos se descargan de `nvidia/Cosmos3-Nano` y `lerobot/Cosmos3-Nano-Policy-LIBERO` en tiempo de ejecucion, por lo que su funcionamiento depende de la disponibilidad de esos repositorios.
- La licencia es `other` y no se detallan en la informacion disponible los terminos exactos para uso comercial; es necesario consultar la licencia del modelo base `nvidia/Cosmos3-Nano` antes de un despliegue productivo.
- El paquete esta atado a hardware Tenstorrent Blackhole (`p150` / `p300c`) y a la pila `ttnn`/`tt-metal`; no es portable a GPU sin reimplementar los programas de dispositivo.
- Varios parametros estan fijados en tiempo de compilacion (`worker_grid`, `num_cameras`, `prompt_bucket`, `gen_row_bucket`, `mm_fidelity`, `att_fidelity`) y cambiarlos exige reconstruir la traza o el binario.
- La evaluacion se limita a un unico entorno simulado (LIBERO-Spatial) con 20 episodios y un intervalo de confianza amplio ([76.4%, 99.1%]); no hay evidencia publicada de transferencia a robot fisico.
- La latencia mediana de politica en bucle cerrado (1271.57 ms) es elevada para control reactivo de alta frecuencia; es adecuada para esquemas de chunking de 16 acciones.
- No se han publicado datos sobre sesgos, riesgo de alucinacion en la ruta de comprension ni cobertura idiomatica del prompt.
- El codigo y los kernels provienen de un unico autor (`changh95`) con 0 descargas y 0 likes en el momento de la consulta; el nivel de mantenimiento y soporte comunitario es bajo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/changh95/cosmos3-nano-base-p150
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Pesos de la politica de demo: https://huggingface.co/lerobot/Cosmos3-Nano-Policy-LIBERO
- Port y codigo: https://github.com/changh95/tt-lerobot
- Paper: https://arxiv.org/abs/2501.03575
- Video de la demo LIBERO-Spatial: https://huggingface.co/changh95/cosmos3-nano-base-p150/resolve/main/demo/cosmos3_nano_libero_spatial.mp4
- Poster de la demo: https://huggingface.co/changh95/cosmos3-nano-base-p150/resolve/main/demo/cosmos3_nano_libero_spatial_poster.png
- Metricas por episodio: https://huggingface.co/changh95/cosmos3-nano-base-p150/blob/main/demo/manifest.json
- Documentacion de la demo: https://huggingface.co/changh95/cosmos3-nano-base-p150/blob/main/demo/README.md
- Guia de servicio: https://huggingface.co/changh95/cosmos3-nano-base-p150/blob/main/SERVING.md
