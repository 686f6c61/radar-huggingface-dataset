# changh95/lingbot-va-base-p300x2

## Resumen
`changh95/lingbot-va-base-p300x2` es un paquete de megakernel en tensor-parallel multi-chip para hardware Tenstorrent Blackhole (configuraciones `1×2` p300c y `1×4` p300x2 QuietBox 2), es decir, una implementación de inferencia optimizada del modelo robótico LingBot-VA. LingBot-VA es un modelo Video-Action de 5.000 millones de parámetros basado en Wan2.2 DiT, con un VAE causal 3D paralelo por cámara que se ejecuta en el propio dispositivo.

El modelo base (`robbyant/lingbot-va-base`) resuelve el problema de predicción de acciones robóticas condicionadas por observación visual en entornos tipo LIBERO. La relevancia de esta variante reside en que reduce el consumo de DRAM por chip y acelera la inferencia mediante AllReduce dentro del propio kernel, en L1 a L1, sobre el tejido Blackhole, sin pasar por DRAM. En `libero_10` largo horizonte alcanza una tasa de éxito de 19/20 (95 %) con 15,59 ms por acción en la configuración de cuatro chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Video-Action) Wan2.2 + VAE causal 3D en dispositivo; megakernel persistente con tensor-parallel en hardware Blackhole |
| Parametros totales | 5B (según model card de la variante) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (contexto visual/acción por chunk de 16 acciones y ventanas kv de 14 y 79 en benchmarks) |
| Tipos de cuantizacion | `bfp8` para paquetes de vídeo (`2 × 4.352 B`); VAE en `f16` |
| Idiomas soportados | no disponible (modelo robótico, sin texto conversacional) |
| Licencia | Apache-2.0 |
| Formato de pesos | no especificado explícitamente; repositorio de 1,0 GB, paquete OCI y pesos enlazados a `robbyant/lingbot-va-base` |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura de difusión por transformer (DiT, Wan2.2) de flujo vídeo-acción, combinada con un codificador-autoencoder causal 3D paralelo por cámara que se ejecuta en el dispositivo. La variante `p300x2` distribuye el modelo entre dos o cuatro chips Blackhole mediante tensor-parallel (`TT_TP_SIZE=2` o `4`) y utiliza un megakernel persistente con 5 anillos ELF de RISC (`109,5 / 84,9 KiB < 128 KiB`).

La innovación técnica principal es el AllReduce de tejido Blackhole L1-a-L1 dentro del kernel, sin tránsito por DRAM, con paquetes de vídeo `bfp8` de `2 × 4.352 B` y un rendimiento agregado de `330,46 GB/s` en configuración `1×4` con topología `FABRIC_2D_TORUS_X`. El VAE causal 3D paralelo por cámara reduce la latencia a 19,61 ms frente a 35,40 ms en un chip, con `PCC = 1.0000`.

No se proporcionan datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) en la información disponible. El modelo base aparece como ajuste fino de `robbyant/lingbot-va-base`.

## Capacidades
- Generación de acciones robóticas en bucle cerrado (closed-loop) para tareas de manipulación tipo LIBERO.
- Predicción vídeo-acción (Video-Action Model, WAM) condicionada por observaciones visuales mediante DiT y VAE causal 3D.
- Evaluación en `libero_10` de horizonte largo con tasa de éxito de 19/20 (95 %) en las configuraciones de 2 y 4 chips.
- Procesamiento en dispositivo del VAE causal 3D con latencia de 19,61 ms.
- Inferencia en tensor-parallel entre 2 y 4 chips Blackhole con AllReduce de tejido L1-a-L1.
- Servicio HTTP mediante FastAPI (`/health`, `/info`, `/predict`).
- No se documentan capacidades de tool calling, agentes multilingües ni razonamiento textual; el modelo está orientado exclusivamente a robótica.

## Casos de uso
- Manipulación robótica de laboratorio en `libero_10`: el modelo ejecuta rollouts cerrados de 16 acciones por chunk con 15,59 ms por acción en 4 chips, adecuado para control en tiempo real en bancos de pruebas MuJoCo.
- Despliegue en QuietBox 2 con cuatro chips Blackhole: la topología `1×4` p300x2 permite servir el modelo de 5B en un chasis compacto con 2,23 GiB de DRAM por chip, útil en entornos sin GPU NVIDIA.
- Investigación en robótica con horizonte largo: la tasa de éxito del 95 % en `libero_10` facilita benchmarking reproducible sobre tareas de manipulación de múltiples pasos.
- Evaluación comparativa de topologías multi-chip: el paquete incluye tablas de rendimiento de 1, 2 y 4 chips con speedups de 1,69× a 1,74×, útil para caracterizar escalabilidad en Blackhole.
- Prototipado de modelos vídeo-acción sobre hardware Tenstorrent: los scripts y manifiestos del repositorio (`PERF_MULTICHIP.md`, `SERVING.md`) permiten reproducir despliegues y contratos HTTP `/predict`.
- Integración en pipelines de robótica con servicio HTTP: el servidor FastAPI expone endpoints de salud e inferencia, lo que facilita la conexión con controladores de robot externos.

## Benchmarks y rendimiento

| Benchmark (`11×10` `tensix`) | 1-Chip | 2-Chip (`1×2`) | 4-Chip (`1×4` p300x2) | Speedup vs 1c |
|---|---:|---:|---:|---:|
| `v5_a10_denoise` (`kv=14`) | 299,65 ms | 205,57 ms | 177,61 ms | 1,69× |
| `v5_a10_full_chunk` (`kv=14`) | 339,93 ms | 234,61 ms | 203,96 ms | 1,67× |
| `v5_a10_full_chunk` (`kv=79`) | 388,45 ms | 263,09 ms | 228,50 ms | 1,70× |
| `v20_a50_full_chunk` (`kv=14`) | 1.322,55 ms | 889,62 ms | 758,08 ms | 1,74× |
| VAE causal 3D en dispositivo (`f16`) | 35,40 ms | 19,61 ms | 19,61 ms (`PCC=1.0`) | 1,81× |
| DRAM por chip | ~6,7 GB | 3,55 GiB | 2,23 GiB | 2,80× menos |

Resultados de evaluación en `libero_10` (horizonte largo, bucle cerrado):

| Topología | Tasa de éxito | Latencia de dispositivo / E2E (por chunk de 16 acciones) | ms/act amortizado | DRAM / Chip |
|---|---:|---:|---:|---:|
| 4-Chip (`1×4` p300x2) | 19/20 (95,0 %) | 238,27 ms / 249,45 ms | 15,59 ms/act | 2,23 GiB (2,39 GB) |
| 2-Chip (`1×2` p300c) | 19/20 (95,0 %) | 273,55 ms / 281,81 ms | 17,61 ms/act | 3,55 GiB (3,81 GB) |

Prueba de humo en silicio Blackhole: arranque en frío y captura de traza Metal en 58,53 s; inferencia de dispositivo en 764,93 ms y RTT HTTP de 783,23 ms (HTTP 200, digest `8026d694d193541e`).

## Requisitos de hardware
- Hardware objetivo: Tenstorrent Blackhole, configuraciones QuietBox 2 `1×2` p300c (2 chips) y `1×4` p300x2 (4 chips); no es compatible con GPU NVIDIA/AMD en esta variante.
- DRAM por chip: 2,23 GiB en `1×4` y 3,55 GiB en `1×2`; la configuración de un chip requiere ~6,7 GB.
- No cabe en GPU de consumo general porque el kernel está compilado para Blackhole (`ttnn` / `tt-metal`).
- Opciones de despliegue: imagen OCI `tt-model/lingbot-va-base-p300x2:989a67a66147` vía `tt-model serve`, o servidor FastAPI `tt_lerobot.megakernel.lingbot_va_tp.server:app` con `uvicorn`.
- Variables relevantes: `TT_TP_SIZE=4`, `TT_VISIBLE_DEVICES=0,1,2,3`, `TT_MESH_GRAPH_DESC_PATH` con `bh_1_4_line_ring.textproto`.
- Latencia medida: 15,59 ms por acción (238,27 ms por chunk de 16 acciones) en 4 chips; 17,61 ms por acción en 2 chips.
- Throughput agregado de tejido: 330,46 GB/s en `1×4` con `FABRIC_2D_TORUS_X`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `changh95/lingbot-va-base-p300x2` | 5B | no disponible | 19/20 en `libero_10`; 15,59 ms/act (4 chips) | Apache-2.0 | Blackhole QuietBox 2 |
| `changh95/lingbot-va-base-p150` | no disponible | no disponible | no disponible (hermano de un chip) | Apache-2.0 | Blackhole p150 |
| `robbyant/lingbot-va-base` | 5B | no disponible | no disponible | Apache-2.0 | pesos base |
| `lerobot/lingbot_va_libero_long` | no disponible | no disponible | demo de `libero_10` | no disponible | Hugging Face |

## Limitaciones y advertencias
- El paquete está ligado al hardware Tenstorrent Blackhole (`ttnn`, `tt-metal`, megakernel); no es portable a GPU convencionales sin recompilación.
- No se documentan sesgos del modelo base; al ser un modelo vídeo-acción entrenado para LIBERO, su generalización fuera de esos entornos es incierta.
- No se especifican datos de entrenamiento, composición del dataset ni proceso de alineación, lo que dificulta evaluar riesgos de alucinación o comportamiento fuera de distribución.
- La licencia Apache-2.0 permite uso comercial, pero el contenedor OCI y el kernel tienen digests específicos que deben verificarse; el repositorio ocupa 1,0 GB y los pesos se descargan desde `robbyant/lingbot-va-base`.
- Requiere `/dev/hugepages-1G` y acceso a dispositivos `/dev/tenstorrent/0..3`; la configuración `TT_METAL_PINNED_MEMORY_CACHE_LIMIT_BYTES=0` es obligatoria en el ejemplo de contenedor.
- No hay información sobre idiomas ni sobre capacidades de texto; no debe emplearse como modelo de lenguaje general.
- La evaluación se limita a 20 episodios de `libero_10`; la tasa del 95 % tiene una muestra pequeña.

## Enlaces
- Hugging Face: https://huggingface.co/changh95/lingbot-va-base-p300x2
- Modelo base: https://huggingface.co/robbyant/lingbot-va-base
- Demo LIBERO largo: https://huggingface.co/lerobot/lingbot_va_libero_long
- Hermano de un chip: https://huggingface.co/changh95/lingbot-va-base-p150
- Repositorio del port: https://github.com/changh95/tt-lerobot
- Vídeo demo 4 chips: https://huggingface.co/changh95/lingbot-va-base-p300x2/resolve/main/demo/lingbot_va_tp4_libero_10.mp4
- Vídeo demo 2 chips: https://huggingface.co/changh95/lingbot-va-base-p300x2/resolve/main/demo/tp2/lingbot_va_tp2_libero_10.mp4
- Documentación de rendimiento: `PERF_MULTICHIP.md` y `SERVING.md` en el repositorio del modelo
