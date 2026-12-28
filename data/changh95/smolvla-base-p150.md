# changh95/smolvla-base-p150

## Resumen

`smolvla-base-p150` es un paquete de megakernel persistente y modular para ejecutar el modelo de vision-lenguaje-accion (VLA) SmolVLA sobre el acelerador Tenstorrent Blackhole, concretamente en las variantes `p150` y QuietBox 2 `p300c` con una rejilla Tensix escalable de 11×10. Lo desarrolla el usuario `changh95` como port del modelo base `lerobot/smolvla_base` al stack `ttnn`/`tt-metal`, empaquetando tres etapas persistentes de `ttnn.generic_op` que se reproducen desde trazas Metal selladas.

El problema que resuelve es la latencia de control en bucle cerrado para manipulacion robotica: el paquete consolida vision (SigLIP-768 de 12 capas), prefijo linguistico (SmolVLM2 Llama de 16 capas) y el expert de acciones (16 capas, profundidad 4) en un unico grafo persistente que evita recapturas entre pasos. Los tiempos declarados por el autor van de 10,6 a 15,4 ms por ciclo, equivalentes a 65-95 Hz de control en bucle cerrado sobre un solo chip Blackhole.

Es relevante ahora porque demuestra inferencia VLA de baja latencia fuera de GPU convencional, con paridad numerica frente a FP32 (PCC superior a 0,9997 en los cinco simuladores evaluados) y sin necesidad de recompilar kernels entre inferencias. El modelo no publica pesos propios en el repositorio: el tamano del repo es 0,0 GB y los pesos se descargan en tiempo de ejecucion desde `lerobot/smolvla_base`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA modular con tres etapas persistentes: vision SigLIP-768 (12 capas), prefijo SmolVLM2 Llama (16 capas, H=960, H_Q=15, H_KV=5, HD=64) y Action Expert de 16 capas con flow matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de robotica, no de texto generativo) |
| Tipos de cuantizacion | bfp8 en 8 bancos para vision y prefijo; bfp8 y trazas Metal selladas en el expert; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible en el repo (0,0 GB); pesos descargados en runtime desde `lerobot/smolvla_base` |

## Arquitectura y entrenamiento

La arquitectura es un VLA basado en SmolVLA con tres etapas encadenadas ejecutadas como megakernel persistente sobre Tenstorrent Blackhole. La etapa `SMOL_VISION` procesa dos camaras a 512×512 con un SigLIP-768 de 12 capas, atencion FlashAttn bloqueada en filas (`ROW_MOP`) con 8 bancos `bfp8`, pixel-shuffle 4×4 y conector lineal, en 5,49 ms para dos camaras. La etapa `SMOL_PREFIX` realiza la proyeccion de estado y el embedding linguistico en dispositivo y ejecuta el SmolVLM2 Llama de 16 capas en 1,81 ms. La etapa `SMOL_EXPERT` ejecuta el Action Expert de 16 capas con profundidad continua 4 y `trid` sin barreras globales, en 4,18 ms para N=10, con un buffer DRAM `ctrl_buf` de 64 B que permite N=1..16 sin recaptura.

El entrenamiento subyacente corresponde al modelo base `lerobot/smolvla_base` y a los checkpoints especificos por simulador citados en las demos (`lerobot/smolvla_robotwin`, `lerobot/smolvla_robocasa`, `lerobot/smolvla_metaworld`, `AleksanderWojsz/smolvla_aloha_sim`, `lerobot/smolvla_libero`). No se documentan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es la persistencia de trazas Metal selladas con digest de kernel `e94fccfeb5081e42`, que elimina la recaptura entre pasos de control y sostiene el rendimiento de 65-95 Hz.

## Capacidades

- Generacion de acciones motoras para manipulacion robotica en bucle cerrado a partir de observaciones visuales y estado del robot.
- Procesamiento de vision multi-camara: hasta dos camaras en la etapa de vision y tres camaras en el escenario RoboCasa365.
- Fusion de instrucciones en lenguaje natural con observaciones visuales mediante el prefijo SmolVLM2 Llama.
- Control bimanual y de un solo brazo, segun el checkpoint y el simulador.
- Ejecucion de politicas con flow matching para el Action Expert.
- Compatibilidad con cinco simuladores distintos: SAPIEN 3 (RoboTwin 2.0), MuJoCo EGL (RoboCasa365, Meta-World MT50, ALOHA Sim, LIBERO-Spatial).
- Soporte de lotes de acciones N=1..16 sin recaptura de kernel gracias al buffer `ctrl_buf`.
- No se documentan capacidades de tool calling, agentes multi-paso, generacion de texto libre ni multilingueismo.

## Casos de uso

- Manipulacion bimanual en simulacion RoboTwin 2.0: el paquete ejecuta tareas de doble brazo AgileX a 15,37 ms por ciclo (58,4× frente a CPU), adecuado para evaluar politicas bimanuales con requisitos de control por debajo de 20 ms.
- Cocina fotorealista en RoboCasa365: con tres camaras y 15,40 ms (64,9 Hz), sirve para prototipar tareas de apertura y cierre de electrodomesticos en MuJoCo antes de trasladar la politica a hardware.
- Evaluacion de politicas en Meta-World MT50: a 10,58 ms (94,6 Hz) permite barrer diez tareas iconicas con latencia compatible con bucles de control de 100 Hz.
- Transferencia bimanual en ALOHA Sim: a 10,57 ms (94,6 Hz) con 4/4 transferencias correctas, util para validar politicas de coordinacion entre dos brazos ViperX.
- Benchmark de navegacion y colocacion en LIBERO-Spatial: 18/20 aciertos con mediana de 11,75 ms en dispositivo y 15,09 ms extremo a extremo, adecuado como referencia reproducible de evaluacion VLA.
- Despliegue en hardware Tenstorrent Blackhole p150 o QuietBox 2 p300c: el megakernel persistente permite integrar el modelo en un controlador embebido sin GPU, con rejilla Tensix 11×10 escalable.
- Comparacion de paridad numerica frente a FP32: los PCC superiores a 0,9997 en los cinco simuladores permiten usar el paquete como referencia de validacion de portes a `ttnn`/`tt-metal`.

## Benchmarks y rendimiento

Resultados declarados por el autor en bucle cerrado sobre un chip Blackhole (rejilla 11×10):

| Benchmark | Simulador | Checkpoint | Tasa de exito | Latencia en dispositivo | Paridad PCC vs FP32 |
|---|---|---|---|---|---|
| RoboTwin 2.0 (8 tareas bimanuales) | SAPIEN 3 | `lerobot/smolvla_robotwin` | 13/16 (81,3%) | 15,37 ms (58,4× CPU) | 0,999961 |
| RoboCasa365 (10 tareas de cocina) | MuJoCo EGL | `lerobot/smolvla_robocasa` | 6/20 (30,0%) | 15,40 ms (64,9 Hz) | 0,999938 |
| Meta-World MT50 (10 tareas) | MuJoCo EGL | `lerobot/smolvla_metaworld` | 12/20 (60,0%) | 10,58 ms (94,6 Hz) | 0,999758 |
| ALOHA Sim (TransferCube bimanual) | MuJoCo EGL | `AleksanderWojsz/smolvla_aloha_sim` | 4/30 | 10,57 ms (94,6 Hz) | 0,999952 |
| LIBERO-Spatial (10 tareas × 2 episodios) | MuJoCo EGL | `lerobot/smolvla_libero` | 18/20 (90,0%) | 11,75 ms (15,09 ms E2E) | 0,9999+ |

Latencia de replay por preset (2 camaras, Tensix):

| Preset | Mediana de replay | p10 | p90 |
|---|---|---|---|
| `c2_l32_s64_n1` | 7,80 ms | 7,72 ms | 8,30 ms |

Desglose por etapa declarado: `SMOL_VISION` 5,49 ms (2 camaras), `SMOL_PREFIX` 1,81 ms, `SMOL_EXPERT` 4,18 ms con N=10 y 307,8 GB/s de ancho de banda DRAM.

## Requisitos de hardware

- VRAM estimada: no aplica; el paquete esta disenado para Tenstorrent Blackhole, no para GPU con VRAM convencional.
- GPU recomendadas: no disponible; el hardware objetivo es Blackhole `p150` o QuietBox 2 `p300c` con rejilla Tensix 11×10.
- Cabe en GPU de consumo: no disponible; no se documenta soporte para RTX 4090, A100 ni H100.
- Opciones de despliegue: stack `ttnn`/`tt-metal` con megakernel persistente de tres etapas `ttnn.generic_op` y trazas Metal selladas; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,6-15,4 ms por ciclo, 65-95 Hz en bucle cerrado, 307,8 GB/s en la etapa del expert, 7,80 ms de mediana en el preset `c2_l32_s64_n1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `smolvla-base-p150` | no disponible | no disponible | 81,3% RoboTwin 2.0, 90,0% LIBERO-Spatial, 60,0% Meta-World | apache-2.0 | paquete de megakernel para Blackhole; pesos en runtime |
| `lerobot/smolvla_base` | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face, libreria lerobot |
| `lerobot/smolvla_robotwin` | no disponible | no disponible | checkpoint usado en RoboTwin 2.0 | no disponible | Hugging Face |
| `lerobot/smolvla_libero` | no disponible | no disponible | checkpoint usado en LIBERO-Spatial | no disponible | Hugging Face |

No se dispone de datos de parametros, contexto ni licencia de los modelos comparables en la informacion proporcionada; la comparativa se limita a los checkpoints citados por el autor.

## Limitaciones y advertencias

- El repositorio no contiene pesos (0,0 GB); la inferencia depende de descargar `lerobot/smolvla_base` en tiempo de ejecucion, lo que introduce una dependencia de red y de version del modelo base.
- Las tasas de exito son especificas de simulador y checkpoint: RoboCasa365 alcanza solo 30,0% y ALOHA Sim 4/30, por lo que no deben extrapolarse a hardware real.
- El paquete esta acoplado a Tenstorrent Blackhole (`p150`/`p300c`) y al stack `ttnn`/`tt-metal`; no se documenta portabilidad a GPU.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera de los cinco simuladores evaluados.
- La paridad PCC se mide frente a FP32 en los propios simuladores; no hay validacion en robot fisico en la informacion disponible.
- La licencia apache-2.0 se aplica al paquete, pero no se detalla la licencia de los checkpoints de simulador citados.
- El digest de kernel `e94fccfeb5081e42` y las trazas Metal selladas implican que cambios en el stack `tt-metal` pueden invalidar el megakernel.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/smolvla-base-p150
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper: https://arxiv.org/abs/2506.01844
- Port en GitHub: https://github.com/changh95/tt-lerobot
- Demo RoboTwin 2.0: https://huggingface.co/changh95/smolvla-base-p150/resolve/main/demo/robotwin2/smolvla_robotwin2_showcase.mp4
- Demo RoboCasa365: https://huggingface.co/changh95/smolvla-base-p150/resolve/main/demo/robocasa/smolvla_robocasa.mp4
- Demo Meta-World: https://huggingface.co/changh95/smolvla-base-p150/resolve/main/demo/metaworld/smolvla_metaworld_showcase.mp4
- Demo ALOHA Sim: https://huggingface.co/changh95/smolvla-base-p150/resolve/main/demo/aloha_sim/smolvla_alohatransfercube_v0_showcase.mp4
- Demo LIBERO-Spatial: https://huggingface.co/changh95/smolvla-base-p150/resolve/main/demo/smolvla_libero_spatial.mp4
- Manifiesto de demos: https://huggingface.co/changh95/smolvla-base-p150/resolve/main/demo/manifest.json
