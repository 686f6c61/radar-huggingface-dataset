# Hooshaai/qwen-2.5-0.5b-token-compressed-attention-wikitext2

## Resumen

El modelo `Hooshaai/qwen-2.5-0.5b-token-compressed-attention-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que se ha sustituido quirúrgicamente el mecanismo de atención de una parte de las capas del decoder por una implementación de atención subcuadrática denominada `token_compressed_attention`, perteneciente al registro `ATTENTION_REGISTRY` del proyecto NeuralOps. El autor, Hooshaai (Mohammad Taha Majlesi), lo publica como parte del "Qwen Attention Zoo", un conjunto de experimentos de cirugía de atención sobre modelos Qwen.

La motivación es doble: por un lado, explorar alternativas de atención subcuadrática que reduzcan el coste computacional del mecanismo de atención en secuencias largas; por otro, medir hasta qué punto es posible recuperar la calidad del modelo original tras reemplazar bloques de atención mediante destilación de conocimiento en dos etapas. El modelo se entrena y evalúa sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`) y reporta una perplejidad de validación de 36,81, frente a 235,49 antes de la destilación.

Es relevante ahora porque documenta de forma transparente el procedimiento de cirugía y destilación, con telemetría detallada (pasos, tiempos, VRAM pico), lo que permite reproducir la metodología y compararla con otras variantes de atención del mismo zoo. No obstante, es un experimento de investigación: su licencia MIT y su tamaño reducido (0,5B) lo hacen accesible, pero no está pensado como modelo de producción generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con cirugía de atención híbrida `hybrid_3_1` |
| Parámetros totales | 0,5B (heredados de Qwen2.5-0.5B; no se reporta recuento exacto del checkpoint) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa `seq_len=512`; el contexto nativo de Qwen2.5-0.5B es de 32 768 tokens) |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 163,48 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer decoder-only con 24 capas, 14 cabezas de query, 2 cabezas KV (GQA), `head_dim=64` y `hidden_size=896`. Sobre esta base se aplica una cirugía de atención con patrón `hybrid_3_1`: 18 de las 24 capas se sustituyen por `token_compressed_attention` mediante el adaptador `QwenAttentionAdapter`, mientras que 6 capas mantienen atención cuadrática completa en los índices `[3, 7, 11, 15, 19, 23]`. El adaptador gestiona la expansión 7x de cabezas KV cuando es necesario y respeta el contrato de `o_proj` único.

El módulo `TokenCompressedAttention` implementa compresión causal por chunks: la secuencia se divide en bloques de tamaño `chunk_size`; dentro de cada bloque se conservan los `top-k` tokens según una puntuación de importancia (`0.5 * ||x|| + learned_score(x) + 0.5 * causal_attn_score(x)`), además del token 0 y los últimos `local_window` tokens del bloque. Los chunks futuros nunca influyen en las selecciones de chunks pasados, preservando la causalidad. El módulo soporta modo causal y bidireccional, cross-attention y GQA nativo.

El entrenamiento se organiza en dos etapas de destilación de conocimiento: una etapa 1 de alineación con backbone congelado (119 pasos, 54,2 s, con `lm_head` bypassado y pérdida MSE/coseno sobre estados ocultos con peso 0,25) y una etapa 2 de destilación multi-capa (277 pasos, 125,8 s, peso 0,50). En total, 396 pasos en 180,3 s con `seq_len=512`, `grad_accum=4` y `topk=64`. La VRAM pico durante el entrenamiento fue de 15 855 MB con autocast FP16 y parámetros maestros del estudiante en FP32.

## Capacidades

- Generación de texto causal en inglés, heredada de la base Qwen2.5-0.5B.
- Razonamiento básico y generación conversacional de baja complejidad, limitada por el tamaño de 0,5B.
- Atención subcuadrática por compresión de tokens en 18 de las 24 capas, con 6 capas de atención cuadrática como anclas.
- Soporte de modo causal y bidireccional en el módulo de atención sustituido.
- Soporte nativo de GQA en el módulo de atención.
- Soporte de cross-attention en el módulo de atención.
- No se documenta soporte de tool calling, function calling ni uso como agente en la información disponible.
- No se documenta modo de razonamiento extendido (etiquetas think) ni capacidades de visión o audio.

## Casos de uso

- Investigación sobre atención subcuadrática: el modelo sirve como banco de pruebas reproducible para evaluar el impacto de sustituir atención cuadrática por compresión de tokens en un transformer pequeño, comparando perplejidad en WikiText-2 frente a la base sin modificar.
- Experimentos de destilación de conocimiento: la telemetría de las dos etapas (pasos, tiempos, VRAM, perplejidad pre y post-KD) permite reproducir y ajustar recetas de destilación sobre modelos Qwen pequeños.
- Estudio de patrones híbridos de atención: el patrón `hybrid_3_1` con anclas cuadráticas en índices concretos permite investigar cuántas capas cuadráticas son necesarias para mantener la calidad.
- Evaluación de eficiencia en secuencias largas: el mecanismo de compresión por chunks con `top-k` y ventana local está diseñado para reducir el coste de atención; puede usarse para medir latencia y memoria frente a la base en contextos controlados.
- Prototipado de pipelines de inferencia con NeuralOps: la API `load_surgeried_model` permite cargar el checkpoint quirúrgico en una línea, útil para integrar variantes de atención en un framework de experimentación.
- Docencia y formación en técnicas de cirugía de modelos: el repositorio documenta el adaptador, el contrato de proyecciones y el flujo de carga, lo que lo convierte en material didáctico sobre modificación de arquitecturas preentrenadas.
- Generación de texto en inglés de baja exigencia: para tareas de completado o generación breve en inglés donde el tamaño de 0,5B sea suficiente, el checkpoint puede ejecutarse en hardware modesto.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Notas |
|---|---|---|---|
| WikiText-2 (`wikitext-2-raw-v1`, validation) | Perplejidad | 36,81 | Resultado final tras destilación; `verified: false` |
| WikiText-2 (baseline post-cirugía, Stage 0) | Perplejidad | 235,49 | Línea base zero-shot tras la cirugía |
| Delta de perplejidad | Perplejidad | -198,67 | Recuperación tras las dos etapas de KD |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del checkpoint (163,48 MB en safetensors de atención) y la base de 0,5B, la inferencia en FP16 requiere del orden de 1-2 GB de VRAM, aunque no se reporta una cifra oficial.
- VRAM de entrenamiento reportada: 15 855 MB pico con autocast FP16 y parámetros maestros en FP32.
- GPU recomendadas: no se especifican modelos concretos; la VRAM de entrenamiento (≈16 GB) sugiere GPUs de gama alta de consumo o profesionales con al menos 16 GB.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con 8 GB o más para inferencia, aunque no se confirma en la documentación.
- Opciones de despliegue: carga vía `neuralops.hub.load_surgeried_model` o mediante `transformers` con `apply_qwen_attention_surgery` y carga de `attention_weights.safetensors`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-token-compressed-attention-wikitext2 | 0,5B | no disponible (entrenado con 512) | 36,81 | MIT | Hugging Face |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | 32 768 | no disponible en la información | Apache 2.0 (según la base) | Hugging Face |
| Otras variantes del NeuralOps Qwen Attention Zoo | no disponible | no disponible | no disponible | MIT (según el proyecto) | Hugging Face / GitHub |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El resultado de perplejidad está marcado como `verified: false`: es un dato declarado por el autor, no verificado de forma independiente.
- El modelo solo declara soporte de inglés; no hay evidencia de capacidades multilingües.
- La longitud de contexto efectiva no está documentada; el entrenamiento se realizó con `seq_len=512`, por lo que el rendimiento en contextos largos no está garantizado pese al contexto nativo de la base.
- Es un experimento de investigación: no se documentan evaluaciones en tareas downstream (razonamiento, código, matemáticas) ni comparativas con la base sin cirugía.
- La carga requiere código específico de NeuralOps (`apply_qwen_attention_surgery`, `load_surgeried_model`) y no es directamente compatible con pipelines estándar de `transformers` sin ese paso.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento; no debe asumirse.
- Riesgo de alucinación y sesgos heredados de Qwen2.5-0.5B, agravados potencialmente por la pérdida de calidad tras la cirugía si la destilación no recupera completamente el comportamiento original.
- La licencia MIT del checkpoint no exime de las obligaciones de la licencia de la base Qwen2.5-0.5B; conviene revisar ambas antes de uso comercial.
- El repositorio contiene solo pesos de atención (`attention_weights.safetensors`), no un checkpoint completo autónomo; es necesario descargar la base Qwen2.5-0.5B por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-token-compressed-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
