# changh95/longwam-base-p300x2

## Resumen

longwam-base-p300x2 es un paquete de megakernel tensor-parallel persistente para Blackhole, desarrollado por el usuario changh95, que ejecuta el modelo de robótica Long-WAM (weights de Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot) sobre múltiples chips Tenstorrent. Está pensado para topologías `1×2` p300c y `1×4` p300x2 (QuietBox 2) y no es un modelo de pesos nuevos: es una implementación de inferencia optimizada de un modelo base de 5B parámetros (Wan2.2 Video DiT + ActionExpert + VAE causal 3D Dual-Pair).

El problema que resuelve es la latencia y el consumo de DRAM al desplegar modelos de política robótica (world-action models) en hardware no GPU. Mediante un all-reduce L1-to-L1 sobre Blackhole Fabric sin paso por DRAM, el paquete reduce el DRAM por chip de 7,14 GiB (1 chip) a 2,35 GiB (4 chips) y baja la latencia de extremo a extremo de 276,90 ms a 202,30 ms en el benchmark `idm_v4_a10`.

Es relevante ahora porque demuestra inferencia en bucle cerrado sobre LIBERO-Spatial con un 95% de éxito (19/20) ejecutándose en hardware Tenstorrent de cuatro chips, con paridad numérica frente a la referencia (PCC 0,999979), lo que abre una alternativa de despliegue edge para robótica manipulativa fuera del ecosistema CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vídeo DiT (Wan2.2, 5B) + ActionExpert + VAE causal 3D Dual-Pair, con megakernel tensor-parallel sobre Blackhole |
| Parametros totales | 5B (según model card del modelo base; el paquete no aporta recuento propio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp8 (usado en el all-reduce del ActionExpert); no se documentan otras |
| Idiomas soportados | no disponible (modelo de robótica/visión-acción, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible en esta ficha (los pesos se cargan desde Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot); tamaño del repo 0.0 GB |
| Topología de ejecución | `1×2` p300c y `1×4` p300x2 (QuietBox 2) |
| Kernel source digest | `887e23c234cedc3c` |
| Digest del all-reduce | `b0098676ad66fd1a` |
| Ancho de banda agregado del fabric | 330,46 GB/s en `1×4` con `FABRIC_2D_TORUS_X` |

## Arquitectura y entrenamiento

El modelo base Long-WAM combina un DiT de vídeo Wan2.2 de 5B parámetros con un módulo ActionExpert para predicción de acciones y un VAE causal 3D "Dual-Pair 2-Chip H-Halo" que procesa secuencias de 13×224×448. Sobre ese modelo, este paquete implementa un megakernel persistente con tensor-parallel que distribuye capas entre chips Blackhole y usa un all-reduce L1-to-L1 por el fabric sin pasar por DRAM. Los anillos de 5 RISC tienen ELF de 79,3 / 109,6 / 109,6 / 119,1 KiB, todos por debajo del límite de 128 KiB.

En entrenamiento no hay información en esta ficha: los pesos provienen de Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot y no se documentan tokens, composición del dataset ni fases de RLHF/DPO. La innovación técnica destacable del paquete es el all-reduce zero-DRAM: el VAE Dual-Pair (`(0 ↔ 1) || (2 ↔ 3)`) tarda 25,28 ms y ahorra 208 MB/chip de DRAM, y el all-reduce del ActionExpert con paquete bfp8 de 3.264 bytes por core tarda 52,72 ms.

## Capacidades

- Generación de vídeo imaginado y predicción de acciones para control robótico (world-action model).
- Ejecución en bucle cerrado sobre LIBERO-Spatial con 19/20 aciertos (95,0%) en `1×4` y `1×2`.
- Modos de inferencia configurables: `idm_v4_a10` (IDM completo de 4 etapas), `idm_v0_a10` (sin imaginar vídeo), `idm_v4_a4` (4 de vídeo + 4 de acción).
- Tensor-parallel multi-chip con all-reduce sobre fabric (`1×2` y `1×4`).
- Codificación/decodificación de vídeo con VAE causal 3D (13×224×448).
- No se documentan capacidades de texto, tool calling, agentes conversacionales ni multilingüismo.

## Casos de uso

- Manipulación robótica en bucle cerrado con LIBERO-Spatial: el paquete ejecuta políticas entrenadas en LIBERO directamente sobre QuietBox 2 con 95% de éxito y latencia de 202 ms por paso, adecuado para evaluar políticas antes de llevarlas a un robot físico.
- Despliegue edge en hardware Tenstorrent: permite ejecutar un WAM de 5B en `1×4` p300x2 con 2,35 GiB de DRAM por chip, útil en entornos donde no hay GPU CUDA disponible.
- Investigación en world-action models: los modos `idm_v0_a10` y `idm_v4_a4` permiten ablacionar cuánto aporta la imaginación de vídeo frente a la predicción directa de acción con latencias de 128–171 ms.
- Benchmarking de fabric multi-chip: las métricas de all-reduce (330,46 GB/s agregado, 25,28 ms de VAE, 52,72 ms de ActionExpert) sirven para validar optimizaciones de comunicación en Blackhole antes de portarlas a otros modelos.
- Sistemas de control con restricción de memoria: la reducción de 7,14 GiB a 2,35 GiB de DRAM por chip hace viable el modelo en configuraciones donde un chip individual no puede alojarlo.
- Integración en pipelines de robótica existentes mediante el puerto `tt-lerobot` (clonado de repositorio y ejecución de `eval_libero` con `--tp-size`), útil para equipos que quieran comparar resultados LIBERO frente a su baseline en GPU.

## Benchmarks y rendimiento

| Benchmark (`11×10` tensix) | 1 chip | 2 chips (`1×2`) | 4 chips (`1×4` p300x2) | Speedup vs 1c |
|---|---|---|---|---|
| `idm_v4_a10` (IDM 4 etapas) | 276,90 ms | 213,32 ms | 202,30 ms | 1,37× |
| `idm_v0_a10` (sin imaginar vídeo) | 165,66 ms | 133,08 ms | 128,12 ms | 1,29× |
| `idm_v4_a4` (4 vídeo + 4 acción) | 245,23 ms | 180,50 ms | 170,73 ms | 1,44× |
| VAE causal 3D (13×224×448) | 40,7 ms | 25,16 ms | 25,28 ms | 1,61× |
| DRAM por chip | 7,14 GiB | 3,88 GiB | 2,35 GiB | 3,04× menos |

| Demo bucle cerrado LIBERO-Spatial | Éxito | Latencia dispositivo / E2E (`v4_a10`) | DRAM/chip | Paridad PCC |
|---|---|---|---|---|
| 4 chips (`1×4` p300x2) | 19/20 (95,0%) | 202,38 ms / 210,97 ms | 2,35 GiB (2,52 GB) | 0,999979 |
| 2 chips (`1×2` p300c) | 19/20 (95,0%) | 214,06 ms / 220,65 ms | 3,88 GiB (4,17 GB) | 0,999972 |

## Requisitos de hardware

- Hardware objetivo Tenstorrent Blackhole: `1×2` p300c (2 chips) o `1×4` p300x2 (QuietBox 2, 4 chips). No es compatible con GPU NVIDIA/AMD ni con CPUs genéricas.
- DRAM requerida por chip: 2,35 GiB en `1×4`; 3,88 GiB en `1×2`; 7,14 GiB con un solo chip.
- Memoria interna de kernel: anillos RISC ELF de 79,3 a 119,1 KiB (límite 128 KiB por core).
- Generación de malla: requiere `TT_MESH_GRAPH_DESC_PATH=$TT_METAL_HOME/tt-train/configs/mgd/bh_1_4_line_ring.textproto` y `TT_VISIBLE_DEVICES=0,1,2,3`.
- Opciones de despliegue: el paquete `tt-lerobot` con el módulo `tt_lerobot.megakernel.longwam_tp.eval_libero`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este hardware).
- Latencia: 202,38 ms por paso (`1×4`) y 214,06 ms (`1×2`) en `v4_a10`; 210,97 ms E2E en `1×4`. El throughput no se indica numéricamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Hardware | Contexto | Rendimiento LIBERO-Spatial | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| changh95/longwam-base-p300x2 | 5B (base) | `1×4` p300x2 / `1×2` p300c | no disponible | 19/20 (95%) en bucle cerrado; 202,38 ms | Apache 2.0 | Hugging Face + GitHub `tt-lerobot` |
| changh95/longwam-base-p150 | 5B (base) | 1 chip Blackhole p150 | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot | 5B | no documentado en esta ficha | no disponible | referencia de pesos; PCC 0,999979 frente al port | no disponible en esta ficha | Hugging Face |

Otras alternativas de world-action models para LIBERO no se detallan en la información proporcionada; no disponible su comparativa directa.

## Limitaciones y advertencias

- El repositorio pesa 0,0 GB: la ficha no contiene los pesos, solo el paquete de kernels y demos; los pesos deben obtenerse de Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot.
- Depende íntegramente de Tenstorrent Blackhole, tt-metal y tt-train; no hay portabilidad documentada a GPU.
- El repo tiene 0 descargas y 0 likes y se creó el 26 de diciembre de 2026: es un artefacto muy reciente y sin validación comunitaria amplia.
- El éxito del 95% se mide solo sobre LIBERO-Spatial con 2 episodios por tarea; no hay datos de generalización a otros benchmarks (LIBERO-Object, LIBERO-Goal, robótica real).
- No hay información sobre sesgos, alucinación (en el sentido de predicción errónea de acciones) ni idiomas; el uso es robótico y cerrado.
- La licencia Apache 2.0 permite uso comercial, pero la licencia del modelo base y del dataset LIBERO debe verificarse por separado (no disponible en esta ficha).
- La paridad PCC (0,999979 / 0,999972) frente al modelo base es muy alta, pero no certifica equivalencia funcional en todos los escenarios; conviene validar en la tarea objetivo antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/longwam-base-p300x2
- Modelo base (weights): https://huggingface.co/Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot
- Sibling de un chip: https://huggingface.co/changh95/longwam-base-p150
- Repositorio del port: https://github.com/changh95/tt-lerobot
- Demo 4 chips: https://huggingface.co/changh95/longwam-base-p300x2/resolve/main/demo/longwam_tp4_libero_spatial.mp4
- Demo 2 chips: https://huggingface.co/changh95/longwam-base-p300x2/resolve/main/demo/tp2/longwam_tp2_libero_spatial.mp4
- Documentación de rendimiento y serving: `PERF_MULTICHIP.md` y `SERVING.md` en el repositorio `tt-lerobot`
