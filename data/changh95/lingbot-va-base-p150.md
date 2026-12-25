# changh95/lingbot-va-base-p150

## Resumen

`changh95/lingbot-va-base-p150` es un paquete de kernel persistente modular (megakernel) para ejecutar el modelo de politica robotica LingBot-VA sobre el acelerador Tenstorrent Blackhole, concretamente en las configuraciones `p150` y QuietBox 2 `p300c`. Lo publica el desarrollador changh95 dentro del proyecto de port `tt-lerobot`, y su modelo base es `lerobot/lingbot_va_base`, un world model video-action con Flow Matching construido sobre la arquitectura Wan2.2 de 5B parametros. El repositorio no contiene pesos: en tiempo de ejecucion descarga los pesos desde Hugging Face Hub.

El interes practico esta en que el paquete descompone la inferencia en cinco etapas compiladas en trazas Metal y ejecutadas sobre `ttnn.generic_op`: un codificador VAE 3D causal en dispositivo, un bucle de denoising de video DiT de 30 capas, un bucle de acciones tambien de 30 capas y dos etapas de commit de clave/valor sobre una cache FIFO de 15 fragmentos. Todo comparte un arena de pesos bfp8 de 4,50 GB y una cache KV en streaming.

La relevancia inmediata es de plataforma: demuestra inferencia de un modelo world-model de robotica en un chip Blackhole con latencias de centenas de milisegundos por chunk de 16 acciones y una tasa de exito de 20/20 en LIBERO-Long cerrado en bucle, lo que abre la puerta a control robotico local sin GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion/Flow Matching sobre Video DiT y Action DiT de Wan2.2 de 30 capas, con VAE 3D causal Wan2.2 y codificador de texto UMT5-XXL; megakernel persistente en Tenstorrent Blackhole con trazas Metal |
| Parametros totales | Backbone Wan2.2-5B en las dos ramas DiT (video y accion); no se desglosa el total exacto del sistema en la informacion disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | `attn_window=30` fragmentos KV, hasta 80 tiles KV y 64 slots de texto colapsado |
| Tipos de cuantizacion | bfp8 (8 bancos) para pesos y cache KV en streaming, fp32 para el residual permanente en L1; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (instrucciones en lenguaje natural mediante UMT5-XXL; no se listan idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos del modelo base `lerobot/lingbot_va_base` descargados de HF Hub en runtime; el repo no incluye pesos (tamano 0,0 GB) |

## Arquitectura y entrenamiento

El paquete implementa un pipeline de cinco etapas sobre `ttnn.generic_op` con programas de dispositivo reproducidos desde trazas Metal. La etapa 0 (`LVA_VAE_ENC`) es un codificador VAE 3D causal de Wan2.2 en dispositivo que acepta `F in {1, 12, 16}` fotogramas de dos camaras a 128x128, con `Row-Aligned TILE_LAYOUT`, desplazamiento FPU asociativo, multicast bfp8 de 8 bancos y cache de caracteristicas causal persistente. La etapa 1 (`LVA_VIDEO_LOOP`) es un Video DiT Wan2.2-5B de 30 capas con `MT=8`, `B=2` y CFG (`256` tokens), peso en streaming de 4,50 GB en bfp8, residual fp32 fijo en L1 (`CB_XRES`), multicast Dual-NoC de bloques K y FlashAttention en streaming bfp8 de hasta 80 tiles con GELU-tanh por Horner y bucle Euler de FlowMatch en dispositivo. La etapa 2 (`LVA_ACTION_LOOP`) reutiliza el arena de pesos bfp8 y la cache KV para el Action DiT de 30 capas, con `MT=1`, `B=1` y 16 tokens de accion, SDPA de accion con split-K cuadiertuple y `N` pasos FlowMatch configurables (1..50). Las etapas 3 y 4 realizan el commit de frames clave y acciones ejecutadas en una cache FIFO de 15 fragmentos.

El entrenamiento hereda de `lerobot/lingbot_va_base` sobre el que se hace finetune y del checkpoint de demo `lerobot/lingbot_va_libero_long`. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La innovacion tecnica destacable es la fusion de todos los bucles de denoising en un unico megakernel persistente sin recompilacion en tiempo de ejecucion para los parametros de pasos, escala de guia y anillos KV.

## Capacidades

- Generacion de video y acciones para control robotico en bucle cerrado mediante Flow Matching (world model video-action).
- Prediccion de chunks de 16 acciones (4 fotogramas x 4 acciones por fotograma) a partir de instrucciones en lenguaje natural y dos camaras RGB.
- Acondicionamiento visual con dos camaras (agentview y wrist) a 128x128 tras redimensionado de 256x256.
- Acondicionamiento textual mediante UMT5-XXL con cache KV colapsada de 30 capas y 64 slots.
- Guia sin clasificador (CFG) con escala configurable entre 1.0 y 10.0.
- Control dinamico de pasos de denoising de video (1..25) y de accion (1..50) sin recompilar trazas.
- Cache de contexto KV en anillo con ventana de 30 fragmentos y commit de frames clave y acciones ejecutadas.
- Inferencia en un chip Blackhole con rejilla escalable de 11x10 o 12x10.
- Evaluacion de politica de robotica en simulacion MuJoCo LIBERO-Long.

## Casos de uso

- Control de brazos manipuladores en simulacion robotica: el modelo predice 16 acciones por chunk en ~404 ms, apto para tareas de pick-and-place y ensamblaje en LIBERO-Long con un chip Blackhole y evaluacion cerrada en bucle.
- Imitacion y aprendizaje por demostracion: usar el world model para rollouts generativos y evaluacion de politicas entrenadas con LeRobot sin necesidad de GPU NVIDIA en la estacion de inferencia.
- Prototipado de politicas en hardware alternativo a CUDA: valida arquitecturas de robotica sobre TT-Metal con latencias p90 de 423 ms por chunk a `v=5, a=10`, permitiendo iterar presets de paso y guia sin recompilar.
- Teleoperacion asistida de bajo coste: la baja latencia (`v1_a1_denoise` en 63,41 ms) permite control reactivo al reaccionar a dos camaras y paradigmas de correccion de trayectoria.
- Evaluacion reproducible de world models: el pipeline ofrece manifiesto por episodio y trazas Metal selladas, util para publicar comparativas de politicas con intervalo de confianza Wilson.
- I+D en inferencia sobre aceleradores sin GPU: el paquete sirve de base para portar otros modelos Wan2.2 o LeRobot a Blackhole reutilizando el arena de pesos bfp8 de 4,50 GB y el esquema de multicast.
- Servicio HTTP de politica robotica: el servidor FastAPI de `tt-lerobot` expone `/health`, `/info` y `/predict`, permitiendo integrar la politica en un bucle de control externo mediante llamadas REST.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| VAE 3D, `F=16` (2 camaras 128x128) | 35,3 ms en dispositivo / 39,2 ms extremo a extremo, frente a 1.307 ms en CPU host (33,8x mas rapido), PCC 0,9999 |
| LIBERO-Long (`libero_10`), 1 chip | Exito 20/20 (100,0%), IC Wilson 95% [83,9%, 100,0%] |
| Latencia de politica (v=5, a=10) | Mediana 404,52 ms / chunk de 16 acciones (25,28 ms/accion), p10 365,33 ms, p90 422,95 ms; extremo a extremo real mediana 411,69 ms (p10 382,14, p90 429,77) |
| Preset `v1_a1_denoise` | Mediana 63,41 ms (p10 63,39, p90 63,43) |
| Preset `v4_a8_denoise` | Mediana 244,44 ms (p10 244,38, p90 244,51) |
| Preset `v5_a10_denoise` | Mediana 299,53 ms (p10 299,50, p90 299,61) |
| Preset `v5_a10_full_chunk` | Mediana 340,01 ms (p10 339,94, p90 340,07) |
| Preset `v10_a20_denoise` | Mediana 574,68 ms (p10 574,60, p90 574,78) |
| Preset `v10_a20_full_chunk` | Mediana 615,39 ms (p10 615,29, p90 615,49) |
| Preset `v20_a50_denoise` | Mediana 1282,12 ms (p10 1282,05, p90 1282,25) |
| Preset `v20_a50_full_chunk` | Mediana 1322,79 ms (p10 1322,65, p90 1322,93) |

No se han publicado resultados de benchmarks clasicos de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia especifica para Tenstorrent Blackhole `p150` o QuietBox 2 `p300c`; no se documenta soporte para GPU NVIDIA ni AMD en este paquete.
- Arena de pesos bfp8 de 4,50 GB compartido por las dos ramas DiT, con residual fp32 fijo en L1 y cache KV en streaming.
- Rejilla de workers compilada de 11x10 (escalable en tensix) o 12x10 (ethernet), dependiente de `TT_MK_DISPATCH`/`PI05_DISPATCH`.
- Un solo chip Blackhole demostrado para evaluacion libe`libero_10` completa.
- No disponible: consumo de VRAM comparable en GPU, opciones vLLM, llama.cpp, Ollama o TGI (los pesos se ejecutan mediante `tt-lerobot` y el servidor FastAPI del proyecto).
- Latencia mediada por chunk: 63,41 ms en el preset `v1_a1_denoise` hasta 1322,79 ms en `v20_a50_full_chunk`; throughput efectivo: 16 acciones cada 404,52 ms (mediana, preset de demo).
- Modo de despliegue proporcionado: servidor FastAPI con endpoints `/health`, `/info`, `/predict` y script `scripts/tt_env.sh` para inicializar el entorno de un chip.

## Comparativa con modelos similares

| Modelo | Backbone | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `changh95/lingbot-va-base-p150` | Wan2.2-5B DiT (video y accion) + VAE 3D | `attn_window=30`, 80 tiles KV | 20/20 en LIBERO-Long; 404,52 ms/chunk en 1 Blackhole | Apache 2.0 | Paquete de kernel; pesos desde `lerobot/lingbot_va_base` |
| `lerobot/lingbot_va_base` | Wan2.2-5B | No disponible | No disponible | No disponible en la informacion proporcionada | Modelo base en HF Hub |
| `lerobot/lingbot_va_libero_long` | Wan2.2-5B finetune LIBERO-Long | No disponible | Usado en la demo con 20/20 | No disponible en la informacion proporcionada | Checkpoint de demo en HF Hub |

No se dispone de datos verificados de otros modelos de robotica comparables (por ejemplo, variantes de pi0 o pi0.5) en la informacion proporcionada; la tabla se limita a la familia LingBot-VA.

## Limitaciones y advertencias

- El paquete no incluye pesos: sin descarga de `lerobot/lingbot_va_base` o `lerobot/lingbot_va_libero_long` en runtime el servicio no arranca.
- Dependencia fuerte de Tenstorrent Blackhole (`p150` o `p300c`); no hay rutas CUDA, ROCm ni CPU documentadas para este paquete.
- Varios parametros estan fijos en la compilacion de trazas (rejilla de workers, numero de camaras, geometria de chunk 4x4, tiles KV y slots de texto): cambiarlos exige recompilar y recapturar trazas.
- El modelo es un world model video-action, no un LLM generalista: no sirve para generacion de texto conversacional ni codigo fuera del contexto de robotica.
- No se listan idiomas soportados ni datos de sesgo; el unico acondicionamiento textual es mediante UMT5-XXL.
- El rendimiento reportado (20/20 en LIBERO-Long) procede de un unico simulador MuJoCo con `MUJOCO_GL=egl`; no hay evidencia de transferencia a robot fisico en la informacion disponible.
- La escala de guia, los pasos de denoising y los shifts de FlowMatch afectan drasticamente a la latencia (de 63 ms a 1322 ms); conviene fijar presets y medir p10/p90 antes de produccion.
- Licencia Apache 2.0 declarada por el autor del paquete, pero las condiciones de los pesos base y del checkpoint de demo no se detallan en la informacion disponible; verificar antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la publicacion: proyecto muy reciente, sin comunidad que valide los resultados.

## Enlaces

- Pagina del modelo: https://huggingface.co/changh95/lingbot-va-base-p150
- Modelo base: https://huggingface.co/lerobot/lingbot_va_base
- Checkpoint de demo LIBERO-Long: https://huggingface.co/lerobot/lingbot_va_libero_long
- Paper / repositorio de LingBot-VA: https://github.com/Robbyant/lingbot-va
- Port para Tenstorrent: https://github.com/changh95/tt-lerobot
- Video de demo: https://huggingface.co/changh95/lingbot-va-base-p150/resolve/main/demo/lingbot_va_libero_10.mp4
- Manifiesto de demo: https://huggingface.co/changh95/lingbot-va-base-p150/blob/main/demo/manifest.json
- Documentacion del contrato HTTP: `SERVING.md` (en el repositorio del paquete)
- Presets de rendimiento: `PERF_PRESETS.md` (en el repositorio del paquete)
