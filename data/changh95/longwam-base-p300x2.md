# changh95/longwam-base-p300x2

## Resumen

`longwam-base-p300x2` es un paquete de megakernel persistente tensor-parallel para el modelo robótico Long-WAM (`Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot`), desarrollado por el usuario `changh95` y orientado al hardware Blackhole de Tenstorrent. Su función no es definir un modelo nuevo, sino distribuir la inferencia de Long-WAM entre varios chips Blackhole (`1×2` p300c y `1×4` p300x2 QuietBox 2) mediante AllReduce en fabric L1-to-L1 sin paso por DRAM.

El modelo subyacente combina un DiT de vídeo Wan2.2 de 5B parámetros, un ActionExpert y un VAE causal 3D con H-Halo de dos pares de chips; el paquete reduce el tiempo de la etapa VAE de 42,03 ms a 25,28 ms y el ActionExpert de 57,04 ms a 52,72 ms mediante comunicación entre chips a 330,46 GB/s agregados.

Es relevante porque demuestra escalado multi-chip efectivo (1,37× en el pipeline completo IDM de 4 etapas y 3,04× menos DRAM por chip) manteniendo la precisión de la política LIBERO-Spatial en 19/20 (95,0%), con latencias de extremo a extremo de ~211 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tensor-parallel multi-chip sobre Blackhole; modelo base: Wan2.2 Video DiT + ActionExpert + Dual-Pair 2-Chip H-Halo 3D Causal VAE |
| Parametros totales | 5B (DiT de vídeo Wan2.2) en el modelo base; total del paquete no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp8 (usado en la comunicación ActionExpert del AllReduce) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (pesos remitidos a `Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot`; repo de este paquete: 0.0 GB) |

## Arquitectura y entrenamiento

El paquete implementa un megakernel persistente tensor-parallel con AllReduce intra-kernel Zero-DRAM entre L1 de distintos chips Blackhole, sobre topología `FABRIC_2D_TORUS_X` (digest `b0098676ad66fd1a`, 330,46 GB/s agregados en `1×4`). Incluye un VAE causal 3D con H-Halo distribuido como dos pares en paralelo sobre enlaces intra-placa (`(0 ↔ 1) || (2 ↔ 3)`), y un AllReduce de ActionExpert con 1 paquete por núcleo en `bfp8` de 3.264 B. El código de kernel tiene digest `887e23c234cedc3c` y se reparte en anillos ELF de 5 RISC de menos de 128 KiB cada uno: `LW_VAE_ENC_TP` (79,25 KiB), `LW_CLEAN_PREFILL_TP` (109,59 KiB), `LW_VIDEO_IMAGINE_TP` (109,59 KiB) y `LW_ACTION_LOOP_TP` (119,12 KiB).

El modelo base es un finetune de `Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot`; los detalles de entrenamiento (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada. El paquete se apoya en el stack `ttnn`/`tt-metal` de Tenstorrent y en el repositorio de port `changh95/tt-lerobot`.

## Capacidades

- Inferencia robótica de extremo a extremo tipo WAM (World-Action Model) con pipeline de 4 etapas IDM.
- Generación de vídeo imaginado (`LW_VIDEO_IMAGINE_TP`) y predicción de acciones (`LW_ACTION_LOOP_TP`) con parada opcional de la etapa de vídeo (`idm_v0`).
- Codificación con VAE causal 3D (`LW_VAE_ENC_TP`) para observaciones de vídeo de 13×224×448.
- Ejecución en bucle cerrado (closed-loop) sobre tareas LIBERO-Spatial.
- Comunicación entre chips por tensor-parallel sobre fabric L1-to-L1 sin DRAM.
- Determinismo numérico en inferencia (`det = 0.0`, `xchip = 0.0`).
- Soporte como modelo de referencia del pipeline `robotics` de Hugging Face.

## Casos de uso

- Evaluación de investigación en manipulación robótica LIBERO: permite reproducir la baseline de 19/20 (95,0%) en LIBERO-Spatial con dos o cuatro chips Blackhole, útil para comparar algoritmos de política sin reentrenar.
- Despliegue en bucle cerrado con requisitos de latencia: el pipeline completo IDM de 4 etapas tarda 202,30 ms de mediana en dispositivo (~211 ms extremo a extremo), suficiente para control a ~5 Hz sobre QuietBox 2.
- Benchmark de escalado multi-chip en Tenstorrent: comparar 1×1, 1×2 y 1×4 proporciona mediciones reproducibles de speedup (1,29×–1,61×) y reducción de DRAM por chip (7,67 GB → 2,52 GB).
- Servicio de inferencia de vídeo+acción con memoria limitada por chip: reduce la presión de DRAM de 7,67 GB a 2,52 GB por chip, habilitando ejecución en placas Blackhole con capacidad restringida.
- Validación de precisión numérica en paralelismo: la métrica `PCC = 0,999979` frente a la ejecución de referencia permite testear regresiones de kernels tensor-parallel en CI de bajo nivel.
- Integración en sistemas robóticos con hardware Tenstorrent: el quickstart en `tt-lerobot` con `TT_MESH_GRAPH_DESC_PATH` permite encajar el modelo en despliegues sobre QuietBox 2 sin reescribir la política.
- Prototipado de ablaciones de etapas (con y sin `video imagine`): la diferencia 202,30 ms vs 128,12 ms permite decidir si el coste de la imaginación de vídeo compensa en la aplicación concreta.

## Benchmarks y rendimiento

| Benchmark (`11×10` `tensix`) | 1-Chip (`1×1`) | 2-Chip (`1×2`) | 4-Chip (`1×4` p300x2) | Speedup vs 1c |
|---|---|---|---|---|
| `idm_v4_a10` (IDM completo, 4 etapas) | 276,90 ms | 213,32 ms | 202,30 ms | 1,37× |
| `idm_v0_a10` (sin video imagine) | 165,66 ms | 133,08 ms | 128,12 ms | 1,29× |
| `idm_v4_a4` (4 vídeo + 4 acción) | 245,23 ms | 180,50 ms | 170,73 ms | 1,44× |
| Stage 1 VAE causal 3D (`13×224×448`) | 40,7 ms | 25,16 ms | 25,28 ms | 1,61× |
| DRAM por chip | 7,67 GB (7,14 GiB) | 4,17 GB (3,88 GiB) | 2,52 GB (2,35 GiB) | 3,04× menos |
| LIBERO-Spatial (20 episodios) | 19/20 (95,0%) | 19/20 (95,0%) | 19/20 (95,0%) | — |

Cifras adicionales reportadas: Stage 1 VAE por H-Halo dual-pair de 42,03 ms → 25,28 ms (-16,75 ms, -208 MB/chip de DRAM); ActionExpert 57,04 → 52,72 ms con AllReduce de 1 pkt/core en bfp8; `PCC = 0,999979` (`v4_a10`), `det = 0,0`, `xchip = 0,0`; mediana en dispositivo de 4 chips 202,38 ms y extremo a extremo real 210,97 ms; 2 chips 214,06 ms de mediana y 220,65 ms extremo a extremo.

## Requisitos de hardware

- Chips: Tenstorrent Blackhole, configuraciones `1×1`, `1×2` (p300c) y `1×4` (p300x2 QuietBox 2). El paquete está orientado a `1×2` y `1×4`.
- DRAM por chip: 2,52 GB (2,35 GiB) en `1×4`, frente a 7,67 GB en single-chip; no se proporciona VRAM porque el destino son aceleradores Tenstorrent, no GPU convencionales.
- GPU: no se describen GPU NVIDIA/AMD compatibles; el stack requerido es `ttnn`/`tt-metal` y el port `tt-lerobot`. No cabe en GPU de consumo convencionales porque el megakernel está compilado para RISC-V/Tensix de Blackhole.
- Despliegue: repositorio `changh95/tt-lerobot`, módulo `tt_lerobot.megakernel.longwam_tp.eval_libero`, con variables `TT_VISIBLE_DEVICES` y `TT_MESH_GRAPH_DESC_PATH` apuntando a `bh_1_4_line_ring.textproto`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana en dispositivo de 202,38 ms y extremo a extremo de 210,97 ms en `1×4` para el pipeline completo; ancho de banda agregado de fabric 330,46 GB/s en `1×4` `FABRIC_2D_TORUS_X`.

## Comparativa con modelos similares

| Modelo | Chips / topología | Pipeline completo | DRAM/chip | LIBERO-Spatial | Licencia |
|---|---|---|---|---|---|
| `longwam-base-p300x2` (este) | 4 (1×2 o 1×4 p300x2) | 202,30 ms / 213,32 ms | 2,52 GB | 19/20 (95,0%) | Apache-2.0 |
| `longwam-base-p150` (hermano single-chip) | 1 | 276,90 ms | 7,67 GB | 19/20 (95,0%) | no disponible en la información dada |
| `Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot` | GPU/otro (no especificado) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Compatibilidad restringida a hardware Blackhole de Tenstorrent y al stack `ttnn`/`tt-metal`; no es desplegable en GPU convencional sin portar los megakernels.
- El repositorio de este paquete pesa 0,0 GB: los pesos deben obtenerse del modelo base `Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot`.
- Cero descargas y cero likes en Hugging Face: es un artefacto experimental de investigación sin validación comunitaria.
- El modelo está especializado en tareas LIBERO y manipulación robótica; no se documentan capacidades de lenguaje general, tool calling, agentes ni multilingüismo.
- La evaluación se limita a 20 episodios de LIBERO-Spatial (2 por tarea), lo que da una muestra pequeña con alta incertidumbre estadística.
- En `idm_v4_a4` y `idm_v4_a10` no se reporta el desglose por etapa ni varianza entre episodios; los datos de latencia son medianas, sin percentiles.
- La licencia Apache-2.0 del paquete no necesariamente cubre los pesos del modelo base; conviene verificar la licencia de `Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot` antes de uso comercial.
- Riesgo de alucinación y sesgos no evaluados en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/longwam-base-p300x2
- Modelo base: https://huggingface.co/Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot
- Repositorio del port: https://github.com/changh95/tt-lerobot
- Hermano single-chip: https://huggingface.co/changh95/longwam-base-p150
- Demo 4 chips (`1×4` p300x2): https://huggingface.co/changh95/longwam-base-p300x2/resolve/main/demo/longwam_tp4_libero_spatial.mp4
- Póster de la demo: https://huggingface.co/changh95/longwam-base-p300x2/resolve/main/demo/longwam_tp4_libero_spatial_poster.png
- Demo 2 chips: `demo/tp2/README.md` en el repositorio del paquete
