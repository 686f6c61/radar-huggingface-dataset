# arianraje/kafka-205m-cosine-trunk-100b

## Resumen

`arianraje/kafka-205m-cosine-trunk-100b` es un checkpoint de preentrenamiento publicado por el usuario `arianraje` bajo licencia Apache 2.0. Recoge el estado de un modelo de lenguaje tipo decoder-only de aproximadamente 205 millones de parámetros no pertenecientes al embedding (254.857.216 en total, con vocabulario de 49.152 tokens) entrenado sobre 100.000 millones de tokens con un scheduler WSD y una tasa de aprendizaje máxima de 0,002. La model card lo asocia a la familia `ArchConv-400M` y describe una arquitectura de transformer con 24 capas organizadas en bloques `8+8+8`, dimensión oculta `d=1024`, cabezas GQA 16Q/8KV con `head_dim=128`, SwiGLU de 3328, Peri-LN, QK-Norm compartida por cabeza y RoPE con `θ=500k`.

Su relevancia es de investigación y reproductibilidad, no de producto: el repositorio no distribuye únicamente pesos de inferencia, sino checkpoints reanudables con estado completo del optimizador (pesos maestros FP32, momentos AdamW FP32, `step`, `tokens_seen` y estados RNG por rango) junto a manifiestos deterministas del conjunto de datos (Dolma-3) y métricas de validación por dominio en BPB. Esto permite reanudar el entrenamiento exacto en otro clúster o ramificar el modelo (por ejemplo, hacia una variante con bucle o una cirugía GQA tipo `Kafka_Mitosis`).

El modelo cuenta con 0 descargas y 0 likes en el momento de la consulta, no tiene pipeline declarado ni idiomas declarados, y no publica resultados de benchmarks ni detalles de evaluación de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con bucle/repetición de capas (`looped-transformer`), 24 capas en bloques 8+8+8, `d=1024`, 16Q/8KV Wide-Q GQA (`head_dim=128`), SwiGLU 3328, Peri-LN, QK-Norm compartida por cabeza, RoPE `θ=500k` |
| Parametros totales | 254.857.216 (50.331.648 de embedding + 204.525.568 no-embedding) |
| Parametros activos | No aplica (no es MoE); el bucle está desactivado en este run (`loop_enabled: false`) |
| Longitud de contexto | No disponible (la configuración de entrenamiento emplea `global_batch_tokens` de 1.048.576, pero no se declara la ventana de contexto) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos BF16 y estado FP32) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `model.safetensors` (BF16 para inferencia), `full_state.pt` (FP32 con pesos, momentos AdamW, step y RNG), `config.json`, `meta.json`, `sha256sums.json`, `metrics.jsonl` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer decoder-only con una disposición de capas en tres bloques de ocho (`8+8+8`) que la model card etiqueta como `ArchConv-400M` y `looped-transformer`, aunque en este checkpoint concreto el bucle está desactivado (`loop_enabled: false`). El bloque de atención usa GQA con 16 cabezas de consulta y 8 de clave/valor (`head_dim=128`), junto con QK-Norm por cabeza compartida, Peri-LN y MLP SwiGLU de dimensión intermedia 3328. El tokenizador es el de `HuggingFaceTB/SmolLM2-360M` con 49.152 tokens (`eos_token_id = 0`) y pesos de embedding atados. La model card cita 396,5 M de parámetros no-embedding en la descripción de la arquitectura y 204.525.568 en los metadatos del run, una discrepancia que conviene verificar antes de reutilizar el modelo.

El entrenamiento cubre 100.000 millones de tokens con un batch global de 1.048.576 tokens, `peak_lr` de 0,002 y el scheduler indicado por la etiqueta `wsd` (warmup-stable-decay). Los datos provienen de Dolma-3, con partición estratificada determinista definida en `manifest_dolma3_6t.json`; hay métricas por paso y validación por dominio en BPB en `metrics.jsonl`. La reanudación exacta requiere reconstruir el flujo determinista de tokens con `python -m kafka_looped.data.prepare_dolma3` y lanzar `torchrun --nproc_per_node=4 -m kafka_looped.train.trainer --config <yaml>`. No se documenta el uso de RLHF, DPO ni SFT; se trata de un checkpoint de preentrenamiento.

## Capacidades

- Generación de texto autoregresiva como modelo base de lenguaje (decoder-only con tokenizador SmolLM2).
- Capacidad de siguiente-token y modelado de lenguaje a escala de preentrenamiento (100B tokens sobre Dolma-3).
- No hay declaración de soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No hay declaración de capacidades multilingües; el campo de idiomas está vacío.
- No hay capacidades de visión, audio ni modo "thinking".
- No hay proceso de alineación documentado (sin RLHF ni DPO), por lo que no cabe esperar comportamiento de asistente por defecto.
- Uso principal previsto por el autor: reanudación exacta de entrenamiento y ramificación (bucle, cirugía GQA `Kafka_Mitosis`).

## Casos de uso

- Reanudación exacta de preentrenamiento en otro clúster: el autor documenta un flujo reproducible (reconstrucción del manifiesto Dolma-3, verificación con `sha256sums.json` y lanzamiento con `torchrun`) que permite continuar desde el checkpoint sin perder estado del optimizador ni el flujo de tokens.
- Ramificación experimental hacia variantes con bucle: el flag `fork_from_ckpt` permite partir de este estado para activar `loop_enabled` y comparar una variante con bucle frente al tronco lineal.
- Cirugía de atención GQA: la model card menciona `Kafka_Mitosis` para experimentos de reconfiguración de cabezas, útil en investigación sobre planes de GQA y eficiencia de inferencia.
- Investigación en schedulers WSD: al guardar métricas paso a paso y por dominio en `metrics.jsonl`, el checkpoint sirve para analizar dinámicas de entrenamiento bajo decaimiento warmup-stable-decay.
- Base para evaluación de modelos pequeños con tokenizador SmolLM2: 205 M de parámetros no-embedding permiten entrenar o afinar en GPUs de consumo, útil para prototipos de NLP en laboratorios con recursos limitados.
- Estudios de determinismo y reproductibilidad: el repositorio incluye estados RNG por rango y un manifiesto determinista de datos, lo que facilita validar reproducibilidad bit a bit entre clústeres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 0,5 GB solo para los pesos (255 M de parámetros a 2 bytes) más activaciones y KV cache; en FP16/BF16 es viable en cualquier GPU de consumo con 4 GB o más. En cuantización de 8 bits o 4 bits (no se distribuyen versiones cuantizadas oficiales) bajaría a menos de 0,3 GB, si bien el autor no publica GGUF ni recetas de cuantización.
- GPU recomendadas para inferencia: RTX 3060/4060/4090 o superiores, así como cualquier A100/H100 sin problema; el modelo cabe holgadamente en GPU de consumo.
- Entrenamiento o reanudación: el autor lanza con `--nproc_per_node=4`, por lo que se asume un nodo de cuatro GPUs con VRAM suficiente para alojar pesos maestros FP32, momentos AdamW FP32 y estados RNG (al menos varias decenas de GB repartidos entre las cuatro tarjetas); no se especifica el modelo exacto de GPU empleado.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; los artefactos entregados son `model.safetensors` y el estado PyTorch (`full_state.pt`) pensados para el framework propio `kafka_looped`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `arianraje/kafka-205m-cosine-trunk-100b` | 254,9 M totales (204,5 M no-embedding) | No disponible | Apache 2.0 | Checkpoints reanudables + BF16 en HF | Preentrenado con 100B tokens, foco en reanudación y ramificación |
| SmolLM2-360M (referencia por tokenizador, no por tamaño) | ~362 M | 8.192 en la versión final | Apache 2.0 | Pesos en HF | Usa el mismo vocabulario de 49.152 tokens; tamaño mayor y con pipeline de instrucciones |
| Modelos comparable de 200-250 M de la familia Pythia/GPT-Neo | 160 M a 410 M | 2.048 en Pythia | Apache 2.0 / MIT según variante | Pesos en HF | Serie de investigación con checkpoints intermedios, pero sin estado de optimizador empaquetado para reanudación exacta |

No se dispone de datos comparativos de rendimiento porque el autor no publica evaluaciones de benchmarks.

## Limitaciones y advertencias

- Es un modelo base de preentrenamiento sin alineación (sin RLHF ni DPO documentado): no debe usarse como asistente conversacional directo sin ajuste posterior.
- No se han publicado benchmarks de calidad ni evaluaciones de seguridad, por lo que no es posible estimar el riesgo de alucinación o de sesgos con datos propios del autor.
- No se declaran los idiomas soportados; el comportamiento fuera de inglés no está garantizado.
- La longitud de contexto no está documentada, lo que limita el diseño de aplicaciones de contexto largo.
- Discrepancia entre la descripción de arquitectura (396,5 M no-embedding) y los metadatos del run (204,5 M no-embedding): hay que verificarlo antes de confiar en un tamaño concreto.
- El run aparece con `loop_enabled: false`, de modo que este checkpoint concreto no contiene el modelo con bucle completo que sugiere el nombre `looped-transformer`.
- El código de entrenamiento (`kafka_looped`) se invoca desde la model card, pero no hay enlace a repositorio público en la información disponible; la reproducibilidad depende de que ese paquete sea accesible.
- La licencia Apache 2.0 permite uso comercial, pero el repo contiene estados de entrenamiento (no solo pesos de inferencia); conviene revisar obligaciones de atribución al redistribuir.
- Cero descargas y cero likes indican ausencia de validación comunitaria y de pruebas externas independientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arianraje/kafka-205m-cosine-trunk-100b
- Tokenizador base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Run de entrenamiento en Weights & Biases: https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-cosine-trunk-100b
- Dataset Dolma-3: no disponible (referenciado en la model card por nombre; no se enlaza en la información disponible)
- Paper o repositorio del código `kafka_looped`: no disponible
