# arianraje/kafka-205m-loop-10b-ramp1b

## Resumen

`arianraje/kafka-205m-loop-10b-ramp1b` es un checkpoint de entrenamiento reanudable y ramificable de un transformer con bucles (*looped transformer*) de la familia `ArchConv-400M`, publicado por el usuario `arianraje`. El modelo pertenece a la ejecución `kafka-205m-loop-fork10B-to-30B-ramp1B`, que parte de 10.000 millones de tokens ya vistos y continúa el preentrenamiento hasta 30.000 millones, con un pico de learning rate de 0,002 y un tamaño de lote global de 1.048.576 tokens por paso.

La arquitectura consta de 24 capas organizadas en tres bloques de 8 (`8+8+8`), dimensión oculta `d=1024`, atención GQA Wide-Q con 16 cabezas de consulta y 8 de clave/valor (`head_dim=128`), SwiGLU con dimensión intermedia 3328, Peri-LN, QK-Norm compartida por cabeza, RoPE con `θ=500k` y vocabulario de 49.152 tokens tomado de `HuggingFaceTB/SmolLM2-360M` (con embeddings atados). El recuento de parámetros indicado en los metadatos de la ejecución es de 50,3 M en embeddings, 204,5 M no-embeddings y 254,9 M en total; la descripción de la arquitectura cita 396,5 M no-embeddings y 446,8 M totales, por lo que existe una discrepancia entre ambas cifras.

Su relevancia es de tipo metodológico más que de rendimiento: el repositorio está diseñado para reanudar exactamente el estado de entrenamiento (pesos maestros FP32, momentos AdamW, paso global, tokens vistos y estados RNG por rango) en otro clúster, o para ramificar el modelo mediante cirugía GQA (`Kafka_Mitosis`) o cambios en la configuración de bucles. No es un modelo listo para producción: no hay pipeline declarado, ni idiomas documentados, ni resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (*looped transformer*), 24 capas en 3 bloques de 8, GQA Wide-Q (16Q/8KV, `head_dim=128`), SwiGLU 3328, Peri-LN, QK-Norm compartida por cabeza, RoPE `θ=500k` |
| Parametros totales | 254.857.216 segun metadatos de la ejecucion (446,8 M segun la descripcion de arquitectura; discrepancia no resuelta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos BF16 y estado FP32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (BF16) y `full_state.pt` (FP32, estado completo de entrenamiento) |

## Arquitectura y entrenamiento

El modelo es un transformer denso con mecanismo de bucles: las 24 capas se agrupan en tres bloques de 8 que pueden recorrerse repetidamente (`loop_enabled: true` en los metadatos de la ejecución). Usa atención grouped-query con 16 cabezas de consulta y 8 de clave/valor, dimensión de cabeza 128, normalización Peri-LN y QK-Norm compartida entre cabezas, activación SwiGLU con dimensión intermedia 3328 y embeddings atados al tokenizer de SmolLM2-360M (49.152 entradas, `eos_token_id = 0`). El campo `s_eff` de los metadatos vale 2693,08, un parámetro relacionado con el esquema de escalado del bucle.

El entrenamiento se realiza sobre Dolma-3 con un reparto estratificado determinista de shards (`manifest_dolma3_6t.json`), lote global de 1.048.576 tokens, pico de learning rate 0,002 y un esquema de scheduler WSD (warmup-stable-decay, segun la etiqueta `wsd`). Este checkpoint concreto corresponde al tramo de 10.000 a 30.000 millones de tokens de la ejecución `kafka-205m-loop-fork10B-to-30B-ramp1B`. El repositorio incluye estado completo reanudable (pesos maestros FP32, momentos AdamW FP32, paso global, tokens vistos, estados RNG por rango) y checkpoints intermedios en BF16, además de `metrics.jsonl` con BPB de entrenamiento y validación por dominio. No se documenta uso de RLHF, DPO ni ajuste de instrucciones.

## Capacidades

- Generacion de texto autoregresiva como modelo base de preentrenamiento.
- Razonamiento y codigo: no hay evaluaciones publicadas que confirmen estas capacidades.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el vocabulario proviene de SmolLM2-360M.
- Capacidades especiales: no se declaran modos de pensamiento, vision ni audio.
- Reanudacion y ramificacion de entrenamiento: es la funcionalidad principal del repositorio, con reconstruccion determinista del flujo de tokens y verificacion por `sha256sums.json`.

## Casos de uso

- Investigacion sobre transformers con bucles: el checkpoint permite continuar el entrenamiento desde 10.000 millones de tokens con el estado exacto (pesos FP32, momentos AdamW, RNG) y comparar variantes de numero de bucles o de reparto de capas sin reiniciar desde cero.
- Reanudacion entre clusters: el procedimiento documentado (reconstruir el flujo de tokens con `python -m kafka_looped.data.prepare_dolma3`, descargar `checkpoints/full_<tokens>M/`, verificar `sha256sums.json` y lanzar `torchrun --nproc_per_node=4 -m kafka_looped.train.trainer`) esta pensado para migrar una ejecucion de preentrenamiento entre infraestructuras sin perder el estado del optimizador.
- Ramificacion por cirugia GQA (`Kafka_Mitosis`): el campo `fork_from_ckpt` permite crear ramas con distinta configuracion de cabezas de atencion a partir del mismo checkpoint, util para estudiar el efecto de la relacion Q/KV en modelos pequenos.
- Estudio de esquemas de scheduler WSD: al incluir `metrics.jsonl` con BPB por dominio, el repositorio sirve para analizar la dinamica de la fase de decaimiento y el reparto de datos Dolma-3.
- Experimentos de eficiencia en modelos de ~250 M de parametros: el checkpoint BF16 (`model.safetensors`) permite evaluar en inferencia el coste y la calidad de un transformer con bucles frente a un transformer denso de tamano comparable.
- Base para ajuste posterior en tareas concretas: al ser un modelo base con licencia Apache 2.0 y tokenizer compatible con SmolLM2-360M, puede usarse como punto de partida para fine-tuning, aunque no hay evaluaciones que respalden su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo incluye `metrics.jsonl` con BPB de entrenamiento y validacion por dominio, sin cifras concretas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~255 M de parametros en BF16, aproximadamente 0,5 GB de pesos mas overhead de activaciones y cache KV; en FP32, alrededor de 1 GB. La longitud de contexto no esta documentada, por lo que el coste de la cache KV no se puede acotar.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente para inferencia y para fine-tuning ligero; para el entrenamiento completo con estado FP32 y AdamW se recomienda A100 o H100, y el propio autor lanza con `torchrun --nproc_per_node=4`.
- Cabe en GPU consumer: si, con margen amplio en tarjetas de 8 GB o mas.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el codigo de referencia es `kafka_looped` (entrenamiento con PyTorch) y los pesos se publican en `safetensors` BF16.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `arianraje/kafka-205m-loop-10b-ramp1b` | 254,9 M (segun metadatos) | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Checkpoint de preentrenamiento con bucles, sin evaluaciones |
| SmolLM2-360M (HuggingFaceTB) | ~362 M | 8.192 tokens (segun documentacion publica del modelo) | Apache 2.0 | Hugging Face, ampliamente usado | Transformer denso con tokenizer compartido; si tiene evaluaciones publicadas |
| SmolLM2-135M (HuggingFaceTB) | ~135 M | 8.192 tokens (segun documentacion publica del modelo) | Apache 2.0 | Hugging Face | Alternativa mas pequena de la misma familia de tokenizer |

La comparacion es aproximada: el modelo de `arianraje` no publica contexto ni benchmarks, por lo que solo se pueden contrastar parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay evaluaciones publicadas (MMLU, HumanEval, GSM8K ni perplejidad en texto): no se puede afirmar su calidad frente a modelos de tamano similar.
- Discrepancia en el recuento de parametros: los metadatos de la ejecucion indican 254,9 M totales, mientras que la descripcion de arquitectura cita 446,8 M; conviene verificar el `config.json` antes de asumir un tamano.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo.
- Idiomas no documentados: el modelo se entreno sobre Dolma-3, de predominio ingles, y no se declara cobertura multilingue.
- Es un checkpoint de preentrenamiento, no un modelo ajustado para instrucciones: no cabe esperar seguimiento fiable de instrucciones ni formato conversacional.
- Riesgo de alucinacion y sesgos: no evaluados; al ser un modelo base pequeno, el riesgo en generacion abierta es alto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio no ofrece garantias de calidad ni soporte.
- El estado completo (`full_state.pt`) esta en FP32 y requiere reconstruir el flujo de tokens determinista para reanudar; un desajuste en el manifiesto de Dolma-3 invalida la reanudacion exacta.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-205m-loop-10b-ramp1b
- Panel de entrenamiento (W&B, CoreWeave): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-loop-fork10B-to-30B-ramp1B
- Tokenizer base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Repositorio de codigo `kafka_looped`: no disponible como enlace directo en la informacion proporcionada
- Paper o blog del modelo: no disponible
