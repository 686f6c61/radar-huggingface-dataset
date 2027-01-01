# changh95/evo1-base-p150

## Resumen
`changh95/evo1-base-p150` es un paquete de despliegue en formato megakernel persistente para el modelo de política robótica EVO-1 (`zuoxingdong/evo1_libero`), orientado específicamente al acelerador Tenstorrent Blackhole en sus variantes `p150` y QuietBox 2 `p300c`. No es un modelo de pesos propios: el repositorio contiene los programas de dispositivo (`ttnn.generic_op`) capturados en una traza de Metal y un contenedor OCI que descarga los pesos desde Hugging Face Hub en tiempo de ejecución, por lo que su tamaño de 1,0 GB corresponde a artefactos de compilación y no a pesos del modelo.

Técnicamente implementa una política de visión-lenguaje-acción (VLA) en tres etapas encadenadas en una única captura de traza: un codificador visual InternViT-300M de 24 capas sobre dos cámaras de 448x448, un prefijo híbrido con embeddings visuales y de token más un Qwen2.5-0.5B de 14 capas, y un Action Expert de profundidad 8 con integrador de Euler para *flow matching*. Su relevancia radica en que demuestra inferencia cerrada de un VLA completo sobre silicio Blackhole con latencia de política de 38,99 ms de mediana y una tasa de éxito del 100 % (20/20) en el benchmark simulado LIBERO-Spatial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA híbrida basada en DiT con *flow matching*: InternViT-300M (24 capas) + prefijo Qwen2.5-0.5B (14 capas) + Action Expert de profundidad 8 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Buckets de tokens de prompt no visuales: 64, 128 o 224; 2x1025 tokens visuales por pasada (2 cámaras, 448x448) |
| Tipos de cuantizacion | Intermedios y proyector en `bfp8`; caché KV en `bfp8`; residuo L1 en `fp32`; fidelidad matemática HiFi2/HiFi3 |
| Idiomas soportados | no disponible (el prompt es una instrucción UTF-8 con plantilla compacta de InternVL3) |
| Licencia | other (heredada del modelo base `zuoxingdong/evo1_libero`) |
| Formato de pesos | no disponible (los pesos se descargan de Hugging Face Hub en tiempo de ejecución; el repo contiene trazas de Metal y programas de dispositivo) |

## Arquitectura y entrenamiento
El paquete organiza la inferencia en tres etapas `ttnn.generic_op` reproducidas desde trazas de Metal, todas capturadas en una única traza por bucket de prompt. La etapa `EVO_VISION` ejecuta un InternViT-300M de 24 capas sobre dos cámaras en lotes, con `2x1025` tokens por pasada, `W_VFC2` sin fusionar, `W_VATTN` en una pasada de 3 filas, intermedios y proyector en `bfp8` y un *pixel-shuffle* 2x2 con doble búfer que tarda 11,73 ms. La etapa `EVO_PREFIX` combina los embeddings de visión y de token y ejecuta un Qwen2.5-0.5B de 14 capas con `W_PDOWN` sin fusionar, `W_PATTN` en una pasada con multicast KV de 4 alimentadores y una SiLU SFPI sin ramas, con un coste de 3,81 ms.

La etapa `EVO_EXPERT` es el Action Expert: una red de profundidad 8 sin barreras con *bank-striping* (`trid`), residuo `fp32` residente al 100 % en L1, caché KV de 8 capas en `bfp8`, `K_LN` paralelo en L1 y un número de pasos de Euler configurable en tiempo de ejecución entre 1 y 32 sin recaptura de traza. Su coste es de 20,21 ms con `N=32` y de 6,54 ms con `N=10`, con un `K_POOL` de aproximadamente 395 GB/s. El número de pasos y el `dt` (`1.0/num_steps`) son parámetros de ejecución, mientras que la rejilla de trabajadores (`11x10` tensix o `12x10` eth), el número de cámaras (1 a 3), los buckets de prompt (64/128/224) y el bucket de fila de acción (64, con `chunk_size=50`) son parámetros compilados. No se proporciona información sobre los datos de entrenamiento (número de tokens, composición del dataset) ni sobre si se emplearon RLHF o DPO; el modelo deriva de un ajuste fino del checkpoint `zuoxingdong/evo1_libero` sobre el benchmark LIBERO.

## Capacidades
- Generación de acciones robóticas de 8 dimensiones a partir de instrucciones en lenguaje natural e imágenes RGB de hasta 3 cámaras, mediante un Action Expert de *flow matching* con integrador de Euler de 1 a 32 pasos.
- Codificación visual con InternViT-300M (24 capas, 448x448, preprocesado bicúbico) y *pixel-shuffle* 2x2 para dos cámaras en una sola pasada.
- Comprensión de instrucciones mediante el prefijo Qwen2.5-0.5B (14 capas) con plantilla compacta de InternVL3 y buckets de 64, 128 o 224 tokens no visuales.
- Control cerrado de bucle a partir de un estado del robot de 8 dimensiones normalizado MIN_MAX y con relleno hasta 24.
- Servidor HTTP con endpoints `/health`, `/info` y `POST /predict` (imágenes en base64, prompt, estado, `num_steps`, `prompt_bucket` y semilla opcional).
- Ejecución persistente mediante megakernel con traza de Metal única por bucket, sin recaptura al variar el número de pasos.
- Capacidad de agentes o *tool calling*: no disponible (modelo de política robótica, no de razonamiento general).
- Capacidad multilingüe: no disponible más allá del manejo de la instrucción en UTF-8.

## Casos de uso
- Control cerrado de manipulación en simulación LIBERO-Spatial: el paquete incluye una demostración validada con 20/20 episodios resueltos y latencia mediana de 38,99 ms, lo que permite integrarlo directamente en bucles MuJoCo con `MUJOCO_GL=egl` sobre un único chip Blackhole.
- Despliegue en robótica de borde con QuietBox 2 o p150: la inferencia completa de las tres etapas en una sola traza de Metal evita el coste de lanzamiento de kernels y encaja en budgets de control de decenas de milisegundos.
- Evaluación comparativa de aceleradores para VLA: la tabla de latencias por preset (`c2_l64_s64_n10` a 22,03 ms frente a `c2_l224_s64_n32` a 36,39 ms) permite presupuestar el impacto de la longitud del prompt y del número de pasos de Euler en tiempo real.
- Investigación en *flow matching* para políticas de acción: el ajuste del número de pasos entre 1 y 32 sin recaptura de traza facilita estudiar el compromiso entre calidad de acción y latencia.
- Integración en pipelines de robótica con `tt-lerobot`: el puerto `changh95/tt-lerobot` y el servidor FastAPI permiten conectar el modelo a un cliente robótico mediante HTTP o mediante el contenedor OCI con `tt-model serve`.
- Validación de portabilidad de modelos de visión-lenguaje-acción a Tenstorrent Blackhole: los presets y parámetros compilados documentados sirven como referencia para portar otros VLA con etapas de visión, prefijo y experto de acción.

## Benchmarks y rendimiento
| Metrica | Resultado |
|---|---|
| Tasa de exito en LIBERO-Spatial (MuJoCo, bucle cerrado, 1 chip Blackhole) | 20/20 (100,0 %), intervalo de Wilson al 95 % [83,9 %, 100,0 %] |
| Latencia de politica (mediana, 160 llamadas en vivo) | 38,99 ms (p10 38,31 ms, p90 40,22 ms) |
| Latencia de dispositivo en smoke test | 39,02 ms (RTT HTTP 41,48 ms) |
| Arranque en frio + captura de traza de Metal | 24,29 s |
| Replay `c2_l64_s64_n10` | mediana 22,03 ms (p10 21,98 ms, p90 22,16 ms) |
| Replay `c2_l64_s64_n16` | mediana 25,84 ms (p10 25,73 ms, p90 26,02 ms) |
| Replay `c2_l64_s64_n32` | mediana 35,78 ms (p10 35,68 ms, p90 35,86 ms) |
| Replay `c2_l128_s64_n10` | mediana 22,25 ms (p10 22,20 ms, p90 22,36 ms) |
| Replay `c2_l128_s64_n16` | mediana 25,98 ms (p10 25,91 ms, p90 26,08 ms) |
| Replay `c2_l128_s64_n32` | mediana 36,03 ms (p10 35,89 ms, p90 36,16 ms) |
| Replay `c2_l224_s64_n10` | mediana 22,60 ms (p10 22,50 ms, p90 22,71 ms) |
| Replay `c2_l224_s64_n16` | mediana 26,38 ms (p10 26,26 ms, p90 26,46 ms) |
| Replay `c2_l224_s64_n32` | mediana 36,39 ms (p10 36,25 ms, p90 36,54 ms) |
| Latencia por etapa (`EVO_VISION` / `EVO_PREFIX` / `EVO_EXPERT`) | 11,73 ms / 3,81 ms / 20,21 ms con `N=32` y 6,54 ms con `N=10` |

## Requisitos de hardware
- VRAM estimada: no aplica en el sentido habitual; el destino es un chip Tenstorrent Blackhole con memoria L1 y DRAM propia. El repositorio ocupa 1,0 GB, pero los pesos se descargan del Hub en tiempo de ejecución y no están cuantificados como GGUF ni safetensors en este paquete.
- GPU recomendadas: no es un modelo para GPU NVIDIA/AMD; requiere sílice Tenstorrent Blackhole `p150` o QuietBox 2 `p300c` con el dispositivo `/dev/tenstorrent/0`.
- Cabe en GPU de consumo: no, el formato de ejecución es específico de Blackhole (`ttnn`, `tt-metal`).
- Opciones de despliegue: contenedor OCI `tt-model/evo1-base-p150:c484e94e3cdd` con `docker run` y montajes de `/dev/hugepages-1G`, caché de Hugging Face y caché de `tt-metal`; o servidor FastAPI/`tt-lerobot` directamente en Python; también mediante `tt-model serve changh95/evo1-base-p150`.
- Rejilla de ejecución: `11x10` tensix (por defecto) o `12x10` eth, configurable con `PI05_DISPATCH` / `TT_MK_DISPATCH`.
- Latencia y throughput: mediana de política de 38,99 ms en el bucle cerrado de LIBERO-Spatial y medianas de replay entre 22,03 ms y 36,39 ms según bucket y número de pasos; el ancho de banda de `K_POOL` se sitúa en torno a 395 GB/s.

## Comparativa con modelos similares
| Modelo | Arquitectura | Contexto / tokens visuales | Rendimiento conocido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `changh95/evo1-base-p150` | Megakernel Blackhole de EVO-1 (InternViT-300M + Qwen2.5-0.5B + Action Expert) | Buckets 64/128/224 no visuales; 2x1025 visuales | 20/20 en LIBERO-Spatial; 38,99 ms medianos | other | Contenedor OCI y repo HF |
| `zuoxingdong/evo1_libero` (modelo base) | EVO-1 original, ajustado en LIBERO | no disponible | no disponible | other (heredada) | Pesos en HF Hub |
| Alternativas VLA de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al tratarse de una política entrenada sobre LIBERO, su comportamiento fuera de ese dominio de tareas no está caracterizado.
- Riesgo de alucinación: el modelo genera acciones continuas, no texto libre; en entornos distintos de los de entrenamiento puede producir trayectorias inválidas sin señal de confianza explícita.
- Limitaciones de contexto: la longitud de instrucción está acotada a buckets de 64, 128 o 224 tokens no visuales; superar el bucket seleccionado requiere cambiar de preset o recapturar la traza. El número de cámaras compilado es de 1 a 3, con 2 por defecto.
- Restricción de hardware: no puede ejecutarse en GPU NVIDIA, AMD ni en CPU; depende de Tenstorrent Blackhole y de los kernels `tt-metal`/`ttnn` del paquete. Cualquier cambio en la rejilla de trabajadores, el número de cámaras, el bucket de prompt, el bucket de fila de acción o la fidelidad matemática exige recompilar.
- Licencia: marcada como `other`, heredada del modelo base `zuoxingdong/evo1_libero`; no se detallan condiciones de uso comercial, por lo que conviene revisar la licencia del modelo base antes de un despliegue en producción.
- Dependencias de ejecución: los pesos nunca se incluyen en el repositorio y se descargan del Hub en tiempo de ejecución, lo que exige conectividad y caché local; el contenedor requiere `--ipc host`, `/dev/hugepages-1G` y el dispositivo `/dev/tenstorrent/0`.
- Validación limitada: la tasa del 100 % procede de 20 episodios simulados (intervalo de Wilson al 95 % de hasta 83,9 % inferior), sin resultados en hardware físico ni en tareas fuera de LIBERO-Spatial.
- Trazabilidad: el paquete está atado al digest de kernel `cb9a9bb3f9016a56` y a la imagen `sha256:c484e94e3cdd...`; cambios en esos artefactos invalidan las latencias publicadas.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/changh95/evo1-base-p150
- Modelo base (pesos): https://huggingface.co/zuoxingdong/evo1_libero
- Paper: https://arxiv.org/abs/2511.04555
- Puerto a Tenstorrent: https://github.com/changh95/tt-lerobot
- Demo en vídeo: https://huggingface.co/changh95/evo1-base-p150/resolve/main/demo/evo1_libero_spatial.mp4
- Póster de la demo: https://huggingface.co/changh95/evo1-base-p150/resolve/main/demo/evo1_libero_spatial_poster.png
- Métricas por episodio: https://huggingface.co/changh95/evo1-base-p150/blob/main/demo/manifest.json
- Informe de smoke test: https://huggingface.co/changh95/evo1-base-p150/blob/main/smoke_result.json
- Manifiesto de kernels: https://huggingface.co/changh95/evo1-base-p150/blob/main/tt_kernel_manifest.json
