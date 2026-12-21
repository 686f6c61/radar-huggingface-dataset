# Hooshaai/qwen-2.5-0.5b-tri-branch-hybrid-wikitext2

## Resumen

`qwen-2.5-0.5b-tri-branch-hybrid-wikitext2` es un checkpoint experimental publicado por Hooshaai (Mohammad Taha Majlesi / Hoosha AI) que parte de `Qwen/Qwen2.5-0.5B` y sustituye quirúrgicamente los bloques de atención de su decodificador por el operador `tri_branch_hybrid` del registro `ATTENTION_REGISTRY` de NeuralOps. El objetivo no es ofrecer un modelo de propósito general, sino validar una topología híbrida de atención subcuadrática (`hybrid_3_1`) y medir su recuperación mediante destilación de conocimiento en dos etapas sobre WikiText-2.

El resultado es un checkpoint de atención únicamente (`attention_weights.safetensors`, 87,05 MB) que debe cargarse sobre el modelo base Qwen2.5-0.5B aplicando antes la cirugía de atención con `apply_qwen_attention_surgery`. La perplexidad de validación en `wikitext-2-raw-v1` pasa de 43.434,69 en el estado inmediatamente posterior a la cirugía (sin entrenamiento) a 221,30 tras 319 pasos de destilación, lo que documenta la viabilidad de la sustitución pero también la brecha respecto al modelo original.

Su relevancia es metodológica: sirve como referencia reproducible para investigar atención híbrida (mayoría de capas subcuadráticas con anclas cuadráticas completas), adaptadores de proyecciones GQA y protocolos de destilación capa a capa en modelos pequeños de 0,5 B de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con atención híbrida `tri_branch_hybrid`, patrón `hybrid_3_1` |
| Parametros totales | 0,5 B (heredados de Qwen2.5-0.5B; `hidden_size=896`, 24 capas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (entrenamiento con `seq_len=512`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, 87,05 MB) más `config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo conserva el backbone de Qwen2.5-0.5B (14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) y reemplaza la atención en 18 de las 24 capas mediante `QwenAttentionAdapter`, que gestiona la expansión 7x de cabezas KV y el contrato de derivación con una única `o_proj`. Las 6 capas restantes mantienen atención cuadrática completa como anclas, en los índices `[3, 7, 11, 15, 19, 23]`, lo que da el patrón intercalado 3:1. El operador `TriBranchHybridAttention` declara soporte para causalidad autorregresiva, bidireccionalidad, atención cruzada, GQA nativo y RoPE.

El entrenamiento consistió en destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`): una etapa 1 de alineación con backbone congelado (97 pasos, 54,5 s) con MSE y coseno de estados ocultos capa a capa (peso 0,25) y `lm_head` omitido, y una etapa 2 de destilación de representaciones multicapa (222 pasos, 125,3 s, peso 0,50). En total, 319 pasos y 180,3 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 21.640 MB en autocast FP16 con parámetros maestros en FP32. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada del modelo base.
- Atención híbrida con 18 capas subcuadráticas y 6 anclas cuadráticas completas.
- Soporte nativo de GQA y RoPE en el operador de atención sustituido.
- Capacidad bidireccional y de atención cruzada a nivel de operador (no explotada en el checkpoint causal).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido; el checkpoint es un artefacto de investigación, no un modelo instructivo.

## Casos de uso

- Investigación en atención subcuadrática: banco de pruebas reproducible para comparar `tri_branch_hybrid` frente a atención cuadrática estándar en un modelo de 0,5 B con métrica única (perplexidad en WikiText-2).
- Validación de adaptadores GQA: el `QwenAttentionAdapter` permite probar contratos de expansión de cabezas KV y de `o_proj` única sobre un backbone conocido sin reentrenar desde cero.
- Estudio de protocolos de destilación: las dos etapas documentadas (alineación con backbone congelado y destilación multicapa) sirven como línea base para experimentar con pesos de MSE/coseno y número de pasos.
- Evaluación de topologías híbridas: el patrón `hybrid_3_1` con anclas en índices fijos permite medir el efecto de la proporción de capas cuadráticas frente a subcuadráticas.
- Reproducción de experimentos: el repositorio incluye `training_metrics.json` y los scripts de carga, lo que facilita replicar la cirugía y la destilación en entornos con una GPU de ~24 GB.
- Docencia y formación: ejemplo compacto de sustitución de módulos de atención en un transformer real, con telemetría completa de antes y después.

## Benchmarks y rendimiento

| Modelo | Dataset | Métrica | Valor |
|---|---|---|---|
| qwen-2.5-0.5b-tri-branch-hybrid-wikitext2 | wikitext-2-raw-v1 (validation) | Perplexity | 221,30 |
| Mismo checkpoint, estado post-cirugía (Stage 0) | wikitext-2-raw-v1 (validation) | Perplexity | 43.434,69 |

Los valores proceden del `model-index` de la model card y no están verificados (`verified: false`). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: el entrenamiento alcanzó un pico de 21.640 MB en FP16 con parámetros maestros en FP32; la inferencia en FP16 de un modelo de 0,5 B requiere aproximadamente 1-2 GB, aunque no se documenta una medición específica.
- GPU recomendadas: no disponible; el proceso de destilación documentado se ejecutó en una GPU con al menos 24 GB.
- GPU de consumo: por tamaño (0,5 B), el modelo cabe en cualquier GPU de consumo moderna en FP16; no se confirma compatibilidad con cuantizaciones porque no se publican ficheros GGUF.
- Despliegue: la carga documentada es mediante `neuralops.hub.load_surgeried_model` o mediante `transformers` más `apply_qwen_attention_surgery` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-tri-branch-hybrid-wikitext2 | 0,5 B | No disponible | PPL 221,30 en WikiText-2 (no verificado) | MIT | Hugging Face (77 descargas) |
| Qwen/Qwen2.5-0.5B (base) | 0,5 B | 32.768 tokens (según documentación de Qwen) | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otros checkpoints de NeuralOps Attention Zoo | 0,5 B | No disponible | No disponible | MIT (según el repositorio NeuralOps) | Hugging Face |

La comparación directa con el modelo base no es posible con los datos proporcionados, ya que la ficha no incluye la perplexidad de Qwen2.5-0.5B original en WikiText-2. El delta documentado dentro del propio experimento (43.434,69 → 221,30) indica que la destilación recupera gran parte del daño de la cirugía, pero no sitúa al checkpoint respecto al original.

## Limitaciones y advertencias

- Es un artefacto de investigación: el checkpoint contiene solo pesos de atención y requiere aplicar la cirugía sobre Qwen2.5-0.5B antes de cargarlo; no es un modelo autónomo.
- La perplexidad de 221,30 en WikiText-2 es alta para un modelo de 0,5 B y sugiere una degradación significativa respecto al modelo base, aunque no se publica la cifra de referencia.
- Métrica única y no verificada: el `model-index` marca el resultado como `verified: false` y no hay benchmarks de razonamiento, código o matemáticas.
- Idioma: solo inglés; no hay evaluación multilingüe.
- Entrenamiento muy corto (319 pasos, 180,3 s) y sobre un único dataset (WikiText-2), lo que limita la generalización.
- No se documentan cuantizaciones ni formatos GGUF, por lo que el despliegue en entornos de consumo requiere convertir pesos manualmente.
- Riesgo de alucinación no evaluado; al no ser un modelo instructivo, no se recomienda su uso en atención al cliente ni en producción conversacional.
- La licencia MIT cubre el checkpoint, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según la documentación de Qwen) que debe respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-tri-branch-hybrid-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results (enlace truncado en la model card)
