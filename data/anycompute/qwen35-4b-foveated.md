# anycompute/qwen35-4b-foveated

## Resumen

`anycompute/qwen35-4b-foveated` es un checkpoint de destilación por capas (stage 1) que sustituye las 8 capas de atención completa de `Qwen/Qwen3.5-4B` por un mecanismo de atención dispersa denominado "3-Tier Content-Adaptive Foveated Attention". El modelo base, de 4B parámetros, combina capas de atención completa con capas GatedDeltaNet (un mecanismo de estado lineal); el adaptador entrenado modifica únicamente las capas de atención completa (capas 3, 7, 11, 15, 19, 23, 27 y 31) y mantiene congelado el resto del backbone.

El objetivo es reducir el coste computacional de la decodificación en contextos largos (hasta 64K tokens en la evaluación) mediante una jerarquía de tres niveles: un núcleo exacto ("fovea") de 4 bloques de 64 tokens más 64 tokens sink, una "parafovea" de 8 bloques resumidos por mean-pooling (compresión 64:1) y una periferia de 256 tokens muestreados con Linear+IS y variable de control. El entrenamiento se realizó sobre 524M tokens de datos de contexto largo de NVIDIA (Nemotron) en 52 A100-80GB durante 71 minutos.

Es relevante como experimento abierto de atención eficiente sobre un modelo híbrido moderno, pero el propio autor documenta que la configuración actual (B=64) degrada severamente las tareas de recuperación de aguja en RULER-64K, por lo que debe considerarse un checkpoint de investigación y no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (capas de atención completa + capas GatedDeltaNet); 8 capas de atención completa sustituidas por atención foveated de 3 niveles |
| Parametros totales | 4B (modelo base Qwen3.5-4B); adaptadores entrenables: 37.8 MB en el checkpoint |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Evaluado a 64K tokens; entrenado con secuencias de 16,384 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Checkpoint PyTorch (`.pt`) con solo los adaptadores (`indexer` + `periphery_lin`); los pesos del backbone Qwen3.5-4B se cargan por separado |

## Arquitectura y entrenamiento

La atención foveated de tres niveles opera con un tamaño de bloque B = 64. El nivel 1 (fovea) mantiene K1 = 4 bloques exactos (256 tokens) más n_sink = 64 tokens sink. El nivel 2 (parafovea) usa K2 = 8 bloques resumidos mediante mean-pooling, lo que comprime 512 tokens con una ratio de 64:1. El nivel 3 (periferia) muestrea L = 256 tokens mediante Linear+IS con variable de control. Solo se entrenan los adaptadores `indexer` y `periphery_lin` en las 8 capas de atención completa; las 24 capas GatedDeltaNet permanecen intactas y congeladas.

El entrenamiento consistió en una destilación por capas en stage 1 sobre el dataset `nemotron_post_16k`, que combina `nvidia/Nemotron-Post-Training-Dataset-v2` y `nvidia/Nemotron-SFT-Long-Context-Transduction-v1` con longitud de secuencia 16,384. Se ejecutaron 615 pasos con batch global de 52 (524.0M tokens, ~3.9 épocas), LR cosine de 3e-4 a 3e-5 con 30 pasos de warmup, en 52 A100-80GB PCIe durante 71 minutos (~62 GPU-horas). La convergencia: `total_loss` de 1.4779 a 0.3107, `out_rel_mse` de 16.49% a 2.49%, `stage1_topk_kl` de 2.6261 a 0.5716, `grad_norm` 0.008 sin NaNs.

## Capacidades

- Generación de texto y razonamiento heredados del backbone Qwen3.5-4B (no modificados por el adaptador).
- Decodificación con atención dispersa en contexto largo (evaluado a 64K tokens con prefill denso y decode foveated).
- Atención jerárquica con tres niveles de granularidad (exacta, resumida y muestreada).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo específicas de este checkpoint; dependen del modelo base y no están verificadas en la información disponible.
- No se documenta modo de razonamiento ni etiquetas think en la información proporcionada.

## Casos de uso

- Investigación en atención eficiente: el checkpoint sirve como punto de partida reproducible para estudiar el compromiso entre coste de decodificación y calidad en contextos largos, con código de entrenamiento público en el repositorio skylight-training.
- Ablaciones de tamaño de bloque y presupuesto de tokens: la configuración B=64, K1=4, K2=8, L=256 puede compararse con la siguiente iteración propuesta (B=4, K1=64, K2=128, L=256) bajo el mismo presupuesto de tokens.
- Destilación por capas sobre modelos híbridos: el adaptador demuestra cómo sustituir capas de atención completa en un modelo con GatedDeltaNet sin tocar las capas de estado lineal, útil para estudiar transferencia de mecanismos de atención.
- Evaluación de recuperación de aguja en RULER: el checkpoint y sus métricas (mk2=0%, mk3=0%, fwe=94.67%) sirven como caso de estudio de fallos de mean-pooling sobre claves post-RoPE.
- Base para stage 2: al ser un checkpoint de stage 1, puede usarse como inicialización para fases posteriores de destilación o fine-tuning con atención foveated.
- Benchmarking de implementaciones dispersas: útil para validar kernels de atención dispersa y comparar latencia frente a atención densa en GPUs A100/H100.

## Benchmarks y rendimiento

Evaluación RULER-64K (prefill denso + decode foveated, 7 tareas):

| Tarea | Score (%) |
|---|---:|
| cwe | 11.40 |
| fwe | 94.67 |
| mk2 | 0.00 |
| mk3 | 0.00 |
| s3 | 38.00 |
| qa_1 | 24.00 |
| qa_2 | 34.00 |
| Media 7 tareas | 28.87 |

Nota diagnóstica del autor: con B=64, el mean-pooling de 64 claves post-RoPE provoca cancelación de fase RoPE en canales de alta frecuencia y diluye agujas de 10 tokens por un factor de 6.4x (confirmado por una ablación de control puramente dispersa de 768 tokens con B=64 que obtuvo mk2 = 2.00%). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, un modelo de 4B en fp16 requiere aproximadamente 8 GB de pesos más KV cache, pero el checkpoint solo contiene adaptadores de 37.8 MB y requiere cargar el backbone Qwen3.5-4B completo.
- GPU recomendadas: el entrenamiento se realizó en 52x NVIDIA A100-80GB PCIe; para inferencia no se especifican GPU concretas.
- Cabe en GPU consumer: no confirmado en la información disponible; por tamaño (4B) es plausible en GPUs de 16-24 GB en cuantización, pero no hay datos publicados.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama, TGI) para este checkpoint; requiere cargar el backbone Qwen3.5-4B y aplicar los adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mecanismo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anycompute/qwen35-4b-foveated | 4B (adaptadores 37.8 MB) | 64K evaluado, 16K entrenado | Atención foveated 3 niveles sobre Qwen3.5-4B | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible en la información | Atención completa + GatedDeltaNet | No disponible en la información | Hugging Face |
| Alternativas de atención dispersa (p. ej. NSA, MoBA) | Variable | Variable | Dispersa nativa o post-hoc | Variable | No disponible en la información |

No se dispone de datos comparativos de rendimiento frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- El propio autor documenta degradación severa en tareas de aguja (mk2=0%, mk3=0%) con B=64 por cancelación de fase RoPE y dilución de agujas de 10 tokens; no es apto para producción en su estado actual.
- Es un checkpoint de stage 1 (destilación por capas), no un modelo final; requiere fases posteriores o fine-tuning.
- El repositorio tiene 0 descargas y 0 likes, y tamaño 0.0 GB en la metadata de Hugging Face (el adaptador pesa 37.8 MB según la model card); disponibilidad y mantenimiento no verificados.
- Licencia no disponible: no se puede confirmar el uso comercial; el modelo base Qwen3.5-4B tiene su propia licencia que debe consultarse.
- Idiomas soportados no disponibles; el comportamiento multilingüe depende del backbone y no está evaluado.
- El checkpoint solo contiene adaptadores; es necesario cargar el backbone Qwen3.5-4B por separado, lo que añade dependencia externa.
- Riesgo de alucinación no evaluado en la información disponible.
- La evaluación RULER-64K usa prefill denso y decode foveated, por lo que no mide el rendimiento completo en modo disperso.
- Sesgos conocidos no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anycompute/qwen35-4b-foveated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Código y scripts de entrenamiento: https://github.com/skylight-org/skylight-training/tree/main/Foveated
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset Nemotron-SFT-Long-Context-Transduction-v1: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Long-Context-Transduction-v1
