# arianraje/kafka-205m-loop-300b

## Resumen
`arianraje/kafka-205m-loop-300b` es un conjunto de checkpoints de preentrenamiento publicados por arianraje (proyecto Kafka) para un transformer con bucle de capas («looped transformer») de tipo ArchConv-400M. El modelo base tiene 24 capas organizadas en tres bloques de 8 (8+8+8), dimensión 1024, GQA Wide-Q con 16 cabezas de consulta y 8 de clave/valor (head_dim 128), SwiGLU con dimensión intermedia 3328, Peri-LN, QK-Norm compartida por cabeza, RoPE con theta 500k y vocabulario de 49.152 tokens tomado de SmolLM2-360M. El recuento real es de unos 254,9M parámetros totales (50,3M de embedding y 204,5M no embedding), no los 205M/400M que sugieren los nombres.

El repositorio no contiene un modelo instructivo terminado, sino estado reanudable y ramificable: matrices maestras FP32 con momentos AdamW, step y tokens vistos exactos, pesos BF16 en safetensors, configuración del particionado de Dolma-3 y métricas por paso. Está pensado para continuar un entrenamiento que va de 300.000M a 320.000M de tokens (run `kafka-205m-loop-fork300B-to-320B-ramp5B`) en otro clúster con `torchrun`, o para crear ramas mediante cirugía GQA («Kafka_Mitosis»).

Su relevancia es de nicho pero concreta: documenta una receta reproducible de preentrenamiento con bucle de capas, schedule WSD, batch global de 1.048.576 tokens y pico de LR 0,002, con verificación por SHA-256 y stream de tokens determinista. Es material útil para investigadores que estudian reutilización de pesos por iteración, forks de entrenamiento o reanudación exacta entre infraestructuras. El repo ocupa 1,5 GB y no registra descargas ni likes, con fecha de creación y actualización el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (ArchConv-400M): 24 capas en 3 bloques de 8 (8+8+8), d=1024, Wide-Q GQA 16Q/8KV con head_dim=128, SwiGLU 3328, Peri-LN, QK-Norm compartida por cabeza, RoPE theta=500k |
| Parametros totales | 254.857.216 (204.525.568 no embedding + 50.331.648 de embedding); la model card cita ademas una referencia de 446,8M totales / 396,5M no embedding para ArchConv-400M |
| Parametros activos | No es MoE; el bucle reutiliza capas compartidas, no disponible el número de capas activas por iteración |
| Longitud de contexto | No disponible (solo se especifica RoPE con theta=500k) |
| Tipos de cuantizacion | No se publican cuantizaciones; pesos en BF16 (inferencia/eval) y FP32 (estado maestro) |
| Idiomas soportados | No disponibles (tokenizador SmolLM2-360M, eos_token_id=0; el corpus Dolma-3 es multilingüe pero no se detallan idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), además de full_state.pt (FP32 maestro + momentos AdamW) y config.json/meta.json/sha256sums.json |

## Arquitectura y entrenamiento
La arquitectura es un transformer denso de 24 capas agrupadas en tres bloques de 8 que se ejecutan en bucle (`loop_enabled: true`), con normalización Peri-LN, QK-Norm compartida entre cabezas y atención GQA de consulta ancha (16 cabezas Q, 8 KV, head_dim 128). El bloque feed-forward es SwiGLU con dimensión intermedia 3328 y el vocabulario de 49.152 tokens proviene del tokenizador de HuggingFaceTB/SmolLM2-360M. La model card declara `s_eff: 2684.36`, coherente con el recálculo efectivo de parámetros cuando se aplica el bucle.

El entrenamiento usa Dolma-3 con un manifiesto de partición estratificada determinista (`manifest_dolma3_6t.json`) que permite reconstruir el stream exacto de tokens con `python -m kafka_looped.data.prepare_dolma3`. La ejecución documentada retoma en 300.000M de tokens y alcanza 320.000M con batch global de 1.048.576 tokens, LR pico 0,002 y schedule WSD (warmup-stable-decay). No se mencionan RLHF, DPO ni ajuste instructivo; se trata de preentrenamiento puro con registro de BPB por dominio en `metrics.jsonl`. El repo publica estado completo reanudable (pesos FP32 maestros, momentos AdamW FP32, step y tokens vistos exactos y estados RNG por rango) para continuar el run o abrir ramas (`fork_from_ckpt`, cirugía GQA «Kafka_Mitosis»).

## Capacidades
- Generación de texto autoregresiva como modelo base preentrenado (sin fine-tuning instructivo documentado).
- Modelado de lenguaje y evaluación por perplejidad/BPB por dominio, con métricas registradas durante el entrenamiento.
- Reanudación exacta de entrenamiento entre clústeres y ramificación de checkpoints (fork de bucle, cirugía GQA).
- Reconstrucción determinista del stream de tokens a partir del manifiesto de Dolma-3.
- Razonamiento, código, matemáticas, visión, audio y uso de herramientas (tool calling): no disponible; no hay indicios de estas capacidades en el material publicado.
- Capacidades multilingües: no disponibles de forma explícita.
- Modo «thinking» o etiquetas think: no disponible.

## Casos de uso
- Investigación sobre transformers con bucle de capas: reutilizar los checkpoints para medir el efecto de iterar el mismo bloque de 8 capas sobre损失的 BPB respecto a un transformer de profundidad equivalente.
- Reanudación exacta de un preentrenamiento en otro clúster: descargar `checkpoints/full_<tokens>M/`, verificar `sha256sums.json` y lanzar `torchrun --nproc_per_node=4 -m kafka_looped.train.trainer --config <yaml>` con `checkpoints/rolling_latest` para continuar sin desviación de estado.
- Ramificación de experimentos (forks): partir de un checkpoint de 300.000M y entrenar varias ramas con distinto LR, duración de la fase de decaimiento o configuración de bucle para comparar curvas de validación con el mismo stream de tokens.
- Cirugía de atención GQA («Kafka_Mitosis»): usar `fork_from_ckpt` para probar reducciones o cambios de cabezas KV manteniendo el resto del estado y cuantificar el impacto en las métricas de validación.
- Reproducción de particiones de datos: emplear `manifest_dolma3_6t.json` y `dataset_meta.json` para regenerar exactamente el mismo corpus de entrenamiento en otro entorno y auditar la composición por dominio.
- Estudio de schedules WSD: analizar `metrics.jsonl` para caracterizar el comportamiento del modelo durante la rampa de 5B tokens declarada en el nombre del run.
- Base para ajuste posterior: partir de los pesos BF16 en safetensors como modelo de aproximadamente 255M parámetros para tareas descendentes en entornos con recursos limitados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona métricas de entrenamiento y validación en formato BPB por dominio (`metrics.jsonl`), sin cifras concretas de MMLU, HumanEval, GSM8K ni comparaciones frente a otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: unos 0,51 GB en BF16 para los 254,9M parámetros; en FP32 serían unos 1,0 GB. El tamaño del repo completo (1,5 GB) se debe a estado de reanudación y pesos duplicados.
- VRAM estimada para entrenamiento: el run documentado se lanza con `torchrun --nproc_per_node=4`, es decir, 4 procesos; la VRAM por proceso no está indicada. Con AdamW en FP32 y pesos maestros FP32, la huella de entrenamiento supera varias veces los pesos de inferencia.
- GPU recomendadas: no disponibles de forma explícita; el proyecto referencia entrenamientos en CoreWeave (W&B en `forge.coreweave.com`).
- Cabe en GPU de consumo: sí, en inferencia BF16 con holgura en tarjetas de 8 GB o superiores (RTX 3060 Ti, RTX 4070, RTX 4090); para entrenamiento completo no hay datos que permitan confirmarlo.
- Opciones de despliegue: no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El único camino documentado es `kafka_looped` con `torchrun` y `trainer`. Al publicar `model.safetensors` y `config.json` con tokenizador estándar, la exportación a otros runtimes requeriría adaptar la lógica de bucle, algo no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kafka-205m-loop-300b | 254,9M totales (204,5M no embedding) | No disponible | Transformer con bucle de capas, estado reanudable | Apache-2.0 | Hugging Face, 0 descargas |
| HuggingFaceTB/SmolLM2-360M | ~360M | 8.192 tokens (según referencia pública) | Transformer denso, base | Apache-2.0 | Ampliamente descargado |
| No disponible | - | - | - | - | - |

No se dispone de datos de rendimiento del modelo que permitan una comparación cuantitativa con SmolLM2-360M ni con otros modelos de tamaño similar. La única comparación operativa es estructural: comparte vocabulario y tokenizador con SmolLM2-360M y declara menos parámetros totales (254,9M frente a ~360M), pero su diseño con bucle y su estado de preentrenamiento parcial (300.000M–320.000M tokens) no son directamente equiparables a un modelo base finalizado.

## Limitaciones y advertencias
- No es un modelo instructivo ni conversacional: no constan fases de SFT, RLHF o DPO; no se debe esperar seguimiento de instrucciones.
- No se han publicado datos sobre sesgos, contaminación del corpus ni condicionamiento por dominio; Dolma-3 puede arrastrar sesgos de los datos web.
- Riesgo de alucinación relevante al ser un modelo base sin entrenamiento de alineamiento, aunque no se haya evaluado.
- La longitud de contexto no está documentada explícitamente; solo se conoce RoPE theta=500k, lo que no garantiza comportamiento fiable a ventanas largas.
- Idiomas: no se detallan; no apto para suponer cobertura multilingüe sin evaluación previa.
- El repositorio no contiene un modelo final para uso general: son checkpoints y estado de reanudación con fines de investigación en entrenamiento; el run documentado es parcial (hasta 320.000M tokens).
- Existe una discrepancia entre los nombres del modelo (205M, ArchConv-400M) y los recuentos reales publicados (254,9M totales, 446,8M en la referencia ArchConv-400M); conviene revisar `meta.json` antes de dimensionar infraestructura.
- Licencia Apache-2.0: permite uso comercial, pero no se aportan garantías ni documentación de seguridad.
- Sin descargas ni validaciones externas (0 descargas, 0 likes, repo creado y actualizado el mismo día): código y configuración no están contrastados por terceros.
- La reanudación exige reproducir exactamente el stream de tokens y verificar `sha256sums.json`; cualquier desviación invalida la continuidad del entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/arianraje/kafka-205m-loop-300b
- Run de entrenamiento en W&B: https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-loop-fork300B-to-320B-ramp5B
- Proyecto W&B: `araje/Kafka_Pretraining`
- Tokenizador base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
