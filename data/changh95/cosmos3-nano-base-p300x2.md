# changh95/cosmos3-nano-base-p300x2

## Resumen

`changh95/cosmos3-nano-base-p300x2` es un paquete de megakernel en Tensor-Parallel persistente para chips Blackhole de Tenstorrent, desarrollado por el usuario changh95, que permite ejecutar el modelo World Action Model NVIDIA Cosmos3-Nano (16,45B parametros, arquitectura MoT) en configuraciones multi-chip de 2 y 4 chips (`1×2` p300c y `1×4` p300x2 QuietBox 2). El repositorio de Hugging Face contiene principalmente el codigo de kernel y la documentacion de rendimiento, no los pesos, que se referencian directamente al modelo base de NVIDIA.

El problema que resuelve es la ejecucion eficiente de un modelo de 16,45B parametros para robótica (World Action Model) sobre hardware Tenstorrent Blackhole, mediante un AllReduce Zero-DRAM L1-to-L1 sobre Blackhole Fabric y un megakernel persistente que reparte el modelo entre chips con Parallelismo de Tensores. En la demo de LIBERO-Spatial alcanza 20/20 (100,0%) con 4 chips, frente a 19/20 (95,0%) con 1 y 2 chips, con una latencia end-to-end de 390,12 ms (1,84x mas rapido que con 1 chip).

Es relevante ahora porque demuestra escalado real de un WAM de NVIDIA sobre silicio de inferencia no-GPU con red Fabric Ethernet, reduciendo la huella de DRAM por chip de ~15,7 GB (1 chip) a 5,00 GB (4 chips) y ofreciendo una ruta practica de despliegue en QuietBox 2 para politicas robóticas de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoT (Mixture-of-Transformers) World Action Model; megakernel persistente Tensor-Parallel sobre Tenstorrent Blackhole |
| Parametros totales | 16,45B (modelo base NVIDIA Cosmos3-Nano) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp8 (paquetes de 4 tiles, 4.352 B); no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | openmdw1.1-license (etiqueta `license: other` en Hugging Face) |
| Formato de pesos | no disponible (el repo no incluye pesos; se apunta a `nvidia/Cosmos3-Nano` y a `lerobot/Cosmos3-Nano-Policy-LIBERO`) |

## Arquitectura y entrenamiento

El modelo base es Cosmos3-Nano de NVIDIA, un World Action Model de 16,45B parametros con arquitectura MoT (Mixture-of-Transformers). El port de changh95 no reentrena el modelo sino que implementa un megakernel persistente Tensor-Parallel para chips Blackhole, con cinco anillos RISC ELF (`C3N_VAE_ENC` 60,03 KiB, `C3N_PREFIX_TP4` 76,48 KiB y `C3N_GEN_DENOISE_TP4` 91,50 KiB, todos por debajo de 128 KiB). El nodo se compone de tres etapas: codificador VAE, prefijo y desruido generativo de 30 pasos.

La innovacion tecnica clave es el AllReduce Zero-DRAM L1-to-L1 sobre Blackhole Fabric, implementado en `code/tt_lerobot/megakernel/fabric_tp/` (digest `b0098676ad66fd1a`). En `1×2` p300c (FABRIC_1D, 2 enlaces Ethernet bidireccionales) mide 116,63 GB/s bidireccionales con 27,8-40,5 µs por AllReduce y 0,0 de diferencia en 50 trazas. En `1×4` p300x2 (FABRIC_2D_TORUS_X, topologia `bh_1_4_line_ring.textproto`, 8 enlaces Ethernet bidireccionales) alcanza 330,46 GB/s agregados en el cable Ethernet, con 77,1-114,2 µs por AllReduce y 0,0 de diferencia en 50 trazas. Se maneja la DRAM asimetrica del QuietBox 2 (`east_x = [6, 6, 5, 6]`) con LUT `PairMap` por chip y coalescing de paquetes bfp8 de 4.352 B (4 tiles). El digest del codigo fuente del kernel es `68a094ec89402037`. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Modelo World Action Model (WAM) para robótica: genera acciones y predicciones visuales a partir de observaciones en tareas manipulativas tipo LIBERO.
- Codificacion VAE en dispositivo (`C3N_VAE_ENC`) para procesar entradas visuales.
- Generacion de prefijo (`C3N_PREFIX_TP4`) y desruido iterativo en N pasos (`C3N_GEN_DENOISE_TP4`, hasta 30 pasos configurables).
- Ejecucion en bucle cerrado (closed-loop) sobre entornos robóticos; validado en LIBERO-Spatial.
- Inferencia paralela en Tensor-Parallel sobre 2 y 4 chips Blackhole con AllReduce sobre Fabric sin DRAM.
- Soporte de modo "cached" de generacion (reutiliza el prefijo para reducir latencia: 382,92 ms frente a 393,69 ms en el preset N=30, 4 chips).
- Capacidades multilingues, tool calling, agentes o vision general: no disponibles en la informacion proporcionada (el modelo base no expone estas especificaciones aqui).

## Casos de uso

- **Control robótico en bucle cerrado para manipulacion en LIBERO**: el modelo ya se evalua en LIBERO-Spatial obteniendo 20/20 (100,0%) con 4 chips y 19/20 (95,0%) con 1 y 2 chips, lo que lo hace adecuado para politicas que necesitan precision alta en tareas de manipulacion.
- **Despliegue en QuietBox 2 con 4 chips silicio Tenstorrent**: para escenarios con restricciones de memoria, el escalado reduce la DRAM por chip a 5,00 GB (4,65 GiB) y alcanza 390,12 ms end-to-end, encajando en plataformas embebidas con silicio no-GPU.
- **Generacion de planes de accion con prefijo reutilizado**: el modo cached baja el tiempo de generacion a 16,94 ms en N=1 y 130,56 ms en N=10 (4 chips), util para bucle de control a alta frecuencia cuando solo cambia la observacion y se conserva el prefijo.
- **Prototipado de WAM en Tensor-Parallel sobre Blackhole**: como paquete reutilizable (`fabric_tp` AllReduce), sirve como base para portar otros modelos MoT o WAM a bajas latencias multi-chip sin pasar por NVIDIA/GPU.
- **Evaluacion reproducida en LIBERO-Spatial**: el comando de quickstart (`python -m tt_lerobot.megakernel.cosmos3_nano_tp.eval_libero --tp-size 4`) permite reproducir el resultado 20/20 y medir latencia, util en comparativas de fabricantes.
- **Punto de partida para politicas robóticas de laboratorio con presupuesto reducido**: la combinacion de `lerobot/Cosmos3-Nano-Policy-LIBERO` como checkpoint demo y hardware p300x2 ofrece una plataforma completa de inferencia sin depender de GPUs de gran formato.
- **Investigacion en redes de interconexion para AllReduce sin DRAM**: los datos de 330,46 GB/s en 8 enlaces Ethernet y 0,0 de diferencia en 50 trazas sirven como referencia para disenar colectivos L1-to-L1 en topologias toroidales.

## Benchmarks y rendimiento

Los datos publicados en la model card son de rendimiento de inferencia y de la demo LIBERO-Spatial. No se publican benchmarks de precision tipo MMLU, HumanEval o GSM8K en la informacion proporcionada.

| Metrica (4 chips `1×4` p300x2) | Valor |
|---|---|
| LIBERO-Spatial episodios | 20/20 (100,0%) |
| Latencia device mediana | 386,96 ms |
| Latencia E2E | 390,12 ms |
| Act-norm PCC | 0,999842 |
| Video PCC | 0,999728 |
| Determinismo (`det`) | 0,0 |
| DRAM por chip | 5,00 GB (4,65 GiB) |

| Benchmark (11×10 tensix) | 1-Chip (`1×1`) | 2-Chip (`1×2`) | 4-Chip (`1×4` p300x2) | Speedup vs 1c |
|---|---|---|---|---|
| `p192, N=30` Full (VAE + Prefix + 30 steps) | 717,04 ms | 476,16 ms | 393,69 ms (12,64 ms/step) | 1,82x |
| `p192, N=30` Cached (gen only) | 695,78 ms | 462,89 ms | 382,92 ms | 1,82x |
| `p192, N=10` Full / Cached | 255,45 / 235,03 ms | 170,42 / 156,74 ms | 141,27 / 130,56 ms | 1,81x |
| `p192, N=1` Full / Cached | 36,4 / 22,9 ms | 32,92 / 19,65 ms | 27,34 / 16,94 ms | 1,33x |
| DRAM / Chip | ~15,7 GB (14,8 GiB) | 8,65 GB (8,06 GiB) | 5,00 GB (4,65 GiB) | 3,14x menos |
| 20-Ep LIBERO-Spatial | 19/20 (95,0%) | 19/20 (95,0%) | 20/20 (100,0%) | — |

| Red Fabric AllReduce | Configuracion | Ancho de banda | Latencia por AllReduce | Determinismo |
|---|---|---|---|---|
| `1×2` p300c (FABRIC_1D) | 2 enlaces ETH bidir | 116,63 GB/s bidir | 27,8-40,5 µs | 0,0 diff x 50 trazas |
| `1×4` p300x2 (FABRIC_2D_TORUS_X) | 8 enlaces ETH bidir | 330,46 GB/s agregado | 77,1-114,2 µs | 0,0 diff x 50 trazas |

## Requisitos de hardware

- **Plataforma destino**: silicio Tenstorrent Blackhole. Compatible con `1×2` p300c y `1×4` p300x2 QuietBox 2 (en este segundo caso con DRAM asimetrica `east_x = [6, 6, 5, 6]`).
- **VRAM/DRAM por chip**: ~15,7 GB (14,8 GiB) en 1 chip, 8,65 GB (8,06 GiB) en 2 chips, 5,00 GB (4,65 GiB) en 4 chips; el AllReduce L1-to-L1 no usa DRAM.
- **GPU**: no aplica; este port esta disenado para chips Blackhole y no se describen requisitos de GPU NVIDIA/AMD en la informacion proporcionada.
- **Memoria de kernel**: ELF RISC por debajo de 128 KiB (`C3N_VAE_ENC` 60,03 KiB, `C3N_PREFIX_TP4` 76,48 KiB, `C3N_GEN_DENOISE_TP4` 91,50 KiB), lo que permite cargar el megakernel en L1 sin salir a DRAM.
- **Opciones de despliegue**: paquete `tt-lerobot` sobre `tt-metal`/`ttnn` con `TT_VISIBLE_DEVICES` y la topologia `bh_1_4_line_ring.textproto`; no se mencionan vLLM, llama.cpp, Ollama o TGI (no aplican a Blackhole en esta informacion).
- **Latencia y throughput**: 390,12 ms E2E en LIBERO-Spatial con 4 chips; 393,69 ms en `p192, N=30` Full (12,64 ms/step); AllReduce de hasta 330,46 GB/s en 1×4 y 116,63 GB/s en 1×2.
- **Reproduccion**: `TT_MESH_GRAPH_DESC_PATH=$TT_METAL_HOME/tt-train/configs/mgd/bh_1_4_line_ring.textproto` y `--tp-size 4` en el script `eval_libero`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `changh95/cosmos3-nano-base-p300x2` (este) | 16,45B (base Cosmos3-Nano) | no disponible | LIBERO-Spatial 20/20; 390,12 ms E2E en 1×4 | openmdw1.1-license | Hugging Face (repo de 0,0 GB, sin pesos) |
| `changh95/cosmos3-nano-base-p150` | 16,45B (base Cosmos3-Nano) | no disponible | 1-chip: LIBERO-Spatial 19/20; ~716-717 ms E2E | openmdw1.1-license (presumible) | Hugging Face (single-chip sibling) |
| `changh95/cosmos3-nano-base-p300c` (impl. 2 chips) | 16,45B (base Cosmos3-Nano) | no disponible | LIBERO-Spatial 19/20; 473,72 ms E2E | openmdw1.1-license | Hugging Face (referenciado como variante) |
| `nvidia/Cosmos3-Nano` (modelo base) | 16,45B | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El repositorio pesa 0,0 GB: no contiene los pesos; hay que descargar `nvidia/Cosmos3-Nano` o `lerobot/Cosmos3-Nano-Policy-LIBERO` por separado.
- Los resultados de LIBERO-Spatial son la unica evaluacion publicada; no hay benchmarks generales de razonamiento, codigo ni idioma que permitan extrapolar capacidades fuera de robótica.
- Requiere silicio Tenstorrent Blackhole y la pila `tt-metal`/`ttnn`; no es desplegable en GPU estandar (vLLM, llama.cpp, Ollama) segun la informacion disponible.
- La licencia `openmdw1.1-license` (etiqueta `license: other`) impone condiciones especificas de Model Open Data/Model Works; conviene revisar los terminos antes de uso comercial o redistribucion.
- El port gestiona la DRAM asimetrica del QuietBox 2 mediante LUT `PairMap`; no se describe compatibilidad con otras topologias o generaciones de chip.
- El determinismo (`det = 0.0`) y las PCC cercanas a 1,0 (0,999842/0,999728) corresponden a la demo publicada; no se especifica tolerancia en condiciones reales de laboratorio.
- No hay informacion sobre sesgos, riesgos de alucinacion o limitaciones multilingues del modelo base en la informacion proporcionada; son advertencias no evaluadas.
- Las cifras de rendimiento corresponden a presets `p192` (VAE + Prefix + 30 steps) en 11×10 tensix; extrapolar a otras resoluciones o configuraciones no esta respaldado por los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/cosmos3-nano-base-p300x2
- Modelo base NVIDIA Cosmos3-Nano: https://huggingface.co/nvidia/Cosmos3-Nano
- Checkpoint demo LIBERO: https://huggingface.co/lerobot/Cosmos3-Nano-Policy-LIBERO
- Hemanos single-chip (p150): https://huggingface.co/changh95/cosmos3-nano-base-p150
- Port `tt-lerobot` en GitHub: https://github.com/changh95/tt-lerobot
- Tabla de rendimiento multi-chip (`PERF_MULTICHIP.md`): ruta relativa en el repositorio, `PERF_MULTICHIP.md`
- Demo LIBERO-Spatial (video): https://huggingface.co/changh95/cosmos3-nano-base-p300x2/resolve/main/demo/cosmos3_nano_tp4_libero_spatial.mp4
- Poster de la demo: https://huggingface.co/changh95/cosmos3-nano-base-p300x2/resolve/main/demo/cosmos3_nano_tp4_libero_spatial_poster.png
- Codigo `fabric_tp` (digest `b0098676ad66fd1a`): `code/tt_lerobot/megakernel/fabric_tp/` en el repo `tt-lerobot`
- Topologia `bh_1_4_line_ring.textproto`: `$TT_METAL_HOME/tt-train/configs/mgd/bh_1_4_line_ring.textproto`
