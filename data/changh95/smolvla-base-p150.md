# changh95/smolvla-base-p150

## Resumen

`changh95/smolvla-base-p150` es un paquete de inferencia (megakernel persistente modular) para el modelo de vision-lenguaje-accion (VLA) SmolVLA de LeRobot, implementado sobre el acelerador Tenstorrent Blackhole (chips `p150` y QuietBox 2 `p300c`). No contiene pesos propios: el repositorio empaqueta programas de dispositivo `ttnn.generic_op` reproducidos desde trazas de Metal y descarga los pesos de `lerobot/smolvla_base` en tiempo de ejecucion.

El paquete divide el pipeline en tres etapas persistentes: vision (SigLIP-768 de 12 capas con pixel-shuffle 4x4 y conector lineal 12288→960), prefijo (SmolVLM2 Llama de 16 capas con H=960, H_Q=15, H_KV=5, HD=64, SwiGLU y RoPE 10000) y experto de accion (16 capas alternando self-attention causal y cross-attention, H=720→736, con proyeccion de estado y pasos Euler en runtime). La relevancia actual es que demuestra inferencia VLA de baja latencia (16-30 ms por paso de politica) fuera de GPUs NVIDIA, sobre hardware Tenstorrent, con evaluacion cerrada en LIBERO-Spatial.

El modelo base SmolVLA es un VLA compacto de flow-matching orientado a robotica manipulativa, publicado en arXiv:2506.01844 y pensado para despliegue en robots de bajo coste. Esta ficha describe el paquete de despliegue Blackhole y el modelo SmolVLA subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) con backbone SigLIP-768 + SmolVLM2 Llama + Action Expert; inferencia sobre megakernel Tenstorrent Blackhole (`ttnn.generic_op`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (buckets de prompt: 32, 64, 128 tokens) |
| Tipos de cuantizacion | bfp8 (arenas bank-striped), HiFi2/HiFi3 (fidelidad de matmul y atencion) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (pesos descargados en runtime desde `lerobot/smolvla_base`; no se empaquetan en el repo) |

## Arquitectura y entrenamiento

El paquete implementa tres etapas persistentes en un megakernel Blackhole. La etapa `SMOL_VISION` ejecuta SigLIP-768 de 12 capas sobre 512x512 (1024 patches), con FlashAttention multicast 1D por fila/columna y GELU-tanh de Horner, seguida de un pixel-shuffle 4x4 a nivel de tile (64 tokens por camara) y un conector lineal 12288→960. La etapa `SMOL_PREFIX` realiza la proyeccion de embeddings de lenguaje (escalado sqrt(960)), la proyeccion de estado y 16 capas de SmolVLM2 Llama (H=960, H_Q=15, H_KV=5, HD=64, SwiGLU, RoPE con base 10 000), con preproyeccion K/V de cross-attention en capas impares hacia 16 caches K/V. La etapa `SMOL_EXPERT` fusiona `action_in_proj` y `action_time_mlp` y ejecuta 16 capas alternas de self-attention causal (pares) y cross-attention (impares) del Action Expert (H=720→736), con residual permanente en L1 fusionado de 5 operaciones por capa, multicast de paquete unico por hub-gather y `N` pasos Euler en runtime (1..16).

Los parametros compilados en la traza incluyen `worker_grid` (11x10 tensix o 12x10 eth), `num_cameras` (1..3, por defecto 2), `prompt_bucket` ({32, 64, 128}), `action_row_bucket` ({32, 64}), `mm_fidelity` y `att_fidelity` (HiFi2/HiFi3). Los parametros de runtime son `num_steps` (1..16, por defecto 10), `dt` (por defecto -0.1), `prompt_bucket`, imagenes RGB, prompt, estado (float[<=32]) y `seed`. El modelo base SmolVLA se entrena con flow-matching (segun el tag `flow-matching` y el articulo arXiv:2506.01844); la model card no detalla el dataset de entrenamiento, el numero de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generacion de acciones roboticas a partir de observaciones visuales (hasta 3 camaras RGB), instruccion en lenguaje natural y vector de estado.
- Politica de control de bucle cerrado para manipulacion (evaluada en LIBERO-Spatial).
- Procesamiento de vision con SigLIP-768 y pixel-shuffle a nivel de tile.
- Razonamiento de prefijo mediante SmolVLM2 Llama de 16 capas.
- Control de pasos de integracion Euler en runtime (`num_steps` 1..16, `dt` configurable) para equilibrar latencia y calidad.
- Multiples presets de prompt bucket (32, 64, 128 tokens) seleccionables por peticion sin recompilar.
- Soporte de bucle cerrado con latencia de politica mediana de ~28,7 ms en 1 chip Blackhole.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni thinking mode; el modelo es especifico de robotica.

## Casos de uso

- Manipulacion robotica en bucle cerrado: el modelo recibe imagenes RGB (hasta 3 camaras), una instruccion y el estado del robot, y devuelve acciones; su latencia de ~28,7 ms por paso permite control reactivo en tareas de pick-and-place, como demuestra la evaluacion en LIBERO-Spatial (17/20, 85,0%).
- Despliegue en hardware Tenstorrent: el megakernel persistente sobre Blackhole `p150`/`p300c` evita depender de GPUs NVIDIA y ofrece latencias estables (p10-p90 de ~16,06-16,17 ms en el preset `c2_l32_s64_n1`), adecuado para robots con restricciones termicas y de consumo.
- Investigacion en VLA sobre aceleradores alternativos: el paquete permite reproducir el pipeline SmolVLA en `tt-metal`/`ttnn` y comparar fidelidades HiFi2/HiFi3 y pasos Euler sin recompilar la traza.
- Servicio HTTP de inferencia robotica: el servidor FastAPI (`code/server/app.py`) expone `/health`, `/info` y `/predict`, integrable en un stack de control de robot que consuma predicciones por red local.
- Evaluacion de políticas en simulacion MuJoCo: con `MUJOCO_GL=egl` y `libero_spatial`, el paquete sirve para validar políticas antes de transferirlas a hardware real.
- Prototipado de tareas con distinto numero de camaras: `num_cameras` configurable (1..3) permite adaptar el mismo binario a estaciones con una, dos o tres camaras.
- Ajuste de compromiso latencia/calidad: los presets con `num_steps` 1, 5 y 10 (16,11 ms, 21,68 ms y 28,63 ms medianos en `c2_l32_s64`) permiten elegir el punto de operacion segun la frecuencia de control del robot.

## Benchmarks y rendimiento

Evaluacion de bucle cerrado en LIBERO-Spatial (MuJoCo, 1 chip Blackhole, rejilla 11x10, pesos `lerobot/smolvla_libero`):

| Metrica | Valor |
|---|---|
| Tasa de exito | 17/20 (85,0%), IC Wilson 95% [64,0%, 94,8%] |
| Latencia mediana de politica | 28,70 ms (p10 28,64 ms, p90 28,76 ms) |
| Llamadas en bucle cerrado | 245 |

Latencia por preset (1 chip Blackhole, rejilla 11x10):

| Preset | Mediana | p10 | p90 |
|---|---:|---:|---:|
| `c2_l32_s64_n1` | 16,11 ms | 16,06 ms | 16,17 ms |
| `c2_l64_s64_n1` | 16,28 ms | 16,23 ms | 16,31 ms |
| `c2_l128_s64_n1` | 16,67 ms | 16,64 ms | 16,71 ms |
| `c2_l32_s64_n5` | 21,68 ms | 21,63 ms | 21,73 ms |
| `c2_l64_s64_n5` | 21,97 ms | 21,93 ms | 22,01 ms |
| `c2_l128_s64_n5` | 22,71 ms | 22,66 ms | 22,78 ms |
| `c2_l32_s64_n10` | 28,63 ms | 28,59 ms | 28,67 ms |
| `c2_l64_s64_n10` | 29,06 ms | 29,01 ms | 29,09 ms |
| `c2_l128_s64_n10` | 30,27 ms | 30,22 ms | 30,32 ms |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole: chip `p150` o QuietBox 2 `p300c`; la evaluacion se realiza en 1 chip con rejilla escalable 11x10 (o 12x10 para eth).
- VRAM: no aplica; el despliegue usa memoria del dispositivo Blackhole, no GPU. No se especifica el consumo de memoria del dispositivo.
- GPU recomendadas: no aplica; el paquete esta compilado para `ttnn`/`tt-metal`, no para CUDA.
- Cabe en GPU consumer: no, el binario es especifico de Blackhole.
- Opciones de despliegue: servidor FastAPI incluido (`code/server/app.py`, puertos `/health`, `/info`, `/predict`) sobre `tt-lerobot`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 16,11-30,27 ms por paso segun preset (`c2_l32_s64_n1` a `c2_l128_s64_n10`); no se reporta throughput agregado.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para contrastar este paquete con alternativas VLA (por ejemplo, pi0, OpenVLA u otros SmolVLA sobre GPU). Los unicos datos disponibles son la tasa de exito en LIBERO-Spatial (85,0%) y las latencias por preset en Blackhole, sin cifras equivalentes de los modelos alternativos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `changh95/smolvla-base-p150` | no disponible | buckets 32/64/128 tokens | LIBERO-Spatial 85,0%; 16-30 ms/paso en Blackhole | apache-2.0 | paquete Blackhole; pesos en `lerobot/smolvla_base` |
| Alternativas VLA | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: depende de la descarga en runtime desde `lerobot/smolvla_base` o `lerobot/smolvla_libero`; sin acceso a Hugging Face Hub no hay inferencia.
- El paquete esta compilado para Tenstorrent Blackhole (`ttnn.generic_op`); no funciona en GPU NVIDIA ni en CPU.
- Los parametros compilados (`worker_grid`, `num_cameras`, `prompt_bucket`, `action_row_bucket`, fidelidades) requieren recompilar la traza si se cambian; solo los parametros de runtime son ajustables sin recompilar.
- La evaluacion de rendimiento se limita a LIBERO-Spatial en simulacion MuJoCo; no hay datos de transferencia a robot real ni de otras tareas.
- La model card no documenta sesgos, riesgos de alucinacion, idiomas soportados ni composicion del dataset de entrenamiento del modelo base.
- La licencia apache-2.0 aplica al paquete; deben verificarse las condiciones de los pesos base (`lerobot/smolvla_base`) y del modelo de evaluacion (`lerobot/smolvla_libero`) antes de uso comercial.
- El digest del kernel (`9676a983657a2a23`) fija la version del binario; cambios en `tt-metal`/`ttnn` pueden romper la compatibilidad.
- La latencia reportada corresponde a 1 chip Blackhole con rejilla 11x10; no se garantiza en configuraciones distintas (por ejemplo, 12x10 eth).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; el modelo es exclusivamente de robotica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/changh95/smolvla-base-p150
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Pesos de evaluacion LIBERO: https://huggingface.co/lerobot/smolvla_libero
- Articulo (arXiv:2506.01844): https://arxiv.org/abs/2506.01844
- Port `tt-lerobot`: https://github.com/changh95/tt-lerobot
- Demo LIBERO-Spatial: https://huggingface.co/changh95/smolvla-base-p150/resolve/main/demo/smolvla_libero_spatial.mp4
- Manifiesto de demo: `demo/manifest.json` y `demo/README.md` (en el repositorio)
- Documentacion de servicio: `SERVING.md` y `PERF_PRESETS.md` (en el repositorio)
