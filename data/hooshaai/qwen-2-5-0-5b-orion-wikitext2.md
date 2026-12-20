# Hooshaai/qwen-2.5-0.5b-orion-wikitext2

## Resumen

`qwen-2.5-0.5b-orion-wikitext2` es un checkpoint experimental publicado por Hoosha AI (Mohammad Taha Majlesi) que parte del modelo base `Qwen/Qwen2.5-0.5B` y sustituye quirúrgicamente los bloques de atención del decodificador por el operador `ORIONAttention` (Optimized Rectified Input-aware Orthogonal Network) de la librería NeuralOps. El modelo no se reentrena desde cero: se aplica una cirugía de atención con patrón híbrido `hybrid_3_1`, en el que 18 de las 24 capas usan `orion` y 6 capas mantienen atención cuadrática completa como anclas, y después se recupera el rendimiento mediante destilación de conocimiento en dos etapas sobre WikiText-2.

El interés del modelo es fundamentalmente de investigación: sirve como banco de pruebas reproducible para evaluar atención subcuadrática en un transformer pequeño (0,5B parámetros, `hidden_size=896`, 14 cabezas de consulta y 2 de clave/valor con GQA) y para medir el coste de recuperación tras una cirugía de atención. Tras la sustitución, la perplejidad en validación de WikiText-2 pasa de 497.411,42 a 209,62 en 257 pasos de optimización (180,1 segundos), lo que documenta tanto la viabilidad del reemplazo como la brecha que queda frente a un modelo sin modificar.

El repositorio es muy ligero (0,1 GB) porque solo contiene los pesos de atención (`attention_weights.safetensors`, 59,29 MB), no el modelo completo: para usarlo hay que cargar `Qwen/Qwen2.5-0.5B` y aplicar la cirugía con la librería NeuralOps. La licencia es MIT y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con atención híbrida: 18/24 capas con `ORIONAttention` y 6/24 capas con atención cuadrática completa (índices 3, 7, 11, 15, 19, 23) |
| Parametros totales | 0,5B (heredados de Qwen2.5-0.5B; el repo solo publica pesos de atención de 59,29 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó `seq_len=512`) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de uso carga en FP16) |
| Idiomas soportados | inglés (`en` en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 59,29 MB), más `config.json` (2,2 KB) y `tokenizer.json` (10,89 MB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen2.5-0.5B: un transformer causal con `hidden_size=896`, 14 cabezas de consulta, 2 cabezas KV (GQA con expansión 14:2), `head_dim=64` y 24 capas. Sobre esa base se aplica una cirugía de atención con el adaptador `QwenAttentionAdapter`, que mapea las proyecciones de `Qwen2Attention` y aplica una expansión automática de 7x en las cabezas KV cuando es necesario, respetando un contrato de `o_proj` único. El patrón `hybrid_3_1` intercala tres capas `orion` por cada capa de atención cuadrática completa, de modo que las capas 3, 7, 11, 15, 19 y 23 actúan como anclas cuadráticas.

El operador `ORIONAttention` declara soporte para atención causal autorregresiva, bidireccional, cross-attention, GQA nativo y operador de atención personalizado; el soporte de RoPE figura como "N/A". El entrenamiento es una destilación de conocimiento en dos etapas sobre `Salesforce/wikitext` (`wikitext-2-raw-v1`): la etapa 1 (alineación con backbone congelado, `lm_head` desactivado) ejecuta 78 pasos en 54,5 segundos con MSE y coseno por capa a peso 0,25; la etapa 2 (KD de representación multicapa) ejecuta 179 pasos en 125,3 segundos con peso 0,50. En total, 257 pasos en 180,1 segundos con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 17.404 MB en autocast FP16 y parámetros maestros del estudiante en FP32.

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Atención híbrida con operador subcuadrático `ORIONAttention` en 18 de las 24 capas, con soporte declarado de GQA, atención bidireccional y cross-attention a nivel de módulo.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento en la información disponible.
- No se documentan capacidades de visión, audio ni multimodalidad.
- Capacidad multilingüe: no disponible; el modelo declara únicamente inglés.
- El modelo es un artefacto de investigación sobre atención, no un asistente conversacional afinado; la etiqueta `conversational` aparece en los tags de Hugging Face pero no hay evidencia de ajuste por instrucciones en la model card.

## Casos de uso

- Investigación sobre atención subcuadrática: el checkpoint permite medir empíricamente la degradación y recuperación de perplejidad al sustituir atención cuadrática por un operador `orion` en un transformer de 0,5B, usando WikiText-2 como referencia reproducible.
- Reproducción de experimentos de cirugía de atención: con `apply_qwen_attention_surgery` y el patrón `hybrid_3_1` se puede replicar el pipeline completo (carga del base, cirugía, carga de pesos y evaluación) en una GPU de consumo, dado el reducido tamaño del modelo.
- Evaluación de técnicas de destilación de conocimiento: las dos etapas documentadas (alineación con backbone congelado y KD de representación multicapa) sirven como plantilla para comparar estrategias de recuperación tras modificar bloques internos.
- Benchmarking de librerías de atención: el modelo es un caso de prueba para validar la integración de `ATTENTION_REGISTRY` de NeuralOps con adaptadores de Qwen2 y contratos de proyección de salida.
- Desarrollo de prototipos de generación de texto en inglés con requisitos mínimos de hardware: al partir de un modelo de 0,5B, cabe en GPUs de gama media y permite iterar rápidamente en tareas de generación corta.
- Estudio de la relación entre perplejidad y calidad generativa: la brecha entre la perplejidad post-cirugía (497.411,42) y la post-destilación (209,62) permite analizar cuánto rendimiento se recupera con un presupuesto de optimización muy limitado (257 pasos, 180 segundos).

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| WikiText-2 (`wikitext-2-raw-v1`, validation) | Perplejidad | 209,62 | Resultado final declarado por el autor; `verified: false` |
| WikiText-2 (`wikitext-2-raw-v1`, validation) | Perplejidad pre-KD (etapa 0) | 497.411,42 | Línea base zero-shot tras la cirugía |
| WikiText-2 (`wikitext-2-raw-v1`, validation) | Delta de perplejidad | -497.201,80 | Recuperación tras la destilación |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible. Los datos de perplejidad proceden del `model-index` de la model card y están marcados como no verificados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento registró un pico de 17.404 MB en FP16 con parámetros maestros en FP32, pero la inferencia de un modelo de 0,5B en FP16 debería situarse muy por debajo (del orden de 1-2 GB incluyendo overhead, estimación no confirmada por el autor).
- GPU recomendadas: no disponible; el pipeline de entrenamiento cabe en una GPU con al menos 17,4 GB de VRAM (por ejemplo, una RTX 4090 o una A100 de 40 GB).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más en FP16, aunque el dato no está confirmado en la documentación.
- Opciones de despliegue: la vía documentada es la librería `neuralops` (`load_surgeried_model`) o la carga manual con `transformers` + `apply_qwen_attention_surgery` + `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos publicado (solo pesos de atención) no es directamente desplegable sin aplicar la cirugía sobre el modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-orion-wikitext2` | 0,5B | no disponible | 209,62 (validation, no verificado) | MIT | Hugging Face, requiere NeuralOps |
| `Qwen/Qwen2.5-0.5B` (base) | 0,5B | 32.768 tokens (según documentación de Qwen2.5) | no disponible en esta ficha | Apache 2.0 (según Qwen2.5) | Hugging Face, transformers |
| `Qwen/Qwen2.5-0.5B-Instruct` | 0,5B | 32.768 tokens (según documentación de Qwen2.5) | no disponible en esta ficha | Apache 2.0 (según Qwen2.5) | Hugging Face, transformers |

La comparativa se limita al modelo base y su variante instruct porque no se han proporcionado datos de otros modelos con atención subcuadrática de tamaño comparable. El checkpoint `orion` no publica pesos completos, solo los de atención, y su perplejidad no es directamente comparable con la del base sin ejecutar la misma evaluación sobre `Qwen/Qwen2.5-0.5B`.

## Limitaciones y advertencias

- Perplejidad elevada: 209,62 en WikiText-2 es un valor alto para un modelo de 0,5B, lo que sugiere que la destilación en 257 pasos no recupera completamente el rendimiento del modelo base.
- Pesos incompletos: el repositorio solo contiene `attention_weights.safetensors`; no es un checkpoint autónomo y requiere cargar `Qwen/Qwen2.5-0.5B` y aplicar la cirugía con NeuralOps antes de la inferencia.
- Dependencia de una librería no estándar: el uso requiere `neuralops` y scripts auxiliares (`qwen_zoo_train_mix`), con riesgo de rotura de API y de reproducibilidad.
- Benchmark no verificado: el resultado de perplejidad está marcado como `verified: false` en el `model-index`.
- Idioma: solo inglés; no hay evidencia de capacidades multilingües.
- Sin ajuste por instrucciones: no se documenta entrenamiento con RLHF, DPO ni SFT conversacional, por lo que no es adecuado como asistente sin un ajuste posterior.
- Sesgos y alucinaciones: no hay evaluación publicada de sesgos ni de tasas de alucinación; al heredar el modelo base, arrastra los sesgos de sus datos de entrenamiento originales, no documentados en esta ficha.
- Uso comercial: la licencia MIT del checkpoint lo permite, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según la documentación de Qwen) que debe respetarse al combinarlos.
- Sin soporte documentado de cuantización ni de motores de inferencia estándar (vLLM, llama.cpp, Ollama), lo que limita su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-orion-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
