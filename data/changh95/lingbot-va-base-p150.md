# changh95/lingbot-va-base-p150

## Resumen

lingbot-va-base-p150 es un paquete de despliegue (no un modelo nuevo) que compila y ejecuta el modelo robotico LingBot-VA sobre aceleradores Tenstorrent Blackhole (chips p150 y QuietBox 2 p300c). Lo publica el usuario changh95 en Hugging Face, con licencia Apache 2.0, y su modelo base es lerobot/lingbot_va_base. El paquete es un megakernel persistente y modular construido con programas de dispositivo ttnn.generic_op que se reproducen desde trazas Metal, de modo que toda la cadena vision-lenguaje-accion se ejecuta en silicio sin retorno al host.

Integra cuatro etapas sobre el dispositivo: un codificador VAE 3D causal de Wan2.2 (LVA_VAE_ENC), un bucle de DiT de video Wan2.2-5B de 30 capas (LVA_VIDEO_LOOP), un bucle de DiT de accion Wan2.2-5B de 30 capas (LVA_ACTION_LOOP) y dos etapas de confirmacion en la cache KV (LVA_VIDEO_COMMIT y LVA_ACTION_COMMIT). Es relevante ahora porque demuestra inferencia de politicas roboticas tipo world model en hardware no-NVIDIA: en la demo cerrada de LIBERO-Long (libero_10) sobre un unico chip Blackhole con rejilla 11x10 alcanza una tasa de exito de 20/20 (100,0%) con una latencia mediana de 404,52 ms por bloque de 16 acciones.

El repositorio pesa 1,0 GB y no incluye los pesos: etiquetado con wan2.2 como libreria, su pipeline es robotics y los pesos se descargan en tiempo de ejecucion desde lerobot/lingbot_va_base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wan2.2-5B DiT de video y de accion (30 capas cada uno) con VAE 3D causal 3D y adaptadores en flujo FlowMatch; megakernel persistente sobre Tenstorrent Blackhole |
| Parametros totales | no disponible (no se reportan parametros del modelo base; el DiT se cita como Wan2.2-5B) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | Ventana de atencion de 30 (attn_window=30), anillo KV de 80 tiles (max_kv_tiles) y 64 slots de texto (txt_kv_slots); tokens por paso: 256 en video (MT=8, B=2 CFG) y 16 tokens de accion (MT=1, B=1) |
| Tipos de cuantizacion | bfp8 en pesos (4,50 GB por arena) y en cache KV; residual en L1 en fp32 (CB_XRES) |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural procesadas por UMT5-XXL) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete de trazas Metal y binarios para tt-metal/ttnn; los pesos no se empaquetan y se descargan de Hugging Face en tiempo de ejecucion (digest de kernel e362cd34f21ef957) |

## Arquitectura y entrenamiento

El modelo base es LingBot-VA (lerobot/lingbot_va_base), un world model de video-accion con matching de flujo (flow matching) y arquitectura DiT heredada de Wan2.2. En esta portacion se detalla la ejecucion en el dispositivo: la etapa 0 codifica en el chip un VAE 3D causal Wan2.2 en streaming (F en {1, 12, 16} fotogramas, 2 camaras 128x128, TILE_LAYOUT alineado a filas, desplazamiento FPU asociativo, multicast bfp8 de 8 bancos y cache de caracteristicas causales persistente); con F=16 tarda 35,3 ms de dispositivo (39,2 ms extremo a extremo) frente a 1.307 ms en CPU host, un 33,8x mas rapido, con PCC de 0,9999.

La etapa 1 aloja el DiT de video de 30 capas (MT=8, B=2 con CFG, 256 tokens, flujo de pesos bfp8 de 4,50 GB en 8 bancos, residual L1 fp32 permanente, arbol de estadisticas transpuesto 16x mas compacto, multicast K-block bpf8 de 3 slots y Dual-NoC, FlashAttention en streaming con multicast KV por filas hasta 80 tiles, GELU-tanh por Horner y bucle CFG + FlowMatch Euler en el dispositivo). La etapa 2 aloja el DiT de accion de 30 capas, que comparte la misma arena de pesos de 4,50 GB y la cache KV en streaming, con SDPA de accion con split-K a 4 vias. Las etapas 3 y 4 hacen la confirmacion en un solo paso (B=2 con CFG) de fotogramas clave de video y de acciones ejecutadas dentro de una cache en anillo FIFO de 15 chunks.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; la model card tampoco especifica una innovacion de entrenamiento, solo el esquema de ejecucion (megakernel persistente, trazas Metal selladas, CFG y bucle Euler en dispositivo). El kernel tambien expone fidelidades de capas muerta y de atencion (LVA_MM_FID y LVA_ATT_FID, con valores LoFi=0, HiFi2=2, HiFi3=3) y parametros de tiempo de ejecucion sin recompilar ni recapturar: num_video_steps 1..25 (por defecto 5), num_action_steps 1..50 (por defecto 10), guidance_scale 1,0..10,0 (por defecto 5,0), snr_shift 5,0 y action_snr_shift 0,05.

## Capacidades

- Generacion de video-accion para robotica: emite bloques de 16 acciones (4 fotogramas x 4 acciones por fotograma) a partir de 2 camaras RGB (agentview y wrist, redimensionadas de 256x256 a 128x128 con image_hflip=True) y una instruccion en lenguaje natural.
- Codificacion de observaciones en dispositivo: VAE 3D causal de Wan2.2 en streaming con latente de 8x16 por camara (concatenacion de anchura).
- Razonamiento multimodal por difusion de flujo: CFG ejecutado en el dispositivo (guidance_scale configurable) y bucle FlowMatch Euler con pasos configurables de 1 a 25 (video) y de 1 a 50 (accion).
- Control cerrado en bucle: politica de chunk de acciones con cache KV circular de 15 chunks y attn_window de 30.
- Soporte en ambiente LIBERO (libero_10 / LIBERO-Long) con simulador MuJoCo (MUJOCO_GL=egl) y rejilla de workers 11x10 o 12x10.
- Multilingue: no disponible; las instrucciones se canalizan por UMT5-XXL, pero no se documentan los idiomas soportados.
- Tool calling, function calling y agentes multi-paso: no disponible.
- Modo de pensamiento especial: no disponible.

## Casos de uso

- Evaluacion de politicas roboticas en LIBERO-Long: ejecutar el bucle cerrado sobre MuJoCo en un unico chip Blackhole (rejilla 11x10) para medir tasa de exito por episodio con la configuracion de demo (v=5, a=10); esta validado con 20/20 episodios correctos y latencia mediana de 404,52 ms por bloque.
- Investigacion de world models en hardware Tenstorrent: usar las trazas Metal selladas del paquete para estudiar costes por etapa (VAE 35,3 ms de dispositivo en F=16), el efecto de fidelidades LVA_MM_FID/LVA_ATT_FID y del anillo KV, sin recompilar el kernel.
- Despliegue de inferencia de baja latencia en robotica de laboratorio: con el preset v1_a1_denoise se obtiene 63,41 ms medianos por chunk de denoising, de modo que un ciclo de control puede reaccionar en decenas de milisegundos; los presets v5_a10_full_chunk (340,01 ms) y v10_a20_full_chunk (615,39 ms) cubren distintos horizontes de accion.
- Barrido de hiperparametros de difusion en produccion: ajustar num_video_steps, num_action_steps, guidance_scale y los snr_shift desde el CTRL_BUF sin recompilar ni recapturar trazas, para balancear calidad y latencia en validacion.
- Empaquetado reproducible como contenedor OCI: la imagen tt-model/lingbot-va-base-p150:1c2d11e4a330 permite levantar el servidor de inferencia en arranque en frio y captura de trazas en 30,31 s, con prueba de humo en silicio (298,16 ms de dispositivo, 304,88 ms de ida y vuelta HTTP, HTTP 200).
- Aceleracion de la linea de vision para politicas VLA: sustituir la codificacion VAE en CPU host (1.307 ms con F=16) por la etapa de dispositivo (35,3 ms) para reducir el coste de preprocesado en bucles de evaluacion o entrenamiento con datos de camara en sim.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| LIBERO-Long (libero_10), 1 chip Blackhole, rejilla 11x10 | 20/20 (100,0%), intervalo de Wilson al 95% [83,9%, 100,0%] |
| Latencia de politica (chunk de 16 acciones, v=5, a=10) | mediana 404,52 ms (25,28 ms por accion); p10 365,33 ms; p90 422,95 ms; 370 llamadas en bucle cerrado |
| Latencia extremo a extremo real | mediana 411,69 ms (p10 382,14 ms, p90 429,77 ms) |
| VAE 3D en dispositivo (F=16) | 35,3 ms de dispositivo; 39,2 ms extremo a extremo frente a 1.307 ms en CPU host (33,8x), PCC 0,9999 |
| Preset v1_a1_denoise | mediana 63,41 ms (p10 63,39; p90 63,43) |
| Preset v4_a8_denoise | mediana 244,44 ms (p10 244,38; p90 244,51) |
| Preset v5_a10_denoise | mediana 299,53 ms (p10 299,50; p90 299,61) |
| Preset v5_a10_full_chunk | mediana 340,01 ms (p10 339,94; p90 340,07) |
| Preset v10_a20_denoise | mediana 574,68 ms (p10 574,60; p90 574,78) |
| Preset v10_a20_full_chunk | mediana 615,39 ms (p10 615,29; p90 615,49) |
| Preset v20_a50_denoise | mediana 1282,12 ms (p10 1282,05; p90 1282,25) |
| Preset v20_a50_full_chunk | mediana 1322,79 ms (p10 1322,65; p90 1322,93) |
| Prueba de humo en contenedor | 298,16 ms de dispositivo, 304,88 ms HTTP RTT, arranque en frio y captura en 30,31 s |

No se publican metricas de lenguage tipo MMLU, HumanEval o GSM8K para este paquete (no es su proposito); los datos anteriores son los reportados en la model card.

## Requisitos de hardware

- Acelerador obligatorio: Tenstorrent Blackhole, chip unico con rejilla escalable 11x10 (tensix) o 12x10 (ether) y placas p150 o QuietBox 2 p300c.
- Memoria en dispositivo: arena de pesos de 4,50 GB en bfp8 compartida entre los dos DiT; cache KV en bfp8 (hasta 80 tiles) y residual L1 en fp32 para CB_XRES (no se indica el tamaño total exacto de L1 ni de DRAM en la informacion disponible).
- Memoria host: no especificada; el paquete ocupa 1,0 GB en el repositorio y descarga los pesos de lerobot/lingbot_va_base en tiempo de ejecucion.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible; esta compilacion apunta exclusivamente a Blackhole y no incluye rutas CUDA.
- Opciones de despliegue: contenedor OCI tt-model/lingbot-va-base-p150:1c2d11e4a330 (sha256 1c2d11e4a330a90d514d94f9df775fed453d89ff5c5a00865cee8e73c069dfcb), servidor tt-dit-server y runtime tt-metal/ttnn con megakernel persistente; no se documentan rutas vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: mediana de 63,41 ms para v1_a1_denoise (denoising de un chunk de accion); 299,53 ms para v5_a10_denoise; mediana de 404,52 ms por chunk de 16 acciones en el bucle cerrado de LIBERO-Long; 1282,12 ms para v20_a50_denoise.
- Parametro determinante de rendimiento: num_video_steps (1..25, por defecto 5) y num_action_steps (1..50, por defecto 10), ajustables sin recompilar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento documentado | Licencia | Hardware de despliegue |
|---|---|---|---|---|---|
| changh95/lingbot-va-base-p150 (este paquete) | DiT Wan2.2-5B de video y de accion (30L cada uno); arena de 4,50 GB en bfp8 | attn_window 30; 80 tiles KV; 64 slots de texto | 20/20 (100,0%) en LIBERO-Long; mediana de 404,52 ms por chunk de 16 acciones | Apache 2.0 | Tenstorrent Blackhole p150 / p300c |
| lerobot/lingbot_va_base (modelo base) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | no disponible (no es un paquete de hardware especifico) |
| lerobot/lingbot_va_libero_long (weights de demo para LIBERO-Long) | no disponible | no disponible | usado en la demo LABER-Long con 20/20 | no disponible | Blackhole (via este paquete) |

No hay en la informacion disponible datos de modelos comparables de otros fabricantes ni del rendimiento del modelo base en GPU, por lo que la comparativa se limita a las variantes dentro del mismo proyecto.

## Limitaciones y advertencias

- Es un paquete de despliegue de compilacion y trazas, no un modelo independiente: el repositorio no contiene pesos y estos se descargan de Hugging Face en tiempo de ejecucion, con el correspondiente requisito de red y de disponibilidad.
- Dependencia dura de Tenstorrent Blackhole (p150/p300c) y de su cadena tt-metal/ttnn con megakernel; no hay GPU, CPU ni otras alternativas documentadas.
- Geometria compilada fija: worker_grid (11x10 o 12x10), num_cameras=2 con camaras a 128x128, chunk de 4 fotogramas x 4 acciones, 80 tiles KV y 64 slots de texto no cambian sin recompilar; solo los pasos de denoising, la escala de guia, los snr_shift y las ventanas activas son parametros en tiempo de ejecucion.
- Latencia depende fuertemente de num_video_steps y num_action_steps: pasar de v1_a1 a v20_a50 multiplica por mas de 20 la mediana (63,41 ms frente a 1282,12 ms).
- No se documentan sesgos, idiomas soportados, riesgos de alucionacion ni evaluaciones fuera de LIBERO-Long; el ambito validado es una tarea robotica simulada con 20 episodios, con intervalo de Wilson al 95% de hasta el 100,0% y un minimo de 83,9%.
- Riesgo de sobreajuste a la demo: el 20/20 corresponde a libero_10 con los pesos de demo lerobot/lingbot_va_libero_long y la configuracion v=5, a=10; no es extrapolable a otras tareas o a robots reales sin evaluacion propia.
- El contendido de las trazas (digest e362cd34f21ef957) y el chip se presentan como deterministas en latencia (p10 y p90 a menos de 1 ms de la mediana), pero no se reporta variabilidad en calidad ni pruebas de estabilidad de larga duracion.
- Licencia Apache 2.0: permite uso comercial, pero no se detalla la licencia del modelo base ni de los pesos descargados en tiempo de ejecucion; conviene verificar la licencia de lerobot/lingbot_va_base antes de produccion.
- Actividad muy baja en el repositorio (0 descargas y 0 me gusta en el momento de la consulta) y fecha de actualizacion reciente; las cifras reportadas no estan verificadas por terceros.
- La model card no detalla intensidades de memoria ni cuantizaciones alternativas a bfp8, ni soporte de multiples chips; la demo usa un solo chip.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/changh95/lingbot-va-base-p150
- Modelo base (pesos): https://huggingface.co/lerobot/lingbot_va_base
- Pesos de demo para LIBERO-Long: https://huggingface.co/lerobot/lingbot_va_libero_long
- Articulo del modelo original: https://github.com/Robbyant/lingbot-va
- Portacion a Tenstorrent: https://github.com/changh95/tt-lerobot
- Video de demo: https://huggingface.co/changh95/lingbot-va-base-p150/resolve/main/demo/lingbot_va_libero_10.mp4
- Póster del video: https://huggingface.co/changh95/lingbot-va-base-p150/resolve/main/demo/lingbot_va_libero_10_poster.png
- Manifiesto de demo: demo/manifest.json
- Informe de prueba de humo: smoke_result.json
- Manifiesto de kernel: tt_kernel_manifest.json
- Contenedor OCI: tt-model/lingbot-va-base-p150:1c2d11e4a330
