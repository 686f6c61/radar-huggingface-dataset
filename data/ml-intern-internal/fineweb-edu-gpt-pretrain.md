# ml-intern-internal/fineweb-edu-gpt-pretrain

## Resumen

`ml-intern-internal/fineweb-edu-gpt-pretrain` no es un modelo entrenado, sino un pipeline reproducible de preentrenamiento "from-scratch" de GPT-2 para FineWeb-Edu. Lo publica el usuario `ml-intern-internal` y describe dos configuraciones: un piloto de 124M parámetros (12 capas, 768 de dimensión, 12 cabezas) sobre 1B tokens y una ejecución completa de 353M parámetros (24 capas, 1024 de dimensión, 16 cabezas) sobre 20B tokens, ambas con contexto de 2048 tokens.

El paquete incluye tokenizador BPE byte-level de 49.152 vocabulario, preparación de datos en streaming a memmaps uint16, bucle de entrenamiento nanoGPT sobre `transformers` `GPT2LMHeadModel` con atención SDPA, autocast bf16, AdamW fusionado y LR coseno con warmup, además de scripts de evaluación con lm-eval. La receta sigue el paper de FineWeb-Edu (filtrado por educational score) y el setup de ablación de SmolLM2.

Es relevante porque documenta de forma transparente costes y expectativas: el autor indica explícitamente que el pipeline se ha revisado sobre papel pero **nunca se ha ejecutado de extremo a extremo**, y que a esta escala y con datos exclusivamente web-educativos los resultados esperados son muy inferiores a SmolLM2-135M/360M entrenados con 2T/4T tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder-only transformer con atención SDPA |
| Parámetros totales | 124M (piloto) / 353M (ejecución completa) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantización | no disponible (pesos en formato HF, sin GGUF/quantizaciones publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible en la ficha del Hub; la model card indica ODC-BY para el dataset y Apache-2.0 para el código |
| Formato de pesos | safetensors en formato Hugging Face (checkpoints guardados directamente en HF format) |

## Arquitectura y entrenamiento

Transformer decoder-only estilo GPT-2 con `GPT2LMHeadModel`, tokenizador BPE byte-level de 49.152 tokens entrenado sobre ~200k documentos streamed de FineWeb-Edu, empaquetado en memmaps uint16 (documentos separados por EOS). El bucle de entrenamiento es DDP con bf16 autocast, AdamW fusionado (betas 0.9/0.95), cosine LR con warmup, grad clip 1.0, weight decay solo en parámetros ≥2D, checkpoints periódicos y validación de loss.

Configuraciones: piloto de 124M con batch global de 128 secuencias (~0,26M tokens/step), LR 6e-4 → 6e-5, warmup 200, ~3.8k pasos y ~3-4 h estimadas en 8×H100. Ejecución completa de 353M con batch global de 256 secuencias (~0,52M tokens/step), LR 3e-4 → 3e-5, warmup 2000, ~38k pasos y ~36 h estimadas en 8×H100 a ~40% MFU (~700-1.500 USD). 20B tokens para 353M parámetros equivalen a ~2,9× Chinchilla-optimal, en una sola época sobre un slice aleatorio de los 1,3T tokens de FineWeb-Edu. No se emplea RLHF, DPO ni SFT. El autor advierte que el pipeline está "desk-checked" pero no ejecutado end-to-end.

## Capacidades

- Generación de texto autoregresiva en inglés (FineWeb-Edu es texto web educativo en inglés; el autor no documenta otros idiomas).
- Capacidad emergente muy limitada a esta escala y presupuesto de tokens; el autor espera HellaSwag ~25-35 y ARC ~30-40 zero-shot.
- Sin datos de matemáticas ni código en el dataset de entrenamiento, por lo que GSM8K queda cerca de aleatorio.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento.
- No hay capacidades de visión ni audio.
- El objetivo principal del repositorio es servir como pipeline reproducible y como línea base didáctica, no como modelo de producción.

## Casos de uso

- Reproducción de la receta FineWeb-Edu a pequeña escala: ejecutar `pilot.sh` para validar el pipeline completo (tokenizer, data prep, train, eval) antes de escalar a ejecuciones mayores.
- Investigación sobre leyes de escalado y presupuestos de cómputo: permite comparar el efecto de 1B vs 20B tokens en modelos de 124M y 353M con una receta fija y trazable.
- Estudio del efecto del filtrado educational-score: al ser el dataset el único factor de datos, sirve para medir la calidad de FineWeb-Edu con HellaSwag/ARC/PIQA/Winogrande/OpenBookQA vía lm-eval.
- Benchmark de infraestructura de entrenamiento: validar MFU (~40% reportado en 8×H100), throughput y estabilidad de DDP+bf16+`torch.compile` antes de aplicar la misma pila a modelos mayores.
- Base para fine-tuning posterior: los checkpoints HF permiten continuar el preentrenamiento o aplicar SFT en dominios concretos partiendo de pesos en formato estándar.
- Docencia de pretraining de LLM: `smoke.sh` ejecuta todas las etapas en ~5 minutos con un modelo de 4 capas y 2M tokens, útil para demostrar el flujo completo sin coste significativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks reales. El autor proporciona únicamente valores **esperados** (no medidos) frente a tarjetas oficiales de SmolLM2-135M y SmolLM2-360M (entrenados con 2T y 4T tokens):

| Métrica | Esta ejecución (esperado) | SmolLM2-135M | SmolLM2-360M |
|---|---|---|---|
| HellaSwag | ~25-35 | 42.1 | 54.5 |
| ARC avg | ~30-40 | 43.9 | 53.0 |
| PIQA | ~62-68 | 68.4 | 71.7 |

El autor señala que HellaSwag y ARC son las métricas de mayor señal para la calidad de FineWeb-Edu (sección 4 del paper).

## Requisitos de hardware

- Entrenamiento completo (353M × 20B tokens): ~36 h en 8×H100 a ~40% MFU, coste estimado 700-1.500 USD.
- Entrenamiento piloto (124M × 1B tokens): ~3-4 h en 8×H100, coste estimado 25-60 USD.
- Escalado reducido con variable `GPUS=4`; el autor sugiere `--gradient_checkpointing` con `--grad_accum 2` si el micro-batch de 32 secuencias provoca OOM.
- Validación end-to-end con `smoke.sh` en ~5 minutos (modelo de 4 capas, 256 dimensión, 2M tokens); hardware exacto no disponible.
- Inferencia del modelo resultante: no se proporcionan cifras de VRAM ni latencia. Por tamaño (124M/353M), el piloto y el modelo completo caben holgadamente en GPUs consumer, pero no hay datos medidos en la información disponible.
- Opciones de despliegue documentadas: checkpoints en HF format, evaluación con lm-eval. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tokens entrenados | Licencia | Estado |
|---|---|---|---|---|---|
| Esta receta (full) | 353M | 2048 | 20B | no disponible (dataset ODC-BY, código Apache-2.0) | Pipeline no ejecutado end-to-end |
| Esta receta (pilot) | 124M | 2048 | 1B | no disponible (dataset ODC-BY, código Apache-2.0) | Pipeline no ejecutado end-to-end |
| SmolLM2-135M | 135M | 2048 | 2T | Apache-2.0 (según su card) | Modelo publicado y evaluado |
| SmolLM2-360M | 360M | 2048 | 4T | Apache-2.0 (según su card) | Modelo publicado y evaluado |

Diferencias clave: SmolLM2 usa 100-200× más tokens y una mezcla que incluye código y matemáticas; esta receta se limita a FineWeb-Edu y su valor diferencial es la reproducibilidad del pipeline, no el rendimiento del modelo.

## Limitaciones y advertencias

- El pipeline se ha revisado sobre papel y **no se ha ejecutado de extremo a extremo**; el autor recomienda lanzar `smoke.sh` antes de cualquier ejecución mayor.
- No hay modelo entrenado ni pesos publicados verificados en el Hub; las cifras de rendimiento de la model card son expectativas, no mediciones.
- La model card impone que `tokenizers` sea 0.x, porque la v1 eliminó el entrenamiento BPE; usar otra versión rompe la preparación de datos.
- Dominio restringido a texto web educativo en inglés: sin datos de código ni matemáticas, lo que limita casos de uso técnicos.
- Escala de parámetros y tokens muy pequeña para razonamiento o uso en producción; se esperan resultados cercanos a aleatorios en tareas como GSM8K.
- Lenguas distintas del inglés no documentadas y probablemente degeneradas por la composición del dataset.
- Licencia del artefacto del Hub indicada como "no disponible": para uso comercial habría que verificar la licencia efectiva de los pesos y del código por separado (dataset ODC-BY, código Apache-2.0).
- Rendimiento esperado claramente inferior a modelos equivalentes con más cómputo; no es una alternativa a SmolLM2 en aplicaciones reales.
- Sin cuantizaciones ni formatos ligeros publicados, y sin datos de sesgos, alucinación o evaluación de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/ml-intern-internal/fineweb-edu-gpt-pretrain
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper FineWeb-Edu: https://arxiv.org/abs/2406.17557
- Paper de ablación SmolLM2: https://arxiv.org/abs/2502.02737
- SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- SmolLM2-360M: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
