# changh95/cosmos3-nano-base-p300x2

## Resumen

`changh95/cosmos3-nano-base-p300x2` es un paquete de despliegue para Tenstorrent Blackhole del modelo NVIDIA Cosmos3-Nano, un World Action Model (WAM) multimodal de 16,45 B parámetros orientado a robótica. El repositorio no redistribuye los pesos originales, sino que apunta a `nvidia/Cosmos3-Nano` y añade un megakernel persistente de tensor-paralelismo sobre fabric Ethernet entre chips, más un contenedor OCI y un servidor HTTP de inferencia.

La propuesta resuelve la inferencia de un modelo de acción robótica de gran tamaño sobre aceleradores Tenstorrent de consumo profesional (QuietBox 2 con 2 o 4 chips Blackhole `p300c`), reduciendo la memoria DRAM por chip de 14,8 GiB con un chip a 4,65 GiB con cuatro chips mediante AllReduce L1-a-L1 sin DRAM. En la demo cerrada de MuJoCo LIBERO-Spatial alcanza 20/20 (100 %) de éxito en la configuración de 4 chips con 386,96 ms de latencia por paso.

El paquete está licenciado bajo OpenMDW 1.1 y su relevancia actual radica en que demuestra tensor-paralelismo multi-chip funcional sobre la pila `tt-metal`/`ttnn` con paridad numérica (PCC 0,9998) frente a la referencia de un chip, algo poco habitual en ecosistemas de aceleradores alternativos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoT (Mixture-of-Transformers) World Action Model; megakernel persistente con tensor-paralelismo sobre fabric Ethernet Blackhole |
| Parámetros totales | 16,45 B (modelo base `nvidia/Cosmos3-Nano`) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `bfp8` (tile-pair coalescing de 4.352 B en el AllReduce); no se documentan otras |
| Idiomas soportados | no disponible (modelo orientado a visión-acción robótica, no a texto) |
| Licencia | OpenMDW 1.1 (`openmdw1.1-license`) |
| Formato de pesos | pesos no incluidos en el repo (puntero a `nvidia/Cosmos3-Nano`); paquete en contenedor OCI y código Python |

## Arquitectura y entrenamiento

Cosmos3-Nano es un World Action Model de 16,45 B parámetros con arquitectura Mixture-of-Transformers (MoT), que procesa observaciones visuales y produce acciones para políticas robóticas. El paquete de `changh95` no reentrena el modelo: añade un megakernel persistente con kernel ELF de 5 anillos RISC (60,0 / 76,5 / 91,5 KiB, todos por debajo de 128 KiB) y un AllReduce sobre fabric Ethernet entre chips Blackhole que opera directamente entre memorias L1, sin pasar por DRAM.

La implementación soporta dos topologías: `1×2` (`p300c`, `FABRIC_1D` con 2 enlaces Ethernet bidireccionales, 116,63 GB/s bidireccionales, 27,8–40,5 µs por AllReduce) y `1×4` (`p300x2`, `FABRIC_2D_TORUS_X` con 8 enlaces, 330,46 GB/s agregados, 77,1–114,2 µs por AllReduce, con segmentos asimétricos `east_x = [6, 6, 5, 6]`). La verificación numérica reporta 0,0 de diferencia en 50 trazas frente a la referencia y paridad PCC de 0,999842 con 4 chips.

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales en bucle cerrado (política de control tipo VLA/WAM).
- Razonamiento visuo-motor para tareas de manipulación del benchmark LIBERO-Spatial.
- Servidor de inferencia HTTP con endpoints `/health`, `/info` y `/predict`.
- Ejecución multi-chip con tensor-paralelismo transparente (`TT_TP_SIZE=2` o `4`) y captura de trazas Metal.
- Soporte de caché de prefijo y generación cacheada (modo `Cached` con latencias inferiores al modo `Full`).
- Integración con `tt-model-manager` para descarga de pesos desde Hugging Face Hub.
- Compatibilidad con el ecosistema LeRobot a través del port `tt-lerobot`.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modalidades de audio o texto conversacional.

## Casos de uso

- Control de robots manipuladores en simulación MuJoCo: el paquete ejecuta rollouts cerrados de LIBERO-Spatial con 10 pasos de difusión a 141,27 ms en modo completo y 130,56 ms en modo cacheado con 4 chips, adecuado para bucles de control de decenas de hercios en simulación.
- Evaluación de políticas robóticas en laboratorio: el servidor HTTP `/predict` permite conectar un entorno simulado o un brazo real a un endpoint remoto sin recompilar el megakernel.
- Investigación en tensor-paralelismo sobre aceleradores Tenstorrent: el código `fabric_tp` y las métricas de AllReduce (116,63 y 330,46 GB/s) sirven de referencia reproducible para estudiar comunicación colectiva entre chips Blackhole.
- Prototipado de políticas VLA en entornos de bajo presupuesto de memoria: con 4,65 GiB de DRAM por chip en la configuración de 4 chips, el modelo cabe en QuietBox 2 sin servidores GPU dedicados.
- Integración en pipelines de robótica con LeRobot: el port `tt-lerobot` permite sustituir el backend de inferencia manteniendo la interfaz de política de LeRobot.
- Benchmarking de latencia de inferencia multi-chip: las tablas de `p192` con N=1, 10 y 30 pasos permiten medir escalado (1,33× a 1,82× frente a un chip) y comparar topologías `1×2` y `1×4`.
- Servicio de inferencia contenerizado en entornos aislados: la imagen OCI `tt-model/cosmos3-nano-base-p300x2:73093e431224` se despliega con `docker run` montando los dispositivos `/dev/tenstorrent/0..3`, útil para reproducibilidad en laboratorio.

## Benchmarks y rendimiento

| Benchmark (`11×10` tensix) | 1 chip | 2 chips (`1×2`) | 4 chips (`1×4`) | Aceleración vs 1 chip |
|---|---|---|---|---|
| `p192, N=30` completo (VAE + prefijo + 30 pasos) | 717,04 ms | 476,16 ms | 393,69 ms (12,64 ms/paso) | 1,82× |
| `p192, N=30` cacheado (solo generación) | 695,78 ms | 462,89 ms | 382,92 ms | 1,82× |
| `p192, N=10` completo / cacheado | 255,45 / 235,03 ms | 170,42 / 156,74 ms | 141,27 / 130,56 ms | 1,81× |
| `p192, N=1` completo / cacheado | 36,4 / 22,9 ms | 32,92 / 19,65 ms | 27,34 / 16,94 ms | 1,33× |
| DRAM por chip | 14,8 GiB | 8,06 GiB | 4,65 GiB | 3,14× menos |

| Topología | Éxito LIBERO-Spatial | Latencia dispositivo / extremo a extremo (N=30) | DRAM por chip | Paridad PCC |
|---|---|---|---|---|
| 4 chips (`1×4`) | 20/20 (100,0 %) | 386,96 ms / 390,12 ms (1,84× vs 1 chip) | 4,65 GiB (5,00 GB) | 0,999842 |
| 2 chips (`1×2`) | 19/20 (95,0 %) | 470,62 ms / 473,72 ms (1,51× vs 1 chip) | 8,06 GiB (8,65 GB) | 0,999+ |

Prueba de humo en silicio Blackhole: arranque en frío más captura de traza Metal en 135,22 s; 137,95 ms de dispositivo y 151,52 ms de RTT HTTP (HTTP 200, digest `68a094ec89402037`).

## Requisitos de hardware

- Hardware específico: QuietBox 2 con chips Tenstorrent Blackhole. Topología mínima documentada: `1×2` (`p300c`, 2 chips); configuración recomendada: `1×4` (`p300x2`, 4 chips).
- Dispositivos expuestos: `/dev/tenstorrent/0` a `/dev/tenstorrent/3` en la configuración de 4 chips.
- Memoria DRAM por chip: 4,65 GiB con 4 chips; 8,06 GiB con 2 chips; 14,8 GiB con 1 chip.
- Hugepages: requiere montaje de `/dev/hugepages-1G`.
- Variables de entorno relevantes: `TT_TP_SIZE` (2 o 4), `TT_VISIBLE_DEVICES`, `TT_MESH_GRAPH_DESC_PATH` (`bh_1_4_line_ring.textproto`), `TT_METAL_PINNED_MEMORY_CACHE_LIMIT_BYTES=0`.
- No es compatible con GPU NVIDIA/AMD ni con GPU de consumo del tipo RTX 4090: el paquete está escrito contra `tt-metal`/`ttnn` y dispositivos Blackhole.
- Opciones de despliegue: imagen OCI (`tt-model/cosmos3-nano-base-p300x2:73093e431224`), `tt-model serve`, o servidor Python/FastAPI con Uvicorn (`tt_lerobot.megakernel.cosmos3_nano_tp.server:app`).
- Latencia: 393,69 ms para `p192, N=30` en 4 chips (12,64 ms por paso); throughput no expresado en tokens/s porque el modelo no genera texto.

## Comparativa con modelos similares

| Modelo / paquete | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `changh95/cosmos3-nano-base-p300x2` (4 chips) | 16,45 B | no disponible | LIBERO-Spatial 20/20; 393,69 ms en `p192, N=30`; 4,65 GiB DRAM/chip | OpenMDW 1.1 | Hugging Face (0 descargas, 0 likes) |
| `changh95/cosmos3-nano-base-p300x2` (2 chips) | 16,45 B | no disponible | LIBERO-Spatial 19/20; 476,16 ms en `p192, N=30`; 8,06 GiB DRAM/chip | OpenMDW 1.1 | Hugging Face |
| `changh95/cosmos3-nano-base-p150` (un chip) | 16,45 B | no disponible | 717,04 ms en `p192, N=30`; 14,8 GiB DRAM | OpenMDW 1.1 | Hugging Face |
| `nvidia/Cosmos3-Nano` (modelo base) | 16,45 B | no disponible | No se reportan benchmarks en la información disponible | no disponible | Hugging Face |
| `lerobot/Cosmos3-Nano-Policy-LIBERO` | no disponible | no disponible | Política LIBERO de referencia usada en las demos | no disponible | Hugging Face |

## Limitaciones y advertencias

- La información disponible no describe sesgos del modelo; no se han publicado evaluaciones al respecto en la model card.
- Riesgo de alucinación en el sentido habitual (generación de texto) no aplica directamente, pero el modelo produce acciones; errores de política en entornos fuera de LIBERO-Spatial no están medidos.
- El paquete está acoplado exclusivamente a Tenstorrent Blackhole y a `tt-metal`/`ttnn`; no funciona sobre GPU convencional.
- El repositorio solo contiene 1,0 GB de artefactos (contenedor y código); las decenas de gigabytes de pesos `nvidia/Cosmos3-Nano` (`16,45 B`) no están aquí: es necesario descargarlos aparte y verificar su licencia original.
- La licencia OpenMDW 1.1 puede imponer condiciones de uso; conviene revisar el texto completo antes de un despliegue comercial. No se documentan restricciones específicas en la model card.
- El mapeo de dispositivos asume `/dev/tenstorrent/0..3`; el despliegue requiere aislamiento de dispositivos e IPC host, y es sensible al montaje de hugepages de 1 GiB.
- El rendimiento reportado corresponde a `11×10` tensix y a entradas `p192`; otras resoluciones o tamaños de lote no están medidos.
- El repo tiene 0 descargas y 0 likes y fue creado el 2026-12-26, por lo que la validación de la comunidad es todavía inexistente.
- No se documentan los datos de entrenamiento, la composición del dataset ni si se aplicó RLHF/DPO: es una laguna relevante para evaluar riesgos de comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/cosmos3-nano-base-p300x2
- Modelo base (pesos): https://huggingface.co/nvidia/Cosmos3-Nano
- Demo de política LIBERO: https://huggingface.co/lerobot/Cosmos3-Nano-Policy-LIBERO
- Variante de un chip: https://huggingface.co/changh95/cosmos3-nano-base-p150
- Port de código: https://github.com/changh95/tt-lerobot
- Vídeo demo 4 chips: https://huggingface.co/changh95/cosmos3-nano-base-p300x2/resolve/main/demo/cosmos3_nano_tp4_libero_spatial.mp4
- Vídeo demo 2 chips: https://huggingface.co/changh95/cosmos3-nano-base-p300x2/resolve/main/demo/tp2/cosmos3_nano_tp2_libero_spatial.mp4
- Resultado de la prueba de humo: https://huggingface.co/changh95/cosmos3-nano-base-p300x2/blob/main/smoke_result.json
- Manifiesto del kernel: https://huggingface.co/changh95/cosmos3-nano-base-p300x2/blob/main/tt_kernel_manifest.json
