# changh95/longwam-base-p150

## Resumen

`longwam-base-p150` es un paquete de megakernel persistente y modular para el modelo Long-WAM (IDM) de robótica, portado a hardware Tenstorrent Blackhole (`p150` y QuietBox 2 `p300c`) mediante los stacks `ttnn` y `tt-metal`. No es un modelo de pesos en sí: el repositorio contiene los programas de dispositivo compilados (traza Metal) que ejecutan el pipeline de inferencia del modelo base `Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot`, cuyos pesos se descargan de Hugging Face en tiempo de ejecución y nunca se almacenan en este repo.

El pipeline se divide en cuatro etapas persistentes: un encoder VAE 3D causal Wan2.2 (`LW_VAE_ENC`), un prefill on-device de Video DiT de 30 capas (`LW_CLEAN_PREFILL`), un bucle de denoising Euler para imaginar frames futuros (`LW_VIDEO_IMAGINE`) y un bucle de acción con un ActionExpert de 30 capas (`LW_ACTION_LOOP`). Todo el cómputo se ejecuta sobre un único chip Blackhole con una malla escalable de workers `11x10`.

Su relevancia radica en que demuestra inferencia de un world-action model de robótica de extremo a extremo sobre aceleradores Tenstorrent, con latencias de política en torno a 937 ms (mediana) y una tasa de éxito del 90 % en el benchmark cerrado LIBERO-Spatial, lo que lo convierte en una alternativa no-NVIDIA para despliegue de políticas robóticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline modular de megakernels persistentes sobre Tenstorrent Blackhole: VAE 3D causal Wan2.2 + Video DiT de 30 capas + ActionExpert de 30 capas (flow matching) |
| Parámetros totales | No disponible (los pesos residen en el modelo base; el repo pesa 0,0 GB) |
| Parámetros activos | No disponible (no es MoE; el ActionExpert usa `D=1024`, `FFN=4096`) |
| Longitud de contexto | No aplica como contexto de texto: `context_bucket=160` (128 tokens UMT5 de texto + 1 proprio = 129 válidos); 392 tokens de vídeo limpio + 196 tokens futuros + 80 tokens de acción |
| Tipos de cuantización | `bfloat8_b` y `bfloat16` (arenas de 8 bancos); residual fp32 residente en L1 |
| Idiomas soportados | No disponible (el prompt de tarea se codifica con UMT5) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible en este repo; los pesos se descargan en runtime del modelo base en Hugging Face |

## Arquitectura y entrenamiento

El paquete implementa cuatro etapas persistentes compiladas como programas `ttnn.generic_op` reproducidos desde trazas Metal:

- **Stage 1 (`LW_VAE_ENC`)**: encoder VAE 3D causal Wan2.2 con `T=13` (48 ticks de historial a stride 4, dando 4 frames latentes limpios), Conv3d causal `3x3x3`, downsampler temporal `3x1x1` a stride 2, `AvgDown3D`, MidBlock SDPA de 392 tokens y 4 frames, `quant_conv` plegado algebraicamente y `patch_embedding` a 392 tokens. Latencia 476,96 ms, PCC 1,0000.
- **Stage 2 (`LW_CLEAN_PREFILL`)**: encoder de propriocepción on-device (`8->4096`), `text_embedder` de vídeo/acción, prefill K/V de cross-attention de 30 capas y Video DiT Wan2.2-5B causal sobre 4 frames limpios (392 tokens, `M_T=13`, packing de 2 filas sobre `y=0..6`, RoPE 3D con half-split EO, máscara block-causal exacta, FFN.2 `K_t=448`). Latencia 69,37 ms, PCC 0,9993–1,0000.
- **Stage 3 (`LW_VIDEO_IMAGINE`)**: comparte la arena de 4,61 GB del Video DiT de 30 capas; bucle Euler de `imagine_steps` (0–8, por defecto 4) sobre 2 frames latentes futuros (196 tokens, `M_T=7`) más una pasada final de KV cache con `imagine_sigma=0.9` que puebla las ranuras 13–19. Latencia 225,54 ms, PCC 0,9986–0,99999.
- **Stage 4 (`LW_ACTION_LOOP`)**: ActionExpert Long-WAM de 30 capas (`D=1024`, `FFN=4096`, `24h x 128`, `action_horizon=80` → `M_T=3` tiles, residual fp32 `CB_XRES` residente al 100 % en L1, arena L1 unificada de 1088 KB, self-attention mixta de 23 tiles sobre 588 tokens de vídeo + 80 de acción) con `num_steps` (1–16, por defecto 10) pasos Euler vía `CTRL_BUF` de dirección fija. Latencia 165,34 ms con `N=10`, PCC 0,9998.

El entrenamiento no se documenta en esta ficha: el repo es un port de inferencia sobre el modelo base `Long-WAM-LIBERO-IDM-LeRobot`. Los detalles del método (flow matching, IDM, LIBERO) remiten al paper arXiv:2603.16666.

## Capacidades

- Generación de acciones robóticas (política visuomotora) a partir de 2 frames RGB de 224x224, estado de 8 dimensiones y un prompt de tarea.
- Razonamiento de mundo (world-action model): imagina frames latentes futuros con un bucle de denoising Euler configurable (`imagine_steps` 0–8).
- Flow matching con pasos Euler configurables (`num_steps` 1–16) y `flow_shift` ajustable sin recompilar.
- Control en bucle cerrado (closed-loop) sobre el simulador MuJoCo `libero_spatial`.
- Codificación de texto de tarea mediante UMT5 cacheado en host (128 tokens).
- Codificación de propriocepción on-device (`8->4096`).
- Ejecución determinista con semilla configurable.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general ni audio: el modelo está especializado en robótica.

## Casos de uso

- **Evaluación de políticas en LIBERO-Spatial**: ejecutar el modelo en bucle cerrado sobre MuJoCo con `MUJOCO_GL=egl` para medir tasa de éxito; el paquete reporta 18/20 (90,0 %) con IC Wilson al 95 % de [69,9 %, 97,2 %].
- **Despliegue de políticas robóticas sobre Tenstorrent Blackhole**: usar el servidor FastAPI (`code/server/app.py`) con `POST /predict` enviando imágenes, estado y prompt para obtener acciones en ~937 ms de mediana.
- **Benchmarking de latencia y reproducibilidad**: comparar presets (`idm_v4_a1`, `idm_v4_a4`, `idm_v4_a10`, `idm_v2_a4`, `idm_v0_a10`) con latencias entre 747 y 938 ms para estudiar el compromiso entre pasos de acción y tiempo de inferencia.
- **Investigación en world-action models**: variar `imagine_steps`, `imagine_sigma` y `flow_shift` en runtime para estudiar cómo afecta la imaginación de frames futuros a la calidad de la política.
- **Integración en pipelines de robótica simulada**: servir el modelo como microservicio HTTP que recibe observaciones y devuelve acciones, integrándolo en un entorno de simulación o en un bucle de control.
- **Validación de ports a aceleradores alternativos**: reutilizar el diseño de megakernels persistentes y las trazas Metal como referencia para portar otros modelos de robótica a `ttnn`/`tt-metal`.
- **Estudios de fidelidad numérica**: las métricas PCC por etapa (1,0000 / 0,9993–1,0000 / 0,9986–0,99999 / 0,9998) permiten auditar la fidelidad del port frente a la implementación de referencia.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Tasa de éxito LIBERO-Spatial (closed-loop) | 18/20 (90,0 %), IC Wilson 95 % [69,9 %, 97,2 %] |
| Latencia de política (mediana) | 937,74 ms (p10 937,01 ms, p90 938,42 ms, 258 llamadas) |
| Preset `idm_v4_a1` | 788,67 ms (p10 788,43 / p90 789,17) |
| Preset `idm_v4_a4` | 837,98 ms (p10 837,37 / p90 838,68) |
| Preset `idm_v4_a10` | 937,48 ms (p10 936,86 / p90 938,14) |
| Preset `idm_v2_a4` | 747,42 ms (p10 746,87 / p90 748,24) |
| Preset `idm_v0_a10` | 756,00 ms (p10 755,48 / p90 756,32) |
| PCC Stage 1 (`LW_VAE_ENC`) | 1,0000 (476,96 ms) |
| PCC Stage 2 (`LW_CLEAN_PREFILL`) | 0,9993–1,0000 (69,37 ms) |
| PCC Stage 3 (`LW_VIDEO_IMAGINE`) | 0,9986–0,99999 (225,54 ms) |
| PCC Stage 4 (`LW_ACTION_LOOP`, N=10) | 0,9998 (165,34 ms) |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible; el modelo es de robótica y no de texto general.

## Requisitos de hardware

- **Acelerador**: 1 chip Tenstorrent Blackhole (`p150` o QuietBox 2 `p300c`); no se ejecuta en GPU NVIDIA.
- **Memoria**: arena del Video DiT de 30 capas de 4,61 GB; arena L1 unificada de 1088 KB para el ActionExpert; residual fp32 `CB_XRES` residente en L1.
- **Malla de workers**: `11x10` (tensix escalable) o `12x10` (eth), fijada en compilación.
- **VRAM en GPU consumer**: no aplica; el paquete está compilado para Blackhole.
- **Despliegue**: servidor FastAPI incluido en `changh95/tt-lerobot` (`python code/server/app.py --weights Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot`), con `source scripts/tt_env.sh 1chip 0` para el entorno.
- **Latencia**: mediana de 937,74 ms por llamada de política en closed-loop; entre 747 y 938 ms según preset.
- **Recompilación**: los parámetros de runtime (`num_steps`, `imagine_steps`, `imagine_sigma`, `flow_shift`, `seed`) no requieren recompilar ni recapturar trazas.

## Comparativa con modelos similares

| Modelo | Tipo | Hardware objetivo | Licencia | Notas |
|---|---|---|---|---|
| `longwam-base-p150` (este) | Port de megakernel de Long-WAM | Tenstorrent Blackhole p150/p300c | Apache 2.0 | 90 % en LIBERO-Spatial, ~937 ms |
| `Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot` | Modelo base (pesos) | GPU (referencia) | No disponible en esta ficha | Mismo método, sin port a Blackhole |
| Otros ports de robótica a Tenstorrent | No disponible | Blackhole | No disponible | No se documentan alternativas en la información proporcionada |

No se dispone de comparativas con modelos de robótica de otros fabricantes (por ejemplo, políticas basadas en VLA) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: requiere descargar `Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot` desde Hugging Face en runtime.
- El paquete está compilado para Blackhole `p150`/`p300c`; no es portable a GPU sin recompilar.
- Varios parámetros están fijados en compilación (`worker_grid`, `num_cameras=2`, `vae_in_frames=13`, `future_tokens=196`, `context_bucket=160`, `action_horizon=80`, `mm_fidelity`, `att_fidelity`); cambiarlos exige recompilar.
- La evaluación reportada se limita a 20 episodios en un único entorno (`libero_spatial`); el intervalo de confianza del 90 % es amplio ([69,9 %, 97,2 %]) y no cubre otras tareas LIBERO ni robots reales.
- La latencia de ~937 ms por paso de política puede ser insuficiente para control robótico de alta frecuencia.
- El prompt de tarea se limita a 128 tokens UMT5; no hay soporte multilingüe documentado.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; el modelo genera acciones, no texto libre.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de los pesos descargados.
- El digest del kernel es `eaa14cc9a338e765`; cambios en el stack `tt-metal`/`ttnn` pueden invalidar las trazas compiladas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/changh95/longwam-base-p150
- Modelo base: https://huggingface.co/Efficient-Large-Model/Long-WAM-LIBERO-IDM-LeRobot
- Paper: https://arxiv.org/abs/2603.16666
- Port tt-lerobot: https://github.com/changh95/tt-lerobot
- Demo vídeo: https://huggingface.co/changh95/longwam-base-p150/resolve/main/demo/longwam_libero_spatial.mp4
- Manifiesto de demo: `demo/manifest.json` y `demo/README.md` en el repo
