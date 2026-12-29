# changh95/cosmos3-nano-base-p300x2

## Resumen

`cosmos3-nano-base-p300x2` es un paquete de inferencia multi-chip desarrollado por el usuario changh95 sobre el modelo NVIDIA Cosmos3-Nano, un World Action Model (WAM) de arquitectura Mixture-of-Transformers (MoT) con 16,45B de parámetros orientado a robótica y generación de acciones. Este repositorio no redistribuye pesos: contiene un megakernel tensorial-paralelo persistente (tensor-parallel) para acelerar hardware Tenstorrent Blackhole en configuraciones de 1×2 (QuietBox p300c) y 1×4 (QuietBox 2 p300x2), con una Reducción AllReduce L1-a-L1 sin tránsito por DRAM sobre el Blackhole Fabric.

El paquete resuelve un problema muy concreto: desplegar Cosmos3-Nano en clústeres Tenstorrent con escalado multi-chip de baja latencia, reduciendo la memoria DRAM por chip de 14,8 GiB (un chip) a 4,65 GiB (cuatro chips) y mejorando la latencia de un ciclo completo de inferencia con 30 pasos de 717,04 ms a 393,69 ms (1,82× de speedup). Es relevante para investigadores interesados en alternativas no NVIDIA para modelos de acción robótica, en particular evaluando el paradigma QuietBox 2 frente a GPUs convencionales.

El listado de Hugging Face está marcado como pipeline `robotics`, con etiquetas de Blackhole, p300c, p300x2, tensor-parallel, fabric, ttnn, tt-metal, megakernel, WAM, cosmos3-nano y libero. El tamaño del repositorio figurado en la información disponible es de 0,0 GB, coherente con que solo se distribuye código, kernels y demos y no los pesos del modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT), World Action Model (WAM) sobre Cosmos3-Nano |
| Parametros totales | 16,45B (modelo base NVIDIA Cosmos3-Nano) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el megakernel emplea tiles `bfp8` en el AllReduce entre chips |
| Idiomas soportados | no disponible |
| Licencia | openmdw1.1-license (`license: other`) |
| Formato de pesos | no disponible; el repo no distribuye pesos y apunta a `nvidia/Cosmos3-Nano` |

## Arquitectura y entrenamiento

El modelo subyacente es Cosmos3-Nano, un World Action Model (WAM) de 16,45B de parámetros con arquitectura Mixture-of-Transformers (MoT), tal como lo describe la model card. Este repositorio no incluye información sobre los datos de entrenamiento del modelo base, ni el número de tokens, ni la composición del dataset, ni si se aplicó RLHF o DPO. Tampoco se documenta el mecanismo de atención ni si el modelo combina capas densas con MoE. Toda la información de entrenamiento del modelo original queda fuera del ámbito de esta ficha técnica.

La contribución técnica del repositorio es el megakernel tensor-paralelo persistente sobre el hardware Tenstorrent Blackhole. Se describe una operación AllReduce L1-a-L1 Zero-DRAM sobre el Blackhole Fabric (módulo `code/tt_lerobot/megakernel/fabric_tp/`, con digest `b0098676ad66fd1a`) que en topología `1×2` (`FABRIC_1D`, dos enlaces Ethernet bidireccionales) alcanza 116,63 GB/s bidireccionales con 27,8–40,5 µs por AllReduce y 0,0 de diferencia en 50 trazas. En topología `1×4` (`FABRIC_2D_TORUS_X`, topología `bh_1_4_line_ring.textproto`, ocho enlaces Ethernet bidireccionales) alcanza 330,46 GB/s de ancho de banda agregado en línea con 77,1–114,2 µs por AllReduce, con fusión (coalescing) de pares de tiles `bfp8` de 4.352 B sobre la asimetría `east_x = [6, 6, 5, 6]`. El kernel fuente tiene digest `68a094ec89402037` con anillos RISC ELF de 5 núcleos que ocupan 60,0 / 76,5 / 91,5 KiB, todos por debajo de los 128 KiB de límite.

## Capacidades

- Generación de planes de acción robóticos (World Action Model) para tareas de manipulación: los demos cerrados en MuJoCo LIBERO-Spatial alcanzan 20/20 y 19/20 episodios correctos con topologías de 4 y 2 chips respectivamente.
- Ejecución cerrada (closed-loop) de políticas robóticas: la demo integra percepción, planificación y acción en un bucle continuo sobre escenarios LIBERO-Spatial.
- Inferencia con pasos de difusión o muestreo iterativo: se documentan latencias para N=1, N=10 y N=30 pasos de generación, lo que evidencia inferencia iterativa con 30 pasos.
- Procesamiento por lotes por chip: cada chip Blackhole trabaja con una rejilla `11×10` de `tensix` para el particionado tensorial del modelo.
- Generación de código de soporte: el repositorio `changh95/tt-lerobot` implementa el megakernel y la capa de evaluación, orientado a extender el runtime a otras arquitecturas.
- Capacidades de visión y texto del modelo base Cosmos3-Nano: la model card no detalla tareas concretas más allá de las demos de política robótica.
- No se documenta soporte de tool calling, function calling, agentes, multilingüismo, thinking mode, audio ni visión genérica en la información proporcionada.

## Casos de uso

- Evaluación de políticas robóticas en LIBERO: el paquete incluye el script `tt_lerobot.megakernel.cosmos3_nano_tp.eval_libero` con `--episodes-per-task` para reproducir los resultados 20/20 y 19/20, útil para validar el runtime antes de integrarlo en producción.
- Investigación en hardware alternativo a GPU: investigadores que comparan el rendimiento de Cosmic3-Nano en QuietBox 2 frente a NVIDIA H100/A100 pueden usar estas métricas (393,69 ms full, 382,92 ms cacheado para N=30) como referencia medida.
- Despliegue escalado de políticas multi-robot: la reducción de DRAM por chip (4,65 GiB en 4 chips frente a 14,8 GiB en 1) permite ejecutar varios agentes o modelos por clúster con menor huella de memoria.
- Prototipado de aplicaciones de manipulación robótica: el demo cerrado sobre MuJoCo LIBERO-Spatial sirve como base para integrar el modelo en entornos con observaciones visuales y comandos de tarea.
- Benchmarking de operaciones colectivas en fabric: el AllReduce L1-a-L1 con 330,46 GB/s y 0,0 de diferencia en 50 trazas permite validar la fiabilidad numérica del tensor-parallel en clusters Blackhole.
- Investigación en megakernels persistentes: los anillos RISC ELF de 5 núcleos y 60–91,5 KiB ofrecen un caso de estudio para diseñar kernels de bajo nivel en Tenstorrent tt-metal.
- Integración en pipelines de robótica sim-to-real: el port a `tt-lerobot` sirve como capa de compatibilidad LeRobot-style, de modo que un investigador puede pivotar entre GPUs y QuietBox sin reescribir la lógica de política.
- Educación e infraestructura de referencia: los scripts de quickstart con `TT_VISIBLE_DEVICES` y `TT_MESH_GRAPH_DESC_PATH` documentan la configuración de malla para 1×2 y 1×4, útiles para replicar topologías en nuevos despliegues.

## Benchmarks y rendimiento

| Benchmark (`11×10` `tensix`) | 1-Chip (`1×1`) | 2-Chip (`1×2` p300c) | 4-Chip (`1×4` p300x2) | Speedup vs 1c |
| :--- | :---: | :---: | :---: | :---: |
| `p192, N=30` Full (VAE + Prefix + 30 steps) | 717,04 ms | 476,16 ms | 393,69 ms (12,64 ms/step) | 1,82× |
| `p192, N=30` Cached (`gen` only) | 695,78 ms | 462,89 ms | 382,92 ms | 1,82× |
| `p192, N=10` Full / Cached | 255,45 / 235,03 ms | 170,42 / 156,74 ms | 141,27 / 130,56 ms | 1,81× |
| `p192, N=1` Full / Cached | 36,4 / 22,9 ms | 32,92 / 19,65 ms | 27,34 / 16,94 ms | 1,33× |
| DRAM / Chip | 14,8 GiB | 8,06 GiB | 4,65 GiB | 3,14× menos |

| Topología | Tasa de éxito LIBERO-Spatial | Latencia dispositivo / E2E (N=30) | DRAM / Chip | Paridad PCC |
| :--- | :---: | :---: | :---: | :---: |
| 4-Chip (1×4 p300x2) | 20/20 (100,0%) | 386,96 ms / 390,12 ms (1,84× vs 1c) | 4,65 GiB (5,00 GB) | 0,999842 |
| 2-Chip (1×2 p300c) | 19/20 (95,0%) | 470,62 ms / 473,72 ms (1,51× vs 1c) | 8,06 GiB (8,65 GB) | 0,999+ |

Métricas de fabric AllReduce: 116,63 GB/s bidireccional en 1×2 con 27,8–40,5 µs por operación; 330,46 GB/s agregados en 1×4 con 77,1–114,2 µs por operación; 0,0 de diferencia en 50 trazas por topología. No se han publicado resultados adicionales de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada por chip: 14,8 GiB en 1×1; 8,06 GiB en 1×2; 4,65 GiB (5,00 GB) en 1×4.
- Hardware objetivo: Tenstorrent Blackhole `p300c` (QuietBox 1×2) y `p300x2` (QuietBox 2 1×4), con rejilla `tensix` de 11×10 y anillos de 5 RISC ELF que ocupan 60,0–91,5 KiB (por debajo del límite de 128 KiB por núcleo).
- No es un modelo de GPU convencional: la información disponible no reporta requisitos ni compatibilidad con A100, H100, RTX 4090 u otras GPUs. El despliegue es específico de Tenstorrent tt-metal.
- Interconexión: fabric Ethernet sobre Blackhole, con 2 enlaces bidireccionales en 1×2 y 8 enlaces bidireccionales en 1×4. El topología de malla se configura con `TT_MESH_GRAPH_DESC_PATH=$TT_METAL_HOME/tt-train/configs/mgd/bh_1_4_line_ring.textproto`.
- Opciones de despliegue documentadas: ejecución directa con Python vía `python -m tt_lerobot.megakernel.cosmos3_nano_tp.eval_libero` y las guías `PERF_MULTICHIP.md` y `SERVING.md` del repo `changh95/tt-lerobot`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput conocidos: 393,69 ms full y 382,92 ms cacheado para N=30 en 4 chips; 476,16 ms y 462,89 ms en 2 chips; 12,64 ms/paso en 4 chips. El throughput en inferencia multi-cliente no se reporta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
| :--- | :---: | :---: | :--- | :--- | :--- |
| `changh95/cosmos3-nano-base-p300x2` (4-chip) | 16,45B | no disponible | LIBERO-Spatial 20/20; 393,69 ms full N=30 | openmdw1.1-license | Hugging Face |
| `changh95/cosmos3-nano-base-p150` (single-chip) | 16,45B | no disponible | 717,04 ms full N=30 en 1 chip | openmdw1.1-license | Hugging Face |
| `lerobot/Cosmos3-Nano-Policy-LIBERO` (policy) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `nvidia/Cosmos3-Nano` (base) | 16,45B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de otros modelos comparables en la misma categoría (WAM robóticos sobre hardware Tenstorrent) en la información proporcionada; el resto de alternativas se reduce a variantes del propio Cosmos3-Nano o distribuciones del mismo modelo base.

## Limitaciones y advertencias

- Este repositorio no distribuye pesos: el tamaño reportado es de 0,0 GB y los pesos residen en `nvidia/Cosmos3-Nano`; cualquier uso en producción depende de descargar los pesos del modelo base y respetar su licencia.
- Dependencia de hardware específico: el megakernel está calibrado para Tenstorrent Blackhole con topologías `FABRIC_1D` y `FABRIC_2D_TORUS_X` (QuietBox p300c y p300x2); no hay documentación de portabilidad a GPU u otros aceleradores.
- La topología 1×4 requiere asimetría `east_x = [6, 6, 5, 6]` y fusión de tiles `bfp8` de 4.352 B; una configuración incorrecta del `TT_MESH_GRAPH_DESC_PATH` impide obtener los 330,46 GB/s documentados.
- La tasa de éxito del demo cae del 100,0% (4 chips) al 95,0% (2 chips); la generalización fuera de LIBERO-Spatial no se documenta.
- No se ha publicado información de sesgos, idiomas, longitudes de contexto, seguridad o alucinación del modelo base en esta información; no puede asumirse su comportamiento en producción fuera de los escenarios LIBERO.
- El AllReduce es Zero-DRAM pero requiere anillos RISC ELF que deben cumplir el límite de 128 KiB por núcleo; ampliaciones del kernel que superen ese límite están fuera del diseño documentado.
- La licencia `openmdw1.1-license` se clasifica como `license: other`; conviene revisar su texto antes de uso comercial, especialmente por la condición de que el usuario final obtenga los pesos de NVIDIA por separado.
- El repositorio tiene 0 descargas y 0 likes en la fecha de los datos, por lo que no existen señales de adopción ni soporte de la comunidad que reduzcan el riesgo de integración.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/changh95/cosmos3-nano-base-p300x2
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Demo de política LIBERO: https://huggingface.co/lerobot/Cosmos3-Nano-Policy-LIBERO
- Hermano single-chip: https://huggingface.co/changh95/cosmos3-nano-base-p150
- Port y código: https://github.com/changh95/tt-lerobot
- Demo 4-chip: https://huggingface.co/changh95/cosmos3-nano-base-p300x2/resolve/main/demo/cosmos3_nano_tp4_libero_spatial.mp4
- Demo 2-chip: https://huggingface.co/changh95/cosmos3-nano-base-p300x2/resolve/main/demo/tp2/cosmos3_nano_tp2_libero_spatial.mp4
- Detalles de demo: https://huggingface.co/changh95/cosmos3-nano-base-p300x2/blob/main/demo/README.md
- Manifest de demo: https://huggingface.co/changh95/cosmos3-nano-base-p300x2/blob/main/demo/manifest.json
