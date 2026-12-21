# Hooshaai/qwen-2.5-0.5b-spectraformer-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-spectraformer-attention-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirurgicamente los bloques de atencion del decodificador por el modulo `spectraformer_attention`, una atencion de tiempo lineal exacta mediante kernelizacion con caracteristicas aleatorias, perteneciente al registro `ATTENTION_REGISTRY` del proyecto NeuralOps. Lo publica la organizacion Hoosha AI (autor: Mohammad Taha Majlesi) y se distribuye con licencia MIT.

El modelo resuelve un problema de investigacion: validar si una atencion subcuadratica puede injertarse en un transformer preentrenado (Qwen2.5-0.5B) y recuperar calidad tras una distillation en dos etapas sobre WikiText-2. Tras la cirugia, la perplejidad causal en validacion se dispara a 21824.58; tras 405 pasos de destilacion (180.3 s), baja a 261.94. Es relevante ahora porque documenta de forma reproducible el coste de recuperacion de una atencion lineal en un modelo de 0.5B y proporciona unicamente los pesos de atencion modificados (124.03 MB en `attention_weights.safetensors`), no un checkpoint completo.

El modelo base Qwen2.5-0.5B tiene 0.49B parametros, contexto nativo de 32768 tokens y arquitectura transformer causal con GQA (14 cabezas de query, 2 de KV, `head_dim=64`, `hidden_size=896`). Este derivado hereda esa arquitectura salvo en las capas sustituidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con atencion hibrida 3:1 (`hybrid_3_1`): 18/24 capas con `spectraformer_attention` y 6/24 capas con atencion cuadratica completa en indices `[3, 7, 11, 15, 19, 23]` |
| Parametros totales | 0.49B (heredados de Qwen/Qwen2.5-0.5B; el repo solo contiene pesos de atencion de 124.03 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-0.5B soporta 32768 tokens |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors FP16/FP32 segun el script de carga) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 124.03 MB) + `config.json` (2.2 KB) + `tokenizer.json` (10.89 MB) + `training_metrics.json` (380 B) |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-0.5B: transformer causal con 24 capas, `hidden_size=896`, 14 cabezas de query y 2 cabezas KV (GQA), `head_dim=64`. La cirugia aplica el patron `hybrid_3_1`: 18 de las 24 capas se transplantan con `spectraformer_attention` mediante el `QwenAttentionAdapter`, que expande las cabezas KV 7x cuando es necesario (14:2 -> expansion) y aplica el contrato Single-`o_proj`. Se conservan 6 capas de atencion cuadratica completa como anclas en los indices `[3, 7, 11, 15, 19, 23]`, de modo que el modelo alterna 3 capas lineales por cada capa cuadratica.

`SpectraformerAttention` implementa atencion lineal exacta mediante kernelizacion con caracteristicas aleatorias. Segun la tabla de capacidades del modulo, soporta atencion causal, bidireccional y cross-attention, pero no soporta GQA nativo (`supports_gqa: No`) ni RoPE (`supports_rope: N/A`), y es un operador de atencion personalizado (`is_custom_attention: Yes`).

El entrenamiento es una destilacion de conocimiento en dos etapas sobre `Salesforce/wikitext` (`wikitext-2-raw-v1`):

- Etapa 0 (post-cirugia, zero-shot): perplejidad causal de 21824.58.
- Etapa 1 (alineacion con backbone congelado): 123 pasos, 54.3 s, `lm_head` eludido, MSE de estados ocultos por capa + coseno con peso 0.25.
- Etapa 2 (KD de representacion multicapa): 282 pasos, 125.7 s, MSE por capa + coseno con peso 0.50.
- Total: 405 pasos, 180.3 s, `seq_len=512`, `grad_accum=4`, `topk=64`, VRAM pico 16513 MB con autocast FP16 y parametros maestros del estudiante en FP32.

Perplejidad final en validacion: 261.94 (delta de -21562.64 respecto a la etapa 0).

## Capacidades

- Generacion de texto causal autorregresiva en ingles.
- Atencion causal, bidireccional y cross-attention a nivel de modulo `spectraformer_attention`.
- Atencion subcuadratica lineal en 18 de las 24 capas, con 6 capas cuadraticas de anclaje.
- Hereda del modelo base Qwen2.5-0.5B las capacidades de chat conversacional, aunque el checkpoint publicado solo contiene pesos de atencion y requiere aplicar la cirugia sobre el modelo base para funcionar.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (herencia del base no verificada en este checkpoint).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun la etiqueta `language: en`.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion sobre atenciones subcuadraticas: el modelo sirve como banco de pruebas reproducible para medir el coste de recuperacion tras sustituir atencion cuadratica por lineal en un transformer preentrenado. La telemetria publicada (PPL 21824.58 -> 261.94 en 405 pasos) permite comparar variantes del registro `ATTENTION_REGISTRY` bajo el mismo protocolo.
- Validacion de tecnicas de cirugia de atencion: el patron `hybrid_3_1` y el `QwenAttentionAdapter` (expansion 7x de cabezas KV, contrato Single-`o_proj`) son directamente reutilizables para probar otras combinaciones de capas lineales y cuadraticas en modelos Qwen2.
- Experimentos de destilacion de conocimiento: la configuracion de dos etapas (alineacion con backbone congelado con peso coseno 0.25, luego KD multicapa con peso 0.50, 405 pasos, `seq_len=512`, `topk=64`) sirve como receta base para destilar checkpoints quirurgicos de otros tamanos.
- Benchmarking de perplejidad en WikiText-2: el valor 261.94 sobre `wikitext-2-raw-v1` (split validation) actua como referencia para comparar implementaciones de atencion lineal dentro del mismo zoo.
- Prototipado de inferencia con atencion lineal en entornos con VRAM limitada: el modulo `spectraformer_attention` reduce la complejidad de atencion de O(n^2) a O(n) en 18 de 24 capas, lo que puede interesar en despliegues de contexto largo, aunque el checkpoint publicado no esta validado para produccion.
- Docencia y divulgacion sobre atencion eficiente: el repositorio incluye scripts de carga (`load_surgeried_model`), tabla de capacidades del modulo y telemetria completa, lo que facilita explicar el impacto de sustituir atencion cuadratica por lineal en un modelo de 0.5B.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Perplejidad (Causal Language Modeling) | Salesforce/wikitext (`wikitext-2-raw-v1`) | validation | 261.94 |

Telemetria de entrenamiento publicada por el autor:

| Etapa | Valor |
|---|---|
| Pre-KD Causal PPL (Stage 0) | 21824.58 |
| Post-KD Causal PPL | 261.94 |
| Delta de perplejidad | -21562.64 |
| Stage 1 (Frozen-Backbone Alignment) | 123 pasos (54.3 s) |
| Stage 2 (Multi-Layer Representation KD) | 282 pasos (125.7 s) |
| Pasos totales / tiempo | 405 pasos / 180.3 s |
| VRAM pico | 16513 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia, el modelo base Qwen2.5-0.5B en FP16 ocupa aproximadamente 1 GB de pesos; el repo solo publica 124.03 MB de pesos de atencion, por lo que la inferencia requiere cargar el modelo base completo y aplicar la cirugia.
- VRAM pico durante el entrenamiento de destilacion: 16513 MB (autocast FP16 con parametros maestros en FP32), segun la telemetria del autor.
- GPU recomendadas: no disponible en la informacion proporcionada. El pico de entrenamiento de 16.5 GB sugiere GPU de gama profesional (A100, H100) o consumer de 24 GB (RTX 3090/4090) para reproducir el entrenamiento.
- Cabe en consumer GPU: si, para inferencia del modelo base de 0.5B en FP16 (aproximadamente 1 GB de pesos) mas overhead; el entrenamiento de destilacion a 16.5 GB requiere GPU de 24 GB o superior.
- Opciones de despliegue: el autor documenta carga mediante `neuralops.hub.load_surgeried_model` y mediante `transformers` + `apply_qwen_attention_surgery` + `load_file` de safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Atencion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-spectraformer-attention-wikitext2 | 0.49B | no disponible (base 32768) | Hibrida 3:1 (spectraformer lineal + cuadratica) | MIT | Hugging Face (solo pesos de atencion, 124.03 MB) |
| Qwen/Qwen2.5-0.5B (base) | 0.49B | 32768 | Cuadratica completa con GQA y RoPE | Apache 2.0 (segun el modelo base) | Hugging Face (checkpoint completo) |
| Otros modelos del NeuralOps Attention Zoo | no disponible | no disponible | Variantes del registro `ATTENTION_REGISTRY` | MIT (repositorio NeuralOps) | Hugging Face / GitHub |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, salvo la perplejidad de 261.94 en WikiText-2 de este checkpoint. La comparativa con alternativas de la misma categoria (atenciones lineales en modelos de 0.5B) no esta disponible.

## Limitaciones y advertencias

- El repositorio solo contiene pesos de atencion (`attention_weights.safetensors`, 124.03 MB), no un checkpoint completo. Para usar el modelo hay que descargar `Qwen/Qwen2.5-0.5B`, aplicar la cirugia con `apply_qwen_attention_surgery` y cargar los pesos con `strict=False`.
- La perplejidad final de 261.94 en WikiText-2 es muy alta para un modelo de 0.5B (los modelos Qwen2.5-0.5B de referencia suelen estar en el rango de decenas), lo que indica una recuperacion parcial tras la cirugia; el modelo no esta listo para produccion.
- El modulo `spectraformer_attention` no soporta GQA nativo (`supports_gqa: No`) ni RoPE (`supports_rope: N/A`); el adaptador expande las cabezas KV 7x, lo que puede alterar el comportamiento posicional respecto al modelo base.
- Solo se ha entrenado y evaluado en ingles (`language: en`) y sobre WikiText-2; no hay evidencia de generalizacion a otros dominios o idiomas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un checkpoint destilado con perplejidad alta, el riesgo es previsiblemente elevado.
- Sesgos conocidos: no documentados en la model card; hereda los del modelo base Qwen2.5-0.5B, no evaluados aqui.
- Restricciones de licencia: MIT para este derivado; el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 segun el modelo base) que debe respetarse al combinarlos.
- El autor no ha verificado los resultados (`verified: false` en el model-index).
- La model card menciona un repo_id alternativo (`tahamajs/qwen-2.5-0.5b-spectraformer-attention-wikitext2`) en los scripts de ejemplo, distinto del ID de este repositorio (`Hooshaai/...`); hay que ajustar las rutas al ID correcto.
- El campo de contexto del derivado no esta documentado; no se garantiza que el contexto de 32768 tokens del base se mantenga tras la cirugia.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-spectraformer-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigacion: https://hooshaai.substack.com/
