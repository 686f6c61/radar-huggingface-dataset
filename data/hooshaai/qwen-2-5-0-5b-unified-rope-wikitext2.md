# Hooshaai/qwen-2.5-0.5b-unified-rope-wikitext2

## Resumen

`qwen-2.5-0.5b-unified-rope-wikitext2` es un checkpoint experimental publicado por Hooshaai (Mohammad Taha Majlesi) que parte de `Qwen/Qwen2.5-0.5B` y sustituye quirúrgicamente los bloques de atención del decoder por el módulo `unified_rope` del registro `ATTENTION_REGISTRY` de la librería NeuralOps. No es un modelo nuevo entrenado desde cero: es un injerto de atención sobre el backbone de Qwen2.5-0.5B seguido de una destilación de conocimiento en dos etapas sobre WikiText-2.

La relevancia es fundamentalmente metodológica: sirve como banco de pruebas reproducible para evaluar módulos de atención subcuadrática dentro de un transformer ya entrenado, midiendo la degradación y la recuperación de perplejidad tras el reemplazo. El checkpoint final alcanza una perplejidad de 15,14 en la validación de `wikitext-2-raw-v1`, frente a 17,57 en el estado inmediatamente posterior a la cirugía (sin destilación).

El modelo tiene 0,5 mil millones de parámetros (heredados de Qwen2.5-0.5B), ventana de contexto de 32 768 tokens según la arquitectura base, licencia MIT y solo soporte declarado para inglés. El repositorio ocupa 0,2 GB y contiene únicamente los pesos de atención (`attention_weights.safetensors`, 161,50 MB), no un checkpoint completo listo para `from_pretrained` directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (Qwen2) con atención híbrida: 18/24 capas con `unified_rope` y 6/24 capas de atención cuadrática completa en índices [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0,5 mil millones (heredados de Qwen2.5-0.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (arquitectura base Qwen2.5-0.5B); entrenamiento con `seq_len=512` |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors FP16) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 161,50 MB) |

Otras especificaciones relevantes del módulo y del injerto:

| Parametro | Valor |
|---|---|
| Clave de registro | `unified_rope` (clase `UnifiedRoPE`) |
| Patrón de cirugía | `hybrid_3_1` (intercalado 3:1) |
| Cabezas de atención | 14 query heads, 2 KV heads, `head_dim=64`, `hidden_size=896` |
| Expansión GQA | 7x automática vía `QwenAttentionAdapter` |
| Contrato de salida | Single-`o_proj` bypass |
| Soporte causal / bidireccional / cross-attention | Sí / Sí / Sí |
| Soporte GQA nativo / RoPE | Sí / Sí |
| Operador de atención personalizado | Sí |
| Librería | neuralops |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer decoder-only con 24 capas, 14 cabezas de query y 2 cabezas KV (GQA), dimensión de cabeza 64 y `hidden_size` 896. Sobre ese backbone se aplica una cirugía de atención con patrón `hybrid_3_1`: 18 de las 24 capas se reemplazan por el módulo `unified_rope` mediante `QwenAttentionAdapter`, que expande las cabezas KV 7x cuando es necesario y fuerza el contrato de proyección de salida única (`o_proj`). Las 6 capas restantes (índices 3, 7, 11, 15, 19 y 23) conservan atención cuadrática completa como anclas. El módulo `unified_rope` declara soporte causal, bidireccional, cross-attention, GQA y RoPE, y se describe en los tags como atención subcuadrática.

El entrenamiento consiste en una destilación de conocimiento en dos etapas sobre `Salesforce/wikitext` (`wikitext-2-raw-v1`). La etapa 1 (alineación con backbone congelado) ejecuta 130 pasos en 54,3 s con `lm_head` desactivado, usando MSE de estados ocultos por capa más una pérdida coseno con peso 0,25. La etapa 2 (destilación de representaciones multicapa) ejecuta 299 pasos en 125,8 s con MSE por capa más coseno con peso 0,50. En total: 429 pasos, 180,4 s, `seq_len=512`, `grad_accum=4`, `topk=64`. El pico de VRAM durante el entrenamiento fue de 16 250 MB con autocast FP16 y parámetros maestros del estudiante en FP32. La perplejidad causal pasó de 17,57 (estado post-cirugía, zero-shot) a 15,14 tras la destilación, una delta de -2,43.

## Capacidades

- Generación de texto causal autoregresiva en inglés, heredada de Qwen2.5-0.5B.
- Atención causal, bidireccional y cross-attention soportadas por el módulo `unified_rope`.
- Soporte nativo de GQA y de embeddings posicionales rotatorios (RoPE).
- Operador de atención personalizado (`is_custom_attention`), lo que permite evaluar rutas de atención no cuadrática.
- Capacidad de servir como banco de pruebas para medir la degradación y recuperación de perplejidad tras injertar módulos de atención.
- No se declaran capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.
- Capacidades multilingües: solo inglés declarado (`language: en`).

## Casos de uso

- Investigación en atención eficiente: el checkpoint permite comparar la perplejidad de `unified_rope` frente a atención cuadrática completa en un backbone conocido (Qwen2.5-0.5B) sin entrenar desde cero, gracias a la métrica aislada de WikiText-2 (15,14).
- Validación de cirugía de atención en producción de investigación: usar `apply_qwen_attention_surgery` con `pattern="hybrid_3_1"` para reproducir el injerto y verificar que el contrato `QwenAttentionAdapter` (14 query heads, 2 KV heads, `head_dim=64`, `hidden_size=896`) se cumple antes de escalar a modelos mayores.
- Experimentos de destilación de conocimiento: la telemetría de dos etapas (130 pasos congelados + 299 pasos multicapa, 180,4 s totales) sirve como receta reproducible para recuperar perplejidad tras sustituir bloques de atención.
- Benchmarking de módulos del `ATTENTION_REGISTRY`: cargar el checkpoint con `load_surgeried_model` y evaluar sistemáticamente distintos módulos de atención bajo el mismo protocolo (`wikitext-2-raw-v1`, split validation).
- Prototipado de inferencia con pesos de atención aislados: el artefacto de 161,50 MB permite distribuir solo los pesos modificados y recomponer el modelo sobre la base pública de Qwen2.5-0.5B.
- Docencia y divulgación técnica: ejemplo mínimo y reproducible de cómo se sustituye la atención de un transformer preentrenado y se mide el impacto con una métrica estándar (perplejidad).

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Split | Métrica | Valor |
|---|---|---|---|---|
| Causal Language Modeling | Salesforce/wikitext (`wikitext-2-raw-v1`) | validation | Perplexity | 15,14 |

Telemetría interna de la destilación declarada por el autor:

| Métrica / etapa | Valor | Notas |
|---|---|---|
| Perplejidad causal pre-KD (etapa 0) | 17,57 | Baseline zero-shot post-cirugía |
| Perplejidad causal post-KD | 15,14 | Validación final |
| Delta de perplejidad | -2,43 | Recuperación tras destilación |
| Etapa 1 (alineación con backbone congelado) | 130 pasos (54,3 s) | `lm_head` desactivado; MSE por capa + coseno (0,25) |
| Etapa 2 (KD de representaciones multicapa) | 299 pasos (125,8 s) | MSE por capa + coseno (0,50) |
| Pasos y tiempo totales | 429 pasos / 180,4 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| VRAM pico en entrenamiento | 16 250 MB | Autocast FP16, maestros en FP32 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del backbone (0,5 mil millones de parámetros), en FP16 rondaría aproximadamente 1 GB de pesos más overhead de activaciones y caché KV, aunque este dato no está declarado por el autor.
- VRAM de entrenamiento declarada: 16 250 MB de pico con autocast FP16 y parámetros maestros en FP32.
- GPU recomendadas: no disponible. El entrenamiento se realizó con un pico de 16 250 MB, compatible con GPUs de 24 GB o superiores (por ejemplo, RTX 4090, A100, H100), pero el autor no especifica el modelo exacto de GPU.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño del modelo (0,5B) sugiere que cabría en GPUs de consumo, pero no hay dato declarado.
- Opciones de despliegue: carga mediante `neuralops.hub.load_surgeried_model` o mediante `apply_qwen_attention_surgery` + carga manual de `attention_weights.safetensors` sobre `Qwen/Qwen2.5-0.5B` en FP16. No se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen-2.5-0.5b-unified-rope-wikitext2` | 0,5B | 32 768 (base Qwen2.5-0.5B) | PPL 15,14 en WikiText-2 validation | MIT | Hugging Face (76 descargas) |
| `Qwen/Qwen2.5-0.5B` (base) | 0,5B | 32 768 | no disponible en esta ficha | Apache 2.0 (según modelo base) | Hugging Face |
| Otros checkpoints de `ATTENTION_REGISTRY` de NeuralOps | no disponible | no disponible | no disponible | MIT (librería) | no disponible en la información |

La comparación directa con la base `Qwen/Qwen2.5-0.5B` es la más relevante metodológicamente: el checkpoint injertado reporta PPL 15,14 tras destilación, pero no se proporciona la PPL de la base sin injerto en la misma configuración, por lo que no puede cuantificarse la brecha respecto al modelo original.

## Limitaciones y advertencias

- El repositorio contiene solo pesos de atención (`attention_weights.safetensors`, 161,50 MB), no un checkpoint completo: no puede cargarse con `AutoModelForCausalLM.from_pretrained` directamente sobre este repo, sino que requiere recomponerlo sobre `Qwen/Qwen2.5-0.5B` y aplicar la cirugía `hybrid_3_1`.
- La perplejidad de 15,14 está declarada por el autor y marcada como no verificada (`verified: false`).
- El entrenamiento se limita a WikiText-2 con `seq_len=512` y 429 pasos totales: la cobertura de dominio y la longitud de contexto efectivamente entrenada son muy reducidas frente a los 32 768 tokens de la arquitectura base.
- Solo se declara inglés (`language: en`); el rendimiento multilingüe no está evaluado.
- No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) ni evaluaciones de seguridad, sesgos o alucinación.
- No se declaran capacidades de tool calling, agentes ni razonamiento multi-paso; no debe asumirse que las herede intactas de Qwen2.5-0.5B tras la cirugía y la destilación.
- La licencia del checkpoint es MIT, pero el modelo base `Qwen/Qwen2.5-0.5B` tiene su propia licencia (Apache 2.0 según el modelo base); conviene verificar la compatibilidad antes de uso comercial.
- Es un artefacto de investigación: no hay evidencia de validación en producción, ni de latencia/throughput, ni de estabilidad numérica del módulo `unified_rope` a contextos largos.
- Existe una discrepancia en la model card: el `repo_id` citado en los ejemplos de código es `tahamajs/qwen-2.5-0.5b-unified-rope-wikitext2`, mientras que el repositorio publicado es `Hooshaai/qwen-2.5-0.5b-unified-rope-wikitext2`; los ejemplos pueden requerir ajustar el identificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-unified-rope-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados de benchmarks: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
