# Hooshaai/qwen-2.5-0.5b-preconditioned-gdn-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-preconditioned-gdn-attention-wikitext2` es un checkpoint experimental de investigación publicado por Hooshaai que parte de `Qwen/Qwen2.5-0.5B` y sustituye quirúrgicamente 18 de sus 24 capas de atención por un módulo propio denominado `preconditioned_gdn_attention` (Gated DeltaNet con precondicionamiento de curvatura), extraído del registro de atención del proyecto NeuralOps. El objetivo no es mejorar la calidad del modelo base, sino validar la viabilidad de injertar mecanismos de atención subcuadráticos en un transformer denso ya entrenado mediante destilación de conocimiento en dos etapas.

El resultado es un artefacto de 0,2 GB que contiene únicamente pesos de atención (`attention_weights.safetensors`, 132,36 MB), no un modelo autónomo: para ejecutarlo hay que cargar el Qwen2.5-0.5B original, aplicar la cirugía de atención con `apply_qwen_attention_surgery` y cargar después los pesos destilados con `strict=False`. La perplejidad declarada en WikiText-2 es de 64.264,64, idéntica a la del punto de partida previo a la destilación, lo que indica que las 6 etapas de optimización (181 segundos en total) no produjeron recuperación medible.

Es relevante ahora como pieza de la llamada "attention zoo" de NeuralOps: un banco de pruebas reproducible para comparar topologías de atención híbridas sobre modelos pequeños antes de escalar a tamaños mayores. No debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 con cirugía de atención híbrida 3:1 (`hybrid_3_1`): 18/24 capas con `preconditioned_gdn_attention`, 6/24 capas con atención cuadrática completa en los índices [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0,5B (heredados de Qwen2.5-0.5B; el repo solo contiene pesos de atención) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (heredada de Qwen2.5-0.5B, no confirmada aquí) |
| Tipos de cuantizacion | No disponible (solo safetensors en FP16; el autor no publica variantes cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (132,36 MB); no incluye pesos completos del modelo, requiere el base Qwen/Qwen2.5-0.5B |

## Arquitectura y entrenamiento

El módulo `PreconditionedGDNAttention` implementa un Gated DeltaNet con precondicionamiento de curvatura: aplica una matriz de precondicionamiento P_t = (diag(s_t) + lambda·I)^(-1/2) sobre las claves antes de la actualización de estado, de forma que la recurrencia S_t = alpha_t·S_{t-1}(I - beta_t·k̃_t·k̃_t^T) + beta_t·k̃_t·v_t^T opera sobre claves blanqueadas. El módulo declara soporte causal autoregresivo, bidireccional, cross-attention y GQA nativo; no usa RoPE (`supports_rope: N/A`) y expone un operador de atención personalizado (`is_custom_attention: Yes`).

La cirugía se aplica mediante `QwenAttentionAdapter`, que adapta las proyecciones originales de Qwen2Attention (14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) con expansión automática de 7x en las cabezas KV y un contrato de bypass de `o_proj` único. El entrenamiento es una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`): etapa 1 de alineación con backbone congelado (2 pasos, 60,4 s, `lm_head` desactivado, MSE y coseno por capa con peso 0,25) y etapa 2 de destilación multi-capa (4 pasos, 120,3 s, peso 0,50). En total 6 pasos de optimización con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 12.358 MB en FP16 con parámetros maestros en FP32.

## Capacidades

- Generación de texto causal autoregresiva (pipeline `text-generation`), limitada al inglés.
- Soporte de conversación multi-turno según los tags (`conversational`), aunque sin evaluación publicada.
- El módulo de atención declara soporte de cross-attention y bidireccionalidad a nivel de operador, aunque el modelo se usa en modo causal.
- Soporte de GQA nativo (14 cabezas de consulta, 2 KV) con expansión 7x en el adaptador.
- No hay evidencia publicada de tool calling, function calling, capacidades de agente, razonamiento multi-paso, matemáticas, código, visión, audio ni modo de razonamiento extendido.
- No se declara soporte multilingüe más allá del inglés.

## Casos de uso

- Investigación en mecanismos de atención subcuadráticos: el checkpoint sirve como punto de partida reproducible para comparar `preconditioned_gdn_attention` frente a otras entradas del `ATTENTION_REGISTRY` de NeuralOps sobre el mismo backbone y dataset, midiendo perplejidad en WikiText-2.
- Validación de pipelines de cirugía de atención: permite probar el flujo completo (`apply_qwen_attention_surgery` + carga de `attention_weights.safetensors` con `strict=False`) antes de aplicarlo a modelos de mayor tamaño, verificando que el adaptador `QwenAttentionAdapter` respeta el contrato de `o_proj` único.
- Benchmarking de destilación de conocimiento: con telemetría detallada por etapa (pasos, tiempos, pico de VRAM, delta de perplejidad), es útil para calibrar hiperparámetros de KD (pesos MSE/coseno, número de pasos, `topk`) en modelos de 0,5B.
- Docencia y divulgación sobre atención lineal y DeltaNet: el módulo expone explícitamente las ecuaciones de precondicionamiento y recurrencia, lo que facilita explicar la diferencia entre atención cuadrática y estado recurrente en un caso real ejecutable.
- Pruebas de integración del hub de NeuralOps: el ejemplo con `load_surgeried_model` permite verificar la carga de pesos quirúrgicos modulares desde Hugging Face Hub en entornos de CI.
- Generación de texto exploratoria en inglés sobre dominios cercanos a WikiText-2 (artículos enciclopédicos): solo como prueba cualitativa, dado el nivel de perplejidad declarado.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| WikiText-2 (`wikitext-2-raw-v1`, validation) | Perplejidad | 64.264,64 | Causal Language Modeling; `verified: false` |
| WikiText-2 (Stage 0, pre-KD) | Perplejidad | 64.264,64 | Baseline cero-shot tras la cirugía |
| WikiText-2 (Post-KD) | Perplejidad | 64.264,64 | Delta +0,00 (sin recuperación) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia del propio autor, el entrenamiento con `seq_len=512` y `grad_accum=4` alcanzó un pico de 12.358 MB en FP16 con parámetros maestros en FP32.
- GPU recomendadas: no especificadas. El pico de entrenamiento (≈12,1 GB) encaja en GPUs de 16 GB o superiores; para inferencia de un modelo de 0,5B en FP16 el requisito real es mucho menor, aunque no está cuantificado por el autor.
- Cabe en GPU de consumo: previsiblemente sí (modelo de 0,5B), pero el autor no publica mediciones de VRAM en inferencia.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El único camino soportado es cargar Qwen/Qwen2.5-0.5B con `transformers`, aplicar `apply_qwen_attention_surgery(..., attn_key="preconditioned_gdn_attention", pattern="hybrid_3_1")` y cargar los pesos con `safetensors`, o usar `neuralops.hub.load_surgeried_model`.
- Latencia y throughput: no disponibles. Solo se publican tiempos de entrenamiento (60,4 s para 2 pasos y 120,3 s para 4 pasos, 181,0 s en total).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-preconditioned-gdn-attention-wikitext2 | 0,5B (solo pesos de atención) | No disponible | 64.264,64 (declarada, no verificada) | MIT | Hugging Face, requiere modelo base |
| Qwen/Qwen2.5-0.5B | 0,5B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otras entradas del NeuralOps Attention Zoo | 0,5B | No disponible | No disponible | MIT (según repo NeuralOps) | Hugging Face / GitHub |

No se dispone de datos suficientes para comparar el rendimiento frente a alternativas de la misma categoría (atención lineal, Mamba, RWKV u otros transformers de 0,5B); los valores de perplejidad de esos modelos no están en la información proporcionada.

## Limitaciones y advertencias

- La perplejidad declarada (64.264,64) es idéntica antes y después de la destilación: el delta es +0,00 y el autor indica que un delta negativo sería señal de recuperación. En la práctica, el checkpoint no muestra mejora medible sobre el punto de partida post-cirugía.
- El repositorio no contiene un modelo completo: solo `attention_weights.safetensors` (132,36 MB), `config.json`, `tokenizer.json` y `training_metrics.json`. No es cargable directamente con `AutoModelForCausalLM.from_pretrained(repo_id)`.
- Requiere código externo (`scripts.benchmarks.qwen_zoo_train_mix.apply_qwen_attention_surgery` o el paquete `neuralops`) para funcionar; sin ese código los pesos son inutilizables.
- Entrenado exclusivamente sobre WikiText-2 en inglés; no hay evidencia de generalización a otros dominios ni idiomas.
- Solo se declara el idioma inglés (`en`); no hay soporte multilingüe verificado.
- El módulo de atención no usa RoPE (`supports_rope: N/A`), lo que puede afectar a la extrapolación de longitud de contexto respecto al Qwen2.5 original.
- No se han publicado evaluaciones de sesgo, alucinación, seguridad ni robustez.
- La licencia MIT aplica al artefacto publicado; el modelo base Qwen/Qwen2.5-0.5B tiene su propia licencia que debe verificarse por separado antes de uso comercial.
- El resultado de perplejidad está marcado como `verified: false` en el `model-index`: es una cifra declarada por el autor, no reproducida de forma independiente.
- Uso en producción no recomendado: es un artefacto de investigación con 6 pasos de optimización y sin evaluación funcional.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-preconditioned-gdn-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Política de uso de IA del autor (TM-AIP v1.1): https://tahamajlesi.me/ai-policy/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
