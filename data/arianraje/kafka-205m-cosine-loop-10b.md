# arianraje/kafka-205m-cosine-loop-10b

## Resumen

`arianraje/kafka-205m-cosine-loop-10b` es un repositorio de checkpoints de entrenamiento reanudable del modelo **kafka-205m-cosine-loop-fork10B**, un transformer con bucles de repetición (*looped transformer*) dentro de la familia interna `ArchConv-400M`. Lo publica el usuario `arianraje` como material de investigación sobre preentrenamiento, no como un modelo listo para producción: el identificador lo describe como un checkpoint intermedio del run `fork10B` a 10.000 millones de tokens, de un plan de entrenamiento que llega hasta 30.000 millones.

El modelo tiene 24 capas organizadas en tres bloques de 8 capas (`8+8+8`) que se ejecutan en bucle, dimensión oculta `d=1024`, atención GQA con 16 cabezas de consulta y 8 de clave/valor (`head_dim=128`) y FFN SwiGLU con dimensión intermedia de 3328. Con el vocabulario de SmolLM2-360M (49.152 tokens), el recuento declarado en la model card es de 204,5 millones de parámetros no-embebidos y 254,9 millones totales, aunque el mismo documento cita 396,5M / 446,8M para la configuración base `ArchConv-400M`; la discrepancia no se explica en la información disponible.

Su relevancia es metodológica: además de pesos BF16 para inferencia, el repo incluye estado completo de reanudación (pesos maestros FP32, momentos de AdamW, `step` global, tokens vistos y estados RNG por rango), un manifiesto determinista de particionado de Dolma-3 y métricas BPB por dominio. Eso permite continuar o bifurcar el entrenamiento en otro clúster con `torchrun`, algo poco habitual en repositorios públicos de modelos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles de repetición (looped transformer), 24 capas en 3 bloques `8+8+8`, `d=1024`, GQA Wide-Q 16Q/8KV `head_dim=128`, SwiGLU `3328`, Peri-LN + QK-Norm compartida por cabeza, RoPE `θ=500k`, embeddings atados |
| Parametros totales | 254.857.216 segun bloque `param_counts` (204.525.568 no-embebidos + 50.331.648 de embedding). La model card cita tambien 446,8M totales / 396,5M no-embebidos para `ArchConv-400M` |
| Parametros activos | No es MoE. El bucle ejecuta las 8 capas del bloque varias veces; `s_eff = 2693,08` no se define en la informacion disponible |
| Longitud de contexto | No disponible (RoPE con `θ=500k`, pero sin ventana de contexto declarada) |
| Tipos de cuantizacion | No se publican pesos cuantizados; los safetensors distribuidos estan en BF16 y el estado completo en FP32 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` (BF16), `full_state.pt` (FP32 con momentos AdamW y RNG), `config.json`, `meta.json`, `sha256sums.json` |

## Arquitectura y entrenamiento

La arquitectura combina un stack de 24 capas con una estrategia de bucles (*looping*): las capas se agrupan en tres segmentos de 8 y la configuración `loop_enabled: true` indica que el bloque se reutiliza en pasadas adicionales, lo que aumenta la profundidad efectiva sin aumentar el número de parámetros. El bloque de atención usa GQA asimétrica con 16 cabezas de consulta y 8 de clave/valor (`head_dim=128`), normalización tipo Peri-LN con QK-Norm compartida por cabeza y RoPE con base 500.000. El feed-forward es SwiGLU con dimensión intermedia de 3328 y el embedding está atado a la matriz de salida, con el vocabulario de `HuggingFaceTB/SmolLM2-360M` (49.152 entradas, `eos_token_id=0`).

El entrenamiento se enmarca en el proyecto `araje/Kafka_Pretraining` (W&B alojado en CoreWeave). La metadata del run indica `global_batch_tokens = 1.048.576`, `peak_lr = 0.002`, un `start_tokens` de 10.000 millones y un `total_tokens` de 30.000 millones, con el tag `wsd` sugiriendo un schedule warmup-stable-decay. Los datos provienen de Dolma-3 según un manifiesto determinista (`manifest_dolma3_6t.json`) con particionado estratificado por dominios, y `metrics.jsonl` registra BPB de validación por dominio. El repo no indica el uso de RLHF, DPO ni datos de instrucciones; se trata de preentrenamiento base. También se menciona una operación denominada `Kafka_Mitosis` de cirugía GQA para ramificar checkpoints, sin más detalle.

## Capacidades

- Generación de texto autoregresiva a partir de un modelo base preentrenado, sin ajuste específico de instrucciones declarado.
- Modelado probabilístico de texto con métricas BPB por dominio sobre Dolma-3, útil para evaluación de preentrenamiento.
- Reutilización de capacidad computacional mediante capas en bucle, orientada a aumentar profundidad efectiva con el mismo presupuesto de parámetros.
- Reanudación exacta de entrenamiento: el formato `full_state.pt` conserva pesos maestros FP32, momentos de AdamW, `step`, tokens consumidos y estados RNG por rango.
- Bifurcación de checkpoints (`fork_from_ckpt`) para continuar un experimento desde un punto intermedio con configuración distinta.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Investigación sobre transformers con bucles: el repo permite estudiar cómo afecta el número de reutilizaciones de capa a la pérdida y a la BPB de validación, gracias a `metrics.jsonl` y a la metadata de configuración.
- Reanudación de preentrenamiento en otro clúster: un grupo puede descargar `checkpoints/full_<tokens>M/`, verificar `sha256sums.json` y relanzar con `torchrun --nproc_per_node=4` sin aproximaciones en el estado del optimizador.
- Estudios de reproducibilidad y determinismo de datos: `manifest_dolma3_6t.json` y `dataset_meta.json` permiten reconstruir el flujo exacto de tokens con `python -m kafka_looped.data.prepare_dolma3`.
- Experimentos de bifurcación y ablación: partiendo de un checkpoint intermedio a 10.000 millones de tokens, se puede cambiar el schedule o la configuración de bucle y comparar contra el tronco original.
- Cirugía de arquitectura (`Kafka_Mitosis` GQA): el estado completo permite explorar modificaciones en la configuración de cabezas Q/KV sin reiniciar desde cero.
- Análisis lingüístico de modelos base pequeños: con 49.152 tokens de vocabulario y pesos BF16 de unos 0,5 GB, el modelo se puede desplegar en un único dispositivo para medir perplejidad por dominio o por idioma, siempre teniendo en cuenta que está entrenado solo a 10.000 millones de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en BF16 (254,9M de parámetros según `param_counts`): aproximadamente 0,5 GB de pesos más estado de activaciones y caché KV; cabe con holgura en GPUs de consumo con 8 GB de VRAM asumiendo secuencias moderadas.
- La model card indica entrenamiento con `torchrun --nproc_per_node=4`, es decir, 4 GPUs por ejecución; no especifica el modelo de acelerador ni la VRAM empleada.
- El estado completo de reanudación (`full_state.pt` con pesos FP32, momentos de AdamW y RNG) ocupa bastante más que el repo de 0,5 GB si se añaden los momentos: previsiblemente en torno a 3 GB por checkpoint, cifra estimada a partir del número de parámetros y no declarada por el autor.
- Opciones de despliegue: `torchrun` con el paquete `kafka_looped`; los `model.safetensors` BF16 son portables a inferencia estándar si se dispone de un `config.json` compatible con Transformers, aunque no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kafka-205m-cosine-loop-10b | 254,9M (según `param_counts`) | No disponible | Transformer con bucles, preentrenamiento en Dolma-3 | Apache-2.0 | 0 descargas, 0 likes en HF |
| SmolLM2-360M (HuggingFaceTB) | ~360M | No disponible en esta ficha | Transformer dense base | Apache-2.0 | Ampliamente distribuido; comparte vocabulario |
| Pythia-410M | ~410M | 2.048 tokens (referencia general) | Transformer dense base | Apache-2.0 | Muy extendido como modelo de investigación |
| MobileLLM / OLMo-1B | 125M-1B | No disponible en esta ficha | Dense base optimizado | Apache-2.0 / otras | Repositorios abiertos con checkpoints completos |

La comparación es aproximada: el dato de contexto de Pythia y las magnitudes de los modelos alternativos provienen de conocimiento general y no de la información proporcionada en esta búsqueda. El diferenciador real de `kafka-205m-cosine-loop-10b` no es su rendimiento frente a esos modelos, sino el paquete de reanudación completo y el esquema de capas en bucle.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no es fiable como asistente conversacional sin fine-tuning posterior.
- Entrenado solo hasta 10.000 millones de tokens según la metadata del run (`start_tokens`), frente a presupuestos mucho mayores en modelos comparables; la calidad esperada es la de un checkpoint intermedio.
- La model card cita dos recuentos de parámetros inconsistentes (254,9M frente a 446,8M para `ArchConv-400M`); conviene verificar `config.json` y `param_counts` antes de asumir el tamaño real.
- No se declaran idiomas soportados; el comportamiento multilingüe es incierto y el modelo no ha pasado por evaluación de sesgo documentada.
- La ausencia de contexto declarado y la definición no documentada de `s_eff` impiden planificar despliegues con secuencias largas sin pruebas previas.
- En el repo hay 0 descargas y 0 likes, con fecha de creación y actualización el 2026-12-31: no hay evidencia pública de uso ni de validación por terceros.
- La licencia Apache-2.0 permite uso comercial, pero el vocabulario proviene de SmolLM2-360M y conviene revisar la cadena de licencias de los datos de Dolma-3 antes de un uso comercial serio.
- Repositorio de 0,5 GB centrado en checkpoints e infraestructura de reanudación: puede no contener todo el código (`kafka_looped`) necesario, que se referencia pero no se distribuye en el listado de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-205m-cosine-loop-10b
- Panel W&B del run: https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-cosine-loop-fork10B
- Tokenizer base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- No se han encontrado papers, blogs ni demos adicionales en la busqueda web.
