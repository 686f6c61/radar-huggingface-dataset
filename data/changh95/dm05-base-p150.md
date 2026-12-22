# changh95/dm05-base-p150

## Resumen

`changh95/dm05-base-p150` es un paquete de megakernel persistente y modular para el modelo de robotica DM0.5 de LeRobot, portado especificamente al acelerador Tenstorrent Blackhole en sus variantes p150 y p300c (QuietBox 2). No se trata de un modelo de lenguaje al uso, sino de una implementacion de inferencia de un modelo de vision-lenguaje-accion (VLA) que ejecuta tres etapas diferenciadas —vision, prefijo y experto de accion— mediante programas de dispositivo `ttnn.generic_op` reproducidos desde trazas de Metal.

El paquete no contiene los pesos: estos se descargan en tiempo de ejecucion desde `lerobot/dm05_base` en Hugging Face Hub. La arquitectura subyacente combina un codificador visual SigLIP-1152 de 27 capas, un backbone Gemma3-4B de 34 capas para el prefijo multimodal y un experto de accion Gemma3-1B con AdaRMSNorm que ejecuta pasos de Euler de flow-matching (entre 1 y 16 pasos configurables).

Su relevancia actual radica en que demuestra inferencia VLA de extremo a extremo sobre hardware no-GPU con latencias de alrededor de 100 a 170 ms por paso en un unico chip Blackhole, con una tasa de exito del 100% (20/20) en la tarea cerrada `libero_spatial` de MuJoCo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA hibrida: SigLIP-1152 (27L) + Gemma3-4B (34L) + Gemma3-1B Action Expert con flow-matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (buckets de prompt de 64, 128 o 256 tokens) |
| Tipos de cuantizacion | no disponible (se mencionan arenas bfp8 y fidelidades HiFi2/HiFi3) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | no disponible en este repo (los pesos se descargan de `lerobot/dm05_base`) |

## Arquitectura y entrenamiento

El modelo base DM0.5 se estructura en tres etapas ejecutadas como megakernel persistente sobre Tenstorrent Blackhole. La etapa `DM05_VISION` procesa imagenes de 448x448 con SigLIP-1152 (27 capas), generando 1024 parches por camara, aplica FlashAttn con multicast de 4 nucleos, GELU-tanh por Horner, PostLN afina, AvgPool FPU 2x2 (256 tokens por camara), `mm_soft_emb_norm` y proyeccion de entrada de 1152 a 2560 dimensiones. La etapa `DM05_PREFIX` intercala texto (x50.5) y vision (x1.0) mediante embeddings en dispositivo y ejecuta Gemma3-4B con H=2560, I=10240, H_Q=8, H_KV=4, HD=256, QK-Norm fusionada, RoPE deslizante y completo, 4 RMSNorm, GeGLU y mascara bidireccional para bloques de imagen, produciendo 34 caches K/V consolidados. La etapa `DM05_EXPERT` ejecuta el experto de accion Gemma3-1B con AdaRMSNorm (H=1024, I=4096, H_Q=8, H_KV=4, HD=256), residuo L1 permanente `CB_XRES`, multicast Hub `CB_ACT`/`CB_RSTD`, QKV+QK-Norm+RoPE fusionados y FlashAttn con KV en streaming de doble buffer, durante N pasos de Euler configurables entre 1 y 16.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable es el uso de megakernels persistentes con trazas de Metal reutilizables, que permiten ejecutar el pipeline completo sin salir del dispositivo y con parametros de compilacion fijos frente a parametros de ejecucion variables.

## Capacidades

- Generacion de acciones roboticas en espacio continuo mediante flow-matching con N pasos de Euler configurables (1 a 16).
- Percepcion visual multimodal: soporta hasta 2 camaras RGB (frontal y de muneca) con imagenes de 448x448.
- Comprension de instrucciones en lenguaje natural con buckets de prompt de 64, 128 o 256 tokens.
- Integracion de estado del robot (vector float de hasta 32 dimensiones) como entrada opcional.
- Ejecucion en bucle cerrado con latencias estables por paso (p10 y p90 muy proximos a la mediana).
- Soporte de inferencia determinista mediante semilla de ruido fp32.
- Capacidades multilingues: no disponible.

## Casos de uso

- Manipulacion robotica en simulacion: el modelo ejecuta politicas VLA en MuJoCo `libero_spatial` con 20/20 de exito y latencia mediana de 159 ms por paso, adecuado para evaluacion cerrada de politicas antes de desplegar en hardware real.
- Control de brazos roboticos en tiempo real: con latencias de 102 a 170 ms por paso en un unico chip Blackhole, el modelo puede cerrar el bucle de control a frecuencias de 6 a 10 Hz en tareas de pick-and-place.
- Investigacion en hardware no-GPU: sirve como referencia para portar modelos VLA a aceleradores Tenstorrent, con parametros de compilacion y ejecucion documentados.
- Prototipado de politicas con flow-matching: permite variar el numero de pasos de Euler (1 a 16) para explorar el compromiso entre calidad de accion y latencia.
- Integracion en pipelines de robotica con multiples camaras: soporta configuracion de 1 o 2 camaras y distintos buckets de prompt sin recompilar.
- Evaluacion comparativa de fidelidades numericas: los parametros `mm_fidelity` y `att_fidelity` (HiFi2/HiFi3) permiten medir el impacto de la precision en el rendimiento de la politica.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exito en `libero_spatial` (MuJoCo, bucle cerrado) | 20/20 (100.0%), IC Wilson 95% [83.9%, 100.0%] |
| Llamadas en bucle cerrado | 214 |
| Latencia mediana de politica | 159.29 ms (p10 159.15 ms, p90 159.43 ms) |

Latencia por preset (1 chip Blackhole, rejilla 11x10):

| Preset | Mediana | p10 | p90 |
|---|---|---|---|
| c2_l64_s32_n1 | 102.46 ms | 102.37 ms | 102.61 ms |
| c2_l128_s32_n1 | 105.23 ms | 105.11 ms | 105.56 ms |
| c2_l256_s32_n1 | 109.71 ms | 109.64 ms | 109.81 ms |
| c2_l64_s32_n5 | 127.71 ms | 127.62 ms | 127.87 ms |
| c2_l128_s32_n5 | 131.11 ms | 131.02 ms | 131.19 ms |
| c2_l256_s32_n5 | 136.89 ms | 136.79 ms | 137.11 ms |
| c2_l64_s32_n10 | 159.30 ms | 159.10 ms | 159.38 ms |
| c2_l128_s32_n10 | 163.15 ms | 163.05 ms | 163.27 ms |
| c2_l256_s32_n10 | 170.70 ms | 170.57 ms | 170.79 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para Tenstorrent Blackhole, no para GPU.
- GPU recomendadas: no disponible (el paquete es especifico para Blackhole p150 y p300c).
- Cabe en GPU consumer: no, el despliegue documentado es sobre Blackhole.
- Opciones de despliegue: servidor FastAPI incluido en `changh95/tt-lerobot` (endpoints `/health`, `/info`, `/predict`), con `ttnn` y `tt-metal`.
- Latencia y throughput: 102 a 171 ms por paso segun preset; 159 ms medianos en la demo de bucle cerrado.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks comparativos en la informacion disponible. El modelo base `lerobot/dm05_base` y la variante de demo `lerobot/dm05_libero` son los unicos puntos de referencia directos mencionados.

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| changh95/dm05-base-p150 | no disponible | no disponible | gemma | Tenstorrent Blackhole |
| lerobot/dm05_base | no disponible | no disponible | no disponible | no disponible |
| lerobot/dm05_libero | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos; requiere descarga en tiempo de ejecucion desde `lerobot/dm05_base`.
- La licencia `gemma` impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion.
- El modelo esta acoplado a Tenstorrent Blackhole (p150/p300c) y a las librerias `ttnn` y `tt-metal`; no es portable a GPU sin un port adicional.
- Varios parametros (rejilla de workers, numero de camaras, buckets de prompt, fidelidades) estan fijados en tiempo de compilacion y requieren reconstruir la traza para cambiarlos.
- El contexto de prompt esta limitado a 256 tokens como maximo en los buckets disponibles.
- No hay informacion sobre sesgos, idiomas soportados ni datos de entrenamiento.
- La evaluacion publicada se limita a `libero_spatial` en simulacion; el rendimiento en hardware real no esta documentado.
- El digest del kernel (`50e168460c7325cc`) identifica una version concreta; cambios en las dependencias pueden romper la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/dm05-base-p150
- Modelo base: https://huggingface.co/lerobot/dm05_base
- Pesos de demo: https://huggingface.co/lerobot/dm05_libero
- Repositorio del port: https://github.com/changh95/tt-lerobot
- Paper tecnico DM0.5: https://www.dexmal.com/blog/dm0.5/index_en.html
- Demo en video: https://huggingface.co/changh95/dm05-base-p150/resolve/main/demo/dm05_libero_spatial.mp4
- Manifiesto de la demo: https://huggingface.co/changh95/dm05-base-p150/blob/main/demo/manifest.json
