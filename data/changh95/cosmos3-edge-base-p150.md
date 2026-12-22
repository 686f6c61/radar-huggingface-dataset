# changh95/cosmos3-edge-base-p150

## Resumen

`changh95/cosmos3-edge-base-p150` es un paquete de megakernel persistente y modular para ejecutar el modelo de robótica NVIDIA Cosmos3-Edge sobre aceleradores Tenstorrent Blackhole (chips `p150` y QuietBox 2 `p300c`). No contiene pesos: el repositorio apunta a `nvidia/Cosmos3-Edge` y descarga los pesos en tiempo de ejecución desde Hugging Face Hub. Lo publica el usuario `changh95` dentro del proyecto `tt-lerobot`, una adaptación de LeRobot para hardware Tenstorrent.

La pieza técnica central es un megakernel compilado con `ttnn.generic_op` y reproducido desde trazas de Metal, dividido en dos etapas persistentes: una ruta de comprensión visual-lenguaje de 28 capas (Nemotron-3 Dense, `H=2048`, `I=9216`, GQA 2:1, M-RoPE 3D) y un bucle de denoising por flow matching con sampler UniPC/Euler ejecutado íntegramente en dispositivo. El modelo resuelve el problema de inferencia de políticas robóticas de baja latencia (visión + lenguaje + acciones de 7 grados de libertad) sin GPU NVIDIA, con latencias de 19,5 ms a 388 ms según el número de pasos.

Es relevante porque demuestra una alternativa de despliegue en hardware no-NVIDIA para modelos de acción mundial (WAM) en robótica, con evaluación cerrada en el simulador LIBERO-Spatial y una tasa de éxito declarada de 19/20 (95,0 %).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Megakernel persistente sobre Tenstorrent Blackhole (`ttnn.generic_op`); ruta VL de 28 capas Nemotron-3 Dense + bucle de denoising flow matching |
| Parámetros totales | No disponible en la información proporcionada (los pesos residen en `nvidia/Cosmos3-Edge`) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; presupuestos de prompt de 128, 192 y 256 tokens; filas de generación `GT=9` (256 vídeo + 32 acción) |
| Tipos de cuantización | No disponible; el kernel usa bfp8 en QKV/O/UP/DOWN con 8 bancos y residuales en fp32 |
| Idiomas soportados | No disponible |
| Licencia | `other` |
| Formato de pesos | No hay pesos en el repositorio (tamaño 0,0 GB); se descargan de `nvidia/Cosmos3-Edge` en tiempo de ejecución |

## Arquitectura y entrenamiento

El paquete implementa dos etapas persistentes compiladas en trazas de Metal. La etapa 1 (`C3E_PREFIX`) ejecuta en dispositivo el embedding de tokens (`131072 x 2048`) y 28 capas densas de Nemotron-3 para comprensión VL, con `H=2048`, `I=9216`, `H_Q=16`, `H_KV=8`, `HD=128`, RMSNorm pre-norm, QKV/O/UP/DOWN en bfp8 con 8 bancos, MLP con `ReLU^2` fusionado, suma residual fp32 fusionada, doble M-RoPE 3D entrelazado (`K_und` y `k_norm_und_for_gen`) y FlashAttn causal GQA 2:1 en un solo chunk, produciendo 28 cachés consolidados `(K_und_for_gen, V_und)`. La etapa 2 (`C3E_GEN_DENOISE`) ejecuta el bucle multi-paso de denoising por flow matching: `vae2llm` y `action2llm` (dominio 5), embedding de timestep sinusoidal enmascarado y por modalidad, 28 capas densas de generación sobre filas alineadas a tile `GT=9` repartidas en 99 núcleos de cómputo, QK-Norm con M-RoPE 3D, FlashAttn bidireccional conjunta GQA 2:1 sobre `[PT | 9]`, `llm2vae`/`llm2action` y paso ODE UniPC/Euler en fp32 en dispositivo controlado por `CTRL_SCHED` sin recompilación ni recaptura de traza.

El codificador de condición es un Wan2.2 VAE Encoder congelado (`192x320 -> 48x1x10x20`), y el postprocesado LIBERO aplica desnormalización por cuantiles de LeRobot sobre 10 dimensiones (`dpos(3)`, `rot6d(6)`, gripper) y conversión SO(3) por SVD de `rot6d` a eje-ángulo para acciones de 7 DoF con `chunk_size=16` y `n_action_steps=16`. El modelo base es un fine-tune de `nvidia/Cosmos3-Edge`; no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El paper asociado es arXiv:2501.03575.

## Capacidades

- Generación de acciones robóticas de 7 grados de libertad a partir de dos cámaras RGB (tercera persona y muñeca) y una descripción de tarea en lenguaje natural.
- Comprensión visual-lenguaje mediante la ruta de 28 capas Nemotron-3 Dense con atención GQA 2:1 y M-RoPE 3D.
- Generación por flow matching con sampler UniPC o Euler configurable en tiempo de ejecución (`num_steps` de 1 a 32, `sampling_shift` ajustable).
- Control de latencia por presupuesto de prompt (128, 192, 256 tokens) y número de pasos sin recompilar el kernel.
- Salida con chunking de acciones (`chunk_size=16`, `n_action_steps=16`) y conversión a eje-ángulo compatible con LIBERO.
- Soporte de servidor HTTP FastAPI con endpoints `/health`, `/info` y `/predict`.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso textual, audio ni multilingüismo.

## Casos de uso

- Evaluación cerrada de políticas robóticas en LIBERO-Spatial: el paquete incluye un demo con MuJoCo (`MUJOCO_GL=egl`) sobre un chip Blackhole con rejilla escalable `11x10`, alcanzando 19/20 (95,0 %) de éxito con latencia mediana de 362,39 ms en 148 llamadas en bucle cerrado.
- Control de robots manipuladores en tiempo real: con `p128_g288_n1_full` la latencia mediana es de 19,52 ms, adecuada para bucles de control de alta frecuencia con un solo paso de denoising.
- Despliegue en hardware Tenstorrent sin GPU NVIDIA: el megakernel evita dependencias de CUDA y aprovecha 99 núcleos de cómputo del chip Blackhole para inferencia persistente.
- Servicio de inferencia robótica vía HTTP: el servidor FastAPI expone `/predict` con contrato documentado en `SERVING.md`, permitiendo integrar la política en un stack de control externo.
- Ajuste de compromiso latencia-calidad en producción: los parámetros en tiempo de ejecución (`num_steps`, `sampler`, `sampling_shift`, `prompt_bucket`) permiten seleccionar presets desde 19,52 ms (1 paso) hasta 387,95 ms (30 pasos, prompt de 256 tokens) sin recompilar.
- Investigación en políticas de acción mundial (WAM): el paquete permite reproducir y medir el rendimiento de Cosmos3-Edge en un acelerador alternativo, con métricas por episodio en `demo/manifest.json`.
- Integración con LeRobot: al usar la librería `lerobot` y el formato de desnormalización por cuantiles, encaja en pipelines existentes de entrenamiento y evaluación de políticas.

## Benchmarks y rendimiento

Evaluación cerrada en LIBERO-Spatial (MuJoCo, 1 chip Blackhole, rejilla `11x10`):

| Métrica | Valor |
|---|---|
| Tasa de éxito | 19/20 (95,0 %) |
| Intervalo de confianza Wilson 95 % | [76,4 %, 99,1 %] |
| Latencia mediana de política | 362,39 ms |
| p10 / p90 | 362,07 ms / 362,89 ms |
| Llamadas en bucle cerrado | 148 |

Latencias por preset (1 chip Blackhole, rejilla `11x10`):

| Preset | Mediana | p10 | p90 |
|---|---:|---:|---:|
| `p128_g288_n1_full` | 19,52 ms | 19,49 ms | 19,57 ms |
| `p192_g288_n1_full` | 20,85 ms | 20,79 ms | 20,91 ms |
| `p256_g288_n1_full` | 22,51 ms | 22,47 ms | 22,53 ms |
| `p192_g288_n1_gen` | 12,17 ms | 12,13 ms | 12,20 ms |
| `p128_g288_n10_full` | 125,26 ms | 125,18 ms | 125,38 ms |
| `p192_g288_n10_full` | 129,34 ms | 129,28 ms | 129,46 ms |
| `p256_g288_n10_full` | 136,03 ms | 135,96 ms | 136,13 ms |
| `p192_g288_n10_gen` | 120,68 ms | 120,58 ms | 121,14 ms |
| `p128_g288_n30_full` | 360,12 ms | 360,05 ms | 360,24 ms |
| `p192_g288_n30_full` | 370,51 ms | 370,38 ms | 370,60 ms |
| `p256_g288_n30_full` | 387,95 ms | 387,76 ms | 388,15 ms |
| `p192_g288_n30_gen` | 361,62 ms | 361,42 ms | 361,77 ms |

No se han publicado en la información disponible resultados de benchmarks generales de lenguaje (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- Acelerador: 1 chip Tenstorrent Blackhole (`p150` o QuietBox 2 `p300c`). No se especifica VRAM ni memoria de dispositivo requerida.
- Rejilla de workers compilada: `11x10` (escalable, por defecto) o `12x10` (variante eth).
- No hay soporte documentado para GPU NVIDIA, AMD ni CPU en esta información.
- Despliegue: servidor FastAPI incluido en `tt-lerobot` (`python code/server/app.py --weights lerobot/Cosmos3-Edge-Policy-LIBERO --port 20000`), con entorno `scripts/tt_env.sh 1chip 0`.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: medianas de 19,52 ms a 387,95 ms según preset (ver tabla anterior); no se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Hardware objetivo | Contexto / presupuesto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `changh95/cosmos3-edge-base-p150` | Megakernel de política robótica | Tenstorrent Blackhole | Prompt 128-256 tokens; `GT=9` | `other` | Hugging Face (repo de 0,0 GB, pesos remotos) |
| `nvidia/Cosmos3-Edge` | Modelo base de acción mundial | GPU NVIDIA (no especificado) | No disponible | No disponible | Hugging Face |
| `lerobot/Cosmos3-Edge-Policy-LIBERO` | Pesos de política LIBERO | No especificado | No disponible | No disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos (0,0 GB); requiere descargar `nvidia/Cosmos3-Edge` desde Hugging Face Hub en tiempo de ejecución.
- La licencia es `other`: no se detallan los términos de uso comercial en la información disponible, por lo que debe revisarse antes de producción.
- El paquete está acoplado a hardware Tenstorrent Blackhole y a la pila `ttnn`/`tt-metal`; no es portable a GPU sin reimplementación.
- La evaluación se limita a LIBERO-Spatial en simulación MuJoCo con 20 episodios; el intervalo de confianza Wilson inferior es del 76,4 %, lo que indica incertidumbre estadística apreciable.
- Los parámetros de compilación (`worker_grid`, `num_cameras`, `prompt_bucket`, `gen_row_bucket`, `mm_fidelity`, `att_fidelity`) están fijos en la traza y requieren recompilación si se cambian.
- La latencia cerrada de 362,39 ms en el demo con 30 pasos puede ser insuficiente para control robótico de alta frecuencia; los presets de 1 paso (19,52 ms) reducen calidad potencialmente.
- No se documentan sesgos, riesgos de alucinación, cobertura idiomática ni limitaciones de contexto más allá de los presupuestos de 128, 192 y 256 tokens.
- El digest del kernel es `110da54c1faeb67e`; cambios en `tt-metal` o `ttnn` pueden invalidar la compatibilidad de la traza.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/cosmos3-edge-base-p150
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Pesos de política LIBERO: https://huggingface.co/lerobot/Cosmos3-Edge-Policy-LIBERO
- Paper: https://arxiv.org/abs/2501.03575
- Repositorio del port: https://github.com/changh95/tt-lerobot
- Demo: https://huggingface.co/changh95/cosmos3-edge-base-p150/resolve/main/demo/cosmos3_edge_libero_spatial.mp4
- Manifiesto de métricas: `demo/manifest.json` (en el repositorio)
- Documentación de servicio: `SERVING.md` y `PERF_PRESETS.md` (en el repositorio)
