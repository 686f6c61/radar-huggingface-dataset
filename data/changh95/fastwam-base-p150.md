# changh95/fastwam-base-p150

## Resumen
`changh95/fastwam-base-p150` es un paquete de megakernels persistentes y modulares para ejecutar FastWAM (un world-action model de robótica basado en Wan2.2) sobre aceleradores Tenstorrent Blackhole `p150` y QuietBox 2 `p300c`. Lo publica el usuario de Hugging Face `changh95` y se apoya en los pesos de `lerobot/fastwam_base`, que se descargan de forma dinámica desde el Hub en tiempo de ejecución y no se empaquetan en este repositorio.

El problema que resuelve es la ejecución de baja latencia de un pipeline de control robótico completo (codificación VAE, prefill de vídeo/texto/acción y bucle de acción con flow matching) sin salir de un único trazado Metal y sin barreras globales entre etapas. Está orientado a despliegue en borde con un único chip Blackhole y una rejilla de trabajadores escalable `11 × 10`.

Es relevante ahora porque demuestra latencias de política de decenas de milisegundos (mediana de 61,75 ms con `N=10` pasos Euler, y 34,93 ms con `N=1`) en hardware no GPU, con una tasa de éxito del 85,0 % (17/20) en la simulación cerrada LIBERO-Spatial. No se trata de un modelo de propósito general, sino de un artefacto de compilación e inferencia específico para robótica con arquitectura MoT de flow matching.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoT (Mixture-of-Transformers) de flow matching: VAE encoder Wan2.2 + Video DiT Wan2.2-TI2V-5B de 30 capas + ActionDiT experto de 30 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | `context_bucket` de 160 (128 tokens UMT5 + 1 proprio, 129 válidos); 98 `video_tokens` válidos (rejilla `1x7x14`, rellenados a 128); horizonte de acción de 32 tokens |
| Tipos de cuantizacion | Pesos en `bfloat8_b` (arenas de 8 bancos, `HiFi2`; `HiFi4` en reducciones de norma/atención); caché KV `bfp8` distribuida en L1 |
| Idiomas soportados | no disponible (el prompt de tarea se codifica con UMT5, pero no se listan idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (los pesos se descargan en runtime desde `lerobot/fastwam_base`; el repositorio ocupa 0,0 GB) |

## Arquitectura y entrenamiento
El pipeline se compone de tres programas ejecutados como megakernels persistentes construidos con `ttnn.generic_op` y reproducidos desde trazas Metal: `FastWAMVAEEncProgram` (encoder VAE de Wan2.2 con atención intermedia de 392 tokens, `quant_conv` plegado, `(mu-mean)/std` y `patch_embedding`), `FastWAMVideoPrefillProgram` (pipeline de 88 núcleos en dos grupos y 22 Dual-NoC con codificador de propiocepción, `text_embedding` de vídeo/acción, prefill de K/V de atención cruzada de 30 capas y un Video DiT Wan2.2-TI2V-5B de 30 capas con FFN.2 residente en DST) y `FastWAMActionLoopProgram` (ActionDiT de 30 capas con `D=1024`, `24h x 128`, `F=4096` y `N` pasos Euler de 1 a 16 en una única traza, con streaming continuo `bfloat8_b` de 8 bancos y caché KV `bfp8` residente en L1).

Las etapas reportan 5,26 ms para `VAE_ENC` (aceleración de 9,14x, PCC 0,999938), 26,22 ms para `VIDEO_PREFILL` (273,7 GB/s de DRAM total) y 3,52 / 12,45 / 30,33 ms para `ACTION_LOOP` con `N = 1 / 4 / 10` (286,5 GB/s, PCC tras postprocesado 0,999907). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; se referencia el preprint arXiv:2603.16666 y el modelo base `lerobot/fastwam_base`.

## Capacidades
- Política robótica de world-action model: genera acciones de 32 tokens a partir de 2 cámaras RGB (224x224, `agentview` y `wrist`), un vector de estado de 8 dimensiones y una instrucción de tarea en texto.
- Codificación de imagen con VAE de Wan2.2 y prefill multimodal de vídeo, texto y acción en una sola pasada.
- Generación de acciones mediante flow matching con muestreo Euler configurable entre 1 y 16 pasos.
- Soporte de parámetros en tiempo de ejecución sin recompilar el kernel: `num_steps`, `sigma_shift`, `seed` e imágenes/estado/prompt por petición.
- Postprocesado integrado: desnormalización MIN_MAX y conmutación del gripper en `[-1]`.
- Servicio HTTP con contrato `/predict` y endpoints `/health` e `/info` mediante servidor FastAPI.
- Ejecución en una única traza Metal con rejilla de trabajadores escalable `11x10` (tensix) o `12x10` (ethernet).

## Casos de uso
- Control de brazos robóticos en manipulación de precisión: el modelo recibe dos vistas de cámara, el estado del propioceptivo y la instrucción, y devuelve una secuencia de 32 acciones con latencia mediana de 61,75 ms (`N=10`), adecuada para bucles cerrados de 10-15 Hz.
- Integración en celdas de recogida y colocación con gripper: el postprocesado activa la conmutación del gripper, lo que simplifica el mapeo directo a actuadores sin capas adicionales.
- Evaluación en simulación LIBERO-Spatial con MuJoCo (`MUJOCO_GL=egl`): el modelo reporta 17/20 de éxito en evaluación cerrada con 92 llamadas en vivo, útil como referencia reproducible para comparar políticas.
- Prototipado en hardware Tenstorrent Blackhole y QuietBox 2: el paquete ya está compilado para rejilla `11x10`, por lo que se evita el trabajo de portar y compilar kernels.
- Investigación en flow matching para robótica: la variación de `num_steps` (1 a 16) y `sigma_shift` en tiempo de ejecución permite estudiar el compromiso entre calidad de acción y latencia sin recompilar.
- Servicio de inferencia local para laboratorios: el servidor FastAPI con `/predict` permite conectar un host Blackhole a un entorno de simulación o a un robot físico mediante peticiones HTTP.
- Benchmarking de megakernels en hardware no GPU: los datos de rendimiento por etapa (5,26 ms VAE, 26,22 ms prefill, 3,52-30,33 ms bucle) sirven como línea base para comparar implementaciones en `ttnn` y `tt-metal`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son de tarea robótica y latencia.

| Metrica | Resultado |
|---|---|
| LIBERO-Spatial cerrado (simulador MuJoCo) | 17/20 (85,0 %), IC Wilson al 95 % `[64,0 %, 94,8 %]` |
| Latencia mediana de política (`N=10`, `ctx=160`, `shift=5`) | 61,85 ms (`p10` 61,75 ms, `p90` 61,94 ms; 92 llamadas) |
| Preset `ctx=160, N=1 (shift=5)` | mediana 34,93 ms (`p10` 34,88 ms, `p90` 35,04 ms) |
| Preset `ctx=160, N=4 (shift=5)` | mediana 43,92 ms (`p10` 43,85 ms, `p90` 43,97 ms) |
| Preset `ctx=160, N=10 (shift=5)` | mediana 61,75 ms (`p10` 61,68 ms, `p90` 61,86 ms) |
| `VAE_ENC` | 5,26 ms, aceleración 9,14x, PCC 0,999938 |
| `VIDEO_PREFILL` | 26,22 ms, 273,7 GB/s de DRAM total |
| `ACTION_LOOP` (`N=1 / 4 / 10`) | 3,52 / 12,45 / 30,33 ms, 286,5 GB/s, PCC 0,999907 |

## Requisitos de hardware
- Un chip Tenstorrent Blackhole (`p150` o QuietBox 2 `p300c`); la evaluación cerrada LIBERO se ejecutó en un único chip.
- Rejilla de trabajadores compilada de `11x10` (tensix escalable) o `12x10` (ethernet), por defecto `11x10`.
- No hay datos de ejecución en GPU convencional (A100, H100, RTX 4090); el paquete está compilado para Tenstorrent Blackhole y no se indica compatibilidad con GPUs.
- Presets de memoria y cuantización fijados en compilación: `bfloat8_b` en arenas de 8 bancos, caché KV `bfp8` en L1 y FFN.2 residente en DST.
- Despliegue mediante `tt-lerobot`, servidor FastAPI en `code/server/app.py` y descarga de pesos desde Hugging Face Hub al arrancar; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 34,93 ms (`N=1`) a 61,75 ms (`N=10`) por llamada de política en un chip; ancho de banda de DRAM de 273,7 GB/s en prefill y 286,5 GB/s en el bucle de acción.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la información proporcionada. La única referencia directa es el modelo base del que derivan los pesos:

| Modelo | Relación | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `changh95/fastwam-base-p150` | Paquete de megakernels para Blackhole `p150`/`p300c` | no disponible | 160 (bucket) | apache-2.0 | Hugging Face Hub, 0 descargas, 0 likes |
| `lerobot/fastwam_base` | Modelo base finetuneado | no disponible | no disponible | no disponible | Hugging Face Hub |
| `lerobot/fastwam_libero_uncond_2cam224` | Pesos de demostración para LIBERO | no disponible | no disponible | no disponible | Hugging Face Hub |
| Otros world-action models | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El repositorio no contiene los pesos (tamaño de 0,0 GB): requiere acceso al Hub y descarga en tiempo de ejecución de `lerobot/fastwam_base`, lo que añade una dependencia externa al despliegue.
- La configuración está fuertemente especializada: `num_cameras=2` (224x224 a 224x448), `video_tokens=98`, `context_bucket=160`, `action_horizon=32` y 30 capas de vídeo y de acción quedan fijados en compilación; cambiarlos implica recompilar la traza.
- Hardware restringido a Tenstorrent Blackhole; no se documenta ejecución en GPU ni en CPU.
- El resultado de 17/20 corresponde a una única configuración de simulación (LIBERO-Spatial) con 20 episodios, por lo que el intervalo de confianza al 95 % es amplio (`[64,0 %, 94,8 %]`) y no garantiza generalización a robots reales.
- No se documentan sesgos, riesgos de alucinación ni cobertura de idiomas; el prompt se codifica con UMT5 sin lista de idiomas declarada.
- La licencia es Apache 2.0, permisiva para uso comercial, pero el modelo base y los pesos de demostración tienen licencias propias no especificadas en la información disponible y conviene verificarlas antes de producción.
- El artefacto tiene 0 descargas y 0 likes y se actualizó el 24 de diciembre de 2026, por lo que la validación comunitaria es inexistente.
- El digest de código del kernel (`eb06570a8d4b115b`) está fijado: cualquier cambio en el código fuente invalida las cifras de latencia reportadas.

## Enlaces
- Hugging Face: https://huggingface.co/changh95/fastwam-base-p150
- Modelo base: https://huggingface.co/lerobot/fastwam_base
- Pesos de demostración LIBERO: https://huggingface.co/lerobot/fastwam_libero_uncond_2cam224
- Paper: https://arxiv.org/abs/2603.16666
- Repositorio del port: https://github.com/changh95/tt-lerobot
- Vídeo de demostración: https://huggingface.co/changh95/fastwam-base-p150/resolve/main/demo/fastwam_libero_spatial.mp4
- Póster de la demostración: https://huggingface.co/changh95/fastwam-base-p150/resolve/main/demo/fastwam_libero_spatial_poster.png
- Manifiesto de la demostración: https://huggingface.co/changh95/fastwam-base-p150/blob/main/demo/manifest.json
