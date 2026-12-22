# changh95/evo1-base-p150

## Resumen

`changh95/evo1-base-p150` es un paquete de megakernel persistente y modular para el modelo de robotica EVO-1 (un modelo vision-language-action, VLA) ejecutado sobre hardware Tenstorrent Blackhole, concretamente en las tarjetas `p150` y QuietBox 2 `p300c`. Lo desarrolla el usuario `changh95` como port del modelo base `zuoxingdong/evo1_libero`, y esta construido sobre `ttnn.generic_op` con programas de dispositivo capturados en trazas de Metal y reproducidos de forma persistente.

El problema que resuelve es la ejecucion de baja latencia de un pipeline VLA completo (vision + prefijo de lenguaje + experto de acciones) sin recapturar trazas en tiempo de ejecucion: el paquete compila tres etapas (`EVO_VISION`, `EVO_PREFIX`, `EVO_EXPERT`) en una unica traza de Metal por bucket de prompt, de modo que los pasos de Euler de la difusion de acciones (`1..32`) se leen dentro de la traza sin recompilar. Es relevante porque demuestra inferencia cerrada de un modelo VLA de ~0.5B de parametros de lenguaje mas un ViT de 300M a latencias de decenas de milisegundos en un chip Blackhole, con una tasa de exito del 100% (20/20) en el benchmark `libero_spatial`.

El repositorio no contiene pesos: estos se descargan en tiempo de ejecucion desde `zuoxingdong/evo1_libero`. El tamano del repo es de 0.0 GB y no tiene descargas ni likes registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline VLA modular: InternViT-300M (24 capas) + Qwen2.5-0.5B (14 capas, GQA 7:1, SwiGLU, RoPE theta=1e6) + ActionEncoder + DiT de 8 capas con cross-attention (flow matching) |
| Parametros totales | No disponible de forma explicita; el componente de lenguaje es Qwen2.5-0.5B y el visual InternViT-300M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; buckets de prompt de 64, 128 y 224 tokens no-imagen, mas 1025 tokens de vision (1024 patches + CLS) |
| Tipos de cuantizacion | No disponible; se menciona `bfp8` para el precalculo de K/V de cross-attention |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | No disponible en este repo (los pesos se descargan de `zuoxingdong/evo1_libero` en tiempo de ejecucion) |

## Arquitectura y entrenamiento

El modelo sigue un diseno VLA de tres etapas. La etapa `EVO_VISION` ejecuta un InternViT-300M de 24 capas sobre imagenes de 448x448 (1025 tokens: 1024 patches mas CLS, con LayerScale plegado), seguido de un pixel-shuffle 2x2 (256 x 4096) y un `InternVLMultiModalProjector` (4096 -> 896 -> GELU -> 896). La etapa `EVO_PREFIX` combina el embedding hibrido de vision y tokens con un Qwen2.5-0.5B de 14 capas (`hidden=896`, GQA 7:1, sesgo en QKV, RoPE dinamico con `theta=1e6`, SwiGLU) y una `language_model.norm` final con compactacion bit-exacta de vistas ausentes. La etapa `EVO_EXPERT` aplica un MLP de estado (24 -> 1024 -> 896), un precalculo unico en `bfp8` de K/V de cross-attention de 8 capas, y `N` pasos de Euler en tiempo de ejecucion (1..32) de ActionEncoder mas 8 bloques DiT de cross-attention (`hidden=896`, 8 cabezas, `head_dim=112 -> 128`, LN1/LN2+time/norm_out plegados), seguido de `seq_pool_proj` (44800 -> 896) y `mlp_head`.

Las tres etapas se capturan en una unica traza de Metal por bucket de prompt. El modelo base `zuoxingdong/evo1_libero` proviene de EVO-1 (arXiv:2511.04555) y esta afinado para LIBERO. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas en bucle cerrado a partir de observaciones visuales e instrucciones en lenguaje natural.
- Procesamiento multimodal: hasta 3 camaras RGB de 448x448 (por defecto 2) mediante InternVL3 bicubico.
- Razonamiento de prefijo en lenguaje con Qwen2.5-0.5B sobre plantilla compacta de InternVL3.
- Generacion de trayectorias de accion mediante flow matching con un numero configurable de pasos de Euler (1..32).
- Entrada de estado del robot de 8 dimensiones (normalizado MIN_MAX y rellenado a 24).
- Control de latencia por bucket de prompt (64, 128, 224 tokens no-imagen) y bucket de fila de accion (64, con `chunk_size=50`).
- Ejecucion persistente con `ttnn.generic_op` sobre Tenstorrent Blackhole sin recaptura de trazas al variar `num_steps`.
- No se documentan capacidades de tool calling, agentes multi-paso, thinking mode, audio ni multilingueismo.

## Casos de uso

- Manipulacion robotica en simulacion LIBERO-Spatial: el modelo ejecuta politicas de bucle cerrado en MuJoCo (`libero_spatial`, `MUJOCO_GL=egl`) con una tasa de exito del 100% (20/20) y latencia mediana de 100.21 ms por llamada, lo que lo hace adecuado para evaluacion reproducible de politicas VLA.
- Control de robots de escritorio con dos camaras: la entrada de 2 camaras RGB de 448x448 mas estado de 8D cubre configuraciones tipicas de brazo manipulador, con latencias de 58 a 98 ms segun el preset.
- Despliegue en hardware de bajo consumo: al ejecutarse en un unico chip Blackhole (`11x10` worker grid escalable), permite inferencia VLA en dispositivos de borde sin GPU dedicada.
- Servicio HTTP de inferencia robotica: el servidor FastAPI (`code/server/app.py`) expone `/health`, `/info` y `/predict` con parametros en tiempo de ejecucion (`num_steps`, `prompt_bucket`, `seed`), integrable en un bucle de control remoto.
- Ajuste de latencia por pasos de difusion: los presets `n10`, `n16` y `n32` permiten intercambiar calidad de accion por latencia (58.34 ms, 68.89 ms y 97.32 ms medianos respectivamente) sin recompilar.
- Investigacion en portabilidad de VLA a aceleradores: el paquete sirve como referencia para portar modelos de robotica basados en InternVL3 + Qwen2 a Tenstorrent mediante trazas de Metal y megakernels persistentes.
- Evaluacion de robustez con semillas: el parametro `seed` opcional permite reproducir el ruido uniforme [-1, 1) en la generacion de acciones para estudios de varianza.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exito en LIBERO-Spatial (bucle cerrado) | 20/20 (100.0%), IC 95% Wilson [83.9%, 100.0%] |
| Latencia mediana de politica (demo) | 100.21 ms (p10 99.81 ms, p90 101.51 ms, 160 llamadas) |
| Preset `c2_l64_s64_n10` | 58.34 ms mediana (p10 58.24, p90 58.39) |
| Preset `c2_l64_s64_n16` | 68.89 ms mediana (p10 68.84, p90 68.96) |
| Preset `c2_l64_s64_n32` | 97.32 ms mediana (p10 97.24, p90 97.45) |
| Preset `c2_l128_s64_n10` | 58.63 ms mediana (p10 58.56, p90 58.93) |
| Preset `c2_l128_s64_n16` | 69.29 ms mediana (p10 69.26, p90 69.34) |
| Preset `c2_l128_s64_n32` | 97.91 ms mediana (p10 97.81, p90 98.02) |
| Preset `c2_l224_s64_n10` | 58.87 ms mediana (p10 58.80, p90 59.00) |
| Preset `c2_l224_s64_n16` | 69.62 ms mediana (p10 69.59, p90 69.75) |
| Preset `c2_l224_s64_n32` | 98.26 ms mediana (p10 98.23, p90 98.32) |

No se han publicado resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en Tenstorrent Blackhole (`p150` o QuietBox 2 `p300c`), no en GPU.
- GPU recomendadas: no disponible; el paquete esta especializado en el stack `ttnn` / `tt-metal` de Tenstorrent.
- Consumer GPU: no soportado por este paquete; requiere hardware Blackhole.
- Opciones de despliegue: servidor FastAPI incluido en `tt-lerobot` (`python code/server/app.py --weights zuoxingdong/evo1_libero --port 20000`), con entorno `scripts/tt_env.sh 1chip 0`.
- Configuracion de dispositivo: worker grid `11x10` (tensix) o `12x10` (eth), fidelidad matematica `HiFi2` / `HiFi3` (por defecto `HiFi3`).
- Latencia: 58.34 ms a 98.26 ms medianos segun preset (ver tabla de benchmarks).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `changh95/evo1-base-p150` | Qwen2.5-0.5B + InternViT-300M | Buckets 64/128/224 + 1025 tokens vision | 20/20 en LIBERO-Spatial; 58-98 ms por paso | other | Paquete de megakernel en HF; pesos en `zuoxingdong/evo1_libero` |
| `zuoxingdong/evo1_libero` | Mismo modelo base | No disponible | No disponible en esta ficha | No disponible | Pesos en HF |
| EVO-1 (arXiv:2511.04555) | No disponible | No disponible | No disponible | No disponible | Paper |

No se dispone de datos suficientes para comparar con alternativas VLA como OpenVLA o pi0 en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos; depende de la descarga en tiempo de ejecucion desde `zuoxingdong/evo1_libero`, por lo que la disponibilidad del paquete esta ligada a ese repositorio.
- Licencia `other`: no se detallan los terminos, por lo que el uso comercial requiere revisar la licencia del modelo base y del codigo `tt-lerobot`.
- Hardware muy especifico: solo funciona en Tenstorrent Blackhole (`p150` / `p300c`); no hay soporte documentado para GPU ni CPU.
- Los parametros de compilacion (`worker_grid`, `num_cameras`, `prompt_bucket`, `action_row_bucket`, `math_fidelity`) quedan fijos en la traza; cambiarlos exige recompilar.
- El numero de camaras esta limitado a 1..3 y las imagenes se redimensionan a 448x448, lo que puede perder detalle en escenas de alta resolucion.
- El estado del robot se limita a 8 dimensiones (rellenado a 24), lo que restringe su aplicacion a robots con espacio de estado reducido.
- No se documentan sesgos, riesgos de alucinacion ni comportamiento multilingue; al ser un modelo de robotica, la evaluacion se limita a tareas de manipulacion.
- La evaluacion publicada se restringe a LIBERO-Spatial en simulacion; no hay evidencia de transferencia a robot real.
- El digest del kernel (`d756862a5452c604`) y la fecha de creacion (2026-12-22) indican un paquete muy reciente y sin descargas ni likes, por lo que su madurez en produccion no esta contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/evo1-base-p150
- Modelo base: https://huggingface.co/zuoxingdong/evo1_libero
- Paper: https://arxiv.org/abs/2511.04555
- Port `tt-lerobot`: https://github.com/changh95/tt-lerobot
- Demo (video): https://huggingface.co/changh95/evo1-base-p150/resolve/main/demo/evo1_libero_spatial.mp4
- Poster de la demo: https://huggingface.co/changh95/evo1-base-p150/resolve/main/demo/evo1_libero_spatial_poster.png
- Manifiesto de la demo: `demo/manifest.json`
- Documentacion de la demo: `demo/README.md`
- Contrato HTTP: `SERVING.md`
- Presets de rendimiento: `PERF_PRESETS.md`
