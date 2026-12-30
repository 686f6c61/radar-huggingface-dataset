# arianraje/kafka-205m-loop-200b-ext320b

## Resumen

`arianraje/kafka-205m-loop-200b-ext320b` es un paquete de checkpoints de entrenamiento reanudable y ramificable para el modelo de lenguaje `kafka-205m-loop-fork200B-ext320B`, tambien denominado `ArchConv-400M`, publicado por el usuario `arianraje` en Hugging Face con licencia Apache 2.0. El artefacto no es un modelo listo para produccion, sino el estado completo de un entrenamiento de tipo *looped transformer* (reutilizacion de bloques con `loop_enabled: true`) llevado hasta 320.000 millones de tokens sobre un corpus estratificado de Dolma-3.

El modelo usa una arquitectura de tipo transformer con 24 capas organizadas como `8+8+8`, dimension oculta `d=1024`, atencion `GQA Wide-Q` con 16 cabezas de query y 8 de key/value y `head_dim=128`, FFN SwiGLU de dimension intermedia 3328, normalizacion Peri-LN con QK-Norm compartida por cabeza, y RoPE con `θ=500k`. El vocabulario es el del tokenizador de `HuggingFaceTB/SmolLM2-360M` (49.152 entradas, `eos_token_id = 0`). Con 204,5 millones de parametros no de embedding y 50,3 millones en el embedding, el total alcanza 254,9 millones de parametros.

Su relevancia es fundamentalmente de investigacion: el paquete incluye estado FP32 maestro, momentos de AdamW, RNG por rango, `step` global y `tokens_seen`, lo que permite reanudar el entrenamiento exacto en otro cluster o ramificarlo con cirugia GQA (`Kafka_Mitosis`) y `fork_from_ckpt`. Esta pensado para reproducir la trayectoria de tokens determinista descrita en `manifest_dolma3_6t.json` y continuar entrenando desde 220.000 millones hasta 320.000 millones de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (*looped transformer*), 24 capas `8+8+8`, `d=1024`, GQA Wide-Q 16Q/8KV con `head_dim=128`, SwiGLU `3328`, Peri-LN, QK-Norm compartida por cabeza, RoPE `θ=500k` |
| Parametros totales | 254.857.216 (embedding 50.331.648; no-embedding 204.525.568). La model card cita tambien `396.5M` no-emb / `446.8M` total para `ArchConv-400M`, dato inconsistente con el bloque de metadatos del run |
| Parametros activos | No es un modelo MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos BF16 en safetensors y estado FP32 en `.pt`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (BF16) y `full_state.pt` (pesos maestros FP32, momentos AdamW, RNG por rango) |

Otros parametros del entrenamiento documentados en la model card: `global_batch_tokens = 1.048.576`, `peak_lr = 0.002`, `s_eff = 2684.36`, `start_tokens = 220.000.000.000`, `total_tokens = 320.000.000.000`, planificador WSD, proyecto de seguimiento W&B `araje/Kafka_Pretraining`.

## Arquitectura y entrenamiento

La arquitectura es un transformer con mecanismo de bucle (`loop_enabled: true`), es decir, una pila de 24 capas dividida en tres segmentos de 8 capas que se recorre mas de una vez durante el calculo. Emplea atencion agrupada de query amplia (16 cabezas de query, 8 de key/value, `head_dim=128`), FFN SwiGLU de dimension 3328, normalizacion Peri-LN y QK-Norm compartida por cabeza, junto con embeddings posicionales rotatorios RoPE con base 500.000. El tokenizador es el de `HuggingFaceTB/SmolLM2-360M`, con 49.152 entradas y `eos_token_id = 0`.

El entrenamiento se realizo sobre Dolma-3, con un reparto estratificado determinista de shards descrito en `manifest_dolma3_6t.json` y reproducible mediante `python -m kafka_looped.data.prepare_dolma3`. El paquete corresponde al tramo entre 220.000 millones y 320.000 millones de tokens de la ejecucion `kafka-205m-loop-fork200B-ext320B`, con planificador de tasa de aprendizaje WSD y `peak_lr = 0.002`. No se documentan en la informacion disponible fases de RLHF, DPO ni fine-tuning de instrucciones. Se incluyen `metrics.jsonl` con la perdida de entrenamiento por paso y la validacion en BPB por dominio, ademas de sumas de verificación `sha256sums.json` para cada checkpoint.

## Capacidades

- Modelo base de lenguaje: el artefacto es un checkpoint de preentrenamiento, no un modelo ajustado para seguir instrucciones; no hay datos publicados de capacidades especificas.
- Generacion de texto autoregresiva con los pesos BF16 de `model.safetensors`.
- Reanudacion exacta de entrenamiento (pesos maestros FP32, momentos AdamW, RNG por rango, `step` y `tokens_seen`).
- Ramificacion de entrenamiento mediante `fork_from_ckpt` (bucle alternativo o cirugia GQA `Kafka_Mitosis`).
- Compatibilidad con el ecosistema `transformers` mediante `config.json` y safetensors (compatibilidad practica no verificada en la informacion disponible).
- Tool calling, function calling, modo pensamiento, vision, audio y multilingue: no disponibles o no documentados.

## Casos de uso

- Reproduccion de entrenamiento en otro cluster: descargar un checkpoint `full_<tokens>M/`, verificar `sha256sums.json` y lanzar `torchrun --nproc_per_node=4 -m kafka_looped.train.trainer` con `checkpoints/rolling_latest` apuntando a esa carpeta para continuar exactamente la trayectoria de 220.000 a 320.000 millones de tokens.
- Ramificacion experimental con bucle: usar `fork_from_ckpt` para continuar el entrenamiento con `loop_enabled` distinto y comparar la curva de validacion BPB por dominio frente al tronco original.
- Cirugia GQA (`Kafka_Mitosis`): punto de partida para reducir o redistribuir cabezas de atencion y medir el impacto en la perdida de validacion sin repetir todo el preentrenamiento.
- Investigacion sobre el planificador WSD: los checkpoints intermedios `weights_<tokens>M/` y `metrics.jsonl` permiten analizar la transicion de la fase de decaimiento y calibrar `peak_lr` o la longitud del warmup.
- Estudio de eficiencia de transformers con bucle: comparar `s_eff = 2684.36` y el coste de calculo de 24 capas recorridas en bucle con un modelo denso de 255 millones de parametros equivalente.
- Evaluacion base con BPB por dominio: `metrics.jsonl` sirve como referencia para comparar el efecto de cambios de datos o arquitectura en tareas de modelado de lenguaje por dominio.
- Base para una futura fase de instruccion: los pesos BF16 pueden servir como inicializacion para SFT o DPO, aunque no se documenta ninguna capacidad de seguimiento de instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo se ofrecen metricas de entrenamiento y validacion en BPB por dominio en `metrics.jsonl`; los valores concretos no aparecen en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 0,5 GB para 254,9 millones de parametros (no verificado en la informacion disponible). En FP32, aproximadamente 1 GB para los pesos maestros.
- VRAM para reanudar entrenamiento: el estado completo incluye pesos maestros FP32, momentos AdamW FP32 y RNG por rango; con 254,9 millones de parametros, los dos momentos y los pesos suman del orden de 3 GB en FP32, mas activaciones y gradientes (estimacion; no disponible como dato oficial).
- GPU recomendadas: la configuracion de lanzamiento usa `--nproc_per_node=4`, por lo que se espera una configuracion de 4 GPU; el modelo concreto no se indica. Cualquier GPU con al menos 8-16 GB (RTX 3090, RTX 4090, A10, L4) deberia ser suficiente para los pesos BF16; para reanudar entrenamiento se recomienda A100/H100 o L40S segun el lote global de 1.048.576 tokens por paso.
- Cabe en GPU de consumo: si, en BF16 el modelo ocupa menos de 1 GB, por lo que cabe en cualquier GPU con 8 GB o mas, incluida RTX 3060 Ti/4060 Ti/4090.
- Opciones de despliegue: el checkpoint esta orientado al marco de entrenamiento `kafka_looped` con `torchrun`; existe `config.json` y `model.safetensors`, pero no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, y no hay pesos GGUF en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arianraje/kafka-205m-loop-200b-ext320b` | 254,9 M totales (204,5 M no-emb) | No disponible | Solo BPB por dominio en `metrics.jsonl`; sin benchmarks publicos | Apache 2.0 | Repositorio de checkpoints en Hugging Face |
| `HuggingFaceTB/SmolLM2-360M` | 360 M | No disponible | No disponible en esta informacion | Apache 2.0 | Modelo base publico en Hugging Face; comparte tokenizador |
| `Qwen2.5-0.5B` | ~0,5 B | No disponible en esta informacion | No disponible en esta informacion | Apache 2.0 | Modelo base e instruct publicos |
| `TinyLlama-1.1B` | 1,1 B | No disponible en esta informacion | No disponible en esta informacion | Apache 2.0 | Modelo base e instruct publicos |

La comparacion se limita a tamano, licencia y disponibilidad: no hay datos de rendimiento publicados en la informacion proporcionada para situar este checkpoint frente a las alternativas de escala comparable (200-500 millones de parametros).

## Limitaciones y advertencias

- No es un modelo ajustado para instrucciones: sin SFT ni RLHF documentados, no se debe esperar seguimiento de ordenes ni respuestas alineadas.
- Riesgo de alucinacion: igual que cualquier modelo base de 255 millones de parametros entrenado solo con objetivo de modelado de lenguaje; no hay evaluaciones de factualidad.
- No hay informacion sobre idiomas soportados; no se puede asumir un minimo multilingue mas alla de la composicion de Dolma-3.
- Longitud de contexto no especificada; RoPE con base 500.000 sugiere soporte de contextos largos, pero no hay valores publicados ni evaluaciones.
- Inconsistencia de parametros en la model card: el texto cita `396.5M` no-emb / `446.8M` total para `ArchConv-400M`, mientras que los metadatos del run dan 204,5 M no-emb y 254,9 M totales. Conviene verificar el `config.json` del repositorio antes de citar cifras.
- Requiere el marco `kafka_looped` para reanudar entrenamiento; no se documenta compatibilidad con librerias estandar de inferencia o entrenamiento.
- La reanudacion exacta depende de reconstruir la trayectoria determinista de tokens desde `manifest_dolma3_6t.json`; un cambio de version de `kafka_looped.data.prepare_dolma3` rompe la equivalencia.
- Licencia Apache 2.0: permite uso comercial sin restricciones de atribucion adicionales, pero no se documentan los terminos de las dependencias (`kafka_looped`) ni del tokenizador de SmolLM2, que también es Apache 2.0.
- Repositorio con 0 descargas y 0 likes; ausencia total de validacion externa, demos o papers asociados.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-205m-loop-200b-ext320b
- Tokenizador base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Seguimiento del entrenamiento (W&B, CoreWeave): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-loop-fork200B-ext320B
- Proyecto de seguimiento: `araje/Kafka_Pretraining` (sin URL publica adicional disponible)
