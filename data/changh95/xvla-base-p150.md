# changh95/xvla-base-p150

## Resumen

`xvla-base-p150` es un paquete de ejecución para Tenstorrent Blackhole del modelo X-VLA (`lerobot/xvla-base`), un modelo de visión-lenguaje-acción (VLA) orientado a robótica. Lo publica el usuario `changh95` como port del modelo original de LeRobot, con un megakernel persistente de tres etapas que ejecuta el 100 % del pipeline en el dispositivo: visión (Florence-2 DaViT), prefijo BART y bucle de acciones por flow-matching.

El modelo subyacente tiene 0,88 B de parámetros y combina un codificador visual DaViT de Florence-2, un encoder BART de 12 capas y un `SoftPromptedTransformer` de 24 capas que genera acciones mediante integración de Euler. La particularidad de este repositorio no es el modelo en sí, sino su portabilidad a hardware Tenstorrent: en lugar de pesos para GPU, distribuye kernels compilados (`ttnn`/`tt-metal`), una imagen OCI y un servidor HTTP compatible con el pipeline `robotics` de Hugging Face.

Es relevante porque demuestra inferencia VLA en tiempo real sobre silicio no-GPU: 63,62 ms por paso en SimplerEnv Bridge WidowX con éxito del 60,0 % (12/20) y 79,84 ms en LIBERO-Spatial con éxito del 100 % (20/20), todo en un único chip Blackhole `11×10`. El repositorio ocupa 12,8 GB y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM/VLA híbrida: Florence-2 DaViT (visión) + BART encoder (12 capas) + `SoftPromptedTransformer` (24 capas) con flow-matching y pasos de Euler; port como megakernel persistente de 3 etapas `ttnn.generic_op` |
| Parametros totales | 0,88 B (según model card: Florence-2 DaViT + BART + 24L SoftPromptedTransformer) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (buckets de prompt compilados de 32, 50 y 64 tokens) |
| Tipos de cuantizacion | `bfp8` (bancos de 8 bits en la etapa de visión); el resto de precisión interna no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (se distribuyen kernels compilados, manifiesto de kernel e imagen OCI; los pesos se descargan de `lerobot/xvla-base`) |

## Arquitectura y entrenamiento

El pipeline de inferencia se divide en tres etapas persistentes ejecutadas íntegramente en el chip Blackhole: `XVLA_VISION` ejecuta un DaViT de Florence-2 de cuatro etapas (`56→28→14→7`) con convolution depthwise 3×3 y downsamplers `s2` implementados con desplazamiento asociativo en FPU, atención de ventana y canal en una sola pasada, y ocho bancos `bfp8`, más un `MultiModalProjector`; su coste medido es de 28,91 ms. `XVLA_PREFIX` ejecuta un encoder BART de 12 capas post-LN sin barreras, con `vlm_proj`, `aux_visual_proj` y `pos_emb` fusionados, en 1,22 ms. `XVLA_ACTION_LOOP` ejecuta el `SoftPromptedTransformer` de 24 capas con `N=1..16` pasos de Euler controlados en tiempo de ejecución mediante un `ctrl_buf` de 256 B en DRAM, sin recaptura de trazas; a `N=10` cuesta 49,53 ms.

Los parámetros de compilación incluyen `worker_grid` (`11×10` en modo `tensix` o `12×10` en `eth`), `num_cameras` (1..4), `num_views` (`num_cameras..4`) y `prompt_buckets` `(32, 50, 64)`. En tiempo de ejecución se pueden cambiar `num_steps` (1..16) y `domain_id` (0..29, dominio de embodiment). El kernel tiene digest `aefe824828e8982c`, con anillos ELF de 5 RISC de 61,5 / 52,1 / 77,5 KiB (por debajo de 128 KiB).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO al modelo base `lerobot/xvla-base`. Los checkpoints de demostración son `lerobot/xvla-widowx` (SimplerEnv Bridge WidowX) y `lerobot/xvla-libero` (LIBERO-Spatial).

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales y un prompt de tarea (pipeline `robotics`, no generación de texto libre).
- Percepción visual multi-cámara y multi-vista: `num_cameras` de 1 a 4 y `num_views` hasta 4.
- Control por flow-matching con integración de Euler configurable entre 1 y 16 pasos.
- Condicionamiento por dominio de embodiment (`domain_id` de 0 a 29) para adaptarse a distintos robots y entornos.
- Prompts de tarea con `prompt_buckets` de 32, 50 y 64 tokens.
- Ejecución 100 % en dispositivo sobre Tenstorrent Blackhole, con servidor HTTP local (`/health`, `/info`) y contenedor OCI.
- No dispone de tool calling, función de agentes, modo de razonamiento extendido ni capacidades de audio según la información disponible.

## Casos de uso

- Manipulación robótica real con brazos WidowX: el modelo genera acciones de forma continua a 63,62 ms por paso en dispositivo, lo que permite bucles de control cerrados a frecuencia de decenas de hercios sin depender de GPU.
- Evaluación en simulador SimplerEnv (SAPIEN 2.2): se usa como política cerrada en tareas de la mesa `bridge_table_1_v1` (cuchara sobre toalla, zanahoria sobre plato, apilado de cubos), con 12/15 de éxito en esas tres tareas.
- Benchmark de manipulación LIBERO-Spatial: 20/20 en 10 tareas con dos episodios cada una, útil como línea base reproducible para comparar políticas VLA sobre hardware Tenstorrent.
- Integración en entornos de laboratorio con QuietBox 2 / `p300c`: la imagen OCI `tt-model/xvla-base-p150:aeefd575a2cb` permite levantar el servicio con `docker run` sobre `/dev/tenstorrent/0`, sin instalar drivers de GPU.
- Servicio de inferencia local de bajo consumo: el servidor HTTP expone `/health` e `/info` y se gestiona con `tt-model serve changh95/xvla-base-p150`, adecuado para despliegues en borde con cache local de pesos.
- Investigación en portabilidad de modelos VLA: los parámetros de compilación (`prompt_buckets`, `num_views`, `worker_grid`) permiten caracterizar el compromiso entre latencia y configuración de entrada, con medianas trazadas de 34,46 ms (`l32_n1`) a 79,67 ms (`l64_n10`).

## Benchmarks y rendimiento

| Benchmark | Modo | Checkpoint | Tasa de éxito | Latencia dispositivo / E2E | Paridad PCC (vs FP32) |
|---|---|---|---|---|---|
| SimplerEnv Bridge WidowX (SAPIEN 2.2) | Sim cerrado | `lerobot/xvla-widowx` | 12/20 (60,0 %) · `table_1`: 12/15 (80,0 %) | 63,62 ms / 69,08 ms | 0,999950 |
| LIBERO-Spatial (MuJoCo, 10 tareas × 2 episodios) | Sim cerrado | `lerobot/xvla-libero` | 20/20 (100,0 %); IC Wilson 95 % [83,9 %, 100,0 %] | 79,84 ms / 82,76 ms | 0,999990 |

Medianas de replay por preset en un chip Blackhole `11×10`:

| Preset (`c2_v4`, `tensix`) | Mediana | p10 | p90 |
|---|---|---|---|
| `c2_v4_l32_n1` | 34,46 ms | 34,43 ms | 34,49 ms |
| `c2_v4_l50_n1` | 35,10 ms | 35,09 ms | 35,13 ms |
| `c2_v4_l64_n1` | 35,11 ms | 35,08 ms | 35,13 ms |
| `c2_v4_l32_n5` | 52,63 ms | 52,60 ms | 52,67 ms |
| `c2_v4_l50_n5` | 54,92 ms | 54,89 ms | 54,94 ms |
| `c2_v4_l32_n10` | 75,37 ms | 75,35 ms | 75,40 ms |
| `c2_v4_l50_n10` | 79,67 ms | 79,63 ms | 79,71 ms |
| `c2_v4_l64_n10` | 79,67 ms | 79,65 ms | 79,70 ms |

Prueba de humo en silicio Blackhole: arranque en frío más tres trazas de Metal en 20,36 s; 75,93 ms en dispositivo (79,23 ms en servidor) a `N=10` y 34,24 ms en dispositivo (37,02 ms en servidor) a `N=1`.

## Requisitos de hardware

- Inferencia exclusivamente sobre Tenstorrent Blackhole: chip `p150` o QuietBox 2 (`p300c`), con rejilla `11×10` en modo `tensix` o `12×10` en modo `eth`.
- VRAM de GPU: no aplica; el modelo se ejecuta en memoria del dispositivo Tenstorrent. Tamaño del repositorio con kernels, contenedor y pesos: 12,8 GB.
- No cabe en GPU de consumo: no hay soporte CUDA, ROCm ni Metal documentado en este repositorio.
- Despliegue mediante contenedor OCI `tt-model/xvla-base-p150:aeefd575a2cb`, que requiere exponer `/dev/tenstorrent/0`, montar `/dev/hugepages-1G` y usar `--ipc host`; variables relevantes `TT_METAL_PINNED_MEMORY_CACHE_LIMIT_BYTES=0`, `PI05_DISPATCH=tensix` y `HF_MODEL`.
- Alternativa gestionada: `tt-model serve changh95/xvla-base-p150` con descarga automática de pesos al cache local de Hugging Face.
- Latencia medida por paso: entre 34,46 y 79,67 ms según buckets de prompt y número de pasos de Euler; E2E HTTP añade del orden de 3 a 5 ms.
- La model card no documenta vLLM, llama.cpp, Ollama ni TGI como opciones de despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `xvla-base-p150` (este) | 0,88 B | no disponible (buckets de 32/50/64) | 60,0 % SimplerEnv Bridge WidowX; 100 % LIBERO-Spatial | Apache-2.0 | Contenedor OCI y kernels para Tenstorrent Blackhole |
| `lerobot/xvla-base` | 0,88 B | no disponible | no disponible en esta información | no disponible en esta información | Pesos de referencia en Hugging Face |
| `lerobot/xvla-widowx` | no disponible | no disponible | 12/20 (60,0 %) en SimplerEnv Bridge WidowX | no disponible en esta información | Checkpoint de demostración |
| `lerobot/xvla-libero` | no disponible | no disponible | 20/20 (100,0 %) en LIBERO-Spatial | no disponible en esta información | Checkpoint de demostración |

No se dispone de datos de otros modelos VLA (por ejemplo, familias π0 o RT-2) en la información proporcionada, por lo que no se incluye comparación adicional.

## Limitaciones y advertencias

- El modelo está especializado en generación de acciones robóticas: no es un modelo de chat ni de generación de texto general.
- Los resultados de éxito provienen de simuladores (SAPIEN 2.2 y MuJoCo) con 20 episodios por benchmark; la varianza estadística es alta, especialmente en SimplerEnv (60,0 % con IC amplio).
- Dependencia total de hardware Tenstorrent Blackhole: no hay ruta de ejecución en CUDA, ROCm ni CPU descrita, lo que restringe la portabilidad y la evaluación fuera de ese silicio.
- Uso de `bfp8` en la etapa visual: la cuantización a 8 bits puede degradar precisión fuera de las condiciones de los benchmarks; la paridad medida es PCC 0,999950–0,999990 pero solo cubre los ecosistemas evaluados.
- `domain_id` y `num_cameras`/`num_views` están limitados a 0..29 y 1..4 respectivamente; configuraciones de robot fuera de esos rangos requieren recompilación.
- Los parámetros compilados (`worker_grid`, `prompt_buckets`, `num_cameras`) no se pueden cambiar en tiempo de ejecución; solo `num_steps` y `domain_id` son dinámicos.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación para este modelo en la información disponible.
- La licencia Apache-2.0 del port cubre el paquete, pero las condiciones del modelo base `lerobot/xvla-base` no se detallan aquí y conviene verificarlas antes de uso comercial.
- Advertencia de despliegue: el contenedor requiere acceso a `/dev/hugepages-1G` y `--ipc host`; sin esos privilegios fallará en entornos restringidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/changh95/xvla-base-p150
- Modelo base: https://huggingface.co/lerobot/xvla-base
- Checkpoint de demostración WidowX: https://huggingface.co/lerobot/xvla-widowx
- Checkpoint de demostración LIBERO: https://huggingface.co/lerobot/xvla-libero
- Paper: https://arxiv.org/abs/2510.10274
- Port en GitHub: https://github.com/changh95/tt-lerobot
- Vídeo de demostración SimplerEnv: https://huggingface.co/changh95/xvla-base-p150/resolve/main/demo/simplerenv/xvla_simplerenv_bridge.mp4
- Vídeo de demostración LIBERO-Spatial: https://huggingface.co/changh95/xvla-base-p150/resolve/main/demo/xvla_libero_spatial.mp4
- Informe de prueba de humo: `smoke_result.json` (en el repositorio)
- Manifiesto de kernel: `tt_kernel_manifest.json` (en el repositorio)
