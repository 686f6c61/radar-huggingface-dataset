# arianraje/kafka-archconv-400m-loop-300b

## Resumen

`arianraje/kafka-archconv-400m-loop-300b` es un paquete de checkpoints para reanudar y ramificar el entrenamiento del modelo ArchConv-400M, un transformer con bucle (looped transformer) de 24 capas organizadas en tres bloques de 8 y 446,8 millones de parametros totales (396,5 millones sin contar embeddings). Ha sido desarrollado por el usuario arianraje como parte del proyecto Kafka, dentro de un preentrenamiento a gran escala sobre Dolma-3 que en esta fase cubre el tramo de 300.000 a 320.000 millones de tokens. El repositorio no contiene una ficha de modelo de inferencia al uso, sino el estado completo de entrenamiento y puntos de control intermedios para clusters distribuidos. Su relevancia actual radica en la arquitectura: un modelo compacto de ~447M con GQA de cabezas anchas, Peri-LN, QK-Norm compartida por cabeza y RoPE con theta 500k, entrenado con un plan de tasa de aprendizaje WSD y un scheduler de bucle efectivo (`s_eff` = 2684,36). Los puntos de control incluyen pesos BF16 en safetensors para evaluacion y estados FP32 con momentos de AdamW para reanudar sin perdida de estado. La licencia es Apache-2.0 y el repo ocupa 1,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer), 24 capas en tres bloques de 8 (8+8+8), `d=1024`, GQA ancha 16Q/8KV con `head_dim=128`, SwiGLU de dimension intermedia 3328, Peri-LN y QK-Norm compartida por cabeza, RoPE `theta=500000` |
| Parametros totales | 446.798.848 (446,8M) |
| Parametros activos | 396.467.200 sin contar embeddings (396,5M) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en BF16 y FP32; no se documentan formatos GGUF/INT8/INT4) |
| Idiomas soportados | No disponibles (el tokenizador proviene de SmolLM2-360B con vocabulario de 49.152 entradas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` (BF16) y `full_state.pt` (FP32 con momentos AdamW), mas `config.json` y `meta.json` |

## Arquitectura y entrenamiento

Elモデlo es un transformer con bucle: las 24 capas se organizan en tres bloques YAML de 8 capas cada uno, de modo que una misma pila puede recorrerse varias veces durante el forward. La dimension del modelo es 1024, con atencion GQA de 16 cabezas de consulta y 8 de clave-valor, head dimension 128 y norma de QK compartida por cabeza. La normalizacion es Peri-LN (LayerNorm aplicada tanto antes como despues de la subcapa) y la capa de alimentacion es SwiGLU con expansion hasta 3328. Se aplica RoPE con theta 500.000 y se usa ampliamente el criterio de tying: el vocabulario del tokenizador de SmolLM2-360M (`eos_token_id=0`, 49.152 tokens) se reutiliza directamente. El conteo de parametros coincide con 50.331.648 embeddings y 396.467.200 parametros no embedding.

El entrenamiento usa un plan WSD (warmup-stable-decay) con pico de learning rate 0,002, batch global de 1.048.576 tokens y un regimen `loop_enabled=true`. Este repositorio corresponde al tramo 300B–320B del run `archconv-400m-loop-fork300B-to-320B-ramp5B`, con `s_eff=2684,36` y un mapa de shards estratificado de Dolma-3 (`manifest_dolma3_6t.json`) para reproducir el flujo de tokens de manera determinista. Los checkpoints incluyen estado completo de reanudacion (FP32 master weights, momentos AdamW, `step` global exacto, tokens vistos y estados RNG por rango) para poder continuar en otro cluster, y puntos de control intermedios BF16 (`weights_<tokens>M`) para evaluacion. El repositorio tambien documenta la operacion `Kafka_Mitosis`, un procedimiento de cirugia de GQA para ramificar el modelo desde un checkpoint dado, y el uso de `fork_from_ckpt` o `checkpoints/rolling_latest` como punto de reanudacion.

No hay informacion sobre datos de instruccion (SFT, RLHF, DPO) ni sobre composicion exacta del corpus mas alla de la mencion a Dolma-3 y al manifiesto de shards de 6T.

## Capacidades

- Generacion de texto autoregresiva en el checkpoint BF16 (`model.safetensors` mas `config.json`).
- Motor de evaluacion reproducible: `metrics.jsonl` registra metrica a nivel de paso y BPB por dominio en validacion.
- Reanudacion y ramificacion de entrenamiento: carga de `full_state.pt` con momentos y RNG exactos, y bifurcacion con `fork_from_ckpt`.
- Cirugia arquitectonica de GQA mediante `Kafka_Mitosis` para experimentos de modulacion de cabezas.
- Preentrenamiento continuado sobre el manifiesto determinista de Dolma-3 con scheduler WSD.
- Modo de bucle activado (`loop_enabled=true`): la pila de 24 capas puede ejecutarse iterativamente con `s_eff` configurable.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo "thinking". El modelo no es un modelo de chat; es un modelo base de preentrenamiento.

## Casos de uso

- Investigacion sobre looped transformers: usar este checkpoint como punto de partida para comparar recuentos de iteraciones de bucle (2x, 3x) con la misma asignacion de parametros y medir el BPB en validacion sin reentrenar desde cero.
- Reanudacion de preentrenamientos a gran escala en otro cluster: copiar `full_<tokens>M/`, verificar `sha256sums.json` y lanzar `torchrun --nproc_per_node=4 -m kafka_looped.train.trainer --config <yaml>` con `fork_from_ckpt` o `rolling_latest`, conservando exactamente los momentos de AdamW y RNG por rango.
- Estudio de estabilidad del plan WSD: el tramo 300B–320B cubre la transicion desde meseta hacia descenso, por lo que se puede reutilizar para calibrar el decaimiento de LR o el ramp de 5B que da nombre al run.
- Reproduccion de token streams: el manifiesto `manifest_dolma3_6t.json` y el script `python -m kafka_looped.data.prepare_dolma3` permiten regenerar exactamente la secuencia de tokens para auditoria de contaminacion o comparaciones controladas entre ramas.
- Experimentos de cirugia GQA: la operacion `Kafka_Mitosis` permite mutar cabezas y evaluar el efecto en BPB por dominio, un caso util para investigacion sobre asignacion de cabezas en modelos pequeños.
- Evaluacion de referencia para modelos compactos (~400–450M): al haber entrenado 320B tokens, sirve como linea base de "modelo pequeño con mucho entrenamiento" frente a SmolLM2-360M o Pythia-410M en tareas de lenguaje generales.
- Generacion de texto en produccion: el checkpoint BF16 puede cargarse como modelo HuggingFace transformers (con el tokenizador de SmolLM2) para prototipos de inferencia local, siempre que se respete la licencia Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es que `metrics.jsonl` contiene BPB por dominio y por paso, pero los valores concretos no aparecen en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,9 GB con pesos BF16 (446,8M parametros a 2 bytes por parametro) mas overhead de atencion (no se publica el contexto maximo, por lo que la memoria KV no puede estimarse con precision). Con cuantizacion a 8 bits cabe en ~0,5 GB y en 4 bits en ~0,25 GB, pero esos formatos no estan documentados.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM para inferencia BF16 (RTX 3050 8GB, RTX 4060, A10, L4, T4). Para entrenamiento continuado con `torchrun --nproc_per_node=4` se indica un setup de 4 rangos (el tipo de GPU no se especifica).
- Cabe en GPU de consumo: si, una RTX 4060, RTX 3060 o incluso una RTX 3050 con 8 GB de VRAM carga los pesos BF16 con holgura; la VRAM de la cache KV depende del contexto, que no se documenta.
- Opciones de despliegue: carga directa con HuggingFace `transformers` usando `model.safetensors` y `config.json`; para reanudar entrenamiento, `torchrun` con el paquete `kafka_looped`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles. No se publican numeros de tokens/segundo ni de latencia de generacion.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `arianraje/kafka-archconv-400m-loop-300b` | 446,8M (396,5M sin embeddings) | No disponible | Apache-2.0 | Looped transformer, 320B tokens vistos en Dolma-3, checkpoint de reanudacion |
| `HuggingFaceTB/SmolLM2-360M` | ~362M | No disponible | Apache-2.0 | Candidato natural a comparacion; comparte tokenizador de 49.152 entradas |
| `EleutherAI/pythia-410m` | ~405M | 2.048 tokens | Apache-2.0 | Linea base historica de preentrenamiento a escala 410M |
| `Qwen/Qwen2.5-0.5B` | ~495M | 32.768 tokens | Apache-2.0 | Modelo pequeno con contexto extendido y datos multilingues |

La comparativa de rendimiento no esta disponible porque no se publican resultados de benchmarks ni de BPB por dominio en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat ni ha pasado por instruccion, RLHF ni DPO; las respuestas seran continuaciones de preentrenamiento y pueden no seguir instrucciones.
- No se documenta la longitud de contexto de entrenamiento ni el maximo soportado; usarlo con secuencias largas sin verificar puede degradar la calidad.
- Sesgos conocidos: no disponibles. Dado que se entrena con Dolma-3, es esperable que herede los sesgos del corpus comun de preentrenamiento.
- Riesgo de alucinacion no medido: el repositorio no publica evaluaciones de factualidad ni de toxicidad.
- El repositorio esta orientado a reanudacion de entrenamiento, no a inferencia de produccion: incluye archivos de 1,8 GB con estados FP32 y momentos AdamW que no son necesarios para servir el modelo, y requiere reimplementar la arquitectura `loop` con el paquete `kafka_looped` para que `config.json` sea parseable por `transformers`.
- El manifiesto de Dolma-3 y el script `kafka_looped` no se distribuyen como paquetes publicos; la reproducibilidad completa depende de acceso al codigo del autor.
- Los checkpoints se distribuyen en FP32 y BF16; no hay cuantizaciones publicadas, por lo que no se puede garantizar comportamiento de formatos GGUF/INT4.
- Estado del repositorio: cero descargas y cero likes en el momento de la consulta, y ultimo commit el 2026-12-31; no hay ecosistema de usuarios ni soporte comunitario.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificaciones, con atribucion y aviso de licencia; no se imponen clausulas extra por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-archconv-400m-loop-300b
- Run de entrenamiento (WandB): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/archconv-400m-loop-fork300B-to-320B-ramp5B
- Tokenizador base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Paper de referencia (Dolma-3): https://huggingface.co/datasets/allenai/dolma3
- Otro material: no disponible en la informacion proporcionada.
