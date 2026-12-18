# emotionlessLiuMou/WebGen-RL-Qwen3.5-9B-webcoder-step10-actor

## Resumen

WebGen-RL-Qwen3.5-9B-webcoder-step10-actor es un checkpoint de entrenamiento completo en formato FSDP (Fully Sharded Data Parallel) generado a partir de un proceso de aprendizaje por refuerzo (RL) sobre el modelo base Qwen/Qwen3.5-9B. Lo publica el usuario emotionlessLiuMou en Hugging Face y corresponde al paso global 10 (`global_step_10`) de la ejecución `WebGen-Qwen3.5-9B-webcoder-20261217-171837-703262`, orientada a tareas de generación de código web ("webcoder").

No se trata de un modelo listo para inferencia directa, sino de un artefacto de reanudación de entrenamiento empaquetado para la librería `verl`. Incluye el estado del dataloader, los 8 shards del modelo en FSDP (unos 35,1 GiB), los 8 shards del optimizador (unos 67,0 GiB) y los ficheros de estado extra (RNG y scheduler). Para pesos de inferencia fusionados en `model.safetensors`, el autor remite a un repositorio hermano (`WebGen-RL-Qwen3.5-9B-webcoder-step10-hf`).

Su relevancia es acotada: se trata de un checkpoint intermedio de un pipeline de RL con `verl` sobre un modelo de 9B, útil para reproducir o continuar el entrenamiento, no como modelo de producción. No hay información pública sobre licencia, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen/Qwen3.5-9B; el checkpoint es FSDP sharded) |
| Parametros totales | ~9B (segun el nombre del modelo base Qwen3.5-9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante para entrenamiento) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | PyTorch FSDP shards (`.pt`): `model_world_size_8_rank_{0..7}.pt`, `optim_world_size_8_rank_{0..7}.pt`, `extra_state_world_size_8_rank_{0..7}.pt`, `data.pt`, `latest_checkpointed_iteration.txt` |

## Arquitectura y entrenamiento

El checkpoint corresponde a un modelo basado en Qwen/Qwen3.5-9B, un transformer de aproximadamente 9.000 millones de parámetros. El autor no detalla la arquitectura interna en la model card, por lo que no se dispone de información sobre número de capas, dimensiones, tipo de atención o si emplea técnicas como attention lineal o decodificación especulativa.

El entrenamiento se ha realizado con la librería `verl` (framework de RL para LLMs) usando FSDP con `world_size=8`, es decir, 8 shards de modelo y 8 de optimizador. El checkpoint está en el paso global 10, lo que indica un entrenamiento muy temprano. La ejecución se denomina `WebGen-Qwen3.5-9B-webcoder-20261217-171837-703262`, lo que sugiere un pipeline de RL orientado a generación de código web. No se especifican el algoritmo de RL (PPO, GRPO, DPO, etc.), el dataset, el número de tokens ni la composición de los datos.

## Capacidades

- Generación de código web (el nombre del run, "webcoder", sugiere especialización en esta tarea, aunque no se documenta explícitamente).
- Capacidades heredadas del modelo base Qwen/Qwen3.5-9B (generación de texto, razonamiento, código, matemáticas), si bien no se detallan en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Reanudación de entrenamiento en `verl`: el checkpoint está empaquetado específicamente para reanudar el entrenamiento con `verl` (incluye estado del dataloader, optimizador y RNG).

## Casos de uso

- Reanudación de entrenamiento RL con `verl`: descargar el checkpoint y cargarlo en un job de `verl` para continuar desde `global_step_10` con el mismo estado de dataloader, optimizador y RNG. Es el caso de uso principal para el que está diseñado el repositorio.
- Reproducción de experimentos: permite reproducir exactamente la ejecución `WebGen-Qwen3.5-9B-webcoder-20261217-171837-703262` en un entorno FSDP de 8 ranks.
- Análisis de dinámica de entrenamiento: al estar en el paso 10, es útil para inspeccionar cómo evoluciona el modelo en las primeras fases del RL (por ejemplo, comparando con checkpoints posteriores o con el modelo base).
- Investigación sobre RL para código web: sirve como punto de partida para estudiar recompensas, currículos o hiperparámetros en tareas de generación de código web.
- Transferencia a otros pipelines: los shards FSDP pueden convertirse a pesos fusionados (el autor publica un repo `-hf` con `model.safetensors`) para integrarlos en pipelines de evaluación o fine-tuning posterior.
- Auditoría de artefactos de entrenamiento: el repositorio permite verificar el estado exacto (iteración, tamaño de shards, ficheros de estado) de un checkpoint intermedio para trazabilidad de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible directamente; al ser un checkpoint FSDP de entrenamiento, no está pensado para inferencia. Como referencia, un modelo de ~9B en precisión completa (fp16/bf16) requiere del orden de 18-20 GB de VRAM para pesos, más overhead de activaciones y KV cache; en cuantización de 4 bits podría caber en GPUs consumer de 12-16 GB, pero esto no está documentado para este checkpoint.
- GPU recomendadas: no disponible. El entrenamiento se realizó con FSDP en 8 ranks, lo que sugiere un nodo de 8 GPUs (posiblemente A100/H100, aunque no se especifica).
- Cabe en consumer GPU: no confirmado; el checkpoint en sí (shards `.pt` de ~35,1 GiB de modelo y ~67,0 GiB de optimizador) no está pensado para cargarse en una GPU consumer. Los pesos fusionados del repo `-hf` podrían caber en GPUs consumer con cuantización, pero no hay datos.
- Opciones de despliegue: `verl` (para reanudar entrenamiento). Para inferencia, el autor remite al repo `-hf` con `model.safetensors`, que podría cargarse con frameworks estándar (transformers, vLLM, llama.cpp si se convierte a GGUF), aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WebGen-RL-Qwen3.5-9B-webcoder-step10-actor | ~9B | no disponible | no disponible | no disponible | Hugging Face (checkpoint FSDP) |
| Qwen/Qwen3.5-9B (modelo base) | ~9B | no disponible | no disponible | no disponible | Hugging Face |
| WebGen-RL-Qwen3.5-9B-webcoder-step10-hf (pesos fusionados) | ~9B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de entrenamiento intermedio (paso 10), no un modelo final ni validado para producción.
- No está empaquetado para inferencia directa: requiere cargar los shards FSDP con `verl` o convertir los pesos (el autor ofrece el repo `-hf` con `model.safetensors`).
- Licencia no disponible: no se puede confirmar si permite uso comercial; hay que consultar la licencia del modelo base Qwen/Qwen3.5-9B.
- Idiomas no disponibles: no se documenta el soporte multilingüe.
- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-9B, heredaría los sesgos del modelo base, pero no se documenta.
- Riesgo de alucinación: no evaluado; al ser un checkpoint temprano de RL, el comportamiento puede ser inestable.
- Longitud de contexto no disponible.
- El tamaño del repositorio (~35,1 GiB de modelo + ~67,0 GiB de optimizador + estado extra) es elevado y requiere espacio en disco y ancho de banda considerables para descargarlo.
- No hay información sobre el algoritmo de RL, el dataset ni las recompensas empleadas, lo que limita la reproducibilidad completa del experimento.

## Enlaces

- Hugging Face (checkpoint FSDP): https://huggingface.co/emotionlessLiuMou/WebGen-RL-Qwen3.5-9B-webcoder-step10-actor
- Hugging Face (pesos fusionados para inferencia): https://huggingface.co/emotionlessLiuMou/WebGen-RL-Qwen3.5-9B-webcoder-step10-hf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Librería `verl`: no se proporciona enlace en la información disponible.
