# mseo4/qwen35-9b-base-nemoterm-sft-s5000-resumable

## Resumen

`mseo4/qwen35-9b-base-nemoterm-sft-s5000-resumable` es un checkpoint de entrenamiento intermedio (paso global 5.000) de un ajuste fino supervisado (SFT) sobre el modelo base Qwen3.5-9B-Base. Lo publica el usuario de Hugging Face mseo4 y no es un modelo listo para inferencia, sino un estado resumible de entrenamiento distribuido con FSDP, pensado para continuar el ajuste en otra máquina con exactamente 4 GPU.

El ajuste se realizó sobre el dataset Nemotron-Terminal con longitud máxima de 65.536 tokens, tasa de aprendizaje 2e-5, batch de 128 y 10 épocas planificadas (28.580 pasos), detenido manualmente en el paso 5.271. El repositorio ocupa 112,9 GB e incluye pesos en fp32, estado del optimizador, estado adicional (scheduler de learning rate y RNG), posición del dataloader y utilidades de verificación de entorno.

Su relevancia es operativa: documenta con precisión cómo reproducir bit a bit la continuación del entrenamiento (hashes de inputs, fingerprint de entorno, replay del orden de datos y comprobaciones de pérdida), lo que lo convierte en un caso práctico de gestión de checkpoints resumibles a gran escala. No hay información sobre licencia, idiomas soportados para inferencia ni capacidades finales del modelo, ya que el checkpoint corresponde a un estado parcial de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B-Base, según nombre del repositorio y referencias del autor) |
| Parametros totales | 9B (según nombre del modelo; no se detalla en la model card) |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | 65.536 tokens (max length de entrenamiento) |
| Tipos de cuantizacion | no disponible (checkpoint en fp32, no cuantizado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (FSDP sharded, fp32), `fsdp_config.json` y ficheros de config/tokenizer de Hugging Face |

## Arquitectura y entrenamiento

El checkpoint se generó con el framework `verl` y paralelismo FSDP con world size 4, es decir, solo carga con exactamente 4 procesos. El modelo base es Qwen3.5-9B-Base con un overlay `mseo3/qwen35-9b-base-opd-overlay` (commit 76383896) y el tokenizer `opd-overlay/sfttok-preserve`. El entrenamiento usa datos de `mseo3/nemotron-terminal-sft-qwen35-le64k` (commit ac877ee2), 46 shards en un orden específico.

La configuración del run `sft_qwen35_9b_base_nemoterm_le64k_lr2e-5_b128_sp2_brewster` es: 10 épocas, cosine schedule, lr 2e-5, warm-up 100 pasos, min_lr_ratio 0.1, weight decay 0.01, clip 1.0, batch 128, max length 65.536. Se ejecutó en GPU H200 (sm90) con kernels fusionados en Triton (`use_fused_kernels=True`), Liger y FlashAttention 3. El autor advierte que en B200 (sm100) la cross-entropy lineal fusionada produce valores y gradientes incorrectos, y la imagen de FA3 es exclusiva de sm90.

## Capacidades

- Generación de texto y razonamiento en el estado parcial del SFT (no se documentan capacidades finales).
- El objetivo del entrenamiento es Nemotron-Terminal, orientado a tareas de terminal y código, aunque la model card no detalla las capacidades resultantes.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: no disponible.
- Reanudación exacta del entrenamiento con 4 GPU (funcionalidad del checkpoint, no del modelo).

## Casos de uso

- Continuacion de un SFT interrumpido en otra maquina: el repositorio incluye `global_step_5000/` con optimizador, scheduler y RNG para reanudar el run exactamente en el paso 5.000 sin perder estado de optimización.
- Reproduccion de resultados de entrenamiento en distribuciones H200 iguales: las utilidades `env_fingerprint.py` y `env_diff.py` permiten comparar versiones de paquetes y builds de PyTorch antes de gastar horas de GPU.
- Auditoria de integridad de datos: `inputs_sha256.txt` y `SHA256SUMS` validan que los shards de datos, tokenizer y modelo base coinciden con los originales.
- Verificacion de orden de datos: `data_order_replay.py` (solo CPU) comprueba que el sampler y el dataloader reproducen los batches siguientes, útil para distinguir fallos de datos de fallos de modelo.
- Punto de partida para ajuste posterior: los checkpoints públicos cada 500 pasos en `mseo3/qwen35-9b-base-nemoterm-sft-s<N>` (bf16, no resumibles) sirven para evaluar modelos intermedios en tareas de terminal.
- Diagnostico de kernels: `kernel_check_lce.py` permite validar si una implementación alternativa de cross-entropy fusionada es correcta en una GPU distinta antes de lanzar el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Checkpoint de entrenamiento en fp32 con estado de optimizador: requiere exactamente 4 procesos (world size 4), con 4 x 9,4 GB de pesos y 4 x 18,8 GB de estado del optimizador, es decir, aproximadamente 28,2 GB por rank en disco y VRAM similar al cargar, más activaciones para batches de 65.536 tokens.
- GPU recomendadas: H200 (sm90), que es la plataforma de origen con kernels fusionados Triton, Liger y FlashAttention 3.
- Consumer GPU: no es viable para entrenamiento; no hay versiones cuantizadas en el repositorio, por lo que no cabe en GPU de consumo.
- Opciones de despliegue: el checkpoint no es de inferencia estándar; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI. Las copias bf16 cada 500 pasos en `mseo3/...-s<N>` podrían usarse para evaluación, pero no hay detalles de despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mseo4/qwen35-9b-base-nemoterm-sft-s5000-resumable | 9B | 65.536 tokens | Checkpoint SFT resumible (fp32, FSDP x4) | no disponible | HF, 0 descargas |
| Qwen/Qwen3.5-9B-Base | 9B | no disponible en esta info | Modelo base | no disponible en esta info | HF (referenciado) |
| mseo3/qwen35-9b-base-nemoterm-sft-s<N> | 9B | 65.536 tokens | Checkpoint SFT bf16 (no resumible) | no disponible | HF (referenciado) |

No se dispone de datos de rendimiento ni de otros modelos comparables equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Es un estado intermedio de entrenamiento (paso 5.000 de 28.580 planificados), no un modelo final; las capacidades son las del SFT parcial.
- El checkpoint solo carga con exactamente 4 procesos (world size 4); no es usable con otra configuración sin adaptación.
- Requiere el mismo código (commit cb5ee536), el mismo modelo base, overlay, tokenizer y datos en el mismo orden para reproducir el entrenamiento.
- En B200 (sm100) la cross-entropy lineal fusionada da resultados incorrectos; la imagen de FlashAttention 3 es exclusiva de sm90.
- El autor indica no iniciar la carga hasta que existan `latest_checkpointed_iteration.txt` y `SHA256SUMS`.
- Licencia no disponible: sin información legal no se puede garantizar uso comercial.
- Idiomas y sesgos: no disponibles; no hay evaluación publicada en la información.
- Riesgo de alucinación: no evaluado en este estado del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/mseo4/qwen35-9b-base-nemoterm-sft-s5000-resumable
- Checkpoints intermedios públicos (bf16): mseo3/qwen35-9b-base-nemoterm-sft-s<N> (referenciado, sin URL completa en la info)
- Overlay: mseo3/qwen35-9b-base-opd-overlay (commit 76383896)
- Dataset: mseo3/nemotron-terminal-sft-qwen35-le64k (commit ac877ee2)
- Modelo base: Qwen/Qwen3.5-9B-Base
