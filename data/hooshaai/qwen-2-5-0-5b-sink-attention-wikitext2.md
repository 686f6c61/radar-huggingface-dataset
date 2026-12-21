# Hooshaai/qwen-2.5-0.5b-sink-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-sink-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (Hoosha AI, con Mohammad Taha Majlesi como responsable) ha sustituido quirurgicamente los bloques de atencion del decoder por el modulo `sink_attention` del registro `ATTENTION_REGISTRY` de NeuralOps, una implementacion de atencion al estilo StreamingLLM con tokens sumidero y cache KV rodante. El modelo resultante se ha destilado sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`) en dos etapas, partiendo de una perplejidad post-cirugia de 618,03 y alcanzando 49,65 en validacion.

El interes no esta en la calidad conversacional del modelo —el checkpoint solo contiene pesos de atencion, no pesos completos del LM— sino en servir como banco de pruebas reproducible para investigar atencion subcuadratica y tecnicas de recuperacion tras cirugia arquitectonica. La topologia `hybrid_3_1` intercala 18 capas con `sink_attention` y conserva 6 capas de atencion cuadratica completa como anclas, lo que permite comparar el impacto de la ventana deslizante frente a la atencion densa clasica.

Con 0,5B parametros, licencia MIT y un artefacto de pesos de 161,50 MB, es un modelo ligero, pensado para investigacion y validacion de ideas, no para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2 con atencion hibrida: 18/24 capas `sink_attention` (StreamingLLM con tokens sumidero y cache KV rodante) y 6/24 capas de atencion cuadratica completa en los indices [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0,5B (heredados de Qwen2.5-0.5B; el repo solo publica pesos de atencion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modulo usa `window_size` y `num_sink_tokens` como parametros de configuracion, pero no se declaran valores |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente FP16/BF16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 161,50 MB) |
| Libreria | neuralops |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (14 cabezas de query, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) y aplica una cirugia de atencion mediante `QwenAttentionAdapter`, que expande las cabezas KV 7x donde es necesario y respeta el contrato de `o_proj` unico. El patron `hybrid_3_1` reemplaza 18 de las 24 capas por `SinkAttention`, que usa la secuencia completa de `hidden_states` para las queries y acumula K/V en una cache que se poda a `[primeros num_sink_tokens] ++ [ultimos window_size - num_sink_tokens]`, conservando las posiciones absolutas para la mascara causal. El modulo soporta atencion causal y bidireccional, cross-attention, GQA nativo y RoPE.

El entrenamiento es una destilacion de conocimiento en dos etapas sobre WikiText-2. La etapa 0 (baseline post-cirugia, sin entrenar) da una perplejidad de 618,03. La etapa 1 (alineacion con backbone congelado, 163 pasos, 54,3 s) omite `lm_head` y optimiza MSE y coseno capa a capa con peso 0,25. La etapa 2 (destilacion de representaciones multicapa, 376 pasos, 125,8 s) repite el esquema con peso 0,50. En total, 539 pasos en 180,3 s con `seq_len=512`, `grad_accum=4` y `topk=64`, alcanzando una perplejidad final de 49,65 (delta de -568,39). El pico de VRAM durante el entrenamiento fue de 11.490 MB en FP16 autocast con parametros maestros en FP32.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del decoder Qwen2.5-0.5B.
- Soporte de atencion causal y bidireccional (util para tareas de encoder o modelos de recuperacion).
- Cross-attention nativa, GQA y RoPE, lo que permite integrar el modulo en arquitecturas encoder-decoder o de recuperacion.
- Ventana de contexto efectiva controlada por `window_size` y `num_sink_tokens`, con cache KV acotada.
- No incluye `lm_head` ni pesos de embedding en el repo: requiere cargar el modelo base y aplicar la cirugia antes de inferir.
- No dispone de tool calling, modo thinking, vision, audio ni capacidades de agente declaradas.
- Multilingue: no; solo ingles segun la model card.

## Casos de uso

- Investigacion en atencion subcuadratica: banco de pruebas reproducible para medir el coste de reemplazar atencion densa por `sink_attention` en un modelo de 0,5B, comparando perplejidad antes y despues de la destilacion.
- Validacion de tecnicas de recuperacion post-cirugia: cuantificar cuanto se recupera con destilacion de representaciones en dos etapas (de 618,03 a 49,65) y extrapolar el esquema a modelos mayores.
- Experimentos de StreamingLLM y cache KV acotada: evaluar el efecto de `num_sink_tokens` y `window_size` en la estabilidad de la generacion con contextos largos.
- Prototipado de modulos de atencion en NeuralOps: usar el checkpoint como referencia para integrar `sink_attention` en nuevos modelos mediante `load_surgeried_model`.
- Docencia y reproducibilidad: ejemplo didactico de cirugia arquitectonica sobre un LM pequeno con metricas y telemetria publicadas.
- Benchmarking de eficiencia: comparar latencia y memoria de la atencion hibrida 3:1 frente a la cuadratica completa en un mismo backbone.

## Benchmarks y rendimiento

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| qwen-2.5-0.5b-sink-attention-wikitext2 | wikitext-2-raw-v1 (validacion) | Perplejidad | 49,65 |
| Baseline post-cirugia (etapa 0) | wikitext-2-raw-v1 (validacion) | Perplejidad | 618,03 |

Los datos anteriores son los declarados por el autor en el model-index; no se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. La metrica de perplejidad figura como no verificada (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B ocupa aproximadamente 1 GB en FP16; con pesos de atencion adicionales, el consumo sera ligeramente superior (no disponible dato exacto).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es suficiente; tambien A100/H100 si se busca throughput.
- Cabe en GPU consumer: si, sin problemas, incluso en GPUs con 4-6 GB de VRAM.
- Opciones de despliegue: el checkpoint no es un LM completo; requiere cargar `Qwen/Qwen2.5-0.5B` con Transformers, aplicar `apply_qwen_attention_surgery` y cargar `attention_weights.safetensors`. Tambien existe la API `neuralops.hub.load_surgeried_model`. No hay conversion a GGUF ni soporte declarado de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El entrenamiento consumio 11.490 MB de VRAM en FP16 con `seq_len=512`, lo que da una idea del coste de un paso, pero no hay mediciones de inferencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-sink-attention-wikitext2 | 0,5B | no disponible | 49,65 (validacion) | MIT | Hugging Face (solo pesos de atencion) |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | 32.768 tokens (segun Qwen) | no disponible | Apache 2.0 | Hugging Face (pesos completos) |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens (segun Qwen) | no disponible | Apache 2.0 | Hugging Face (pesos completos) |

La comparativa es limitada: el modelo publicado es un experimento de atencion, no un LM desplegable, por lo que la comparacion directa con el Qwen2.5-0.5B original solo es valida en terminos de arquitectura y perplejidad en WikiText-2.

## Limitaciones y advertencias

- El repositorio solo contiene `attention_weights.safetensors` (161,50 MB); no incluye `lm_head`, embeddings ni pesos completos del modelo, por lo que no se puede usar con `AutoModelForCausalLM.from_pretrained` directamente sin aplicar la cirugia.
- La perplejidad de 49,65 no esta verificada (`verified: false`) y procede unicamente del autor; no hay evaluacion independiente.
- Entrenado exclusivamente sobre WikiText-2 en ingles: el dominio y el idioma estan muy acotados, con riesgo alto de alucinacion fuera de ese registro.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- No dispone de tool calling, agentes, vision ni modo thinking.
- La licencia MIT permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene licencia Apache 2.0, que debe respetarse igualmente.
- El autor indica que el modulo `sink_attention` usa una cache KV acotada; el comportamiento con contextos muy largos depende de `window_size` y `num_sink_tokens`, cuyos valores no se publican en la model card.
- No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni mediciones de latencia o throughput.
- El campo `library_name: neuralops` y la dependencia de `scripts.benchmarks.qwen_zoo_train_mix` implican que la reproducibilidad depende del repositorio NeuralOps del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-sink-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
