# Hooshaai/qwen-2.5-0.5b-reap-moe-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-reap-moe-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (Hoosha AI / Mohammad Taha Majlesi) ha sustituido quirúrgicamente 18 de las 24 capas de atención del transformer original por un módulo propio denominado `REAPMoEAttention` (Robust Expert Allocation and Pruning Mixture of Experts Attention), implementado en la librería NeuralOps. El resultado es un modelo híbrido con patrón de intercalado `hybrid_3_1`: tres capas con atención subcuadrática `reap_moe` por cada capa con atención cuadrática completa, que se conserva en los índices 3, 7, 11, 15, 19 y 23.

El modelo se ha recuperado mediante destilación de conocimiento en dos etapas sobre el conjunto WikiText-2 (`Salesforce/wikitext`, split de validación), partiendo de una perplejidad de 139,79 tras la cirugía y alcanzando 24,89 tras 447 pasos de optimización. El repositorio ocupa 0,2 GB y contiene únicamente los pesos de atención (`attention_weights.safetensors`, 193,45 MB), no un checkpoint completo listo para usar: es necesario cargar el modelo base Qwen2.5-0.5B y aplicar la cirugía antes de inyectar los pesos.

Su relevancia es fundamentalmente metodológica: sirve como banco de pruebas reproducible para evaluar si módulos de atención subcuadrática con enrutamiento tipo MoE pueden sustituir atención cuadrática en modelos pequeños sin degradar gravemente la perplejidad. No es un modelo orientado a producción, sino una contribución de investigación con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con cirugía de atención híbrida `hybrid_3_1`: 18/24 capas con `REAPMoEAttention` y 6/24 con atención cuadrática completa |
| Parametros totales | No disponible (deriva de Qwen2.5-0.5B; el repo solo publica pesos de atención de 193,45 MB) |
| Parametros activos | No disponible (el módulo se denomina MoE, pero no se publica el número de expertos ni de parámetros activos) |
| Longitud de contexto | No disponible en la información proporcionada (entrenamiento con `seq_len=512`) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el ejemplo de carga usa FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, 193,45 MB), más `config.json` (2,2 KB), `tokenizer.json` (10,89 MB) y `training_metrics.json` (359 B) |

## Arquitectura y entrenamiento

El punto de partida es `Qwen/Qwen2.5-0.5B`, un transformer causal con 24 capas, `hidden_size=896`, 14 cabezas de consulta, 2 cabezas KV (GQA 14:2) y `head_dim=64`. Sobre esa base, el autor aplica una cirugía de atención con patrón `hybrid_3_1` mediante `QwenAttentionAdapter`, que mapea las proyecciones `Qwen2Attention` y aplica una expansión automática 7x de las cabezas KV cuando es necesario, respetando un contrato de `o_proj` único. Se transplantan 18 de las 24 capas con `REAPMoEAttention` y se preservan 6 capas de anclaje cuadráticas en los índices 3, 7, 11, 15, 19 y 23.

El módulo `REAPMoEAttention` declara soporte causal autorregresivo, bidireccional y de atención cruzada, pero **no** soporta GQA nativo (`supports_gqa: No`), lo que explica la expansión de cabezas KV en el adaptador. El soporte de RoPE figura como `N/A` y el operador de atención es personalizado (`is_custom_attention: Yes`).

El entrenamiento consiste en una destilación de conocimiento en dos etapas desde el modelo base hacia el estudiante con atención sustituida. La etapa 0 (post-cirugía, sin entrenar) parte de una perplejidad causal de 139,79 en `wikitext-2-raw-v1`. La etapa 1 (alineación con backbone congelado) ejecuta 135 pasos en 54,1 s con `lm_head` puenteado y pérdida de MSE y coseno sobre estados ocultos por capa (peso 0,25). La etapa 2 (destilación multi-capa de representaciones) ejecuta 312 pasos en 125,8 s con la misma familia de pérdidas (peso 0,50). En total: 447 pasos, 180,2 s de cómputo, `seq_len=512`, `grad_accum=4`, `topk=64` y un pico de VRAM de 16.196 MB con autocast FP16 y parámetros maestros del estudiante en FP32. La perplejidad final de validación es 24,89, lo que supone un delta de -114,90 respecto al punto de partida.

## Capacidades

- Generación de texto causal autorregresiva en inglés.
- El módulo `REAPMoEAttention` declara soporte para atención causal, bidireccional y cruzada, aunque el pipeline publicado es `text-generation`.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma del repositorio.
- No se declara modo de razonamiento explícito ni etiquetas think.
- No se declaran capacidades de visión, audio ni multimodalidad.
- El modelo no es directamente ejecutable: requiere cargar Qwen2.5-0.5B, aplicar `apply_qwen_attention_surgery` con `attn_key="reap_moe"` y `pattern="hybrid_3_1"`, y luego cargar `attention_weights.safetensors` con `strict=False`.

## Casos de uso

- Investigación en mecanismos de atención subcuadrática: el checkpoint permite reproducir el experimento de sustituir atención cuadrática por un módulo MoE subcuadrático en un transformer pequeño y medir el impacto en perplejidad sobre WikiText-2, comparando contra el punto de partida de 139,79 y el resultado final de 24,89.
- Línea base para destilación de conocimiento: las métricas publicadas por etapa (135 pasos de alineación con backbone congelado y 312 pasos de destilación multi-capa) sirven como referencia para calibrar recetas de destilación en modelos de menos de 1.000 millones de parámetros.
- Evaluación de adaptadores de atención: el `QwenAttentionAdapter` con expansión 7x de cabezas KV y contrato de `o_proj` único es un caso de estudio sobre cómo injertar operadores personalizados en arquitecturas GQA existentes sin rediseñar el modelo completo.
- Pruebas de la librería NeuralOps: el repositorio incluye dos rutas de carga (manualmente con `transformers` y con `neuralops.hub.load_surgeried_model`) que permiten validar la integración de pesos quirúrgicos modulares desde el Hub.
- Experimentos de eficiencia de memoria y cómputo: con un pico de entrenamiento de 16.196 MB en FP16 y un checkpoint de 193,45 MB, el modelo cabe en GPU de consumo y sirve para medir latencia y throughput de atención híbrida frente a atención cuadrática completa.
- Docencia y divulgación técnica: es un ejemplo compacto y reproducible de cirugía de atención, destilación en dos etapas y publicación de pesos parciales con `strict=False` para explicar estos conceptos en cursos o talleres.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Causal Language Modeling | `Salesforce/wikitext` (`wikitext-2-raw-v1`, validation) | Perplexity | 24,89 |

Telemetría interna del proceso de destilación publicada por el autor:

| Etapa | Metrica | Valor |
|---|---|---|
| Stage 0 (post-cirugía, zero-shot) | Perplejidad causal | 139,79 |
| Post-KD | Perplejidad de validación | 24,89 |
| Delta | Perplejidad | -114,90 |
| Stage 1 (alineación con backbone congelado) | Pasos / tiempo | 135 / 54,1 s |
| Stage 2 (destilación multi-capa) | Pasos / tiempo | 312 / 125,8 s |
| Total | Pasos / tiempo | 447 / 180,2 s |
| Entrenamiento | VRAM pico | 16.196 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: no disponible de forma explícita. El autor reporta 16.196 MB de pico durante el entrenamiento (FP16 con autocast y parámetros maestros en FP32, `seq_len=512`, `grad_accum=4`). En inferencia, un modelo de la clase 0,5B en FP16 debería ocupar del orden de 1-2 GB, pero es una estimación no confirmada en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada. El entrenamiento se ejecutó con un pico de 16.196 MB, compatible con GPU de 24 GB o superiores; no se especifica el modelo exacto.
- Compatibilidad con GPU de consumo: el tamaño del checkpoint (193,45 MB) y el pico de entrenamiento permiten inferir que cabe en GPU de consumo de gama media-alta, aunque no se detalla ninguna GPU concreta.
- Opciones de despliegue: la carga se documenta con `transformers` (`AutoModelForCausalLM` y `AutoTokenizer`) más `safetensors`, y con la API `neuralops.hub.load_surgeried_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; tampoco se publican pesos GGUF.
- Latencia y throughput: no disponibles. Solo se reporta el tiempo de entrenamiento (180,2 s para 447 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-reap-moe-wikitext2` | No disponible (base 0,5B) | No disponible | PPL 24,89 en WikiText-2 (no verificado) | MIT | Hugging Face, requiere cirugía sobre Qwen2.5-0.5B |
| `Qwen/Qwen2.5-0.5B` | 0,5B | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |
| Otros modelos de 0,5B con atención subcuadrática | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con el modelo base no es posible con los datos proporcionados: la model card no incluye la perplejidad de Qwen2.5-0.5B en WikiText-2, por lo que no se puede cuantificar la pérdida o ganancia atribuible a la cirugía de atención. Tampoco se identifican en la información disponible alternativas comparables de la misma categoría (transformers de 0,5B con atención MoE subcuadrática).

## Limitaciones y advertencias

- El repositorio contiene únicamente pesos de atención (`attention_weights.safetensors`); no es un checkpoint autónomo. Sin Qwen2.5-0.5B y el código de NeuralOps (`apply_qwen_attention_surgery`) el modelo no se puede cargar.
- La carga de pesos se hace con `strict=False`, por lo que pueden quedar parámetros sin inicializar o desalineados sin aviso explícito.
- El módulo `REAPMoEAttention` no soporta GQA nativo; el adaptador fuerza una expansión 7x de cabezas KV, lo que puede alterar el comportamiento original de las proyecciones.
- El soporte de RoPE figura como `N/A` en el módulo, lo que puede afectar a la generalización más allá de la longitud de secuencia de entrenamiento (`seq_len=512`).
- El modelo solo está etiquetado en inglés; no hay evidencia de capacidades multilingües.
- La perplejidad de 24,89 está marcada como `verified: false` en el `model-index`: es un dato declarado por el autor, no reproducido de forma independiente.
- No se han publicado evaluaciones de sesgo, toxicidad, alucinación ni de rendimiento en tareas downstream (razonamiento, código, matemáticas), por lo que no se recomienda su uso en producción sin una evaluación propia.
- La licencia MIT permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse por separado antes de cualquier despliegue.
- El número de descargas (93) y de likes (0) indica que es un artefacto de investigación con poca validación comunitaria.
- El autor publica el repositorio bajo dos identificadores distintos (`Hooshaai/...` en la URL del Hub y `tahamajs/...` en los ejemplos de código y la citación), lo que puede causar confusión al resolver rutas de carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-reap-moe-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados de benchmarks: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/wikitext
