# Hooshaai/qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2` es un checkpoint experimental publicado por Hoosha AI (colectivo de investigación en ML de código abierto) que parte del modelo base `Qwen/Qwen2.5-0.5B` y sustituye quirúrgicamente 18 de sus 24 capas de atención por el módulo `svd_llm_v2_attention` del registro `ATTENTION_REGISTRY` de NeuralOps. Se trata de una atención factorizada por SVD con buffers explícitos U, Sigma y V^H y adaptadores LoRA entrenables para la recuperación de representaciones.

El modelo no es un modelo de propósito general listo para producción: es un artefacto de investigación sobre atención subcuadrática que demuestra que es posible reemplazar bloques de atención en un transformer preentrenado y recuperar capacidad predictiva mediante destilación de conocimiento en dos etapas. El resultado declarado es una perplejidad de 185,32 en el split de validación de WikiText-2, partiendo de una línea base post-cirugía de 242.621,87.

Su relevancia actual reside en el creciente interés por arquitecturas de atención eficiente (subcuadráticas, lineales, factorizadas) y por técnicas de "cirugía" de modelos preentrenados que permiten adaptar checkpoints existentes sin reentrenar desde cero. El repo ocupa 0,1 GB y solo contiene los pesos de atención modificados, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atención híbrida 3:1: 18/24 capas con `svd_llm_v2_attention` y 6/24 capas con atención cuadrática completa |
| Parametros totales | No disponible (modelo base Qwen2.5-0.5B; el repo solo contiene 89,03 MB de pesos de atención) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 89,03 MB) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen2.5-0.5B` y aplica una cirugía de atención con patrón `hybrid_3_1`: se sustituyen 18 de las 24 capas (las que no están en los índices `[3, 7, 11, 15, 19, 23]`) por el módulo `SVDLLMV2Attention`, que factoriza las matrices de atención mediante SVD con buffers U, Sigma y V^H explícitos y adaptadores LoRA entrenables. El `QwenAttentionAdapter` mapea las proyecciones originales de Qwen2 (14 cabezas de query, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) con expansión automática 7x de cabezas KV y contrato de bypass con una única `o_proj`. El módulo soporta atención causal, bidireccional, cross-attention y GQA nativo; el soporte de RoPE aparece como `N/A` en la tabla de capacidades del módulo.

El entrenamiento consistió en una destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`). La etapa 1 (alineación con backbone congelado) ejecutó 120 pasos en 54,5 s con `lm_head` bypassado y una pérdida de MSE y coseno por capas con peso 0,25. La etapa 2 (destilación de representaciones multicapa) ejecutó 273 pasos en 125,5 s con peso 0,50. En total, 393 pasos de optimización en 180,4 s con `seq_len=512`, `grad_accum=4` y `topk=64`, alcanzando un pico de VRAM de 18.045 MB en FP16 autocast con parámetros maestros en FP32.

## Capacidades

- Generación de texto autoregresiva causal en inglés, heredada del modelo base Qwen2.5-0.5B.
- Atención subcuadrática mediante factorización SVD con adaptadores LoRA de recuperación.
- Soporte de atención causal, bidireccional y cross-attention a nivel de módulo.
- Soporte nativo de GQA (grouped-query attention) con expansión 7x de cabezas KV.
- Capacidad de ser cargado como módulo quirúrgico sobre el modelo base mediante el adaptador `QwenAttentionAdapter` o la API `load_surgeried_model` de NeuralOps.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación en atención eficiente: el checkpoint permite comparar el comportamiento de una atención factorizada por SVD frente a la atención cuadrática original en un transformer real, con métricas de perplejidad antes y después de la cirugía.
- Validación de técnicas de cirugía de modelos: sirve como referencia reproducible para evaluar pipelines de sustitución de bloques de atención en modelos preentrenados sin reentrenamiento completo.
- Experimentos de destilación de conocimiento: el registro de telemetría en dos etapas (alineación con backbone congelado y destilación multicapa) es un caso de estudio para diseñar esquemas de recuperación tras modificaciones arquitectónicas.
- Benchmarking de módulos de atención: el módulo `svd_llm_v2_attention` puede integrarse en otros modelos Qwen2 con el mismo contrato de adaptador para medir su impacto en perplejidad y coste computacional.
- Desarrollo de la librería NeuralOps: el repo actúa como ejemplo funcional de la API `load_surgeried_model` y del registro `ATTENTION_REGISTRY` para desarrolladores que contribuyan a la librería.
- Docencia y divulgación técnica: ilustra de forma concreta cómo se factoriza una matriz de atención, cómo se aplica una cirugía selectiva por capas y cómo se mide la recuperación mediante destilación.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Causal Language Modeling | Salesforce/wikitext (`wikitext-2-raw-v1`, validation) | Perplejidad | 185,32 | No |

Telemetría de entrenamiento declarada por el autor:

| Metrica / Etapa | Valor |
|---|---|
| Perplejidad causal pre-KD (etapa 0, post-cirugía) | 242.621,87 |
| Perplejidad causal post-KD | 185,32 |
| Delta de perplejidad | -242.436,55 |
| Etapa 1 (alineación con backbone congelado) | 120 pasos (54,5 s), MSE + coseno con peso 0,25 |
| Etapa 2 (destilación de representaciones multicapa) | 273 pasos (125,5 s), MSE + coseno con peso 0,50 |
| Pasos y tiempo totales | 393 pasos / 180,4 s (`seq_len=512`, `grad_accum=4`, `topk=64`) |
| VRAM pico | 18.045 MB (FP16 autocast, maestros en FP32) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo solo contiene 89,03 MB de pesos de atención y requiere cargar el modelo base Qwen2.5-0.5B completo (aproximadamente 1 GB en FP16).
- VRAM pico durante el entrenamiento declarado: 18.045 MB en FP16 autocast con parámetros maestros en FP32.
- GPU recomendadas: no especificadas en la información disponible; el entrenamiento reportado cabe en una GPU de 24 GB (por ejemplo, RTX 3090/4090 o A10G).
- Cabe en GPU de consumo: sí, el modelo base de 0,5B en FP16 ocupa aproximadamente 1 GB, por lo que es viable en GPUs de consumo con 4 GB o más.
- Opciones de despliegue: la carga se documenta mediante la librería `neuralops` (`load_surgeried_model`) o mediante `transformers` con `AutoModelForCausalLM` más la función `apply_qwen_attention_surgery`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2 | Base 0,5B (solo pesos de atención en repo) | No disponible | 185,32 | MIT | Hugging Face (Hooshaai) |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face (Qwen) |
| Otros modelos de atención subcuadrática | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos publicados en la información proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El checkpoint es experimental y de investigación: no está pensado para uso en producción sin validación adicional.
- La perplejidad declarada (185,32) es muy alta en términos absolutos y refleja una recuperación parcial tras la cirugía; el modelo base Qwen2.5-0.5B sin modificar tiene una perplejidad sustancialmente menor.
- Solo se ha entrenado sobre WikiText-2 en inglés; el dominio y la cobertura lingüística son muy limitados.
- No se documentan evaluaciones de sesgo, toxicidad, alucinación ni robustez.
- El soporte de RoPE aparece como `N/A` en el módulo de atención, lo que puede afectar a la generalización en secuencias largas.
- El repo contiene únicamente los pesos de atención modificados (`attention_weights.safetensors`); es imprescindible cargar el modelo base `Qwen/Qwen2.5-0.5B` y aplicar la cirugía con el adaptador `QwenAttentionAdapter` para obtener un modelo funcional.
- La librería `neuralops` y las funciones auxiliares (`apply_qwen_attention_surgery`, `load_surgeried_model`) son necesarias para la carga; no se documenta compatibilidad con el ecosistema estándar de inferencia (vLLM, llama.cpp, TGI).
- Aunque la licencia es MIT, el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse antes de uso comercial.
- No se han publicado resultados de benchmarks en tareas de razonamiento, código o matemáticas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT en NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Política de uso de IA del autor: https://tahamajlesi.me/ai-policy/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
