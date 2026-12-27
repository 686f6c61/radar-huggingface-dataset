# arianraje/kafka-205m-trunk-320b-cd5b

## Resumen

`arianraje/kafka-205m-trunk-320b-cd5b` es un checkpoint de entrenamiento reanudable del modelo de lenguas Kafka en su variante "trunk" de 205M de parametros no de embedding, publicada por el usuario `arianraje` bajo licencia Apache 2.0. Forma parte de una familia experimental de transformers con arquitectura propia (`ArchConv-400M`, con hasta 24 capas dispuestas como 8+8+8 en configuracion "looped") y una dimension oculta de 1024 con atencion de tipo Wide-Q GQA (16 cabezas de consulta y 8 de clave-valor, `head_dim=128`).

El checkpoint corresponde a un entrenamiento que arranca en 320.000 millones de tokens y se extiende hasta 325.000 millones, con un batch global de 1.048.576 tokens por paso y una tasa de aprendizaje maxima de 0,002 bajo un esquema de scheduling WSD (warmup-stable-decay). El uso previsto por el autor no es el de un modelo listo para inferencia de produccion, sino el de un punto de control completo (pesos maestros FP32, momentos AdamW, estado de RNG por rango, `step` y `tokens_seen` globales) para reanudar el entrenamiento en otro cluster o para ramificarlo en variantes ("looped branch" o cirugia GQA tipo `Kafka_Mitosis`).

Su relevancia es de nicho pero clara: expone de forma reproducible todo el pipeline de preentrenamiento de un modelo de ~255M de parametros totales entrenado sobre datos Dolma-3 con un manifiesto determinista de shards, lo que permite a investigadores reproducir el flujo de tokens exacto, verificar la integridad con `sha256sums.json` y continuar el entrenamiento con `torchrun`. No dispone de descargas ni likes, no ha publicado datos de benchmarks y las capacidades de generacion no estan documentadas en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con formulation "looped" (enabled: false en este run), `ArchConv-400M` configurable a 24 capas 8+8+8, `d=1024` |
| Parametros totales | 254.857.216 (desglose: 50.331.648 de embedding, 204.525.568 no de embedding); la model card menciona ademas una configuracion `ArchConv-400M` de 396.5M no-emb / 446.8M total |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con RoPE `theta=500000`, sin ventana maxima declarada) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors y FP32 para el estado de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `model.safetensors` (BF16) y `full_state.pt` (FP32 master weights + momentos AdamW) |

Detalles adicionales de la arquitectura declarados en la model card: atencion Wide-Q GQA con 16 cabezas query y 8 key/value, `head_dim=128`; SwiGLU con dimension intermedia 3328; normalizacion Peri-LN mas QK-Norm compartida por cabeza; embeddings atados; vocabulario de 49.152 tokens tomado de `HuggingFaceTB/SmolLM2-360M` con `eos_token_id=0`.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer denso con modificaciones propias: atencion GQA de ratio 2:1 con `head_dim=128` y QK-Norm compartida por cabeza, bloque MLP SwiGLU con dimension 3328 (ratio de expansion ~3,25x sobre `d=1024`), Peri-LN y embeddings ligados al head de salida. El campo `loop_enabled` esta a `false` en este run, por lo que la variante "looped" no esta activa en este checkpoint; `s_eff` es 2684,36 aunque su definicion no se detalla. El vocabulario reutiliza el tokenizer de SmolLM2-360M (49.152 entradas), lo que introduce 50,3M de parametros solo en embeddings.

El entrenamiento procesa un batch global de 1.048.576 tokens por paso con pico de learning rate de 0,002 y scheduler WSD. El run cubre el intervalo de 320.000M a 325.000M tokens (5.000 millones de tokens extra) sobre el dataset Dolma-3, con un manifiesto deterministico de split estratificado de shards (`manifest_dolma3_6t.json`) del que el autor no declara el volumen total. El repo incluye estado completo reanudable: pesos maestros FP32, momentos AdamW FP32, contador global de paso y tokens, estados RNG por rango, `metrics.jsonl` con BPB por dominio en validacion y sumas SHA-256 para verificacion de integridad. No se menciona RLHF, DPO ni ningun tipo de post-entrenamiento por preferencias.

## Capacidades

- Generacion de texto autoregresiva en modelo de lenguajes causal (no hay evidencia de capacidades verificadas mas alla de la entrenabilidad).
- Preentrenamiento base: no se declara ajuste por instrucciones, chat, tool calling ni function calling.
- No se documenta soporte de agentes, razonamiento multi-paso, modo de pensamiento ni capacidades multimodales (vision o audio).
- Capacidades multilingues: no disponibles; el manifiesto de datos es Dolma-3, que es un corpus mayoritariamente en ingles, pero el autor no confirma la composicion final por idioma.
- Capacidad destacada: reanudacion exacta del entrenamiento y ramificacion (incluida cirugia GQA tipo `Kafka_Mitosis`) mediante checkpoint completo con RNG y optimizador.

## Casos de uso

- Reproduccion de entrenamiento a gran escala: reconstruyendo el flujo de tokens con `prepare_dolma3` a partir de `manifest_dolma3_6t.json` y verificando `sha256sums.json`, se puede comparar la reproducibilidad bit a bit de un run de 320.000M a 325.000M tokens.
- Reanudacion en otro cluster: el checkpoint incluye `step`, `tokens_seen` y estados RNG por rango, de modo que `torchrun --nproc_per_node=4` puede continuar el entrenamiento exacto sin re-calcular el estado del optimizador.
- Ramificacion experimental ("looped branch"): el autor contempla `fork_from_ckpt` para lanzar nuevas ramas que activen el modo looped o apliquen cirugia GQA, comparando arquitecturas partiendo del mismo punto de control.
- Investigacion sobre scheduling WSD: `metrics.jsonl` registra BPB por dominio a lo largo del entrenamiento, util para estudiar la dinamica de la fase de decaimiento a partir del paso 320.000M.
- Estudio de eficiencia de tokenizer y embeddings: con embeddings ligados y un vocabulario heredado de SmolLM2, el modelo sirve como banco de pruebas para cuantificar el coste de la parte no-emb (`204.5M` de `254.8M` parametros) frente a la parte embebida.
- Evaluacion de BPB multi-dominio: los logs de validacion por dominio permiten analizar la transferencia del modelo a distintos subdominios de Dolma-3 sin necesidad de ejecutar inferencia adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica objetiva que aparece en la ficha es el `metrics.jsonl` con BPB por dominio en validacion, pero no se han incluido valores concretos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 254,9M parametros totales, aproximadamente 0,5 GB en BF16 o 0,25 GB en INT8/FP8, mas overhead de activaciones para contextos largos.
- GPU recomendadas: no disponible; el run se lanzo con `torchrun --nproc_per_node=4`, lo que indica entrenamiento en al menos 4 GPUs, pero el autor no especifica modelo.
- Cabe holgadamente en GPU de consumo: un RTX 3060 de 12 GB o incluso modelos con 6-8 GB pueden alojar el modelo en BF16 con contextos moderados.
- Opciones de despliegue: los pesos `model.safetensors` son compatibles en principio con frameworks que acepten el `config.json` del repo; el autor no documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y su formulacion no es estandar de Hugging Face transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arianraje/kafka-205m-trunk-320b-cd5b` | 254,9M | no disponible (RoPE theta=500k) | sin benchmarks | Apache 2.0 | HF: 0 descargas, 0 likes |
| `HuggingFaceTB/SmolLM2-360M` | ~362M | 8.192 | benchmarks publicos de MMLU/HellaSwag/ARC | Apache 2.0 | HF, tokenizer reutilizado por Kafka |
| `Qwen2.5-0.5B` | ~494M | 32.768 | benchmarks publicos | Apache 2.0 | HF, amplia adopcion |

La comparacion con SmolLM2-360M es directa por el tokenizer compartido: Kafka tiene un tercio menos de parametros totales y declara un RoPE con theta mucho mayor (500k frente a 10k en SmolLM2-360M), pero no publica evaluaciones que permitan concluir una ventaja. Frente a Qwen2.5-0.5B, el modelo de Kafka es mas pequeno pero tampoco tiene datos de rendimiento publicados. No se dispone de modelos comparables directos dentro de la linea `ArchConv` fuera del propio repositorio.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento, no un modelo afinado para instrucciones; no se debe esperar utilidad conversacional sin un ajuste posterior.
- Ausencia total de benchmarks publicados: no hay evidencia externa de MMLU, HumanEval, GSM8K ni evaluciones similares para este checkpoint.
- La configuracion declarada en la ficha presenta dos cifras de parametros potencialmente contradictorias (`254.857.216` en el run metadata frente a `446.8M total` asociados a `ArchConv-400M` en la descripcion), lo que obliga a verificar `config.json` antes de consumir el modelo.
- Licencia Apache 2.0 permite uso comercial, pero el corpus de entrenamiento (Dolma-3) y el tokenizer heredado de SmolLM2-360M imponen restricciones de atribucion y reproducibilidad que conviene revisar.
- El autor no documenta capacidades multilingues ni cobertura de idiomas.
- Riesgo alto de alucinacion y salidas incoherentes dado que el modelo solo ha visto 325.000M tokens sobre un vocabulario de 49.152 tokens y con una formulacion experimental no estandarizada.
- La funcionalidad "looped" aparece desactivada, por lo que el modelo no aprovecha las ventajas presuntas de esa variante arquitectonica.
- No hay pruebas de integracion con framworks de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), y la arquitectura no es un transformer estandar, lo que puede requerir codigo propietario de la libreria `kafka_looped`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arianraje/kafka-205m-trunk-320b-cd5b
- Run de W&B (enlace en la model card, host `forge.coreweave.com`): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-trunk-320b-cd5b
- Tokenizer base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Dataset de referencia: Dolma-3 (no se proporciona enlace directo en la informacion disponible)
