# mseo4/qwen35-9b-base-nemoterm-sft-s5000-resumable

## Resumen

`mseo4/qwen35-9b-base-nemoterm-sft-s5000-resumable` no es una release de inferencia: es un checkpoint intermedio de entrenamiento (paso 5.000 de un SFT planificado a 28.580 pasos) empaquetado en formato `verl` para poder reanudar el entrenamiento en otra máquina. El autor (mseo4) lo publica el 26 de diciembre de 2026 para migrar el run `sft_qwen35_9b_base_nemoterm_le64k_lr2e-5_b128_sp2_brewster` desde un host con 4 GPU H200 (sm90) a otro con 4 GPU B200 (sm100).

El modelo base es Qwen3.5-9B-Base, con una capa overlay (`mseo3/qwen35-9b-base-opd-overlay`) y un tokenizador propio (`opd-overlay/sfttok-preserve`), afinado sobre el dataset `mseo3/nemotron-terminal-sft-qwen35-le64k` con longitud máxima de 65.536 tokens, batch 128, lr 2e-5 y cosine scheduling. El dominio del SFT son tareas de terminal y agentes.

Su relevancia es puramente de ingeniería de entrenamiento: documenta de forma detallada las diferencias de reproducibilidad entre Hopper y Blackwell (kernels fusionados, FlashAttention 3, kernels Triton de FLA, allocator de Arrow) y cómo detectarlas con fingerprints de entorno y hashes de batches. No hay ninguna model card de uso de inferencia, benchmarks ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B-Base), detalles finos no disponibles; pesos en formato FSDP world size 4 |
| Parametros totales | No disponible (el nombre del repo indica 9B aproximados) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (max_token_len_per_gpu usado en entrenamiento) |
| Tipos de cuantizacion | No disponible; los checkpoints son fp32 (modelo, 4 x 9,4 GB) y fp32 para optimizador (4 x 18,8 GB) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint `verl`/FSDP: `model_world_size_4_rank_{0..3}.pt`, `optim_world_size_4_rank_{0..3}.pt`, `extra_state_*.pt`, `data_0.pt`, `fsdp_config.json` y `huggingface/` con config y tokenizador. Existen copias solo-modelo en bf16 en `mseo3/qwen35-9b-base-nemoterm-sft-s<N>` |

Otros datos del entrenamiento declarados: run con 10 épocas planificadas (28.580 pasos), cosine, warm-up 100 pasos, `min_lr_ratio` 0,1, weight decay 0,01, grad clip 1,0, batch 128, `lr` final registrado 1,8717e-5 en el paso 5.000, parada manual en el paso 5.271 el 30 de noviembre de 2026.

## Arquitectura y entrenamiento

El objeto es un checkpoint intermedio de SFT sobre Qwen3.5-9B-Base con un overlay de pesos (`mseo3/qwen35-9b-base-opd-overlay`, rev 76383896) y tokenizador derivado (`sfttok-preserve`). El entrenamiento usa el framework `verl` con FSDP en 4 GPU, paralelismo de secuencia Ulysses (`ulysses_sequence_parallel_size=1`) y una longitud máxima por GPU de 65.536 tokens. El dataset son 46 shards de `mseo3/nemotron-terminal-sft-qwen35-le64k` (rev ac877ee2), cargados en orden por el launcher. Los datos de mezcla del dataset, número total de tokens vistos e innovaciones de arquitectura no se detallan.

El checkpoint se guarda con el estado completo necesario para reanudar: pesos en fp32, estado del optimizador, estado extra del scheduler (epoch 5.000), RNG, posición del dataloader (`data_0.pt`) y `fsdp_config.json`. La carga requiere exactamente 4 procesos (world size 4).

Las notas de reproducibilidad son la parte técnicamente más sustancial del repo. En Brewster se usaron kernels fusionados (fused linear cross-entropy en Triton), Liger y FlashAttention 3 en H200 (sm90, driver 590.48.01). En Centralia (B200, sm100, driver 580.178.04) el fused linear cross-entropy produce valores y gradientes incorrectos (comprobado el 21 de noviembre), FA3 no existe para sm90-only y se cambia a `flash_attention_2`; un fichero parcheado de FLA 0.5.2 (`fla/ops/common/chunk_o.py`) limita Blackwell a 2 y 4 warps porque con Triton 3.6 los kernels `chunk_fwd_kernel_o` y `chunk_bwd_kernel_dv_local` devolvían valores no deterministas (diferencia del 6,5 % en el vector de gradiente a 27k tokens entre dos backward con pesos idénticos). Además `chunk_bwd_dqkwg` ejecuta kernel tilelang en Hopper y Triton en B200, y en Centralia se fija `ARROW_DEFAULT_MEMORY_POOL=system` para evitar el estancamiento del allocator por defecto de pyarrow.

La verificación de equivalencia se hace con `inputs_sha256.txt` (67 ficheros de entrada), `env_fingerprint.py`/`env_diff.py` (281 versiones de paquetes, 530 ficheros de código, 186 claves de configuración) y `data_order_replay.py` (hashes de batches de los pasos 5001-5271). Resultado medido en un resume de 4 tarjetas, pasos 5001-5025: LR y tokens globales idénticos en 25 de 25 pasos, y `train/loss` entre 0,00015 y 0,00022 por encima del log de Brewster, que corresponde al offset fused-vs-unfused medido en Brewster (0,00012-0,00019 más bajo con fused).

## Capacidades

- No se publica ninguna evaluación de capacidades en la información disponible; el modelo es un checkpoint de entrenamiento, no una release lista para uso.
- El dominio declarado del dataset de SFT es terminal y uso agéntico (`nemotron-terminal-sft`), por lo que se espera capacidad orientada a tareas de línea de comandos, aunque no hay benchmarks que lo respalden.
- Longitud de contexto de entrenamiento: 65.536 tokens.
- No hay datos sobre tool calling, function calling, capacidades multilingües, modo thinking, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Reanudación de entrenamiento distribuido en otro host: el caso de uso real y único documentado. Se coloca `global_step_5000/` y `latest_checkpointed_iteration.txt` bajo `ckpt/<run name>/`, se verifica `SHA256SUMS` y se arranca con `resume_mode=auto` y 4 GPU, reproduciendo el estado exacto optimizador, scheduler y dataloader.
- Comparación de precisión de kernels entre generaciones de GPU: el repo incluye `kernel_check_lce.py` para validar que cualquier kernel sustituto de la fused linear cross-entropy pasa valores y gradientes en sm100 antes de gastar horas de GPU.
- Auditoría de reproducibilidad de entornos de entrenamiento: `env_fingerprint.py` y `env_diff.py` permiten capturar versiones de paquetes, hash de código, config resuelta y probe de tokenizador en una imagen de entrenamiento y detectar diferencias respecto a un run de referencia.
- Verificación de orden de datos: `data_order_replay.py` reconstruye el sampler y el loader en CPU a partir de `data_0.pt` y compara tokens por batch y hashes con el log original, sin consumir GPU.
- Análisis de determinismo de kernels Triton: el caso documentado del parche en `chunk_o.py` sirve como plantilla para detectar y acotar configuraciones de warps no deterministas en FLA/Triton sobre Blackwell.
- Extracción de pesos solo-modelo para evaluación: las copias públicas en bf16 (`mseo3/qwen35-9b-base-nemoterm-sft-s<N>`, cada 500 pasos) permiten evaluar checkpoints intermedios sin cargar el estado del optimizador.
- Coste y planificación de infraestructura: los tamaños del repo (112,9 GB) y del checkpoint (4 x 9,4 GB de pesos fp32 + 4 x 18,8 GB de optimizador) permiten dimensionar disco, transferencia y memoria GPU para continuar el run a 65.536 tokens por batch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos números de rendimiento que aparecen son de entrenamiento: en Brewster con Liger activado el paso es aproximadamente un 10 % más rápido; en el resume de Centralia los pasos 5001-5005 muestran `train/loss` de 0,328164, 0,348971 y 0,338484 y `grad_norm` de 0,224890, 0,246151 y 0,225469, frente a 0,229985, 0,2466 y 0,2256 en el log de Brewster (-2,2 %, -0,2 % y -0,06 %).

## Requisitos de hardware

- Carga del checkpoint: obligatoriamente 4 procesos (`model_world_size_4_rank_{0..3}.pt`, world size 4). No se indica que cargue con otro número de procesos.
- Memoria: pesos fp32 de 9,4 GB por rango (4 x 9,4 GB) y estado de optimizador fp32 de 18,8 GB por rango (4 x 18,8 GB); el entrenamiento completo necesita además activaciones para lotes de hasta 65.536 tokens por GPU.
- GPU validadas: NVIDIA H200 (sm90, driver 590.48.01) en el run original; NVIDIA B200 (sm100, driver 580.178.04) en el host de continuación.
- No cabe en GPU consumer: el requisito de 4 GPU con memoria de clase H200/B200 y checkpoint fsdp world size 4 lo descarta.
- Software de entrenamiento: `verl` (código cb5ee536), `use_liger=True`, FlashAttention 3 en sm90; en sm100 `attn_implementation=flash_attention_2`, kernels fusionados desactivados, FLA 0.5.2 con el parche de `chunk_o.py` y Triton 3.6.
- Variables de entorno relevantes: `ARROW_DEFAULT_MEMORY_POOL=system` y `TRITON_CACHE_DIR` propio en Centralia.
- Despliegue en inferencia (vLLM, llama.cpp, Ollama, TGI): no disponible; no hay conversión GGUF ni serving documentado para este checkpoint. Para inferencia solo existen las copias solo-modelo en bf16 en `mseo3/qwen35-9b-base-nemoterm-sft-s<N>`.
- Latencia y throughput: no disponibles, salvo la mejora relativa del ~10 % por paso con Liger activado.

## Comparativa con modelos similares

No hay modelos comparables en la información disponible; el único pariente directo documentado son las copias solo-modelo del mismo run.

| Modelo | Tipo | Formato | Reanudable | Contexto | Licencia |
|---|---|---|---|---|---|
| `mseo4/qwen35-9b-base-nemoterm-sft-s5000-resumable` (este) | Checkpoint de entrenamiento completo | verl/FSDP, fp32, 4 ranks, 112,9 GB | Si, con 4 procesos | 65.536 | No disponible |
| `mseo3/qwen35-9b-base-nemoterm-sft-s<N>` | Copia solo-modelo del paso N | bf16 | No | 65.536 | No disponible |
| Qwen3.5-9B-Base | Modelo base | no disponible | No aplica | no disponible | no disponible |

## Limitaciones y advertencias

- No es utilizable para inferencia directa: los pesos son fp32 en 4 shards FSDP y solo cargan con exactamente 4 procesos.
- No se declara licencia; la licencia del modelo base Qwen3.5-9B-Base ni el dataset ni el overlay se especifican, por lo que el uso comercial no se puede confirmar.
- El entrenamiento se interrumpió a mano en el paso 5.271 de 28.580 planificados (10 épocas); el modelo está a un ~18 % del plan, sin evaluación de calidad.
- Reproducibilidad frágil entre dos hosts: aunque el fingerprint coincida en 281 paquetes, 530 ficheros de código, 186 claves de configuración y 67 ficheros de entrada, las diferencias de kernel (fused lineal, FA3, FLA Triton, tilelang) introducen offsets medidos de 0,00015-0,00022 en la loss.
- Riesgo de resultados incorrectos en Blackwell si se usan kernels fusionados; la fused linear cross-entropy produce valores y gradientes erróneos en sm100 y cualquier kernel sustituto debe pasar `kernel_check_lce.py`.
- Riesgo de no determinismo con Triton 3.6 en sm100 en configuraciones de 8 warps de FLA, con desviaciones del 6,5 % en gradientes; el parche incluido acota a 2 y 4 warps.
- El allocator por defecto de pyarrow se estanca en Centralia; sin `ARROW_DEFAULT_MEMORY_POOL=system` el run puede bloquearse.
- No empezar antes de que existan `latest_checkpointed_iteration.txt` y `SHA256SUMS` en el repo con la subida completa.
- Baches concretos por lose：los ids de revisión dependen de assets externos (`mseo3/qwen35-9b-base-opd-overlay@76383896`, `mseo3/nemotron-terminal-sft-qwen35-le64k@ac877ee2`) y del código del trainer cb5ee536, que no está en este repositorio.
- Sesgos y tasa de alucinación: no disponibles. No hay evaluación de calidad ni de idiomas.

## Enlaces

- https://huggingface.co/mseo4/qwen35-9b-base-nemoterm-sft-s5000-resumable
- Copias solo-modelo por paso: https://huggingface.co/mseo3/qwen35-9b-base-nemoterm-sft-s<N> (patrón declarado para cada 500 pasos)
- Overlay de pesos: https://huggingface.co/mseo3/qwen35-9b-base-opd-overlay (rev 76383896)
- Dataset de SFT: https://huggingface.co/datasets/mseo3/nemotron-terminal-sft-qwen35-le64k (rev ac877ee2)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Ficheros internos de reanudación en el repo: `global_step_5000/`, `latest_checkpointed_iteration.txt`, `SHA256SUMS`, `kit/README_brewster.md`, `kit/kernel_check_lce.py`, `kit/env_fingerprint.py`, `kit/env_diff.py`, `kit/data_order_replay.py`, `kit/inputs_sha256.txt`, `kit/brewster_steps_5001_5271.json`
