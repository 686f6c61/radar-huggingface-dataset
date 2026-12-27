# Constant8868/trace-mm-h200-results

## Resumen
`Constant8868/trace-mm-h200-results` es un repositorio de artefactos, no un modelo entrenado de uso general: agrupa los resultados de un entrenamiento completo en 5 folds de la pipeline TRACE_MM (código `xiaopanz/TRACE_MM`), ejecutada sobre un nodo de 8 GPU NVIDIA L20X (arquitectura Hopper SM90). Contiene adaptadores LoRA de dos componentes: por un lado, el world model `Long-WAM` v3 (`wam_evo_v3/adapters/fold{0..4}`) con 627,9 MiB por fold; por otro, el router basado en `google/gemma-4-31B-it` (`gemma31b_router/fold{0..4}`) con 934,2 MiB por adaptador en BF16.

El paquete ocupa 7,64 GiB en 57 ficheros verificados mediante `SHA256SUMS.txt`, incluye las predicciones de Stage-2 (calibración y held-out, 7.833 filas JSONL en total) y un parche `patches/h200_fixes.patch` con dos correcciones de bugs upstream más una optimización de atención híbrida para Gemma-4 en Hopper. Su relevancia es documental y reproducibilidad: permite reproducir exactamente el entrenamiento, la calibración y la inferencia del router y del world model sin reentrenar, algo poco habitual en investigación robótica open source.

La licencia no está declarada, los idiomas no están declarados y el pipeline declarado en la ficha de Hugging Face es `robotics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio de artefactos (adaptadores LoRA sobre dos modelos base): `Long-WAM` como world model y `google/gemma-4-31B-it` como VLM router; el base Gemma-4 usa atención híbrida (sliding/full) |
| Parametros totales | No disponible (pesos base no incluidos; el modelo base es `google/gemma-4-31B-it`, ~31B según su nombre) |
| Parametros activos | No disponible (no se indica que los modelos base sean MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; adaptadores LoRA del router en BF16 (934,2 MiB por fold) y adaptadores Long-WAM v3 en `lora_adapter.pt` (627,9 MiB por fold) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (etiqueta del repo), `lora_adapter.pt` y `critic.pt` (PyTorch), JSONL de predicciones, parche diff |

## Arquitectura y entrenamiento
El repositorio agrupa dos entrenamientos de 5 folds sobre el código `xiaopanz/TRACE_MM` (commit `46fd94a4dc52e6c5b120c28cf938591c7f821a2d`) ejecutado en un nodo de 8 GPU NVIDIA L20X (Hopper SM90, 140,4 GiB HBM3e por GPU, NV18 NVLink). El componente `wam-v3` es un world model `Long-WAM` (configuración `config_robocasa365.yaml`) entrenado con adaptadores LoRA: los folds 0 a 3 usan DDP sobre 2 GPU con `gbs=28`, 1400 pasos y ~44,9 minutos de wall time a 14,5–14,6 ciclos/s; el fold4 escala a 8 GPU con `gbs=112`, 462 pasos, 15,1 minutos y 57,05 ciclos/s. El pico de VRAM en todos los folds es de 129,35 GiB. El AUROC de validación del crítico está entre 0,9971 y 0,9997, con pérdidas finales `vid`/`act` entre 0,0557/0,01437 (fold0) y 0,09711/0,01864 (fold4).

El componente `gemma31b-router` entrena adaptadores LoRA sobre `google/gemma-4-31B-it` (revisión `842da3794eaa`) para la etapa de readout/router: entre 7,77 y 8,18 h por fold en los folds 0–3 y 2,65 h en el fold4, con `best_calibration_nll` entre 0,2032 y 0,2751. El parche incluido añade, entre otros cambios, un camino de atención rápida (`TRACE_GEMMA4_FAST_ATTN=1`) que compila `flex_attention` para 50 capas sliding y usa SDPA eficiente CUTLASS con `repeat_kv` para 10 capas causales con `head_dim=512`, con equivalencia numérica frente a `sdpa`/`flex_attention` y una mejora de ~1,6–1,7× en wall time de entrenamiento. No se detallan el número de tokens de entrenamiento, la composición de los datasets ni si hubo RLHF o DPO; sí se citan como datasets derivados `xzhang975/trace-wam-v3-encoded-latents` y `xzhang975/trace-router-d10-rows-v3`, ambos verificados por SHA-256.

## Capacidades
- Generación de artefactos de entrenamiento reproducibles: adaptadores LoRA de world model y de router, críticos y métricas por fold.
- Predicción de logits de readout para router (`q_raw`, `p_answer`, `z_answer`, `lse_answer`) listas para ajuste de calibración.
- Evaluación de world model robótico mediante el crítico (`critic.pt`) y métricas AUROC.
- Integración con el código `xiaopanz/TRACE_MM` para evaluación (`fareevo_v3_recoverable_eval`) y ajuste (`readout_calibration`).
- Aplicación de parche soportada sobre el commit upstream indicado (`git apply patches/h200_fixes.patch`).
- Verificación de integridad de 57 ficheros mediante `SHA256SUMS.txt`.
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión, audio ni modo de razonamiento más allá de lo que heredan de los modelos base no incluidos.

## Casos de uso
- Reproducción exacta de experimentos publicados: descargar el repo y ejecutar `sha256sum -c SHA256SUMS.txt` para validar los 57 ficheros antes de reutilizarlos en evaluación comparativa de TRACE_MM.
- Evaluación del world model `Long-WAM` v3: copiar o enlazar `wam_evo_v3/adapters/fold{0..4}/{lora_adapter.pt,critic.pt}` en `runs/wam_evo_v3/adapters/` y lanzar `fareevo_v3_recoverable_eval` sobre el conjunto de test.
- Ajuste de calibración del router Gemma-4-31B: alimentar `gemma31b_router/pred/fold{0..4}/{calib,heldout}/predictions.jsonl` (6.160 filas de calibración y 1.673 held-out) al módulo `readout_calibration` para obtener probabilidades calibradas.
- Auditoría de clasificación de episodios: las predicciones por `(episode, step)` permiten inspeccionar qué trayectorias el router asigna a qué categoría, con `best_calibration_nll` como métrica de referencia (0,2032–0,2751).
- Despliegue de optimizaciones en Hopper: aplicar `patches/h200_fixes.patch` sobre `xiaopanz/TRACE_MM` para evitar el crash de workers con `--data-workers > 0` y activar la atención rápida de Gemma-4 con ~1,6–1,7× de speedup.
- Comparativa de escalado DDP: emplear los registros de los folds 0–3 (2 GPU, `gbs=28`, 44,9 min) frente al fold4 (8 GPU, `gbs=112`, 15,1 min) para planificar presupuestos de entrenamiento en clústeres Hopper.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son métricas internas de entrenamiento y validación:

| Componente | Metrica | Rango observado (5 folds) |
|---|---|---|
| `wam-v3` | AUROC de validación del crítico | 0,9971 – 0,9997 |
| `wam-v3` | Pérdida final `vid` | 0,0557 – 0,15695 |
| `wam-v3` | Pérdida final `act` | 0,01049 – 0,01864 |
| `wam-v3` | Throughput DDP | 14,52 – 57,05 ciclos/s |
| `wam-v3` | VRAM pico | 129,35 GiB |
| `gemma31b-router` | `best_calibration_nll` | 0,2032 – 0,2751 |
| `gemma31b-router` | Predicciones calibración / held-out | 6.160 / 1.673 filas |
| Atención Gemma-4 en Hopper | Mejora de wall time en entrenamiento | ~1,6–1,7× |

## Requisitos de hardware
- Entrenamiento e inferencia del pipeline tal como se documenta: nodo de 8 GPU NVIDIA L20X (Hopper SM90), 140,4 GiB HBM3e por GPU y NV18 NVLink; pico de VRAM de 129,35 GiB por proceso en `wam-v3`.
- El fold4 demuestra escalado a 8 GPU para `wam-v3`; los folds 0–3 funcionan con DDP sobre 2 GPU.
- VRAM estimada para inferencia con adaptadores LoRA del router Gemma-4-31B: no disponible explícitamente; por tamaño del adaptador (934,2 MiB en BF16) requiere cargar adicionalmente el modelo base `google/gemma-4-31B-it`, no incluido en el repo.
- Cabeza en GPU consumer: no disponible; no se reportan pruebas en A100, H100 ni RTX 4090, y el pico de VRAM documentado (129,35 GiB) excede cualquier GPU consumer actual.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI); el uso previsto es ejecutar el código `xiaopanz/TRACE_MM` con los scripts `h200_orchestrator.py` y `predict_link.sbatch`.
- Latencia y throughput: 14,52–57,05 ciclos/s en `wam-v3` y ~7,8 h promedio por fold en `gemma31b-router` (folds 0–3); no se reportan latencias de inferencia en producción.

## Comparativa con modelos similares
No disponible. El repositorio no publica resultados comparables frente a otros world models robóticos ni frente a otros routers, y los pesos base (`Long-WAM`, `google/gemma-4-31B-it`) no se incluyen ni se evalúan contra alternativas en la información disponible.

## Limitaciones y advertencias
- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor o consultar el repositorio upstream `xiaopanz/TRACE_MM` antes de cualquier despliegue.
- Idiomas no declarados: no hay garantía de soporte multilingüe más allá de lo que herede `google/gemma-4-31B-it`.
- No es un modelo autónomo: sin los pesos base `google/gemma-4-31B-it` y `Long-WAM` (configuración `config_robocasa365.yaml`), los adaptadores son inutilizables.
- Los artefactos están vinculados a revisiones concretas de código y modelos (`46fd94a4dc52e6c5b120c28cf938591c7f821a2d`, `842da3794eaa`); cambios en esas dependencias pueden invalidar la reproducibilidad.
- El parche `patches/h200_fixes.patch` solo se ha validado sobre el commit indicado de TRACE_MM y sobre `transformers 5.20.2` + `torch 2.8.0+cu128`; en otras versiones la activación de `TRACE_GEMMA4_FAST_ATTN=1` no está garantizada.
- Pico de VRAM de 129,35 GiB por proceso: obliga a nodos Hopper con HBM3e grandes; no es viable en GPU consumer ni en GPU de 40/80 GB sin reducción de configuración no documentada.
- No se reportan sesgos, tasas de alucinación ni evaluaciones de seguridad; no hay material para valorarlos.
- Repositorio con 0 descargas y 0 likes a la fecha de creación/actualización (2026-12-27): sin validación comunitaria independiente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Constant8868/trace-mm-h200-results
- Código TRACE_MM (upstream): https://github.com/xiaopanz/TRACE_MM
- Modelo base VLM: https://huggingface.co/google/gemma-4-31B-it
- Dataset de latentes: https://huggingface.co/datasets/xzhang975/trace-wam-v3-encoded-latents
- Dataset de filas del router: https://huggingface.co/datasets/xzhang975/trace-router-d10-rows-v3
