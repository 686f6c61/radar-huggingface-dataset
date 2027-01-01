# changh95/cosmos3-edge-base-p150

## Resumen
Cosmos3-Edge-Base-P150 es un paquete de megakernel persistente y modular para ejecutar el modelo de robotica NVIDIA Cosmos3-Edge sobre aceleradores Tenstorrent Blackhole (chips `p150` y QuietBox 2 `p300c`). Lo publica el usuario `changh95` como port optimizado con `ttnn.generic_op` y trazas de Metal, con el objetivo de llevar un modelo de world-action modeling (WAM) de NVIDIA a silicio Tenstorrent en lugar de GPU convencional.

El modelo base, `nvidia/Cosmos3-Edge`, combina una via de comprension visual-lenguaje de 28 capas (Nemotron-3 Dense VL) con una via de generacion que aplica denoising por flow-matching sobre tokens de video y de accion, lo que permite producir acciones de robot a partir de imagenes de camara y una descripcion textual de la tarea. El paquete incluye un VAE 2D Wan2.2 en dispositivo, un bucle de denoising UniPC/Euler y una politica cerrada evaluada en el simulador LIBERO-Spatial con un 95,0 % de exito (19/20) y una latencia mediana de politica de 170,33 ms en un solo chip Blackhole.

Es relevante ahora porque demuestra inferencia de un modelo de robotica de gran escala con megakernels persistentes, latencias de decenas a centenares de milisegundos y soporte de `lerobot`, abriendo la evaluacion de WAM en hardware no NVIDIA. Los pesos no se distribuyen en el repositorio (1,0 GB): se descargan en tiempo de ejecucion desde `nvidia/Cosmos3-Edge`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de dos vias (comprension VL + generacion) con VAE 2D Wan2.2 y denoising flow-matching; ejecutado como megakernel persistente en Tenstorrent Blackhole |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como numero de tokens; el presupuesto de prompt se gestiona con buckets de 128, 192, 224 y 256 tokens; filas de generacion fijas en 288 (256 de video + 32 de accion) |
| Tipos de cuantizacion | bfp8 para pesos y QKV/O/UP/DOWN en 8 bancos, activaciones residentes al 100 % en L1, pasos ODE en fp32 y ruido en fp32 |
| Idiomas soportados | no disponible (prompts en lenguaje natural, formato JSON de tarea Cosmos3) |
| Licencia | other (licencia del modelo base NVIDIA Cosmos3-Edge) |
| Formato de pesos | puntero a `nvidia/Cosmos3-Edge` en Hugging Face; el repo contiene el paquete de kernel y la imagen OCI, no los pesos |

## Arquitectura y entrenamiento
El paquete implementa tres etapas persistentes sobre un grid escalable de 11 x 10 workers en un chip Blackhole. La etapa 0 (`C3E_VAE_ENC`) es un VAE 2D Wan2.2 en dispositivo que transforma una entrada de 192 x 320 en una representacion 10 x 20 x 48, con TILE_LAYOUT alineado por filas, desplazamiento asociativo en FPU, multicast bfp8 de 8 bancos, `quant_conv`/estandarizacion fusionados y patchify 2x2 en sitio hacia `x_vid[0..49]`, con unos 4,1 ms frente a unos 120 ms en CPU host. La etapa 1 (`C3E_PREFIX`) ejecuta el embedding de tokens (131072 x 2048) y la via de comprension VL Nemotron-3 Dense de 28 capas (H=2048, I=9216, 16 cabezas de consulta, 8 KV, HD=128), con RMSNorm fusionado, MLP ReLU^2 fusionado, M-RoPE 3D dual y FlashAttn causal `ROW_MOP` de una pasada con `rt=2`, produciendo 28 caches consolidados `(K_und_for_gen, V_und)` en bfp8.

La etapa 2 (`C3E_GEN_DENOISE`) mantiene un bucle de denoising flow-matching multipaso sobre 99 nucleos de computo: `vae2llm`, `action2llm` del dominio 5, embedding de modalidad y de timestep enmascarado, la via de generacion VL Nemotron-3 Dense de 28 capas sobre `GT=9`, feeder bancolocal 50/50 West/East, activaciones en L1, cache KV de prefijo en bfp8 fragmentada en L1, FlashAttn bidireccional conjunta sobre `[PT | 9]`, `llm2vae`/`llm2action` y paso ODE fp32 exacto UniPC o Euler controlado por `CTRL_SCHED` en tiempo de ejecucion. Los parametros de compilacion fijan grid, numero de camaras (2), buckets de prompt, filas de generacion y fidelidad de multiplicacion/atencion (HiFi2 por defecto, HiFi3 opcional); pasos, sampler, `sampling_shift`, `dt`, bucket de prompt, imagenes, prompt y semilla son parametros de ejecucion sin recompilacion. La model card no detalla datos de entrenamiento ni si hubo RLHF/DPO; el digest del kernel es `59cc107f90cdd2b4`.

## Capacidades
- Generacion de acciones de robot (politica visomotora) a partir de dos camaras (vista de agente y muneca) y un prompt en lenguaje natural con formato JSON de tarea Cosmos3.
- Comprension visual-lenguaje con una via dedicada de 28 capas y embedding de 131072 entradas.
- Generacion de video latente mediante denoising flow-matching con samplers UniPC y Euler y shift de sigma configurable.
- Control de la trayectoria de denoising en tiempo de ejecucion: `num_steps` de 1 a 32, `sampling_shift` mayor que 0,0 y `dt` opcional, sin recapturar trazas.
- Ejecucion de bucle cerrado en simulacion MuJoCo/LIBERO-Spatial, validada con 19/20 episodios correctos.
- Soporte de buckets de prompt (128, 192, 224, 256) para equilibrar latencia y longitud de instruccion.
- Ejecucion sobre un unico chip Blackhole con grid escalable de 11 x 10 o 12 x 10 workers.
- No se documentan capacidades de tool calling, uso de agentes, audio ni modo de razonamiento extendido.

## Casos de uso
- Politica visomotora en simulacion robótica: el paquete ejecuta el bucle cerrado sobre LIBERO-Spatial con MuJoCo (`MUJOCO_GL=egl`) y dos imagenes RGB por paso, con latencia mediana de 170,33 ms por llamada, adecuada para evaluar tareas de manipulacion en tiempo casi real.
- Control de brazo robotico en laboratorio con hardware Tenstorrent: al caber en un solo chip Blackhole `p150` o en un QuietBox 2 `p300c`, permite desplegar la politica sin GPU NVIDIA y con una huella energetica y termica menor.
- Prototipado rapido de tareas nuevas: los parametros de ejecucion (`num_steps`, `sampler`, `sampling_shift`, `prompt`) permiten ajustar la calidad frente a la latencia sin recompilar, por ejemplo pasando de 15,10 ms con 1 paso a 172,10 ms con 30 pasos.
- Linea base de comparacion para WAM en hardware no NVIDIA: el paquete sirve para medir throughput y latencia de referencia (p. ej. 15,10 ms en `p128_g288_n1_full`) frente a implementaciones en GPU.
- Generacion de video latente condicionada por instruccion: la etapa de denoising con UniPC puede usarse para predecir fotogramas futuros con `GT=9` y 288 filas de generacion, util en planificacion con modelo del mundo.
- Integracion en pipelines `lerobot`: el paquete se distribuye como libreria `lerobot` con imagen OCI `tt-model/cosmos3-edge-base-p150:3abdc2186450`, lo que facilita reproducir el entorno y encadenar la politica con el resto del stack de aprendizaje por refuerzo.
- Evaluacion de cuantizacion bfp8 en robotica: las fidelidades HiFi2/HiFi3 configurables en multiplicacion y atencion permiten medir el impacto de la precision reducida sobre la tasa de exito en tareas de manipulacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card proporciona metricas de la demo LIBERO-Spatial y latencias por preset:

| Metrica | Valor |
|---|---|
| Tasa de exito LIBERO-Spatial (policy) | 19/20 (95,0 %), IC Wilson 95 % [76,4 %, 99,1 %] |
| Llamadas en bucle cerrado | 148 |
| Latencia mediana de politica | 170,33 ms (p10 169,85 ms, p90 170,90 ms) |
| Latencia E2E mediana | 173,09 ms (p10 172,64 ms, p90 173,79 ms) |
| VAE Encoder en dispositivo (192x320 -> 10x20x48) | ~4,1 ms frente a ~120 ms en CPU host |

| Preset (1 chip Blackhole, grid 11 x 10) | Mediana | p10 | p90 |
|---|---:|---:|---:|
| `p128_g288_n1_full` | 15,10 ms | 15,08 ms | 15,12 ms |
| `p192_g288_n1_full` | 15,38 ms | 15,35 ms | 15,42 ms |
| `p224_g288_n1_full` | 15,50 ms | 15,45 ms | 15,53 ms |
| `p256_g288_n1_full` | 15,67 ms | 15,64 ms | 15,71 ms |
| `p192_g288_n1_gen` | 9,72 ms | 9,69 ms | 9,75 ms |
| `p128_g288_n10_full` | 63,82 ms | 63,77 ms | 63,92 ms |
| `p192_g288_n10_full` | 64,61 ms | 64,56 ms | 64,78 ms |
| `p224_g288_n10_full` | 65,07 ms | 65,00 ms | 65,11 ms |
| `p256_g288_n10_full` | 65,59 ms | 65,47 ms | 65,65 ms |
| `p192_g288_n10_gen` | 59,05 ms | 58,99 ms | 59,13 ms |
| `p128_g288_n30_full` | 172,10 ms | 171,96 ms | 172,24 ms |
| `p192_g288_n30_full` | 174,17 ms | 173,87 ms | 174,44 ms |
| `p224_g288_n30_full` | 174,94 ms | 174,69 ms | 175,10 ms |
| `p256_g288_n30_full` | 176,29 ms | 176,04 ms | 176,62 ms |
| `p192_g288_n30_gen` | 168,45 ms | 168,31 ms | 168,81 ms |

## Requisitos de hardware
- Acelerador: un chip Tenstorrent Blackhole (`p150`) o QuietBox 2 (`p300c`); el paquete no es portable a GPU ni a CPU mas alla de la referencia de VAE Encoder en host (~120 ms).
- Grid de computo: 11 x 10 workers escalables (tensix) o 12 x 10 (eth), con 99 nucleos de computo dedicados en la etapa de generacion.
- Memoria: activaciones residentes al 100 % en L1; no se indica VRAM ni DRAM requerida en la informacion disponible.
- Despliegue: imagen OCI `tt-model/cosmos3-edge-base-p150:3abdc2186450` (`sha256:3abdc21864508502c7dc27ce305b4570c483b23d4b1d6982b541be618a74dddc`) y libreria `lerobot`; el paquete usa `tt-dit-server`, `tt-model-cache`, `tt-model-catalog` y `tt-model-container`.
- Pesos: se descargan en tiempo de ejecucion desde `nvidia/Cosmos3-Edge` en Hugging Face Hub; no estan incluidos en el repo de 1,0 GB.
- Latencia: entre 9,72 ms (1 paso, solo generacion, bucket 192) y 176,29 ms (30 pasos, bucket 256, completo) por llamada en un chip; la demo en bucle cerrado con LIBERO-Spatial mide 170,33 ms medianos por paso de politica.
- Herramientas de evaluacion: MuJoCo con `MUJOCO_GL=egl` para la demo LIBERO-Spatial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| changh95/cosmos3-edge-base-p150 | no disponible | buckets de prompt 128-256 tokens, 288 filas de generacion | LIBERO-Spatial 95,0 % (19/20); 15,10-176,29 ms por preset en 1 chip Blackhole | other | Hugging Face, imagen OCI y repo `changh95/tt-lerobot` |
| nvidia/Cosmos3-Edge | no disponible | no disponible | no disponible | other | Hugging Face (modelo base, pesos descargados en runtime) |
| lerobot/Cosmos3-Edge-Policy-LIBERO | no disponible | no disponible | no disponible | no disponible | Hugging Face (pesos de demo para la politica LIBERO) |

No se han identificado en la informacion disponible otros paquetes de ejecucion de Cosmos3-Edge sobre hardware Tenstorrent ni modelos WAM de robotica comparables con datos publicados; los datos de parametros, contexto y rendimiento de los dos modelos de referencia no figuran en la model card.

## Limitaciones y advertencias
- La model card no documenta sesgos, composicion del dataset ni evaluaciones de seguridad; no hay evidencia de mitigaciones.
- Riesgo de alucinacion en la via de comprension VL y en la generacion de video latente: no se publican evaluaciones de fidelidad fuera del bucle de LIBERO-Spatial.
- Contexto limitado: el prompt se restringe a buckets de 128 a 256 tokens y la generacion a un maximo de 288 filas (256 de video y 32 de accion), por lo que tareas con instrucciones largas o multiples objetos quedan fuera de diseno.
- Idiomas: no disponibles; solo se documenta prompt en lenguaje natural con formato JSON de tarea Cosmos3.
- Licencia "other" heredada de `nvidia/Cosmos3-Edge`: es obligatorio revisar los terminos del modelo base antes de cualquier uso comercial; el paquete redistribuye solo el kernel y la imagen, no los pesos.
- Dependencia de hardware propietario: el rendimiento declarado solo es valido en Blackhole `p150`/`p300c`; no hay datos de latencia en otros aceleradores.
- Los parametros de compilacion (`worker_grid`, `num_cameras`, `prompt_bucket`, `gen_row_bucket`, `mm_fidelity`, `att_fidelity`) son fijos en la traza o binario: cambiarlos exige recompilar, no basta con reconfigurar en tiempo de ejecucion.
- Validacion acotada: la tasa de exito del 95,0 % proviene de 20 episodios en un simulador (LIBERO-Spatial) y no de un robot fisico; el intervalo de confianza inferior es del 76,4 %.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 22 de diciembre de 2026: es un port reciente con poca validacion externa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/changh95/cosmos3-edge-base-p150
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Pesos de la politica LIBERO: https://huggingface.co/lerobot/Cosmos3-Edge-Policy-LIBERO
- Port y codigo: https://github.com/changh95/tt-lerobot
- Paper: https://arxiv.org/abs/2501.03575
- Demo LIBERO-Spatial: https://huggingface.co/changh95/cosmos3-edge-base-p150/resolve/main/demo/cosmos3_edge_libero_spatial.mp4
- Poster de la demo: https://huggingface.co/changh95/cosmos3-edge-base-p150/resolve/main/demo/cosmos3_edge_libero_spatial_poster.png
- Manifiesto de la demo: https://huggingface.co/changh95/cosmos3-edge-base-p150/blob/main/demo/manifest.json
