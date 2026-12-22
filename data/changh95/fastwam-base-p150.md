# changh95/fastwam-base-p150

## Resumen

fastwam-base-p150 es un paquete de megakernel persistente y modular para el modelo FastWAM (world-action model para robótica) portado a aceleradores Tenstorrent Blackhole, concretamente a las tarjetas p150 y QuietBox 2 p300c. Lo publica el usuario changh95 y se apoya en el modelo base lerobot/fastwam_base, un world-action model basado en Wan2.2-TI2V-5B con un experto ActionDiT de tipo mixture-of-transformers (MoT) y flow matching para generar acciones. El repositorio no contiene los pesos: estos se descargan de Hugging Face Hub en tiempo de ejecución.

El problema que resuelve es la ejecución de baja latencia de un pipeline completo de política robótica (codificación de vídeo con VAE, prefill multimodal con atención cruzada de acciones y bucle iterativo de flow matching) sobre hardware Tenstorrent, sin GPU. Para ello compila tres programas de dispositivo (`ttnn.generic_op`) que se reproducen desde trazas de Metal: VAE_ENC, VIDEO_PREFILL y ACTION_LOOP, con pesos en `bfloat8_b` repartidos en ocho bancos y residuos en fp32 residentes en L1.

Su relevancia es práctica: demuestra latencias de política de 93,63 ms (N=1) a 158,52 ms (N=10) por llamada en un solo chip Blackhole con rejilla escalable de 11x10, y una tasa de éxito del 85,0% (17/20) en la tarea cerrada `libero_spatial` de MuJoCo. Es, por tanto, una referencia para quien quiera llevar modelos de acción robótica a hardware no-GPU manteniendo precisión numérica (PCC de 0,9998 a 1,0000 en prefill y 0,999983 tras postprocesado en el bucle de acciones).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Wan2.2-TI2V-5B Video DiT (30 capas) más experto ActionDiT MoT (30 capas, D=1024, 24 cabezas x 128, F=4096) con flow matching Euler; VAE 2D colapsado con atención intermedia de 392 tokens |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 160 (bucket de contexto; 128 tokens de texto UMT5 más 1 de propiocepción, 129 válidos) |
| Tipos de cuantización | `bfloat8_b` en 8 bancos para DiT y ActionDiT; fp32 en residuos L1 y parciales FFN.2; `mm_fidelity` HiFi3 por defecto (~6,6 GB de DRAM) |
| Idiomas soportados | no disponible (el prompt de tarea se codifica con UMT5) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible en este repo (los pesos se descargan de lerobot/fastwam_base en tiempo de ejecución; el repo pesa 0,0 GB) |

## Arquitectura y entrenamiento

El pipeline consta de tres etapas compiladas. `FastWAMVAEEncProgram` aplica un encoder VAE de Wan2.2 colapsado a 2D (Conv3d causal con T=1, AvgDown3D, atención intermedia de 392 tokens), con `quant_conv` plegado algebraicamente, normalización `(mu-mean)/std` y `patch_embedding`; procesa dos cámaras de 224x224 y produce 98 tokens de vídeo de dimensión 3072 (rejilla 1x7x14, rellenada a 128) en 47,99 ms con PCC 0,999985. `FastWAMVideoPrefillProgram` ejecuta el encoder de propiocepción, los `text_embedding` de vídeo y acción, el prefill de K/V de atención cruzada de acciones en 30 capas y el Video DiT de 30 capas, con AdaLN precomputado en t=0, RoPE 3D con half-split permutado EO y FFN.2 en caso B con `K_t=448` y parciales fp32 en L1; tarda 38,51 ms con unos 138 GB/s de DRAM y PCC entre 0,9998 y 1,0000. `FastWAMActionLoopProgram` ejecuta el ActionDiT de 30 capas durante N pasos Euler de flow matching (1 a 16, con `shift=5.0` no uniforme), con un tile M=1 de 32 tokens de acción, residuo fp32 `CB_XRES` residente en L1 y activaciones multicast por Hub; 7,25 / 28,87 / 72,16 ms para N = 1 / 4 / 10, con PCC extremo a extremo de 0,999972 y 100,0% de coincidencia exacta en la pinza.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El modelo base es lerobot/fastwam_base y la evaluación cerrada usa los pesos lerobot/fastwam_libero_uncond_2cam224. El digest del código del kernel es `54dde063eb191088`. La innovación técnica principal es el uso de megakernels persistentes con programas de dispositivo reutilizables desde trazas de Metal, parámetros compilados fijos (rejilla 11x10, 2 cámaras, 98 tokens de vídeo, 30+30 capas, horizonte de 32 acciones) y parámetros en tiempo de ejecución (pasos N, `sigma_shift`, semilla) sin recompilar.

## Capacidades

- Generación de acciones robóticas de 32 tokens por paso de flow matching, condicionada por dos imágenes RGB de 224x224, un estado de 8 dimensiones y un prompt de tarea.
- Codificación multimodal de vídeo (dos cámaras) y texto (UMT5) en un único prefill.
- Inferencia iterativa configurable: de 1 a 16 pasos Euler con `shift` no uniforme, seleccionable por petición sin recompilación.
- Control determinista mediante semilla para el ruido de acción.
- Postprocesado integrado: desnormalización MIN_MAX y conmutación de pinza con umbral en `[-1]`.
- Servicio HTTP con contrato `/predict` y endpoints `/health` e `/info` mediante servidor FastAPI.
- Ejecución en hardware Tenstorrent Blackhole (p150 y p300c) con rejilla de workers escalable (11x10 o 12x10 con Ethernet).
- No se documentan capacidades de visión general, audio, tool calling ni razonamiento conversacional: el modelo es específico de política robótica.

## Casos de uso

- Manipulación robótica en simulación cerrada: el modelo genera acciones de pinza y brazo a partir de dos vistas y estado propioceptivo; en `libero_spatial` con MuJoCo logra 17/20 (85,0%) con latencia mediana de 158,93 ms, adecuado para bucles de control a decenas de hercios.
- Control de robots de laboratorio con hardware Tenstorrent: al ejecutarse sobre un chip Blackhole p150 sin GPU, encaja en estaciones de robótica con restricciones de consumo o de suministro de GPU.
- Evaluación de precisión numérica de ports: los PCC documentados por etapa (0,999985 en VAE, 0,9998–1,0000 en prefill, 0,999983 tras postprocesado) permiten usar el paquete como referencia de validación de kernels `ttnn`.
- Ajuste de compromiso latencia-calidad en producción: `num_steps` de 1 a 16 permite elegir entre 93,63 ms (N=1) y 158,52 ms (N=10) sin recompilar, útil para robots con presupuestos de tiempo variables.
- Integración en pipelines de investigación con LeRobot: al apuntar a lerobot/fastwam_base y a checkpoints de LIBERO, se puede sustituir la inferencia GPU por la ruta Blackhole manteniendo el mismo contrato de observaciones.
- Servicio de política como microservicio: el servidor FastAPI con `/predict`, `/health` e `/info` permite desplegar la política detrás de un orquestador que envíe imágenes, estado y prompt por petición.
- Reproducción de experimentos de world-action models: el paquete fija parámetros compilados y expone los de ejecución, lo que facilita comparar configuraciones de flow matching (`sigma_shift`, semilla) de forma controlada.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Éxito en `libero_spatial` (MuJoCo, bucle cerrado, 1 chip) | 17/20 (85,0%), IC 95% Wilson [64,0%, 94,8%] |
| Latencia de política (mediana, 91 llamadas en vivo) | 158,93 ms (p10 158,80 ms, p90 159,06 ms) |
| Preset ctx=160, N=1 (shift=5) | 93,63 ms (p10 93,55 / p90 93,80) |
| Preset ctx=160, N=4 (shift=5) | 115,35 ms (p10 115,14 / p90 115,49) |
| Preset ctx=160, N=10 (shift=5) | 158,52 ms (p10 158,36 / p90 158,65) |
| VAE_ENC | 47,99 ms, PCC 0,999985 |
| VIDEO_PREFILL | 38,51 ms, ~138 GB/s DRAM, PCC 0,9998–1,0000 |
| ACTION_LOOP (N=1 / 4 / 10) | 7,25 / 28,87 / 72,16 ms |
| PCC extremo a extremo (acción) | 0,999972; tras postprocesado 0,999983 |
| Coincidencia exacta de pinza | 100,0% |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole p150 o QuietBox 2 p300c; la demo se ejecuta en un solo chip con rejilla escalable de 11x10 (o 12x10 con Ethernet).
- Memoria: el preset HiFi3 usa ocho bancos `bfloat8_b` con aproximadamente 6,6 GB de DRAM; no se indica requisito de VRAM porque no es hardware GPU.
- GPU: no aplica; no se documenta ejecución en A100, H100 ni RTX 4090.
- Despliegue: servidor FastAPI incluido en el repositorio tt-lerobot (`python code/server/app.py --weights ... --port 20000`), con endpoints `/health`, `/info` y `/predict`.
- Entorno: `source scripts/tt_env.sh 1chip 0`; pila `ttnn` / `tt-metal`; simulación con MuJoCo y `MUJOCO_GL=egl`.
- Latencia y throughput: latencias medianas de 93,63 a 158,52 ms por política según N; no se publica throughput agregado ni concurrencia soportada.
- No se documentan opciones de despliegue alternativas como llama.cpp, Ollama, vLLM o TGI, que no son aplicables a este formato de megakernel.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Los únicos puntos de referencia son el modelo base lerobot/fastwam_base (misma arquitectura, ejecución en GPU no documentada aquí) y el checkpoint lerobot/fastwam_libero_uncond_2cam224 usado en la demo; no se dispone de parámetros, contexto, rendimiento ni licencia detallados de esos dos para construir una tabla fiable.

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin acceso a Hugging Face Hub en tiempo de ejecución, el despliegue falla.
- Los parámetros compilados son fijos (rejilla 11x10, 2 cámaras de 224x224, 98 tokens de vídeo, 30+30 capas, horizonte de 32 acciones, bucket de contexto 160): cambiar la configuración exige recompilar trazas.
- El contexto es muy corto (160, con 129 válidos) y el prompt de tarea se codifica con UMT5; no hay soporte multilingüe documentado y se desconoce el comportamiento fuera de inglés.
- El modelo está especializado en política robótica y no en generación de texto, código o razonamiento general; no debe emplearse fuera de ese dominio.
- La evaluación se limita a `libero_spatial` en simulación con 20 episodios; el intervalo de confianza [64,0%, 94,8%] indica incertidumbre considerable y no hay validación en robot real.
- Riesgo de alucinación en el sentido de acciones erróneas: el 100% de coincidencia de pinza corresponde a la comparación numérica frente a la referencia, no a una garantía de éxito físico.
- Dependencia fuerte de Tenstorrent (`ttnn`, `tt-metal`, trazas de Metal y digest de kernel `54dde063eb191088`): versiones distintas de la pila pueden invalidar las trazas.
- Licencia Apache 2.0 en este paquete, pero el uso comercial también depende de la licencia y condiciones de los pesos descargados de lerobot/fastwam_base y del checkpoint de LIBERO.
- No se documentan sesgos, datos de entrenamiento ni composición del dataset, por lo que no se puede evaluar su comportamiento fuera de la distribución de LIBERO.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/changh95/fastwam-base-p150
- Modelo base: https://huggingface.co/lerobot/fastwam_base
- Pesos de la demo LIBERO: https://huggingface.co/lerobot/fastwam_libero_uncond_2cam224
- Paper: https://arxiv.org/abs/2603.16666
- Port y servidor: https://github.com/changh95/tt-lerobot
- Vídeo de la demo: https://huggingface.co/changh95/fastwam-base-p150/resolve/main/demo/fastwam_libero_spatial.mp4
- Póster de la demo: https://huggingface.co/changh95/fastwam-base-p150/resolve/main/demo/fastwam_libero_spatial_poster.png
- Manifiesto de métricas: https://huggingface.co/changh95/fastwam-base-p150/blob/main/demo/manifest.json
- Documentación de la demo: https://huggingface.co/changh95/fastwam-base-p150/blob/main/demo/README.md
- Contrato HTTP: https://huggingface.co/changh95/fastwam-base-p150/blob/main/SERVING.md
- Presets de rendimiento: https://huggingface.co/changh95/fastwam-base-p150/blob/main/PERF_PRESETS.md
