# changh95/pi0-base-p150

## Resumen
`changh95/pi0-base-p150` es un paquete de inferencia (megakernel persistente y contenedor OCI) para el modelo robótico Vision-Language-Action Pi-0 de Physical Intelligence, portado a la arquitectura Blackhole de Tenstorrent (grid Tensix de 11×10, placa p150 y QuietBox 2 p300c). No es un modelo nuevo: reempaqueta los pesos de `lerobot/pi0_base` en un formato ejecutable con `ttnn`/`tt-metal` sobre silicio Tenstorrent.

La pila divide la inferencia en tres etapas persistentes reutilizadas mediante un trace de Metal por cada bucket de prompt: visión (SigLIP-SO400M de 27 capas), prefijo bidireccional (PaliGemma-2B de 18 capas) y experto de flujo (Gemma-300M de 18 capas). El resultado son latencias cerradas de 24-29 ms por paso de control (aproximadamente 35-41 Hz) en un único chip, suficiente para bucles de control robótico en tiempo real.

Su relevancia actual está en que permite ejecutar un VLA multimillonario de parámetros en hardware de bajo consumo energético alternativo a NVIDIA, con demos de bucle cerrado en MuJoCo (ALOHA bimanual y LIBERO-Spatial) y una API HTTP `/predict` lista para integrarse en un stack robótico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA compuesto: SigLIP-SO400M (vision, 27 capas) + PaliGemma-2B (prefill bidireccional, 18 capas) + Gemma-300M (denoiser flow-matching, 18 capas) |
| Parametros totales | No disponible de forma explicita; la model card indica los tamanos parciales (SigLIP-SO400M, PaliGemma-2B, Gemma-300M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (buckets de prompt compilados: 32, 64, 128 y 224 tokens) |
| Tipos de cuantizacion | `bfp8` en las etapas de vision y KV caches; precision de referencia comparada FP32 (parity PCC) |
| Idiomas soportados | No disponible |
| Licencia | `gemma` (licencia Gemma, heredada del modelo base) |
| Formato de pesos | Paquete Tenstorrent (`tt-metal`/`ttnn`) con imagen OCI; pesos de `lerobot/pi0_base` |
| Hardware objetivo | Tenstorrent Blackhole p150 / p300c, grid Tensix 11×10 o 12×10 |
| Tamano del repo | 1.0 GB |

## Arquitectura y entrenamiento
El modelo base Pi-0 (paper arXiv:2410.24164) es un transformer de vision-lenguaje-accion: procesa observaciones de camara (1 a 4 cámaras RGB de 224×224) junto con un prompt de tarea y genera acciones mediante un denoiser de flow-matching (pasos Euler, configurables de 1 a 16, por defecto 10). En este port se separan tres fases en kernels persistentes `ttnn.generic_op`:

- Stage 1 (`VISION`): SigLIP-SO400M de 27 capas más proyector multimodal, con `ROW_MOP`, `trid` de profundidad 4 y FlashAttention por lotes de 2 filas en `bfp8` (5,74 ms).
- Stage 2 (`PREFIX`): prefill bidireccional de PaliGemma-2B de 18 capas que escribe 18 KV caches en `bfp8` en L1 permanente (12,01 ms).
- Stage 3 (`PI0_EXPERT`): denoiser Gemma-300M de 18 capas ejecutado en 9,22-10,06 ms para N=10 pasos, con un ancho de banda sostenido de 330-360 GB/s y un búfer de control DRAM de 64 bytes para cambiar `num_steps` entre 1 y 16 sin recapturar el trace.

Los parámetros compilados son `worker_grid` (11×10 o 12×10), `num_cameras` (1 a 4), `prompt_buckets` (32/64/128/224) y `action_row_bucket` (32/64). La model card no documenta detalles del entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO); esos datos no están disponibles en la información proporcionada.

## Capacidades
- Generación de acciones robóticas de 7 dimensiones (incluye manipulador bimanual) condicionada por imagen y texto.
- Percepción visual multimodal mediante SigLIP-SO400M con 1 a 4 cámaras RGB a 224×224.
- Comprensión de instrucciones en lenguaje natural como prompt de tarea (PaliGemma-2B).
- Control en bucle cerrado con latencia de 24-29 ms por paso, apto para manipulación en tiempo real.
- Denoiser de flow-matching configurable en 1 a 16 pasos Euler sin recaptura de trace.
- Servidor HTTP con endpoints `/health`, `/info` y `/predict`.
- Ejecución en un único chip Tenstorrent Blackhole (p150 o p300c).
- Sin soporte documentado de tool calling, capacidades de agente, audio o razonamiento de texto general.

## Casos de uso
- Manipulación bimanual de laboratorio con ALOHA (ViperX): control a 41 Hz con checkpoint `BrunoM42/pi0_aloha_transfer_cube`, adecuado para tareas de transferencia de objetos con dos brazos donde la latencia por debajo de 30 ms es crítica para el bucle de control.
- Benchmarking de políticas VLA en simulación: despliegue del checkpoint `lerobot/pi0_libero_finetuned_v044` sobre LIBERO-Spatial (85 % de éxito en 17/20 episodios), útil para prototipar antes de pasar a hardware físico.
- Robot de pick-and-place en línea de montaje: con 2 cámaras y prompt de bucket 64, la mediana es de 27,04 ms, lo que permite integrarlo en un lazo de control a 30 Hz sin riesgo de deriva.
- Investigación en hardware alternativo: permite validar infraestructura Tenstorrent frente a GPU NVIDIA con el mismo modelo y checkpoint, midiendo paridad numérica (PCC 0,9995-0,999774).
- Servicio de inferencia robótica en borde: la imagen OCI (arranque en frío y captura de trace en 52,89 s) corre sobre QuietBox 2, apto para despliegues en planta con bajo consumo.
- Integración en simuladores MuJoCo personalizados: la API HTTP `/predict` permite conectar el modelo a entornos Mujoco o robóticos propios sin recompilar el kernel, cambiando simplemente `HF_MODEL`.
- Escalado a 4 cámaras: el rango compilado `num_cameras 1..4` cubre configuraciones de robot con múltiples puntos de vista en una sola plataforma.

## Benchmarks y rendimiento

| Benchmark | Modo | Checkpoint | Éxito | Latencia en dispositivo | Paridad PCC vs FP32 |
|---|---|---|---|---|---|
| ALOHA Sim (TransferCube bimanual) | Bucle cerrado MuJoCo | `BrunoM42/pi0_aloha_transfer_cube` | 8/20 (40,0 %) | 24,38 ms (41,0 Hz); 23,71 ms en trace replay | 0,999774 |
| LIBERO-Spatial (10 tareas × 2 episodios) | Bucle cerrado | `lerobot/pi0_libero_finetuned_v044` | 17/20 (85,0 %); CI Wilson 95 % [64,0 %, 94,8 %] | 28,84 ms (mediana sobre 337 llamadas) | ≥ 0,9995 |

Rendimiento por preset (2 cámaras, grid Tensix, mediana/p10/p90 en ms):

| Preset | Mediana | p10 | p90 |
|---|---|---|---|
| `c2_l32_s32` | 27,03 | 26,99 | 27,07 |
| `c2_l64_s32` | 27,04 | 26,98 | 27,12 |
| `c2_l128_s32` | 27,36 | 27,31 | 27,45 |
| `c2_l224_s32` | 27,93 | 27,85 | 27,99 |
| `c2_l32_s64` | 27,83 | 27,74 | 27,94 |
| `c2_l64_s64` | 27,91 | 27,82 | 27,96 |
| `c2_l128_s64` | 28,32 | 28,19 | 28,45 |
| `c2_l224_s64` | 28,88 | 28,79 | 29,04 |

Smoke test en silicio: arranque en frío y captura de Metal trace en 52,89 s; 32,43 ms en dispositivo con RTT HTTP de 100,65 ms.

## Requisitos de hardware
- Chip Tenstorrent Blackhole: p150 o QuietBox 2 (p300c), grid Tensix de 11×10 (predeterminado) o 12×10 (`eth`).
- No se ejecuta en GPU convencional (NVIDIA/AMD): el paquete está ligado a `tt-metal`/`ttnn` y a Blackhole.
- Memoria: repositorio de pesos de 1,0 GB; requiere `/dev/hugepages-1G` y puede desactivar la caché de memoria fijada de `tt-metal` con `TT_METAL_PINNED_MEMORY_CACHE_LIMIT_BYTES=0`.
- Despliegue mediante contenedor OCI (`tt-model/pi0-base-p150:639f5e8da114`, digest sha256 `639f5e8da114...`) con `docker run --device /dev/tenstorrent/0 --ipc host`, o mediante el servidor Python/FastAPI de `tt-lerobot` (`uvicorn ... tt_lerobot.megakernel.pi0.server.app:app`).
- Arranque de servicio vía `tt-model serve changh95/pi0-base-p150` (descarga pesos de Hugging Face Hub a la caché local).
- Latencia: 27-29 ms por paso con 2 cámaras; 32,43 ms en dispositivos en el smoke test.
- Throughput en el bucle de control: 41,0 Hz en ALOHA; 330-360 GB/s de ancho de banda sostenido en la etapa denoiser.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / buckets | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `changh95/pi0-base-p150` (este) | SigLIP-SO400M + PaliGemma-2B + Gemma-300M | Buckets 32-224 | 85 % LIBERO-Spatial; 40 % ALOHA; 27-29 ms por paso | Gemma | Solo Blackhole p150/p300c |
| `lerobot/pi0_base` | Misma arquitectura | No disponible | Referencia del port (paridad PCC 0,9995+) | Gemma | GPU/CPU vía PyTorch |
| Checkpoints específicos `lerobot/pi0_libero_finetuned_v044` y `BrunoM42/pi0_aloha_transfer_cube` | Misma familia | No disponible | Mismos resultados que aquí (son los pesos evaluados) | Gemma | GPU/CPU |

No están disponibles en la información proporcionada comparativas con otros modelos VLA de la misma categoría (por ejemplo, OpenVLA o pi-0.5) ni cifras oficiales de Pi-0 sobre benchmarks estándar de language/vision fuera del port.

## Limitaciones y advertencias
- No es un modelo de texto general: las capacidades quedan restringidas a generación de acciones VLA condicionadas por imagen y prompt; no hay soporte documentado para chat, código o razonamiento textual.
- La licencia es `gemma`, con las restricciones y condiciones de uso comercial de la familia Gemma; revisar el texto antes de desplegar en productos.
- Depende de infraestructura propietaria (Tenstorrent Blackhole, `tt-metal`, `ttnn`) y del contenedor OCI; no funciona con vLLM, llama.cpp, Ollama ni TGI.
- El tamaño de prompt está fijado por buckets compilados (32, 64, 128, 224); los prompts más largos o irregulares pueden requerir recompilar o recapturar el trace.
- Los parámetros `num_cameras` (1-4) y `worker_grid` (11×10 o 12×10) son compilados, lo que exige compilación previa para cambios. Solo `num_steps` (1-16) es dinámico en tiempo de ejecución.
- Los resultados de éxito (40 % en ALOHA, 85 % en LIBERO) son de simulación MuJoCo en bucle cerrado; el rendimiento en robots físicos y con condiciones de iluminación reales no está documentado.
- Riesgo de alucinación visual y de errores en la planificación motora inherente a los modelos VLA; no hay datos sobre sesgos específicos ni evaluaciones de seguridad.
- El paquete tiene 0 descargas y 0 likes en la fecha de la ficha; no hay comunidad de verificación independiente.
- La paridad numérica frente a FP32 es alta (PCC ≥ 0,9995), pero la cuantización `bfp8` puede degradar tareas con acciones de alta precisión.

## Enlaces
- Hugging Face: https://huggingface.co/changh95/pi0-base-p150
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Paper Pi-0: https://arxiv.org/abs/2410.24164
- Repositorio de portabilidad: https://github.com/changh95/tt-lerobot
- Demo ALOHA Sim: https://huggingface.co/changh95/pi0-base-p150/resolve/main/demo/aloha_sim/pi0_alohatransfercube_v0_showcase.mp4
- Demo LIBERO-Spatial: https://huggingface.co/changh95/pi0-base-p150/resolve/main/demo/pi0_libero_spatial.mp4
- Checkpoint ALOHA: https://huggingface.co/BrunoM42/pi0_aloha_transfer_cube
- Checkpoint LIBERO: https://huggingface.co/lerobot/pi0_libero_finetuned_v044
- Manifiesto de kernel: https://huggingface.co/changh95/pi0-base-p150/resolve/main/tt_kernel_manifest.json
- Resultado del smoke test: https://huggingface.co/changh95/pi0-base-p150/resolve/main/smoke_result.json
