# changh95/molmoact2-base-p150

## Resumen
`changh95/molmoact2-base-p150` es un paquete de inferencia para el modelo robótico MolmoAct2 de AllenAI, empaquetado como megakernel persistente y modular para aceleradores Tenstorrent Blackhole (p150 y QuietBox 2 p300c). No es un modelo entrenado desde cero: redistribuye los pesos originales de `allenai/MolmoAct2` (descargados en tiempo de ejecución desde Hugging Face Hub) junto con los programas de dispositivo `ttnn.generic_op` que implementan las tres etapas del pipeline de visión-lenguaje-acción.

El modelo base es una política VLA (vision-language-action) compuesta por un codificador SigLIP-1152 de 25 capas, un componente de lenguaje Qwen3-4B de 36 capas y un experto de acción DiT con AdaLN-Zero y flow matching. El paquete descompone la inferencia en tres etapas (`MOLMO_VISION`, `MOLMO_PREFIX`, `MOLMO_EXPERT`) con trazas Metal reutilizables, lo que permite latencias de política de decenas de milisegundos en un solo chip Blackhole.

Su relevancia actual radica en que demuestra inferencia robótica en silicio Tenstorrent con latencia de bucle cerrado: 52,20 ms de mediana en MuJoCo `libero_spatial` con una tasa de éxito de 19/20 (95,0%). Para desarrolladores e investigadores, es un ejemplo reproducible de despliegue de un VLA de varios miles de millones de parámetros fuera de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA multimodal: SigLIP-1152 (25 capas) + Qwen3-4B (36 capas) + DiT de acción con AdaLN-Zero y flow matching |
| Parametros totales | no disponible (el repo de 1,0 GB contiene kernels y artefactos, no los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | Prefijo de 512, 576 o 640 tokens totales (buckets fijos); chunk de acción de 32 filas (chunk_size=10) |
| Tipos de cuantizacion | `bfp8` (KV multicast, `CB_KV_L1`), `HiFi2`/`HiFi3` como fidelidad aritmética; no se documentan GGUF ni formatos de cuantización estándar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos referenciados desde `allenai/MolmoAct2` en HF Hub (no incluidos); artefactos propios en contenedor OCI y manifiestos JSON |

## Arquitectura y entrenamiento
El pipeline se ejecuta en tres etapas de dispositivo con `ttnn.generic_op`:

- **`MOLMO_VISION`**: SigLIP-1152 de 25 capas con dos cámaras en lote a 378x378 en una sola pasada, alimentador `trid` de profundidad 8, FlashAttention `ROW_MOP` bloqueada de 4 filas sobre 96 núcleos, GELU de Horner de grado 6, pooling de atención 2x2 en `bfp8` y proyector SwiGLU. Tiempo indicado: 13,49 ms.
- **`MOLMO_PREFIX`**: incrustación intercalada de visión y tokens más Qwen3-4B de 36 capas, con 99 núcleos activos (`NB=9`), fusión completa en FPU de `W_VQKV+QK-Norm+RoPE`, multicast KV 1D por fila en `bfp8` y `W_VATTN` con `ROW_MOP` de 2 filas. Tiempo indicado: 24,03 ms con prefijo de 512 tokens.
- **`MOLMO_EXPERT`**: DiT de 36 capas con AdaLN-Zero y flow matching, sin barreras globales, con cuatro bandas disjuntas y múltiples hubs. Fusiona `PreCtx` de 2 filas en `CB_KV_L1` en L1 distribuida, anillo de pesos `trid` de profundidad 8, `VEC`/`MOD_TAB` compactos de 1 fila, `CB_ROPE96` fijado, atención cruzada split-K en 3 vías sobre 24 núcleos y `ctrl` de 64 B en DRAM para ejecutar pasos Euler con distinto `N` sin recaptura. Tiempo indicado: 13,09 ms con `N=8` y 274,6 GB/s.

No se documentan detalles del dataset de entrenamiento, número de tokens, composición, ni uso de RLHF o DPO. El paquete sí expone una digestión del código de kernel (`d970f30e26c5017f`) para verificación de integridad.

## Capacidades
- Política robótica de visión-lenguaje-acción: genera acciones de 10 pasos (chunk de 32 filas) a partir de 1 a 3 cámaras RGB, una instrucción en texto y un estado de robot de 8 dimensiones.
- Entrada multimodal: hasta tres cámaras a 378x378 redimensionadas automáticamente.
- Control de pasos de difusión: de 1 a 16 pasos Euler ajustables en tiempo de ejecución sin recompilar ni recapturar trazas (por defecto 8).
- Normalización de estado: normalización por cuantiles enmascarada a 256 bins discretos.
- Condicionamiento por prompt textual mediante plantilla de instrucción de MolmoAct2.
- Semilla RNG opcional para el ruido Gaussiano N(0,1) del flujo.
- Ejecución de bucle cerrado en simulación MuJoCo `libero_spatial` sobre una rejilla de trabajadores escalable de 11x10.
- No se describen capacidades de tool calling, agentes de texto, multilingüismo general, razonamiento simbólico ni visión fuera del pipeline de política.

## Casos de uso
- **Manipulación robótica en bucle cerrado**: el paquete ejecuta la política completa (visión, prefijo VLM y experto de acción) con una mediana de 52,20 ms por llamada, adecuada para control a decenas de hercios en tareas de pick-and-place sobre `libero_spatial`.
- **Evaluación de VLA en hardware no-GPU**: permite medir tasas de éxito y latencia de un policy de varios miles de millones de parámetros sobre un único chip Blackhole, útil para comparar arquitecturas de acelerador frente a GPU.
- **Investigación en compilación de megakernels**: las trazas Metal reutilizables y el control de presets permiten estudiar particionado de rejilla (11x10 tensix o 12x10 ethernet), fusión de operadores y efecto de los buckets de prefijo en el rendimiento.
- **Despliegue en contenedor OCI con `tt-model serve`**: integrable en infraestructura de laboratorio mediante `tt-model-manager`, descargando los pesos de `allenai/MolmoAct2` a caché local en el arranque y usando el endpoint `POST /predict`.
- **Ajuste del número de pasos de difusión para control de latencia**: barrer `num_steps` entre 1 y 10 permite pasar de 39,44 ms a 52,80 ms con prefijo de 512 tokens, útil para comprometer precisión y frecuencia de control.
- **Integración en plataformas LeRobot**: el puerto `changh95/tt-lerobot` enlaza este paquete con el ecosistema LeRobot para sustituir el backend de ejecución en experimentos de aprendizaje robótico.
- **Reproducción de resultados con pesos LIBERO**: el uso de `allenai/MolmoAct2-LIBERO-LeRobot` permite validar la tasa de éxito publicada (95,0%, IC de Wilson al 95% [76,4%, 99,1%]) en entornos MuJoCo propios.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Éxito en `libero_spatial` (MuJoCo) | 19/20 (95,0%), IC 95% de Wilson [76,4%, 99,1%] |
| Latencia de política en bucle cerrado | mediana 52,20 ms; p10 51,94 ms; p90 52,56 ms (237 llamadas) |
| Arranque en frío + captura de traza Metal | 38,42 s |
| Prueba de humo en silicio | 51,17 ms de dispositivo, 53,26 ms de RTT HTTP |

Latencias por preset (1 chip Blackhole, rejilla 11x10):

| Preset | Mediana | p10 | p90 |
|---|---:|---:|---:|
| `c2_p512_s32_n1` | 39,44 ms | 39,40 ms | 39,57 ms |
| `c2_p512_s32_n4` | 43,91 ms | 43,83 ms | 44,03 ms |
| `c2_p512_s32_n8` | 49,91 ms | 49,71 ms | 50,06 ms |
| `c2_p512_s32_n10` | 52,80 ms | 52,71 ms | 52,91 ms |
| `c2_p576_s32_n1` | 40,84 ms | 40,73 ms | 40,97 ms |
| `c2_p576_s32_n4` | 45,32 ms | 45,25 ms | 45,38 ms |
| `c2_p576_s32_n8` | 51,30 ms | 51,21 ms | 51,39 ms |
| `c2_p576_s32_n10` | 54,32 ms | 54,20 ms | 54,39 ms |
| `c2_p640_s32_n1` | 44,70 ms | 44,63 ms | 44,82 ms |
| `c2_p640_s32_n4` | 49,23 ms | 49,09 ms | 49,35 ms |
| `c2_p640_s32_n8` | 55,31 ms | 55,21 ms | 55,47 ms |
| `c2_p640_s32_n10` | 58,32 ms | 58,23 ms | 58,48 ms |

No se han publicado resultados de benchmarks de texto estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- **Acelerador**: Tenstorrent Blackhole, compatible con p150 y QuietBox 2 p300c; la demo se ejecuta en un único chip Blackhole con rejilla escalable 11x10 (tensix) o 12x10 (ethernet).
- **VRAM o memoria**: no aplica VRAM; los pesos se descargan en tiempo de ejecución a caché local y parte del estado (`CB_KV_L1`, `CB_ROPE96`) reside en L1 distribuida. El repo ocupa 1,0 GB pero no contiene los pesos.
- **GPU recomendadas**: no aplica; el paquete requiere hardware Tenstorrent, no GPU NVIDIA ni AMD.
- **Consumer GPU**: no soportado según la información disponible.
- **Despliegue**: contenedor OCI `tt-model/molmoact2-base-p150:6790fa048173` ejecutado con `docker run` sobre `/dev/tenstorrent/0` y `/dev/hugepages-1G`, o mediante `tt-model serve changh95/molmoact2-base-p150` con `tt-model-manager`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia**: 39,44 a 58,32 ms según bucket de prefijo y número de pasos Euler; arranque en frío y captura de trazas en 38,42 s.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `changh95/molmoact2-base-p150` | Paquete de kernels TT para VLA | no disponible (pesos en `allenai/MolmoAct2`) | prefijo 512-640 tokens | Apache 2.0 | HF Hub + OCI |
| `allenai/MolmoAct2` | Modelo base VLA | no disponible | no disponible | Apache 2.0 (según el paquete derivado) | HF Hub |
| `allenai/MolmoAct2-LIBERO-LeRobot` | Pesos ajustados para LIBERO | no disponible | no disponible | no disponible | HF Hub |
| `changh95/tt-lerobot` | Puerto o adaptador de integración | no aplica | no aplica | no disponible | GitHub |

No se dispone de datos comparativos de rendimiento con otras implementaciones de MolmoAct2 ni de otros modelos VLA en la información proporcionada.

## Limitaciones y advertencias
- Dependencia estricta de hardware Tenstorrent Blackhole: no hay ruta de ejecución en GPU documentada.
- Los parámetros compilados (`worker_grid`, `num_cameras`, `prompt_bucket`, `action_row_bucket`, `math_fidelity`) están fijados en la traza o binario; cambiarlos exige recaptura o recompilación.
- El prefijo está acotado a buckets de 512, 576 o 640 tokens: las instrucciones o secuencias más largas deben encajarse en el bucket superior o fallarán por diseño.
- Los pesos no están incluidos en el repositorio y deben descargarse de `allenai/MolmoAct2`; sin acceso a HF Hub la ejecución no es posible.
- La evaluación pública se limita a una única tarea de simulación (`libero_spatial`) con 20 episodios, por lo que el IC del 95% es amplio ([76,4%, 99,1%]) y no garantiza transferencia a robots reales.
- No hay información sobre sesgos, comportamientos seguros ante instrucciones adversarias ni sobre el conjunto de entrenamiento; en aplicaciones de control físico se recomienda validación supervisada y límites mecánicos externos.
- La licencia Apache 2.0 se declara para este paquete, pero no se detalla en la información disponible la licencia y las condiciones de uso comercial de los pesos base ni de los pesos ajustados a LIBERO.
- El paquete fija la digestión de kernel `d970f30e26c5017f`; mezclar pesos actualizados con kernels antiguos puede invalidar la reproducibilidad de los resultados publicados.

## Enlaces
- Repositorio del paquete en Hugging Face: https://huggingface.co/changh95/molmoact2-base-p150
- Modelo base: https://huggingface.co/allenai/MolmoAct2
- Pesos ajustados a LIBERO: https://huggingface.co/allenai/MolmoAct2-LIBERO-LeRobot
- Paper (arXiv): https://arxiv.org/abs/2508.07917
- Puerto tt-lerobot (GitHub): https://github.com/changh95/tt-lerobot
- Demo en vídeo: https://huggingface.co/changh95/molmoact2-base-p150/resolve/main/demo/molmoact2_libero_spatial.mp4
- Póster de la demo: https://huggingface.co/changh95/molmoact2-base-p150/resolve/main/demo/molmoact2_libero_spatial_poster.png
- Métricas por episodio: https://huggingface.co/changh95/molmoact2-base-p150/blob/main/demo/manifest.json
- Documentación de la demo: https://huggingface.co/changh95/molmoact2-base-p150/blob/main/demo/README.md
- Resultado de la prueba de humo: https://huggingface.co/changh95/molmoact2-base-p150/blob/main/smoke_result.json
- Manifiesto de kernels: https://huggingface.co/changh95/molmoact2-base-p150/blob/main/tt_kernel_manifest.json
