# changh95/longwam-base-p300x2

## Resumen
`longwam-base-p300x2` es un paquete de inferencia persistente con megakernel optimizado para Tenstorrent Blackhole de un modelo robótico Long-WAM (World-Action Model). Lo publica el usuario `changh95` en Hugging Face y deriva del checkpoint base `Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot`, que combina un video DiT Wan2.2 de 5B, un ActionExpert y un VAE causal 3D Dual-Pair 2-Chip.

El problema que resuelve es servir Long-WAM en configuraciones multi-chip (2 y 4 chips Blackhole en QuietBox) con tensor parallelism explícito y un megakernel persistente, reduciendo latencias frente a la ejecución en un solo chip. Sobre LIBERO-Spatial en MuJoCo logra 19/20 (95,0 %) en closed-loop con 202,38 ms de latencia de dispositivo en 4 chips y 2,35 GiB de DRAM por chip.

Es relevante ahora porque expone una alternativa de hardware distinto a GPU para modelos de robótica y vídeo de ~5B parametros, con un OCI container listo para usar (`tt-model/longwam-base-p300x2:dfcb10a70759`) y un servidor FastAPI con endpoint HTTP `/predict`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Video DiT Wan2.2 (5B) + ActionExpert + VAE causal 3D Dual-Pair 2-Chip; megakernel persistente con tensor parallelism sobre Blackhole |
| Parametros totales | ~5B (componente DiT Wan2.2; el total exacto del paquete no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo robótico, no LLM) |
| Tipos de cuantizacion | AllReduce del ActionExpert en `bfp8`; cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Paquete de kernel/megakernel + pesos referenciados en `Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot`; imagen OCI; repo de 1,0 GB |

## Arquitectura y entrenamiento
El modelo subyacente es Long-WAM orientado a control robótico sobre LIBERO. Combina tres piezas: un Video DiT heredado de Wan2.2 (~5B), un ActionExpert que produce acciones y un VAE causal 3D con H-Halo. Este repositorio no contiene un modelo entrenado de cero, sino el empaquetado de inferencia para Tenstorrent Blackhole: un megakernel persistente con cinco anillos RISC ELF (79,3 / 109,6 / 109,6 / 119,1 KiB, todos < 128 KiB) y AllReduce Zero-DRAM L1-a-L1 mediante Blackhole Fabric.

La innovación técnica destacable es el AllReduce en tela (fabric): en `1×4` con topología `FABRIC_2D_TORUS_X` reporta 330,46 GB/s agregados. El VAE Dual-Pair reparte pares `(0 ↔ 1) || (2 ↔ 3)` con 25,28 ms y ahorro de 208 MB/chip de DRAM; el AllReduce del ActionExpert con paquetes de 1 pkt/core en `bfp8` (3.264 B) tarda 52,72 ms. El digest del kernel es `887e23c234cedc3c` y el del fabric `b0098676ad66fd1a`.

No se dispone de datos de entrenamiento (tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada.

## Capacidades
- Generación de vídeo/imaginación de trayectorias (video imagine) en el pipeline de identificación de modelo dinámico (IDM) de 4 etapas.
- Predicción de acciones robóticas (ActionExpert) para control closed-loop.
- Ejecución en LIBERO-Spatial con 19/20 (95,0 %) de éxito demostrado en MuJoCo.
- Codificación/decodificación 3D causal de observaciones con VAE Dual-Pair.
- Tensor parallelism multi-chip (2 y 4 chips) con AllReduce en fabric.
- Servidor HTTP FastAPI con endpoints `/health`, `/info` y `/predict`.
- Despliegue mediante contenedor OCI y `tt-model serve`.
- No disponible: tool calling, agentes, capacidades multilingües o de conversación; es un modelo de robótica, no de lenguaje.

## Casos de uso
- Evaluación de políticas robóticas en LIBERO-Spatial: ejecutar rollouts closed-loop en MuJoCo con 19/20 de éxito para validar checkpoints antes de transferirlos a un robot físico.
- Despliegue en edge con Tenstorrent QuietBox 2: usar el OCI container en un QuietBox de 4 chips Blackhole para inferencia local a ~202 ms de latencia de dispositivo, sin GPU.
- Benchmarking de tensor parallelism: comparar `1×1`, `1×2` y `1×4` con los presets `idm_v4_a10`, `idm_v0_a10` y `idm_v4_a4` para medir escalado y consumo de DRAM por chip.
- Servicio HTTP de inferencia robótica: integrar el endpoint `/predict` del servidor FastAPI en un bucle de control que envíe observaciones y reciba acciones.
- Investigación en world models para manipulación: usar la etapa de video imagine (`v4`) frente a la variante sin imagine (`v0`) para estudiar el impacto de la imaginación en el éxito de la tarea.
- Reducción de huella de memoria en multi-chip: aprovechar el ahorro de DRAM (de 7,14 GiB a 2,35 GiB por chip) para encajar el pipeline en presupuestos de memoria ajustados.
- Reproducción de resultados: ejecutar `smoke_result.json` y `tt_kernel_manifest.json` para verificar integridad del kernel (digest `887e23c234cedc3c`) y latencias en silicio Blackhole.

## Benchmarks y rendimiento
Datos del autor sobre `11×10` tensix (LIBERO-Spatial, MuJoCo):

| Métrica | 1-Chip (`1×1`) | 2-Chip (`1×2`) | 4-Chip (`1×4` `p300x2`) | Speedup vs 1c |
|---|---:|---:|---:|---:|
| `idm_v4_a10` (IDM completo, 4 etapas) | 276,90 ms | 213,32 ms | 202,30 ms | 1,37× |
| `idm_v0_a10` (sin video imagine) | 165,66 ms | 133,08 ms | 128,12 ms | 1,29× |
| `idm_v4_a4` (4 video + 4 action) | 245,23 ms | 180,50 ms | 170,73 ms | 1,44× |
| Stage 1 VAE causal 3D (`13×224×448`) | 40,7 ms | 25,16 ms | 25,28 ms | 1,61× |
| DRAM por chip | 7,14 GiB | 3,88 GiB | 2,35 GiB | 3,04× menos |

Closed-loop LIBERO-Spatial:

| Topología | Éxito | Latencia dispositivo / E2E (`v4_a10`) | DRAM/chip | Parity PCC |
|---|---:|---:|---:|---:|
| 4-Chip (`1×4` `p300x2`) | 19/20 (95,0 %) | 202,38 ms / 210,97 ms | 2,35 GiB (2,52 GB) | 0,999979 |
| 2-Chip (`1×2` `p300c`) | 19/20 (95,0 %) | 214,06 ms / 220,65 ms | 3,88 GiB (4,17 GB) | 0,999972 |

Smoke test en silicio Blackhole: arranque en frío y captura de traza en 48,58 s; 206,54 ms de dispositivo y 217,67 ms de RTT HTTP. AllReduce del ActionExpert: 52,72 ms; VAE Dual-Pair: 25,28 ms; ancho de banda agregado de fabric: 330,46 GB/s.

No hay resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) porque no es un modelo de lenguaje.

## Requisitos de hardware
- Hardware objetivo: Tenstorrent Blackhole, configuraciones `1×1` (un chip), `1×2` `p300c` y `1×4` `p300x2` en QuietBox 2 (4 chips Blackhole, 11×10 tensix).
- VRAM/DRAM: 7,14 GiB por chip con 1 chip, 3,88 GiB con 2 chips y 2,35 GiB con 4 chips.
- No cabe en GPU consumer (RTX 4090, etc.): el paquete utiliza `ttnn`, `tt-metal` y dispositivos `/dev/tenstorrent/0..3`.
- Despliegue: contenedor OCI `tt-model/longwam-base-p300x2:dfcb10a70759`; `tt-model serve changh95/longwam-base-p300x2`; servidor Python FastAPI vía `tt_lerobot.megakernel.longwam_tp.server:app`.
- Requisitos del contenedor: `--ipc host`, `hugepages-1G`, volúmenes de caché de Hugging Face y `tt-metal`, `TT_TP_SIZE=4`, `TT_METAL_PINNED_MEMORY_CACHE_LIMIT_BYTES=0`.
- Variables y configuración: `TT_VISIBLE_DEVICES=0,1,2,3`, `TT_MESH_GRAPH_DESC_PATH=.../bh_1_4_line_ring.textproto`.
- Latencia estimada: 202-214 ms de dispositivo en 2 y 4 chips según el preset; throughput no disponible más allá de los tiempos por inferencia.
- No hay instrucciones publicadas para vLLM, llama.cpp, Ollama o TGI; el despliegue es específico de Tenstorrent.

## Comparativa con modelos similares

| Modelo | Parámetros | Hardware objetivo | Éxito LIBERO-Spatial | Latencia | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| `longwam-base-p300x2` (este) | ~5B (DiT Wan2.2) | Blackhole 1×2 / 1×4 | 19/20 (95,0 %) | 202-214 ms device | apache-2.0 | HF + OCI container |
| `changh95/longwam-base-p150` (sibling de 1 chip) | ~5B | Blackhole 1×1 | No disponible | No disponible (referencia en este repo: 276,90 ms en `idm_v4_a10`) | apache-2.0 | HF |
| `Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot` (base) | ~5B | GPU genérica | No disponible | No disponible | No disponible en la información | HF |

No se han identificado en la información disponible otros world models robóticos comparables con datos verificables.

## Limitaciones y advertencias
- Es un paquete de inferencia para hardware Tenstorrent Blackhole: no funciona en GPU NVIDIA/AMD ni en CPUs estándar.
- No es un modelo de lenguaje: no ofrece generación de texto, tool calling ni capacidades multilingües.
- Las métricas de éxito (19/20) corresponden al entorno simulado LIBERO-Spatial en MuJoCo; el rendimiento en robot físico no está documentado.
- La licencia apache-2.0 del paquete no necesariamente cubre los pesos base (`Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot`), cuya licencia no está disponible en la información proporcionada; conviene verificar antes de uso comercial.
- Los datos de entrenamiento, sesgos y riesgo de alucinación del modelo base no están documentados.
- Requiere `hugepages-1G`, IPC host y acceso a `/dev/tenstorrent/*`; el despliegue en entornos sin privilegios o sin paginación huge es problemático.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación de la comunidad.
- La topología de fabric debe coincidir con la descripción de malla (`bh_1_4_line_ring.textproto` para 1×4); configuraciones distintas pueden fallar.
- Dependencia fuerte de versiones concretas de `tt-metal` y `ttnn`; la reproducibilidad fuera de la imagen OCI publicada no está garantizada.

## Enlaces
- Hugging Face: https://huggingface.co/changh95/longwam-base-p300x2
- Modelo base: https://huggingface.co/Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot
- Sibling de un chip: https://huggingface.co/changh95/longwam-base-p150
- Repositorio de código: https://github.com/changh95/tt-lerobot
- Demo 4 chips: https://huggingface.co/changh95/longwam-base-p300x2/resolve/main/demo/longwam_tp4_libero_spatial.mp4
- Demo 2 chips: https://huggingface.co/changh95/longwam-base-p300x2/resolve/main/demo/tp2/longwam_tp2_libero_spatial.mp4
- Manifiestos y documentación en el repo: `demo/README.md`, `demo/manifest.json`, `demo/tp2/README.md`, `demo/tp2/manifest.json`, `PERF_MULTICHIP.md`, `SERVING.md`, `smoke_result.json`, `tt_kernel_manifest.json`, `tt-model.yaml`, `build_info.json`
