# Hooshaai/qwen-2.5-0.5b-rala-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-rala-attention-wikitext2` es un checkpoint experimental publicado por Hooshaai (Mohammad Taha Majlesi / Hoosha AI) en el que los bloques de atencion del decodificador de `Qwen/Qwen2.5-0.5B` se sustituyen quirurgicamente por `RALALinearAttention` (Rank-Augmented Linear Attention), un operador de atencion lineal subcuadratica del registro `ATTENTION_REGISTRY` del proyecto NeuralOps. El modelo base tiene 0,5 mil millones de parametros y una ventana de contexto nativa de 32 768 tokens; el checkpoint resultante se ha entrenado mediante destilacion de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`).

El interes de la ficha es metodologico mas que de rendimiento: documenta un patron de cirugia hibrida `hybrid_3_1` en el que 18 de las 24 capas usan atencion lineal RALA y 6 capas conservan atencion cuadratica completa como anclas (indices 3, 7, 11, 15, 19 y 23). El resultado publicado es una perplejidad de validacion de 121 980 150,39 en WikiText-2, identica a la linea base previa a la destilacion, lo que indica que el proceso de recuperacion no ha convergido. Se trata, por tanto, de un artefacto de investigacion reproducible, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atencion hibrida: 18/24 capas con `RALALinearAttention` y 6/24 capas con atencion cuadratica completa |
| Parametros totales | 0,5 mil millones (heredados de `Qwen/Qwen2.5-0.5B`; `hidden_size=896`, 14 cabezas de consulta, 2 cabezas KV, `head_dim=64`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens en el modelo base; el entrenamiento de destilacion se realizo con `seq_len=512` |
| Tipos de cuantizacion | No disponible (el repo solo publica pesos en safetensors de 124,39 MB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (124,39 MB), `config.json` (2,2 KB), `tokenizer.json` (10,89 MB), `training_metrics.json` (370 B); requiere aplicar la cirugia de atencion sobre el modelo base |

## Arquitectura y entrenamiento

El checkpoint no contiene un modelo completo: contiene unicamente los pesos de atencion trasplantados. El procedimiento, implementado en `QwenAttentionAdapter` dentro de NeuralOps, mapea las proyecciones de `Qwen2Attention` (14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) con una expansion automatica de 7x de las cabezas KV cuando es necesario y aplica un contrato de bypass de `o_proj` unico. El patron `hybrid_3_1` intercala tres capas RALA por cada capa de atencion cuadratica completa, de modo que las capas 3, 7, 11, 15, 19 y 23 actuan como anclas de atencion exacta. `RALALinearAttention` soporta causalidad autoregresiva, bidireccionalidad y atencion cruzada, pero no soporta GQA nativo ni RoPE de forma nativa (`supports_gqa: No`, `supports_rope: N/A`).

El entrenamiento consistio en destilacion de conocimiento en dos etapas sobre `wikitext-2-raw-v1`: una etapa 1 de alineacion con backbone congelado (4 pasos, 55,1 s, `lm_head` en bypass, MSE y coseno por capa con peso 0,25) y una etapa 2 de destilacion de representaciones multicapa (9 pasos, 128,1 s, MSE y coseno con peso 0,50). En total, 13 pasos de optimizacion en 183,8 s con `seq_len=512`, `grad_accum=4` y `topk=64`. El pico de VRAM fue de 21 553 MB en autocast FP16 con parametros maestros del estudiante en FP32. La perplejidad causal de la etapa 0 (linea base cero-shot tras la cirugia) fue de 121 980 150,39 y la perplejidad final tras la destilacion fue exactamente la misma, con un delta de +0,00: no hubo recuperacion medible.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada de la arquitectura Qwen2.5-0.5B.
- Atencion lineal subcuadratica en 18 de las 24 capas, con soporte causal, bidireccional y de atencion cruzada a nivel de modulo.
- Atencion cuadratica completa preservada en 6 capas ancla, lo que mantiene la conectividad global del modelo.
- Soporte de tool calling y function calling: no disponible (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: limitadas al ingles segun la metadata del modelo.
- Modo de razonamiento o thinking: no disponible.
- Vision y audio: no disponibles.
- Estado real de generacion: la perplejidad de 1,2e8 indica que la salida de texto no es coherente en la practica; las capacidades anteriores son las del modelo base, no las verificadas en este checkpoint.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint sirve como referencia reproducible para estudiar el impacto de sustituir atencion cuadratica por atencion lineal RALA en un transformer pequeno, comparando la perplejidad antes y despues de la cirugia en WikiText-2.
- Validacion de pipelines de cirugia de atencion: `apply_qwen_attention_surgery` y el patron `hybrid_3_1` pueden probarse sobre Qwen2.5-0.5B para verificar que el adaptador de proyecciones (expansion 7x de cabezas KV, contrato de `o_proj` unico) carga y ejecuta sin errores.
- Benchmarking de operadores de atencion: el modulo `RALALinearAttention` puede aislarse para medir latencia y memoria frente a atencion cuadratica en secuencias de 512 a 32 768 tokens, aunque el modelo resultante no genere texto util.
- Docencia y divulgacion tecnica: ilustra de forma concreta que es una cirugia de atencion hibrida y por que la destilacion de conocimiento necesita mas de 13 pasos para recuperar perplejidad en un modelo de 0,5B.
- Pruebas de infraestructura de carga: el repo permite validar el flujo `hf_hub_download` + `load_file` + `load_state_dict(strict=False)` y la API `neuralops.hub.load_surgeried_model` en un entorno de desarrollo.
- Reproduccion de experimentos: los artefactos (`training_metrics.json`, configuracion de las dos etapas de KD) permiten replicar el experimento con mas pasos o mayor `seq_len` para comprobar si la perplejidad se recupera.
- No es adecuado para atencion al cliente, generacion de codigo, agentes ni ninguna tarea de produccion: la perplejidad de validacion de 121 980 150,39 descarta cualquier uso generativo real.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Causal Language Modeling | `Salesforce/wikitext` (`wikitext-2-raw-v1`, split validation) | Perplexity | 121 980 150,39 | No |

Telemetria de destilacion declarada por el autor:

| Metrica / etapa | Valor | Notas |
|---|---:|---|
| Perplejidad causal pre-KD (etapa 0) | 121 980 150,39 | Linea base cero-shot tras la cirugia |
| Perplejidad causal post-KD | 121 980 150,39 | Perplejidad final de validacion |
| Delta de perplejidad | +0,00 | Sin recuperacion |
| Etapa 1 (alineacion con backbone congelado) | 4 pasos (55,1 s) | `lm_head` en bypass; MSE y coseno por capa (0,25) |
| Etapa 2 (KD de representaciones multicapa) | 9 pasos (128,1 s) | MSE y coseno por capa (0,50) |
| Pasos y tiempo totales | 13 pasos / 183,8 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| Pico de VRAM en GPU | 21 553 MB | Autocast FP16 con parametros maestros FP32 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de ninguna otra tarea estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 para los 0,5B parametros del modelo base, mas el overhead de activaciones; el repo solo ocupa 0,1 GB porque contiene unicamente los pesos de atencion (124,39 MB).
- VRAM para el entrenamiento de destilacion: 21 553 MB de pico segun el autor, con autocast FP16 y parametros maestros en FP32; encaja en una GPU de 24 GB como la RTX 4090 o la A10G.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas para inferencia del modelo base; para reproducir la destilacion, RTX 4090, A10G, L4 (24 GB) o superiores (A100, H100).
- Cabe en GPU consumer: si, en tarjetas desde 4 GB para inferencia; el cuello de botella es la carga del modelo base y la aplicacion de la cirugia, no el checkpoint.
- Opciones de despliegue: la model card solo documenta la carga mediante `transformers` + `safetensors` con `apply_qwen_attention_surgery`, y la API `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la atencion lineal personalizada probablemente requiera kernels propios no incluidos en esos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-rala-attention-wikitext2` | 0,5B | 32 768 (base) | 121 980 150,39 (declarada) | MIT | Hugging Face, 76 descargas |
| `Qwen/Qwen2.5-0.5B` | 0,5B | 32 768 | No disponible en la informacion | Apache 2.0 (modelo base) | Hugging Face |
| `Qwen/Qwen2.5-0.5B-Instruct` | 0,5B | 32 768 | No disponible en la informacion | Apache 2.0 | Hugging Face |

El checkpoint de Hooshaai no es comparable en rendimiento con el modelo base ni con la variante Instruct: la perplejidad declarada es ocho ordenes de magnitud superior a lo esperable en un modelo de 0,5B funcional, y el entrenamiento de destilacion no produjo mejora medible. La comparativa relevante es metodologica (cirugia de atencion y destilacion), no de calidad de generacion.

## Limitaciones y advertencias

- Perplejidad de validacion de 121 980 150,39 en WikiText-2: el modelo no genera texto coherente y no debe usarse en produccion.
- El delta de perplejidad tras la destilacion es +0,00, lo que indica que las 13 iteraciones de KD no recuperaron la calidad del modelo base; el checkpoint es un artefacto de investigacion en estado fallido.
- El checkpoint contiene solo pesos de atencion: no es autocontenido y requiere descargar `Qwen/Qwen2.5-0.5B` y aplicar `apply_qwen_attention_surgery` antes de cargar `attention_weights.safetensors` con `strict=False`.
- El snippet de la model card referencia `tahamajs/qwen-2.5-0.5b-rala-attention-wikitext2` mientras que el ID del repo es `Hooshaai/qwen-2.5-0.5b-rala-attention-wikitext2`; hay que ajustar el `repo_id` al ID real.
- `RALALinearAttention` no soporta GQA nativo ni RoPE nativo, por lo que la expansion 7x de cabezas KV y el manejo posicional son responsabilidad del adaptador; cualquier incompatibilidad del adaptador afecta a la correccion del modelo.
- Idioma limitado al ingles segun la metadata; no hay evaluacion multilingue.
- Licencia MIT para el checkpoint, pero el modelo base `Qwen/Qwen2.5-0.5B` tiene su propia licencia (Apache 2.0) que debe respetarse al redistribuir el modelo completo.
- Riesgo de alucinacion: no evaluado, pero irrelevante dado que la generacion no es funcional.
- Sin soporte documentado en motores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI); el despliegue requiere el codigo de NeuralOps.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan evaluar capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-rala-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados de benchmarks: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/wikitext
