# changh95/dm05-base-p150

## Resumen

dm05-base-p150 es un paquete de megakernel persistente y modular para el modelo de vision-lenguaje-accion (VLA) DM0.5 de Dexmal, portado a hardware Tenstorrent Blackhole (chips p150 y QuietBox 2 p300c). Lo publica el usuario changh95 dentro del repositorio `tt-lerobot` y no contiene pesos: en tiempo de ejecucion descarga el checkpoint `lerobot/dm05_base` desde Hugging Face Hub. El problema que resuelve es la ejecucion de inferencia completa de un VLA multimodal sobre aceleradores Tenstorrent con latencias de decenas de milisegundos, mediante programas de dispositivo `ttnn.generic_op` persistentes reproducidos desde trazas Metal.

El modelo subyacente combina tres etapas: un codificador visual SigLIP-1152 de 27 capas que procesa dos camaras en un solo pase, una pila de lenguaje Gemma3-4B de 34 capas (`H=2560`, `I=10240`) que consume texto e imagen intercalados, y un "Action Expert" de 8x8 nucleos en 64 nucleos (`H=1024`, `I=4096`) que genera acciones mediante flow matching con pasos Euler configurables entre 1 y 16. Todo el pipeline corre en un unico chip Blackhole con una malla de trabajadores escalable de 11x10.

Es relevante ahora porque demuestra que un VLA de nueva generacion, entrenado originalmente para GPU y basado en Gemma3, puede ejecutarse en aceleradores Tenstorrent con latencia mediana de 41,70 ms a 66,86 ms segun el preset, y con una tasa de exito del 100 % (20/20) en evaluacion cerrada sobre LIBERO-Spatial en MuJoCo. Ademas, expone de forma explicita que parametros quedan fijados en compilacion y cuales se pueden cambiar en tiempo de ejecucion sin recapturar trazas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA modular de tres etapas: vision SigLIP-1152 (27 capas) + lenguaje Gemma3-4B (34 capas, 8 cabezas Q, 4 KV, `HD=256`) + Action Expert de 64 nucleos con flow matching; megakernel persistente en Tenstorrent `ttnn.generic_op` |
| Parametros totales | no disponible (no se indica recuento de parametros del conjunto; la pila de lenguaje corresponde a Gemma3-4B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible como ventana de tokens; el presupuesto de tokens de prompt se gestiona por buckets de 64, 128 y 256 tokens de texto, con atencion deslizante/completa en las 34 capas de Gemma3 y caches K/V de SigLIP sobre 2 camaras de 1024 parches cada una |
| Tipos de cuantizacion | Pesos y caches en bfp8 (arenas `bfp8` con striping por bancos), proyeccion multimodal de entrada en bf16, residual del Action Expert en fp32 en L1, entradas de estado en float32 |
| Idiomas soportados | no disponible (soporta instrucciones en lenguaje natural, segun el campo `prompt` de tipo natural language) |
| Licencia | gemma |
| Formato de pesos | Pesos no incluidos en el repositorio (tamano 0,0 GB); se descargan en tiempo de ejecucion desde `lerobot/dm05_base` en Hugging Face Hub y se consume mediante la libreria `lerobot`. Formato concreto de los ficheros: no disponible |

## Arquitectura y entrenamiento

La arquitectura del port se organiza en tres etapas compiladas. La etapa `DM05_VISION` ejecuta un SigLIP-1152 de 27 capas sobre dos camaras en un unico pase (`2x1024` parches), con FlashAttention 1D de 2 filas y multicast KV sobre 96 nucleos, GELU-tanh de grado 4 evaluada por Horner, arenas bfp8 con striping por bancos y streaming de pesos con profundidad 8; a continuacion aplica PostLN afina, un AvgPool `2x2` en FPU (256 tokens por camara), `mm_soft_emb_norm`, `mm_input_projection` (1152 a 2560 en bf16) y untilize en dispositivo, todo dentro de un solo `ttnn.generic_op` persistente. La etapa `DM05_PREFIX` intercala embeddings de texto (escala 50.5) y vision (escala 1.0) y ejecuta las 34 capas de Gemma3-4B con fusion de W_VQKV, QK-Norm y RoPE deslizante/completa, fusion de PostNorm y RMS, FlashAttention con multicast KV 5x5 y tres alimentadores, GeGLU y caches K/V en bfp8; el resultado son 34 caches K/V consolidados.

La etapa `DM05_EXPERT` implementa un Action Expert unificado de 64 nucleos (8x8) sin barrera global, con anillo de pesos de profundidad 4 en un solo banco, residual `CB_XRES` en fp32 residente en L1, FlashAttention paralela por trozos en 32 nucleos con prefetch KV bfp8 deduplicado por GQA, moduladores AdaRMSNorm compactos en L1 y un `ctrl_buf` de 64 bytes en DRAM que permite cambiar el numero de pasos Euler `N` entre 1 y 16 sin recapturar trazas. El digest del codigo de kernel es `bee8054413d6d5f6`.

Los datos de entrenamiento del modelo base DM0.5 (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se detallan en la informacion disponible, que solo referencia la publicacion tecnica de Dexmal y el checkpoint base `lerobot/dm05_base`. Si se documenta que el paradigma de generacion de acciones es flow matching con integracion Euler y paso `dt` configurable (por defecto `-0.1` con 10 pasos).

## Capacidades

- Generacion de acciones roboticas continuas a partir de observaciones visuales (dos camaras RGB: frontal y de muneca) y una instruccion en lenguaje natural, mediante flow matching.
- Comprension de instrucciones en lenguaje natural con un presupuesto de prompt por buckets de 64, 128 y 256 tokens.
- Percepcion visual con SigLIP-1152 sobre dos camaras, 1024 parches por camara y 256 tokens agregados por camara.
- Procesamiento multimodal intercalado texto-imagen dentro de la pila Gemma3-4B.
- Aceptacion opcional de estado del robot (`state`, vector float de hasta 32 componentes si `add_state=True`).
- Control del numero de pasos de integracion Euler (1 a 16) en tiempo de ejecucion sin recompilar ni recapturar trazas.
- Control del paso de integracion `dt` en tiempo de ejecucion y de la semilla de ruido fp32.
- Ejecucion de inferencia cerrada de bajo nivel de latencia sobre un unico chip Blackhole con servidor HTTP FastAPI.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, razonamiento explicito, vision general fuera del pipeline de robotica ni audio.

## Casos de uso

- Manipulacion robotica de laboratorio en simulacion: el paquete ejecuta politicas VLA cerradas sobre LIBERO-Spatial en MuJoCo (`MUJOCO_GL=egl`), con 20/20 aciertos y latencia mediana de 59,28 ms por llamada en el demo publicado; es adecuado para validar control en bucle cerrado antes de transferir a hardware.
- Control de brazo robotico en tiempo real: con presets de 41,70 ms a 48,36 ms para un paso Euler y 59,02 ms a 66,86 ms para diez pasos, la latencia queda por debajo de los 70 ms, lo que permite ciclos de control de decenas de hercios en tareas de pick-and-place.
- Despliegue en robotica de bajo consumo o entornos sin GPU: el pipeline completo cabe en un chip Tenstorrent Blackhole (p150 o QuietBox 2 p300c) con malla de trabajadores 11x10, lo que resulta adecuado para plataformas embebidas con restricciones de consumo y sin CUDA.
- Evaluacion comparativa de poli­ticas VLA: el servidor expone `/health`, `/info` y `/predict`, permitiendo automatizar barridos de `num_steps`, `dt`, `seed` y `prompt_bucket` para medir el compromiso entre precision de la accion y latencia.
- Integracion en pipelines de investigacion en robótica con LeRobot: al consumir el checkpoint `lerobot/dm05_base` o `lerobot/dm05_libero` mediante la libreria `lerobot`, se puede sustituir el backend de inferencia por Tenstorrent sin cambiar el formato de observaciones ni de acciones.
- Servicio de inferencia remoto para bancos de pruebas multi-robot: el contrato HTTP de `/predict` con `SERVING.md` permite que varios clientes envien imagenes, instruccion y estado a un unico host Blackhole y reciban acciones, con presets de latencia documentados en `PERF_PRESETS.md`.
- Prototipado de control por instrucciones naturales en tareas de alcance espacial: el bucket de prompt de 256 tokens cubre instrucciones detalladas con 48,36 ms de latencia a un paso y 66,86 ms a diez pasos, util para evaluar sensibilidad a la formulacion del prompt.

## Benchmarks y rendimiento

Evaluacion cerrada sobre LIBERO-Spatial en MuJoCo con pesos `lerobot/dm05_libero` y un chip Blackhole:

| Metrica | Valor |
|---|---|
| Tasa de exito | 20 / 20 (100,0 %), intervalo de Wilson al 95 % [83,9 %, 100,0 %] |
| Latencia mediana de politica | 59,28 ms (p10 59,06 ms, p90 59,50 ms, 212 llamadas cerradas) |
| Latencia extremo a extremo mediana | 61,36 ms (p10 61,08 ms, p90 61,78 ms) |

Latencia por preset en un chip Blackhole con malla escalable 11x10 (replay mediano, p10, p90):

| Preset | Mediana | p10 | p90 |
|---|---|---|---|
| `c2_l64_s32_n1` | 41,70 ms | 41,54 ms | 41,78 ms |
| `c2_l128_s32_n1` | 46,69 ms | 46,53 ms | 46,85 ms |
| `c2_l256_s32_n1` | 48,36 ms | 48,22 ms | 48,48 ms |
| `c2_l64_s32_n5` | 49,30 ms | 49,03 ms | 49,44 ms |
| `c2_l128_s32_n5` | 54,55 ms | 54,45 ms | 54,65 ms |
| `c2_l256_s32_n5` | 56,53 ms | 56,37 ms | 56,63 ms |
| `c2_l64_s32_n10` | 59,02 ms | 58,78 ms | 59,14 ms |
| `c2_l128_s32_n10` | 64,41 ms | 64,22 ms | 64,55 ms |
| `c2_l256_s32_n10` | 66,86 ms | 66,74 ms | 66,94 ms |

No se han publicado resultados de benchmarks de lenguaje o razonamiento (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Acelerador: un chip Tenstorrent Blackhole (`p150`) o QuietBox 2 (`p300c`); no se ejecuta en GPU NVIDIA ni en CPU.
- Malla de trabajadores compilada: `11x10` (escalable en Tensix) o `12x10` (variante eth), configurable mediante `TT_MK_DISPATCH` o `PI05_DISPATCH`.
- Memoria: no se publica cifra de VRAM o DRAM; si se especifica que los pesos y caches K/V de SigLIP y Gemma3 residen en bfp8, el residual del Action Expert en fp32 en L1 y el `ctrl_buf` en 64 bytes de DRAM.
- Camaras y estado: hasta 2 camaras RGB y un vector de estado de hasta 32 flotantes.
- Opciones de despliegue: servidor FastAPI en `code/server/app.py` del repositorio `tt-lerobot`, con endpoints `/health`, `/info` y `/predict`, y entorno preparado con `scripts/tt_env.sh 1chip 0`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 41,70 ms a 66,86 ms por paso de inferencia segun preset y bucket de prompt; el throughput no se publica.
- Compilacion: los parametros `worker_grid`, `num_cameras`, `prompt_bucket`, `action_row_bucket`, `mm_fidelity` (HiFi2 o HiFi3) y `att_fidelity` (HiFi2 o HiFi3) quedan fijados en la traza o binario; `num_steps`, `dt`, `prompt_bucket` por peticion, `images`, `prompt`, `state` y `seed` son de tiempo de ejecucion.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A continuacion se comparan unicamente los aspectos documentados:

| Modelo | Hardware objetivo | Pipeline | Licencia | Disponibilidad |
|---|---|---|---|---|
| dm05-base-p150 | Tenstorrent Blackhole p150 / p300c | VLA con SigLIP-1152, Gemma3-4B y Action Expert con flow matching | gemma | Repositorio Hugging Face del port; pesos en `lerobot/dm05_base` |
| DM0.5 base (`lerobot/dm05_base`) | no disponible | Mismo VLA de Dexmal, checkpoint de referencia | gemma (heredada) | Hugging Face Hub |
| DM0.5 LIBERO (`lerobot/dm05_libero`) | no disponible | Checkpoint ajustado para LIBERO-Spatial | gemma (heredada) | Hugging Face Hub |
| Alternativas VLA equivalentes | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos (tamano 0,0 GB): sin acceso a Hugging Face Hub en tiempo de ejecucion no se puede cargar el modelo.
- El paquete esta acoplado al hardware Tenstorrent Blackhole y a `tt-metal`/`ttnn`; no hay backend alternativo documentado.
- Varios parametros criticos (`worker_grid`, `num_cameras`, `prompt_bucket`, `action_row_bucket` y las fidelidades `mm_fidelity` y `att_fidelity`) solo pueden cambiarse recompilando o recapturando la traza, lo que limita la flexibilidad en produccion.
- El digest del codigo de kernel (`bee8054413d6d5f6`) fija la version exacta de los kernels; cambios de version de `tt-metal` pueden invalidar las trazas.
- La licencia es `gemma`, con las restricciones y obligaciones de la licencia de Gemma; deben revisarse antes de cualquier uso comercial o redistribucion, y se heredan del modelo base `lerobot/dm05_base`.
- La evaluacion publicada se limita a LIBERO-Spatial en simulacion con 20 episodios; el intervalo de confianza inferior del 95 % es del 83,9 %, por lo que la tasa real de exito fuera de ese conjunto no esta acotada con precision.
- No se documentan idiomas soportados ni evaluaciones de robustez multilingue del prompt.
- Riesgo de alucinacion y sesgos: no se publican analisis especificos del modelo base DM0.5 en la informacion disponible; al tratarse de un VLA de control, los errores se manifiestan como trayectorias de accion incorrectas mas que como texto inventado.
- El estado del robot es opcional (`add_state=True`) y esta limitado a 32 flotantes; sin el, la politica depende exclusivamente de imagen e instruccion.
- No se publica throughput, consumo energetico ni comportamiento con mas de un chip o con lotes superiores a una peticion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/dm05-base-p150
- Checkpoint base: https://huggingface.co/lerobot/dm05_base
- Checkpoint de demo LIBERO: https://huggingface.co/lerobot/dm05_libero
- Repositorio del port: https://github.com/changh95/tt-lerobot
- Publicacion tecnica de Dexmal DM0.5: https://www.dexmal.com/blog/dm0.5/index_en.html
- Demo en video: https://huggingface.co/changh95/dm05-base-p150/resolve/main/demo/dm05_libero_spatial.mp4
- Poster de la demo: https://huggingface.co/changh95/dm05-base-p150/resolve/main/demo/dm05_libero_spatial_poster.png
- Manifiesto de metricas de la demo: https://huggingface.co/changh95/dm05-base-p150/blob/main/demo/manifest.json
- Documentacion de la demo: https://huggingface.co/changh95/dm05-base-p150/blob/main/demo/README.md
- Contrato HTTP de servicio: https://huggingface.co/changh95/dm05-base-p150/blob/main/SERVING.md
- Presets de rendimiento: https://huggingface.co/changh95/dm05-base-p150/blob/main/PERF_PRESETS.md
