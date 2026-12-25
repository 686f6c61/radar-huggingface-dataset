# changh95/pi0-base-p150

## Resumen

`changh95/pi0-base-p150` es un paquete de kernels persistentes ("megakernel") para ejecutar el modelo de robotica Pi-0 (base `lerobot/pi0_base`) sobre hardware Tenstorrent Blackhole, en concreto en los aceleradores `p150` y en la QuietBox 2 `p300c`. No contiene pesos: el repositorio describe y proporciona los programas de dispositivo (`ttnn.generic_op`) que implementan las tres etapas de inferencia (vision SigLIP-SO400M, prefill bidireccional PaliGemma-2B y denoiser flow-matching Gemma-300M) a partir de trazas Metal capturadas.

El objetivo es reducir la latencia de control de un VLA (vision-language-action) en entornos de robotica de bucle cerrado hasta el rango de 27-29 ms por accion sobre un unico chip Blackhole con una malla escalable de 11 x 10 nucleos, lo que permite cumplir requisitos de control a decenas de hercios sin GPU. El repositorio incluye una demo de evaluacion en el simulador LIBERO-Spatial con una tasa de exito declarada de 17/20 (85,0%).

Su relevancia ahora es doble: demuestra que un VLA de la familia Pi-0 (construido sobre PaliGemma/Gemma y SigLIP) es desplegable en aceleradores no-NVIDIA mediante reescritura manual de los kernels, y sirve como referencia tecnica de integracion de `lerobot` con Tenstorrent. El tamano del repositorio es 0,0 GB porque los pesos se descargan en tiempo de ejecucion desde Hugging Face Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA compuesto: backbone SigLIP-SO400M (27 capas, vision) + PaliGemma-2B (18 capas, prefill bidireccional) + Gemma-300M (18 capas, denoiser flow-matching) sobre megakernel persistente en Tenstorrent Blackhole (ttnn.generic_op) |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base es `lerobot/pi0_base`) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Prefill de prompt en buckets de 32, 64, 128 y 224 tokens; sufijo de acciones en buckets de 32 (H<=31) o 64 (H<=63) |
| Tipos de cuantizacion | Intermedios en `bfp8`; pesos en HiFi3 (vision/atencion/experto) y HiFi2 (VLM). No se documentan formatos GGUF/AWQ/etc. |
| Idiomas soportados | No disponibles (modelo orientado a instrucciones de robotica en texto) |
| Licencia | `gemma` (Gemma License) |
| Formato de pesos | No disponible (pesos descargados en tiempo de ejecucion desde `lerobot/pi0_base`; no se almacenan en el repo) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pi-0: un backbone de vision SigLIP-SO400M de 27 capas con proyector multimodal lineal (1152 -> 2048), un VLM PaliGemma-2B de 18 capas que procesa el prompt de forma bidireccional, y un denoiser de 18 capas tipo Gemma-300M que resuelve un proceso de flow matching para generar acciones continuas de robot. La inferencia se divide en tres etapas ejecutadas como megakernel persistente:

- **Stage 1 (VISION)**: SigLIP-SO400M + proyector, con `ROW_MOP` + `k_steps`, feeder de pesos `trid` de profundidad 4, FlashAttn batched a 2 filas e intermedios `bfp8`; coste declarado de 5,74 ms.
- **Stage 2 (PREFIX)**: prefill bidireccional PaliGemma-2B de 18 capas, con `W_VDOWN` agrupado, `W_VATTN` en una pasada y escritura de 18 caches K/V `bfp8` en L1 permanente; coste declarado de 12,01 ms.
- **Stage 3 (PI0_EXPERT)**: denoiser Gemma-300M con `W_at2` distribuido entre cores Owner, `state_proj` elevado invariante al paso, `o_proj`/`down` en `bfp8`, GELU de Horner y `ctrl_buf` de 64 B en DRAM para ejecutar pasos Euler de 1 a 16 sin recapturar traza; coste declarado de 9,22-10,06 ms con `N=10` y ancho de banda sostenido de 330-360 GB/s.

Las tres etapas se capturan en una unica traza Metal por bucket de prompt. No se han publicado en la informacion disponible detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO: el repositorio es un port de inferencia, no un modelo nuevo entrenado. La digest del codigo fuente del kernel es `522bb464a74b57ac`.

## Capacidades

- Generacion de acciones de robotica (control continuo) condicionada a imagenes RGB (1 a 4 camaras, 224x224), estado de robot de 8 dimensiones e instruccion en texto.
- Procesamiento multimodal vision-lenguaje en la etapa de prefill mediante PaliGemma-2B y SigLIP-SO400M.
- Generacion determinista o con semilla opcional (`seed`) de ruido inicial del proceso de flow matching.
- Numero de pasos Euler configurable entre 1 y 16 sin recompilar la traza.
- Buckets de prompt configurables (32, 64, 128, 224 tokens) y buckets de sufijo de accion (32, 64 filas) para ajustar latencia.
- Ejecucion en un unico chip Blackhole con malla de trabajadores 11x10 (tensix) o 12x10 (eth).
- Servicio HTTP FastAPI con endpoints `/health`, `/info` y `/predict` (num_steps, prompt_bucket, images, prompt, state, seed).
- Ajuste fino posterior sobre el backbone `lerobot/pi0_base` (compatible con `lerobot/pi0_libero_finetuned_v044` usado en la demo).
- No se documentan capacidades de tool calling, agentes multi-paso, audio, thinking mode ni generacion de codigo.

## Casos de uso

- Control de brazos manipuladores en bucle cerrado: el modelo recibe imagenes de 2-4 camaras y el estado articular, y devuelve una secuencia de acciones en torno a 28 ms por paso, suficiente para políticas a decenas de hercios en plataformas tipo LIBERO o entornos de laboratorio.
- Investigacion en VLA sobre hardware no-NVIDIA: permite evaluar Pi-0 y sus finetunes en Blackhole `p150`/`p300c` sin depender de CUDA, reutilizando las trazas Metal y los presets de latencia documentados.
- Evaluacion comparativa de latencia entre configuraciones: los presets `c2_l32_s64`, `c2_l64_s64`, `c2_l128_s64`, `c2_l224_s64`, `c2_l32_s32`, `c2_l64_s32`, `c2_l128_s32` y `c2_l224_s32` permiten medir el impacto de la longitud de prompt y del horizonte de accion en un mismo hardware.
- Simulacion masiva de politicas: al reducir la latencia a ~27 ms y soportar 337 llamadas en bucle cerrado en la demo, se pueden ejecutar episodios de LIBERO-Spatial en paralelo o en serie con millones de pasos de evaluacion.
- Servicio de politica remoto mediante HTTP: el servidor FastAPI (`/predict`) acepta imagenes en base64, prompt UTF-8 y estado 8D, lo que permite desacoplar el control del robot del chip Blackhole en arquitecturas cliente-servidor.
- Ajuste fino de dominio sobre Pi-0 y despliegue en el mismo megakernel: al cargar pesos de Hub en tiempo de ejecucion (por ejemplo `lerobot/pi0_libero_finetuned_v044`), el port sirve como banco de pruebas para nuevos finetunes sin reescribir kernels.
- Prototipado de control con horizonte variable: los buckets de sufijo 32/64 permiten elegir entre politicas de horizonte corto (H<=31) y largo (H<=63) y estudiar el compromiso entre frecuencia de control y estabilidad.

## Benchmarks y rendimiento

Resultados de la demo LIBERO-Spatial en bucle cerrado declarados por el autor (1 chip Blackhole, malla 11x10, pesos `lerobot/pi0_libero_finetuned_v044`):

| Metrica | Valor |
|---|---|
| Simulador | MuJoCo `libero_spatial` (`MUJOCO_GL=egl`) |
| Tasa de exito | 17/20 (85,0%), IC 95% Wilson [64,0%, 94,8%] |
| Latencia de politica (mediana) | 28,84 ms |
| Percentiles | p10 28,52 ms / p90 29,26 ms |
| Llamadas en bucle cerrado | 337 |

Latencia por preset (1 chip Blackhole, malla 11x10):

| Preset | Mediana | p10 | p90 |
|---|---:|---:|---:|
| `c2_l32_s64` | 27,83 ms | 27,74 ms | 27,94 ms |
| `c2_l64_s64` | 27,91 ms | 27,82 ms | 27,96 ms |
| `c2_l128_s64` | 28,32 ms | 28,19 ms | 28,45 ms |
| `c2_l224_s64` | 28,88 ms | 28,79 ms | 29,04 ms |
| `c2_l32_s32` | 27,03 ms | 26,99 ms | 27,07 ms |
| `c2_l64_s32` | 27,04 ms | 26,98 ms | 27,12 ms |
| `c2_l128_s32` | 27,36 ms | 27,31 ms | 27,45 ms |
| `c2_l224_s32` | 27,93 ms | 27,85 ms | 27,99 ms |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Acelerador objetivo: Tenstorrent Blackhole `p150` o QuietBox 2 `p300c`; la demo se ejecuta en 1 chip con malla escalable 11x10 (tensix) o 12x10 (eth).
- No se documenta VRAM ni memoria HBM: el modelo usa L1 permanente y DRAM para el `ctrl_buf` de 64 B, con ancho de banda sostenido de 330-360 GB/s en la etapa de experto.
- No aplica el despliegue en GPU consumer (RTX 4090), A100 ni H100: el megakernel esta escrito especificamente para `ttnn.generic_op` y trazas Metal de Tenstorrent.
- Opciones de despliegue: servidor FastAPI incluido (`code/server/app.py`) con contrato HTTP `/predict`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 27,03-28,88 ms segun preset en un chip; el desglose por etapa es 5,74 ms (VISION), 12,01 ms (PREFIX) y 9,22-10,06 ms (PI0_EXPERT con N=10).
- El repositorio no contiene pesos (0,0 GB): la primera ejecucion descarga `lerobot/pi0_base` o el finetune seleccionado desde Hugging Face Hub.

## Comparativa con modelos similares

No se dispone de datos de otros ports de Pi-0 o modelos VLA para Tenstorrent en la informacion proporcionada. Comparativa con el modelo base de referencia:

| Modelo | Hardware objetivo | Contexto/prompt | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `changh95/pi0-base-p150` | Tenstorrent Blackhole `p150`/`p300c` | Buckets 32-224 tokens, sufijo 32/64 | 27,0-28,9 ms por paso | `gemma` | Repo HF con kernels; pesos en `lerobot/pi0_base` |
| `lerobot/pi0_base` | GPU NVIDIA (PyTorch) | No disponible | No disponible | `gemma` | Repo HF base |
| `lerobot/pi0_libero_finetuned_v044` | Compatible con este megakernel | No disponible | No disponible | `gemma` | Repo HF de finetune |

## Limitaciones y advertencias

- Es un port de inferencia, no un modelo nuevo: la calidad de la politica depende integramente de `lerobot/pi0_base` o del finetune que se cargue.
- No se documentan sesgos conocidos, pero al heredar PaliGemma/Gemma los sesgos del backbone pueden afectar a instrucciones ambiguas o fuera de dominio.
- Riesgo de alucinacion en la interpretacion de la instruccion de texto y de confusion ante imagenes fuera de la distribucion de entrenamiento del modelo base (escena de robotica).
- Limitaciones de contexto: el prompt se trunca o rellena en buckets de 32, 64, 128 o 224 tokens; no hay ventana larga arbitraria, por lo que instrucciones muy densas pueden perder informacion.
- Idiomas soportados no disponibles; no se garantiza un comportamiento uniforme fuera del ingles ni del castellano.
- Restricciones de licencia: la licencia `gemma` impone los terminos de uso de Gemma; es obligatorio revisar las clausulas de uso comercial y politicas prohibidas antes de produccion.
- Acoplamiento fuerte al hardware: parametros como `worker_grid`, `num_cameras`, buckets de prompt, bucket de filas de accion y fidelidad matematica estan fijados en tiempo de compilacion de la traza; cambiarlos exige recapturar el megakernel.
- Unicamente estan verificados los presets y latencias con 1 chip Blackhole; no hay datos publicados de escalado multi-chip ni de estabilidad a largo plazo en produccion.
- El repositorio no incluye pesos; cualquier despliegue requiere acceso y descarga desde Hugging Face Hub, con los riesgos de versionado que conlleva.
- La demo de exito (17/20) procede de un unico entorno simulado (LIBERO-Spatial); no hay validacion en robot fisico en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/pi0-base-p150
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Finetune usado en la demo: https://huggingface.co/lerobot/pi0_libero_finetuned_v044
- Paper Pi-0: https://arxiv.org/abs/2410.24164
- Repositorio del port (tt-lerobot): https://github.com/changh95/tt-lerobot
- Demo en video: https://huggingface.co/changh95/pi0-base-p150/resolve/main/demo/pi0_libero_spatial.mp4
- Poster de la demo: https://huggingface.co/changh95/pi0-base-p150/resolve/main/demo/pi0_libero_spatial_poster.png
- Manifiesto de la demo: demo/manifest.json (en el repo)
- Documentacion de la demo: demo/README.md (en el repo)
- Contrato HTTP de servicio: SERVING.md (en el repo)
- Presets de rendimiento: PERF_PRESETS.md (en el repo)
