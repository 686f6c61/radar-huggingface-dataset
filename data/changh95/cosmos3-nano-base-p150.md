# changh95/cosmos3-nano-base-p150

## Resumen

`changh95/cosmos3-nano-base-p150` es un paquete de megakernel persistente y modular que porta el modelo NVIDIA Cosmos3-Nano al hardware Tenstorrent Blackhole (chips `p150` y QuietBox 2 `p300c`). Lo publica el usuario changh95 bajo el ecosistema de herramientas `tt-*` de Tenstorrent (tt-metal, ttnn, tt-model-container) y la librería LeRobot. Su función es ejecutar en silicio Tenstorrent un pipeline robótico completo: codificación VAE, camino de comprensión multimodal basado en Qwen3-VL de 36 capas y bucle de denoising por flow matching para generar trayectorias de acción, sin dependencias de GPU NVIDIA en tiempo de ejecución.

El modelo subyacente es NVIDIA Cosmos3-Nano, orientado a robótica y world action models (WAM). En este fork no se hornean pesos: la tarjeta enlaza a `nvidia/Cosmos3-Nano` y descarga los pesos de Hugging Face en tiempo de ejecución. La relevancia ahora mismo es que demuestra inferencia de política robótica cerrada en un chip Blackhole con una tasa de éxito de 19/20 (95,0 %) en LIBERO-Spatial y una latencia de política de 713,62 ms de mediana con 30 pasos de denoising.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion/flow-matching multimodal: VAE causal Wan2.2 (encoder congelado, 1 frame) + camino de comprension Qwen3-VL de 36 capas (H=4096, I=12288, H_Q=32, H_KV=8, HD=128) + transformer de denoising por flow matching con UniPC/Euler |
| Parametros totales | No disponible (la model card no declara el recuento; el token embedding declarado es 151936 x 4096) |
| Parametros activos | No disponible (no se describe arquitectura MoE) |
| Longitud de contexto | No disponible como ventana textual; el presupuesto de tokens de comprension se gestiona por `prompt_bucket` en {128, 192, 224, 256} |
| Tipos de cuantizacion | No disponible de forma general; se mencionan convs en formato bfp8 y splice en fp32 dentro del encoder VAE |
| Idiomas soportados | No disponibles (la tarjeta no declara idiomas; el prompt es una capitulo de tarea Cosmos3 en lenguaje natural) |
| Licencia | `other` (licencia propia del pack; hereda restricciones del modelo base NVIDIA Cosmos3-Nano) |
| Formato de pesos | No disponible en el repo: los pesos se descargan en tiempo de ejecucion desde `nvidia/Cosmos3-Nano` (tamano del repo 1,0 GB, digest de kernel `67249baf824d7848`) |

## Arquitectura y entrenamiento

El paquete implementa tres etapas persistentes sobre `ttnn.generic_op`, reejecutadas desde trazas de Metal. La etapa 0 (`C3N_VAE_ENC`) ejecuta en dispositivo el encoder VAE 2D causal de Wan2.2 congelado en un solo frame, con reduccion espacial `192x320 -> 96x160 -> 48x80 -> 24x40 -> 12x20`, convs en bfp8 con 8 bancos, Shift mediante FPU asociativa, AvgDown3D puro en FPU, MidAttn a `12x20`, crop fusionado `10x20`, `quant_conv[:48]`, normalizacion `(mu-mean)/std`, patchify `2x2` y splice fp32 enmascarado hacia `X_VID[0..1, 0..5]`. La etapa 1 (`C3N_PREFIX`) ejecuta el token embedding (151936 x 4096) y las 36 capas del camino de comprension Qwen3-VL, con DRAM banco-local mitad oeste/este, Dual-NoC (`WF_Y=9`), anillos bidireccionales de 1 salto y activaciones 100 % residentes en L1, produciendo 36 caches consolidados `(K_ALL, V_ALL)` en una pasada de atencion causal de 2 cabezas (`ROW_MOP`).

La etapa 2 (`C3N_GEN_DENOISE`) es el bucle persistente de denoising multi-paso por flow matching, con atencion conjunta bidireccional sobre `[PT | 9]` en una pasada de 2 cabezas, activaciones residentes en L1 a lo largo de las 36 capas y de todos los pasos, y paso ODE en fp32 exacto en dispositivo (`UniPC` o `Euler`) guiado por `CTRL_SCHED` en tiempo de ejecucion sin recompilacion ni recaptura de traza. La model card no documenta corpus de entrenamiento, numero de tokens, ni si hubo RLHF/DPO: se trata de un port de inferencia sobre un modelo base, no de un entrenamiento nuevo.

## Capacidades

- Generacion de acciones roboticas: inferencia de politica de accion (9 filas activas, `GEN_ROWS_PAD=288` alineado a tile) a partir de dos camaras RGB (`agentview` y `wrist`).
- Codificacion de imagen a latente mediante el encoder VAE causal Wan2.2 integrado en dispositivo.
- Comprension multimodal de tarea: el camino Qwen3-VL procesa el prompt de tarea en lenguaje natural junto con las observaciones visuales.
- Generacion por flow matching con sampler seleccionable (`unipc` o `euler`), `sampling_shift` configurable (por defecto 5.0) y `num_steps` en el rango 1..32.
- Decodificacion persistente multi-paso con presupuesto variable de tokens de prompt (128/192/224/256) seleccionable por peticion.
- Ejecucion con semilla fija de ruido de video y accion (`seed`), lo que permite reproducibilidad en evaluacion cerrada.
- Control de fidelidad de matriz y atencion en dos niveles (HiFi2/HiFi3) fijados en compilacion.
- Capacidad de demo: evaluacion cerrada sobre MuJoCo LIBERO-Spatial con grilla escalable de 11x10 workers en un solo chip Blackhole.

## Casos de uso

- Politica visomotora de manipulacion en simulacion: ejecutar el bucle completo (VAE -> comprension -> 30 pasos de denoising) para cerrar el lazo de control en LIBERO-Spatial; la medicion publicada da 19/20 episodios resueltos con 713,62 ms de mediana por llamada, adecuado para controles a ~1,4 Hz.
- Evaluacion de modelos roboticos en hardware no NVIDIA: emplear el port para reproducir experimentos de Cosmos3-Nano sobre Tenstorrent Blackhole (`p150` o QuietBox 2 `p300c`), descargando los pesos del repo oficial en tiempo de ejecucion.
- Servirlike local con presets de baja latencia: con `num_steps=1` el preset `p128_g288_n1_full` meas 47,19 ms de mediana, util para pruebas de humo y ciclos cerrados rapidos de iteracion sobre el pipeline.
- Generacion de trayectorias de accion dadas dos vistas de camara: la entrada exige `[agentview_rgb, wrist_rgb]`, por lo que encaja en entornos manipulativos con camara fija y camara en muneca, un montaje habitual en laboratorios de robotica.
- Prototipado de tareas LIBERO-Spatial: usar el checkpoint de politica enlazado (`lerobot/Cosmos3-Nano-Policy-LIBERO`) como referencia y el contenedor OCI `tt-model/cosmos3-nano-base-p150` para reproducir el manifest de metricas por episodio.
- Investigacion en megakernels persistentes: el paquete sirve como caso de estudio de ejecucion con trazas de Metal, activaciones L1-residentes y cambio del scheduler ODE sin recompilacion, util para disenar kernels propios en tt-metal/ttnn.
- Integracion con LeRobot: al declararse en la libreria `lerobot` y con `pipeline_tag: robotics`, se puede conectar a los flujos de importacion y evaluacion de LeRobot para comparar politicas sobre el mismo benchmark.

## Benchmarks y rendimiento

Los resultados publicados son de evaluacion cerrada y latencias del pack, no de benchmarks estandar de lenguaje.

| Metrica | Valor |
|---|---|
| LIBERO-Spatial tasa de exito | 19 / 20 (95,0 %), IC Wilson 95 %: [76,4 %, 99,1 %] |
| Llamadas cerradas registradas | 147 |
| Latencia de politica, mediana | 713,62 ms (p10 712,13 ms; p90 716,13 ms) |
| Latencia E2E, mediana | 716,67 ms (p10 714,99 ms; p90 721,42 ms) |

| Preset (1 chip Blackhole, grilla 11x10) | Mediana | p10 | p90 |
|---|---:|---:|---:|
| `vae_enc_192x320` | 4,26 ms | 4,24 ms | 4,29 ms |
| `p128_g288_n1_full` | 47,19 ms | 47,09 ms | 47,25 ms |
| `p192_g288_n1_full` | 47,84 ms | 47,73 ms | 47,94 ms |
| `p256_g288_n1_full` | 48,61 ms | 48,40 ms | 48,81 ms |
| `p192_g288_n1_gen` | 26,95 ms | 26,78 ms | 27,09 ms |
| `p192_g288_n10_full` | 255,45 ms | 255,07 ms | 256,10 ms |
| `p192_g288_n10_gen` | 235,03 ms | 234,62 ms | 235,31 ms |
| `p128_g288_n30_full` | 710,07 ms | 709,34 ms | 710,69 ms |
| `p192_g288_n30_full` | 717,04 ms | 716,22 ms | 717,81 ms |
| `p256_g288_n30_full` | 722,69 ms | 721,89 ms | 723,67 ms |
| `p192_g288_n30_gen` | 695,78 ms | 694,94 ms | 697,29 ms |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje en la informacion disponible.

## Requisitos de hardware

- Acelerador requerido: chip Tenstorrent Blackhole (`p150`) o QuietBox 2 (`p300c`). No es ejecutable en GPU NVIDIA ni en CPU con este paquete.
- Configuracion de workers fijada en compilacion: grilla `11x10` (tensix escalable) o `12x10` (ethernet); la evaluacion publicada usa 1 chip Blackhole con `11x10`.
- Memoria: la model card no publica cifras de VRAM/DRAM total; documenta que las activaciones se mantienen 100 % residentes en L1, DRAM banco-local repartida 50/50 oeste/este, y que los pesos se descargan en tiempo de ejecucion.
- Opciones de despliegue: contenedor OCI `tt-model/cosmos3-nano-base-p150:19b14799cbe6` (sha256 `19b14799cbe6099071e6dc36f807629331009e4514947058d341c5f315bca947`) o ejecucion directa con `tt-metal`/`ttnn` desde el repo `changh95/tt-lerobot`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 4,26 ms para el encoder VAE; 47,19-48,61 ms con 1 paso de denoising; 251,92-258,04 ms con 10 pasos; 710,07-722,69 ms con 30 pasos (mediana por preset).
- Throughput: no disponible de forma explicita (se puede derivar de 1/mediana: aprox. 1,41 llamadas por segundo con 30 pasos y hasta ~21 llamadas por segundo con 1 paso).

## Comparativa con modelos similares

| Modelo | Naturaleza | Contexto / presupuesto | Rendimiento publicado | Licencia | Disponibilidad en Tenstorrent |
|---|---|---|---|---|---|
| `changh95/cosmos3-nano-base-p150` | Kernel persistente para Cosmos3-Nano sobre Blackhole | `prompt_bucket` 128/192/224/256; hasta 32 pasos de denoising | LIBERO-Spatial 19/20 (95,0 %); politica mediana 713,62 ms | `other` | Si, en Blackhole `p150`/`p300c` |
| `nvidia/Cosmos3-Nano` | Modelo base original (difusion multimodal para robotica) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | La del modelo base (no especificada aqui) | No disponible en la informacion proporcionada |
| `lerobot/Cosmos3-Nano-Policy-LIBERO` | Checkpoint de politica afinada para LIBERO | No disponible | Asociado a la demo de LIBERO-Spatial (pesos usados en la demo) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |
| `changh95/tt-lerobot` | Repo de port y herramientas asociadas | No aplica | No disponible | No disponible en la informacion proporcionada | Si, repo GitHub del mismo autor |

No se han identificado otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La tarjeta no documenta sesgos del modelo; al heredar de NVIDIA Cosmos3-Nano, sus sesgos y riesgos no estan caracterizados aqui.
- La generacion de acciones y video es estocastica por diseno (ruido con `seed` fijo); no se informa de riesgo de alucinacion textual ni de evaluacion de robustez fuera de LIBERO-Spatial.
- La licencia `other` no se detalla en la model card; antes de uso comercial hay que revisar la licencia del modelo base `nvidia/Cosmos3-Nano` y los terminos del contenedor OCI, no solo la del pack.
- El modelo solo se ha ejecutado en un chip Blackhole; no hay datos de rendimiento en otras configuraciones ni de escalado multi-chip.
- Varios parametros estan fijados en compilacion (`worker_grid`, `num_cameras=2`, `prompt_bucket` entre {128, 192, 224, 256}, `gen_row_bucket=288`, `mm_fidelity` y `att_fidelity`): cambiar cualquiera exige recompilar, con la consiguiente recaptura de trazas.
- La demo evalua 20 episodios; con 19/20 el intervalo Wilson al 95 % baja hasta el 76,4 %, por lo que la tasa real puede ser notablemente inferior.
- El paquete no incluye pesos: depende de descargarlos de `nvidia/Cosmos3-Nano` en tiempo de ejecucion, y el repo ocupa 1,0 GB principalmente por kernel, contenedor y demo.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta: no hay evidencia publica de despliegues en produccion.
- No se declaran idiomas soportados ni metricas de capacidades de lenguaje; no conviene usarlo como sustituto de un modelo de chat general.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/changh95/cosmos3-nano-base-p150
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Checkpoint de politica LIBERO: https://huggingface.co/lerobot/Cosmos3-Nano-Policy-LIBERO
- Repositorio del port: https://github.com/changh95/tt-lerobot
- Paper: https://arxiv.org/abs/2501.03575
- Demo de video LIBERO-Spatial: https://huggingface.co/changh95/cosmos3-nano-base-p150/resolve/main/demo/cosmos3_nano_libero_spatial.mp4
- Poster de la demo: https://huggingface.co/changh95/cosmos3-nano-base-p150/resolve/main/demo/cosmos3_nano_libero_spatial_poster.png
- Manifest de metricas: https://huggingface.co/changh95/cosmos3-nano-base-p150/blob/main/demo/manifest.json
- README de la demo: https://huggingface.co/changh95/cosmos3-nano-base-p150/blob/main/demo/README.md
