# changh95/evo1-base-p150

## Resumen

`evo1-base-p150` es un paquete de megakernel persistente y modular para el modelo de robotica (VLA, vision-language-action) EVO-1 sobre hardware Tenstorrent Blackhole, concretamente la tarjeta `p150` y el QuietBox 2 `p300c`. No es un modelo de lenguaje generalista, sino una compilacion especifica de los programas de dispositivo del modelo base (`zuoxingdong/evo1_libero`) usando `ttnn.generic_op` y trazas de Metal, pensada para ejecutar inferencia cerrada de politica robotica con latencia muy baja en un unico chip Blackhole.

La pila consta de tres etapas: vision (`EVO_VISION`, un InternViT-300M de 24 capas que procesa dos camaras a 448x448 en una sola pasada), prefijo (`EVO_PREFIX`, un Qwen2.5-0.5B hibrido de 14 capas con embed de vision y tokens) y experto de accion (`EVO_EXPERT`, un Action Expert de profundidad 8 tipo DiT con flow matching y `num_steps` Euler configurables en tiempo de ejecucion). Los pesos no se incluyen en el repositorio: se descargan en tiempo de ejecucion desde el Hub (`zuoxingdong/evo1_libero`), y el repositorio ocupa 0.0 GB.

Su relevancia ahora es de nicho pero notable: demuestra que un VLA de tres etapas puede caber y ejecutarse de forma persistente en un acelerador no GPU con latencias medianas de 22-36 ms por accion en un chip Blackhole, con una tasa de exito del 100 % (20/20) en la demo cerrada de LIBERO-Spatial en MuJoCo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA hibrido en tres etapas: InternViT-300M (vision, 24 capas) + Qwen2.5-0.5B (prefijo, 14 capas) + Action Expert tipo DiT con flow matching (profundidad 8); implementado como megakernel persistente con `ttnn.generic_op` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; los buckets de prompt no-imagen son {64, 128, 224} tokens |
| Tipos de cuantizacion | no disponible; se mencionan intermedios `bfp8` y residuales `fp32` en L1, y fidelidad `HiFi2`/`HiFi3` en el kernel |
| Idiomas soportados | no disponibles |
| Licencia | other |
| Formato de pesos | descarga desde Hugging Face Hub en tiempo de ejecucion (`zuoxingdong/evo1_libero`); no se especifica formato de fichero en la informacion disponible |

## Arquitectura y entrenamiento

El modelo es un VLA de tres etapas encadenadas dentro de una unica traza de Metal por bucket de prompt. La etapa de vision es un InternViT-300M de 24 capas que procesa dos camaras a 448x448 (2x1025 tokens en una pasada) con `W_VFC2` sin fusionar, `W_VATTN` de 3 filas en 1 pasada y un pixel-shuffle 2x2 con doble buffer de 11,73 ms. La etapa de prefijo fusiona el embed de vision con los tokens de texto y ejecuta 14 capas de Qwen2.5-0.5B (`W_PDOWN` sin fusionar, `W_PATTN` en 1 pasada con multicast KV de 4 feeders y SiLU SFPI sin ramas), con 3,81 ms. La etapa de experto de accion es un DiT de profundidad 8 con bancos `trid` estratificados sin barreras, residual `CB_XRES` fp32 residente al 100 % en L1 y cache KV `bfp8` de 8 capas, con `N` pasos Euler en tiempo de ejecucion (1..32, sin recaptura de traza), 20,21 ms a `N=32` y 6,54 ms a `N=10`, con un `K_POOL` de ~395 GB/s.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Se infiere del nombre y la demo que el modelo base esta afinado sobre LIBERO (benchmark de manipulacion robotica), aunque los datos concretos de entrenamiento no aparecen en la model card. La innovacion tecnica destacable es el patron de megakernel persistente con replay de trazas: las tres etapas se capturan en una sola traza de Metal por bucket de prompt y los parametros de runtime (`num_steps`, `dt`, `prompt_bucket`, `seed`) se leen sin recapturar la traza.

## Capacidades

- Control de robotica de manipulacion en bucle cerrado: genera acciones (8D de estado, con chunk de 50 y `action_row_bucket=64`) a partir de hasta 3 camaras y una instruccion en lenguaje natural.
- Procesamiento de vision multi-camara: soporta `num_cameras` de 1 a 3 a 448x448 RGB, con resize bicubico y plantilla compacta de InternVL3.
- Fusion vision-lenguaje-accion con un prefijo Qwen2.5-0.5B y un experto de accion con flow matching.
- Control del numero de pasos de integracion Euler en tiempo de ejecucion (1..32) para intercambiar latencia y calidad sin recompilar.
- Soporte de estado del robot y normalizacion MIN_MAX con padding a 24.
- No se documentan en la informacion disponible capacidades de tool calling, agentes multi-paso, razonamiento general, codigo, matematicas, audio ni thinking mode.

## Casos de uso

- Evaluacion de politicas VLA en simulacion (LIBERO-Spatial con MuJoCo y `MUJOCO_GL=egl`): la demo cerrada procesa 160 llamadas en vivo con una mediana de 38,99 ms y una tasa de exito del 100 % (20/20), lo que permite iterar rapido sobre politicas sin depender de GPU.
- Control en tiempo real de brazos roboticos en bucle cerrado: con latencias medianas de 22-36 ms por accion en un chip Blackhole, el modelo puede operar como politica reactiva en tareas de manipulacion que requieren respuesta sub-50 ms.
- Despliegue en entornos de borde con hardware Tenstorrent: el megakernel persistente elimina la sobrecarga de lanzamiento de kernels y permite ejecutar la politica completa en un unico chip Blackhole `p150` o QuietBox 2 `p300c` sin servidor GPU adicional.
- Servicio de inferencia robotica via HTTP: el proyecto `tt-lerobot` expone un servidor FastAPI con endpoints `/health`, `/info` y `/predict`, integrable en arquitecturas de control por microservicios.
- Ajuste del compromiso latencia-calidad en produccion: con `num_steps` de 1 a 32 y buckets de prompt de 64 a 224 tokens, se puede reducir la latencia a ~22 ms (N=10) en tareas sencillas o subir a ~36 ms (N=32) en tareas de mayor precision.
- Investigacion en compilacion de megakernels para aceleradores no GPU: el patron de trazas de Metal y replays por bucket sirve como referencia para portar otros modelos VLA o modelos de lenguaje a Tenstorrent.
- Benchmarking de politicas de manipulacion: la evaluacion reproducible en LIBERO-Spatial con manifest por episodio y clips permite comparar configuraciones del modelo contra el base.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tasa de exito en LIBERO-Spatial (demo cerrada, MuJoCo) | 20 / 20 (100,0 %), IC 95 % Wilson [83,9 %, 100,0 %] |
| Latencia mediana de politica (demo cerrada) | 38,99 ms (p10 38,31 ms, p90 40,22 ms, 160 llamadas) |
| Latencia mediana de replay, `c2_l64_s64_n10` | 22,03 ms (p10 21,98, p90 22,16) |
| Latencia mediana de replay, `c2_l64_s64_n16` | 25,84 ms (p10 25,73, p90 26,02) |
| Latencia mediana de replay, `c2_l64_s64_n32` | 35,78 ms (p10 35,68, p90 35,86) |
| Latencia mediana de replay, `c2_l128_s64_n10` | 22,25 ms (p10 22,20, p90 22,36) |
| Latencia mediana de replay, `c2_l128_s64_n16` | 25,98 ms (p10 25,91, p90 26,08) |
| Latencia mediana de replay, `c2_l128_s64_n32` | 36,03 ms (p10 35,89, p90 36,16) |
| Latencia mediana de replay, `c2_l224_s64_n10` | 22,60 ms (p10 22,50, p90 22,71) |
| Latencia mediana de replay, `c2_l224_s64_n16` | 26,38 ms (p10 26,26, p90 26,46) |
| Latencia mediana de replay, `c2_l224_s64_n32` | 36,39 ms (p10 36,25, p90 36,54) |
| Desglose por etapa | Vision 11,73 ms; prefijo 3,81 ms; experto 20,21 ms (N=32) / 6,54 ms (N=10), K_POOL ~395 GB/s |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta compilado para Tenstorrent Blackhole, no para GPU.
- GPU recomendadas: no aplica; el hardware objetivo es Blackhole `p150` (tarjeta) o QuietBox 2 `p300c`, con rejilla de workers `11x10` (tensix) o `12x10` (eth).
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecucion en RTX 4090 u otras GPU.
- Opciones de despliegue: servidor FastAPI de `tt-lerobot` (`python code/server/app.py --weights zuoxingdong/evo1_libero --port 20000`), con contrato HTTP `/predict`, `/health` e `/info`; el entorno se prepara con `source scripts/tt_env.sh 1chip 0`. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 22-36 ms por accion segun preset (un chip Blackhole, rejilla `11x10`); 38,99 ms medianos en la demo cerrada de LIBERO-Spatial.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Hardware |
|---|---|---|---|---|---|---|
| `evo1-base-p150` (este) | VLA (InternViT + Qwen2.5-0.5B + DiT) | no disponible | no disponible (buckets 64/128/224) | 20/20 LIBERO-Spatial; 22-36 ms en Blackhole | other | Tenstorrent Blackhole |
| `zuoxingdong/evo1_libero` (base) | VLA EVO-1 | no disponible | no disponible | no disponible | no disponible | GPU (presumible) |
| Otros VLA comparables (OpenVLA, Pi0) | VLA | no disponible | no disponible | no disponible | no disponible | GPU |

La informacion disponible no permite una comparativa numerica con alternativas como OpenVLA o Pi0; ambas referencias se citan solo como categorias y no se dispone de sus datos en la fuente.

## Limitaciones y advertencias

- El repositorio contiene solo el paquete de kernel; los pesos se descargan en tiempo de ejecucion desde `zuoxingdong/evo1_libero`, por lo que la reproducibilidad depende de ese repositorio externo.
- La licencia es `other` sin texto de licencia en la informacion disponible; es necesario revisar los terminos del modelo base antes de cualquier uso comercial.
- El modelo esta compilado de forma estatica para Blackhole: no corre en GPU ni en CPU, y varios parametros (`worker_grid`, `num_cameras`, `prompt_bucket`, `action_row_bucket`, `math_fidelity`) quedan fijados en la traza y requieren recompilacion para cambiarlos.
- La evaluacion publicada cubre exclusivamente LIBERO-Spatial en MuJoCo con 20 episodios; el intervalo de confianza al 95 % [83,9 %, 100,0 %] no permite descartar tasas de exito considerablemente inferiores.
- No se documentan sesgos, limitaciones de idioma ni evaluaciones reales fuera de simulacion; el modelo esta pensado para control de robotica y no como asistente generalista.
- No se especifican requisitos de memoria, latencia de arranque ni estabilidad en ejecucion prolongada, ni el coste computacional del proceso de compilacion de trazas de Metal.
- Riesgo de alucinacion en instrucciones fuera del dominio de manipulacion: el modelo genera acciones robotizadas, no texto libre verificable, pero su comportamiento ante instrucciones no vistas o mal formadas no esta documentado.

## Enlaces

- https://huggingface.co/changh95/evo1-base-p150
- https://huggingface.co/zuoxingdong/evo1_libero
- https://arxiv.org/abs/2511.04555
- https://github.com/changh95/tt-lerobot
- https://huggingface.co/changh95/evo1-base-p150/resolve/main/demo/evo1_libero_spatial.mp4
- https://huggingface.co/changh95/evo1-base-p150/resolve/main/demo/evo1_libero_spatial_poster.png
- https://huggingface.co/changh95/evo1-base-p150/blob/main/demo/manifest.json
- https://huggingface.co/changh95/evo1-base-p150/blob/main/demo/README.md
- https://huggingface.co/changh95/evo1-base-p150/blob/main/SERVING.md
- https://huggingface.co/changh95/evo1-base-p150/blob/main/PERF_PRESETS.md
