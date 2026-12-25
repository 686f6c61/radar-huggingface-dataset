# changh95/cosmos3-nano-base-p150

## Resumen
Cosmos3-Nano-Base-P150 es un paquete de megakernel persistente y modular para el modelo de robotica NVIDIA Cosmos3-Nano, portado a aceleradores Tenstorrent Blackhole (P150 y QuietBox 2 P300C). Lo mantiene el usuario changh95 dentro del proyecto tt-lerobot y permite ejecutar la tuberia completa de vision-lenguaje-accion (VAE encoder, pathway de comprension Qwen3-VL de 36 capas y bucle de denoising por flow matching) íntegramente en chip, con activaciones residentes en L1.

El modelo base es un modelo mundo-accion (world action model, WAM) que combina un codificador de vision congelado derivado de Wan2.2, un tronco de comprension basado en Qwen3-VL de 4096 dimensiones de ocultas y una cabeza generativa que produce video y acciones mediante integracion de ecuaciones diferenciales (UniPC o Euler) sobre un objetivo de flow matching. La version P150 aporta un megakernel de tres etapas compiladas a trazas de Metal y reutilizables con `ttnn.generic_op`.

Su relevancia es practica: demuestra inferencia de un modelo de robotica de gran tamano en hardware no-GPU, con latencia de extremo a extremo de unos 717 ms en bucle cerrado sobre la tarea LIBERO-Spatial y una tasa de exito de 19/20 episodios (95,0%). El repositorio no contiene pesos: estos se descargan en tiempo de ejecucion desde el Hub de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: VAE causal 2D congelado (Wan2.2) + pathway de comprension tipo transformer Qwen3-VL (36 capas) + cabeza generativa de flow matching (denoising iterativo) |
| Parametros totales | No disponible (depende del modelo base nvidia/Cosmos3-Nano) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | Presupuesto de tokens de comprension configurable por bucket: 128, 192, 224 o 256 tokens; filas generativas alineadas a tile con 288 filas base (GT=9) |
| Tipos de cuantizacion | bfp8 en convoluciones del VAE (8 bancos) y operaciones fp32 para splice, paso ODE y ruido; sin cuantizacion de pesos de extremo a extremo documentada |
| Idiomas soportados | No disponible |
| Licencia | other (heredada del modelo base nvidia/Cosmos3-Nano) |
| Formato de pesos | No incluido en este repositorio (el repo ocupa 0,0 GB); los pesos se descargan de Hugging Face Hub en tiempo de ejecucion |

## Arquitectura y entrenamiento
El paquete organiza la inferencia en tres etapas persistentes compiladas en trazas de Metal y reejecutadas mediante `ttnn.generic_op` en Blackhole:

- **Stage 0 (`C3N_VAE_ENC`)**: codificador VAE causal 2D congelado de Wan2.2 de un fotograma, con reduccion espacial `192x320 -> 96x160 -> 48x80 -> 24x40 -> 12x20`, convoluciones bfp8, AverageDown3D en FPU pura, atencion intermedia a `12x20`, recorte a `10x20`, `quant_conv[:48]`, normalizacion `(mu-mean)/std`, patchify `2x2` y splice fp32 enmascarado sobre `X_VID[0..1, 0..5]`.
- **Stage 1 (`C3N_PREFIX`)**: embedding de tokens de `151936 x 4096` y pathway de comprension Qwen3-VL de 36 capas con `H=4096`, `I=12288`, 32 cabezas de consulta, 8 de clave/valor, `HD=128` y `eps=1e-6`; memoria DRAM local 50/50 Oeste/Este, Dual-NoC con `WF_Y=9`, anillos bidireccionales de 1 salto, activaciones 100% residentes en L1 y atencion causal de 2 cabezas en una sola pasada (`ROW_MOP`), que consolida 36 caches `(K_ALL, V_ALL)`.
- **Stage 2 (`C3N_GEN_DENOISE`)**: bucle persistente de denoising multi-paso con flow matching, atencion bidireccional conjunta en una pasada sobre `[PT | 9]` y paso ODE en fp32 (UniPC o Euler) gobernado por `CTRL_SCHED` en tiempo de ejecucion, sin recompilacion ni recaptura de trazas.

Sobre el entrenamiento del modelo base no hay informacion en la documentacion disponible: no se indica numero de tokens, composicion del dataset ni uso de RLHF o DPO. El paquete es una adaptacion de inferencia (finetune/port declarado respecto a `nvidia/Cosmos3-Nano`), no un reentrenamiento.

## Capacidades
- Generacion conjunta de video y acciones para control robotico mediante flow matching con muestreadores UniPC y Euler.
- Comprension multimodal de imagenes: dos camaras (`agentview_rgb` y `wrist_rgb`) concatenadas en un lienzo lateral.
- Seguimiento de instrucciones en lenguaje natural con captions de tarea en formato JSON de Cosmos3.
- Atencion conjunta bidireccional entre tokens de prompt y filas generativas, con dos niveles de fidelidad (HiFi2 y HiFi3) para operaciones matriciales y de atencion.
- Ejecucion persistente en un solo chip Blackhole con rejilla escalable `11x10` (Tensix) o `12x10` (ethernet).
- Parametros en tiempo de ejecucion sin recompilar: `num_steps` de 1 a 32, `sampler`, `sampling_shift`, `dt`, `prompt_bucket` y `seed`.
- Servidor FastAPI de inferencia incluido en el port `tt-lerobot`.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso
- **Manipulacion robotica en bucle cerrado**: el modelo recibe pares de imagenes (vista de agente y muneca) y un prompt de tarea, y devuelve acciones en decenas de milisegundos por paso; con `num_steps=30` la latencia medida es de 717 ms, adecuada para politicas de control de baja frecuencia en laboratorio.
- **Evaluacion estandarizada en LIBERO-Spatial**: reproduce la demo del autor con MuJoCo y `MUJOCO_GL=egl`, con 19/20 episodios resueltos, util para comparar politicas y configuraciones de sampler sobre el mismo benchmark.
- **Reduccion de dependencia de GPU en robotica embebida**: despliega inferencia sobre una tarjeta Tenstorrent P150 o un QuietBox 2 P300C, evitando CuPy/CUDA en puestos de laboratorio o cabinas con restricciones termicas y de consumo.
- **Prototipado de world action models**: los puntos de control de fidelidad (`C3N_MM_FID`, `C3N_ATT_FID`) y el numero de pasos permiten barrer precision frente a latencia (por ejemplo, `n1_full` a 47,19 ms frente a `n30_full` a 710,07 ms).
- **Servicio de inferencia via API**: el servidor FastAPI del port permite exponer inferencia remota sobre HTTP para orquestadores de experimentos que envian imagenes y prompts JSON.
- **Investigacion en compilacion de megakernels**: la separacion entre parametros compilados (rejilla, numero de camaras, buckets, fidelidad) y de tiempo de ejecucion (pasos, sampler, shift, seed) sirve como caso de estudio de reejecucion de trazas sin recompilacion.

## Benchmarks y rendimiento
Resultados publicados por el autor en el cierre LIBERO-Spatial con los pesos de demostracion `lerobot/Cosmos3-Nano-Policy-LIBERO`:

| Metrica | Valor |
|---|---|
| Tasa de exito LIBERO-Spatial | 19/20 (95,0%), IC de Wilson al 95% [76,4%, 99,1%] |
| Llamadas en bucle cerrado | 147 |
| Latencia mediana de politica | 713,62 ms (p10 712,13 ms, p90 716,13 ms) |
| Latencia E2E mediana | 716,67 ms (p10 714,99 ms, p90 721,42 ms) |

Latencia de reejecucion por preset en 1 chip Blackhole con rejilla `11x10`:

| Preset | Mediana | p10 | p90 |
|---|---|---|---|
| `vae_enc_192x320` | 4,26 ms | 4,24 ms | 4,29 ms |
| `p128_g288_n1_full` | 47,19 ms | 47,09 ms | 47,25 ms |
| `p192_g288_n1_full` | 47,84 ms | 47,73 ms | 47,94 ms |
| `p224_g288_n1_full` | 48,10 ms | 47,99 ms | 48,22 ms |
| `p256_g288_n1_full` | 48,61 ms | 48,40 ms | 48,81 ms |
| `p192_g288_n1_gen` | 26,95 ms | 26,78 ms | 27,09 ms |
| `p128_g288_n10_full` | 251,92 ms | 251,36 ms | 252,40 ms |
| `p192_g288_n10_full` | 255,45 ms | 255,07 ms | 256,10 ms |
| `p224_g288_n10_full` | 256,85 ms | 256,31 ms | 257,26 ms |
| `p256_g288_n10_full` | 258,04 ms | 257,55 ms | 258,53 ms |
| `p192_g288_n10_gen` | 235,03 ms | 234,62 ms | 235,31 ms |
| `p128_g288_n30_full` | 710,07 ms | 709,34 ms | 710,69 ms |
| `p192_g288_n30_full` | 717,04 ms | 716,22 ms | 717,81 ms |
| `p224_g288_n30_full` | 719,71 ms | 718,74 ms | 721,00 ms |
| `p256_g288_n30_full` | 722,69 ms | 721,89 ms | 723,67 ms |
| `p192_g288_n30_gen` | 695,78 ms | 694,94 ms | 697,29 ms |

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- **Acelerador objetivo**: un chip Tenstorrent Blackhole en configuracion P150 o QuietBox 2 P300C; la rejilla de trabajadores se compila a `11x10` (Tensix escalable) o `12x10` (ethernet).
- **VRAM/DRAM**: no se publica cifra explicita; la documentacion indica memoria DRAM local 50/50 banco Oeste/Este y activaciones residentes en L1, con pesos descargados en tiempo de ejecucion desde el Hub.
- **GPU consumer**: no aplica; el megakernel depende de trazas de Metal y de `ttnn.generic_op` de Tenstorrent, no de CUDA.
- **Despliegue**: port `tt-lerobot` (clonacion del repositorio, `source scripts/tt_env.sh 1chip 0`) y servidor FastAPI en `code/server/app.py`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia**: mediana de 47,19 ms con un paso de denoising (prompt de 128 tokens) y de 717,04 ms con 30 pasos (prompt de 192 tokens); el codificador VAE tarda 4,26 ms.
- **Dependencias**: el servidor descarga los pesos de `lerobot/Cosmos3-Nano-Policy-LIBERO` o `nvidia/Cosmos3-Nano` desde Hugging Face Hub en el arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Resultado disponible |
|---|---|---|---|---|---|
| Cosmos3-Nano-Base-P150 | No disponible | Buckets de 128 a 256 tokens | Tenstorrent Blackhole P150/P300C | other | 95,0% en LIBERO-Spatial (1 chip) |
| nvidia/Cosmos3-Nano (base) | No disponible | No disponible | No disponible | other | No disponible aqui |
| lerobot/Cosmos3-Nano-Policy-LIBERO | No disponible | No disponible | No disponible | No disponible | Pesos de la demo sobre este port |
| Alternativas de robotica con VLM | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye otros modelos comparables con datos de rendimiento; la comparativa se limita a las variantes del mismo linaje Cosmos3-Nano.

## Limitaciones y advertencias
- **Licencia**: la etiqueta es `other`; las condiciones concretas heredan del modelo base y deben revisarse antes de cualquier uso comercial.
- **Repositorio sin pesos**: el espacio Hugging Face ocupa 0,0 GB; el despliegue requiere acceso de red al Hub para descargar pesos y un entorno Tenstorrent configurado.
- **Dependencia de hardware exotico**: el megakernel esta acoplado a Blackhole, `ttnn` y `tt-metal`; no es portable a GPU sin reescritura.
- **Parametros compilados**: rejilla de trabajadores, numero de camaras, buckets de prompt y fidelidad matmul/atencion estan fijados en compilacion; cambiarlos exige recompilar la traza.
- **Resolucion y camaras fijas**: el VAE asume entrada de `192x320` en dos vistas combinadas; no se documenta soporte para otro numero de camaras o resoluciones.
- **Idiomas**: no se documentan idiomas soportados; el prompt debe seguir el formato de caption JSON de Cosmos3.
- **Generalizacion**: los unicos resultados son LIBERO-Spatial con 20 episodios; la tasa del 95,0% tiene un intervalo de confianza amplio ([76,4%, 99,1%]) y no garantiza rendimiento en entornos fisicos reales.
- **Latencia**: 717 ms por paso de accion limita el uso a politicas de baja frecuencia; no hay datos de despliegues multi-chip.
- **Sesgos y alucinacion**: no hay informacion sobre evaluaciones de sesgo ni sobre tasas de alucinacion visual o de la cabeza generativa.
- **Modelo de investigacion**: el proyecto procede de un port comunitario, no de un canal de soporte oficial de dos fabricantes.

## Enlaces
- Repositorio del modelo: https://huggingface.co/changh95/cosmos3-nano-base-p150
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Pesos de la politica de demo: https://huggingface.co/lerobot/Cosmos3-Nano-Policy-LIBERO
- Port y servidor: https://github.com/changh95/tt-lerobot
- Paper: https://arxiv.org/abs/2501.03575
- Demo y metricas: https://huggingface.co/changh95/cosmos3-nano-base-p150/resolve/main/demo/manifest.json y https://huggingface.co/changh95/cosmos3-nano-base-p150/resolve/main/demo/README.md
- Video de la demo: https://huggingface.co/changh95/cosmos3-nano-base-p150/resolve/main/demo/cosmos3_nano_libero_spatial.mp4
