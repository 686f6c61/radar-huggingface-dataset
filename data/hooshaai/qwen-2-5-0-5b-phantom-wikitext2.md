# Hooshaai/qwen-2.5-0.5b-phantom-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-phantom-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decoder por el operador `PHANTOMAttention` (Parameter-Hashed AttentioN with Token-wise Orthogonal Mapping), un mecanismo de atención subcuadrática registrado en la librería NeuralOps bajo la clave `phantom`. El modelo lo publica Hooshaai (autoría de Mohammad Taha Majlesi) como parte del proyecto NeuralOps Attention Zoo, un banco de pruebas para comparar operadores de atención alternativos sobre arquitecturas transformer estándar.

La relevancia de esta ficha es experimental más que de producto: se trata de una ablación reproducible de atención subcuadrática sobre un modelo pequeño (0.5B parámetros, `hidden_size=896`, 14 cabezas de consulta y 2 cabezas KV en configuración GQA) entrenado con destilación de conocimiento en dos etapas sobre WikiText-2. El resultado publicado es una perplejidad de validación de 150.68 en `wikitext-2-raw-v1`, recuperada desde una línea base post-cirugía de 46013.23 tras 454 pasos de optimización (180.2 segundos). El repositorio contiene únicamente los pesos de atención modificados (`attention_weights.safetensors`, 57.24 MB), no un modelo completo autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con atención híbrida: 18/24 capas con `PHANTOMAttention` subcuadrática y 6/24 capas con atención cuadrática estándar (patrón `hybrid_3_1`) |
| Parametros totales | ~0.5B (heredados de Qwen2.5-0.5B; el repo solo publica 57.24 MB de pesos de atención) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó `seq_len=512`; la ventana nativa de Qwen2.5-0.5B no se declara en la ficha) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors FP16; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, 57.24 MB) más `config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y aplica una cirugía de atención mediante `QwenAttentionAdapter` sobre el patrón `hybrid_3_1`: se reemplazan 18 de las 24 capas (las no ancladas) con `PHANTOMAttention`, manteniendo capas cuadráticas completas en los índices `[3, 7, 11, 15, 19, 23]` como anclas. El adaptador mapea las proyecciones de `Qwen2Attention` (14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) con expansión automática de cabezas KV 7x cuando es necesario y respeta el contrato de bypass de una sola `o_proj`. Según el perfil del módulo, `PHANTOMAttention` soporta causalidad, bidireccionalidad y cross-attention, pero no soporta GQA nativo ni rotary embeddings (`supports_rope: N/A`).

El entrenamiento consiste en destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`): la etapa 1 (alineamiento con backbone congelado) ejecuta 138 pasos (54.3 s) con `lm_head` bypassado y pérdida MSE + coseno por capa con peso 0.25; la etapa 2 (destilación de representación multicapa) ejecuta 316 pasos (125.6 s) con peso 0.50. En total, 454 pasos en 180.2 segundos con `seq_len=512`, `grad_accum=4` y `topk=64`, alcanzando 14820 MB de VRAM pico en FP16 autocast con parámetros maestros en FP32. La perplejidad causal pasó de 46013.23 (línea base cero-shot post-cirugía) a 150.68 tras la destilación, un delta de -45862.55.

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada de la arquitectura Qwen2.5-0.5B.
- Atención subcuadrática en 18 de las 24 capas mediante `PHANTOMAttention`, con soporte declarado de máscara causal, bidireccional y cross-attention.
- Compatibilidad con el contrato de atención de Qwen2 (proyecciones Q/K/V/O, GQA con 14 cabezas de consulta y 2 KV, `head_dim=64`).
- Carga mediante la API universal `neuralops.hub.load_surgeried_model` o mediante `apply_qwen_attention_surgery` + carga manual de `attention_weights.safetensors`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- Capacidad multilingüe: no disponible; la ficha declara únicamente inglés.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como referencia reproducible para comparar `PHANTOMAttention` frente a atención cuadrática estándar sobre el mismo backbone Qwen2.5-0.5B, con métricas de perplejidad en WikiText-2 y telemetría de destilación documentada.
- Ablaciones de topología híbrida: el patrón `hybrid_3_1` (18 capas subcuadráticas + 6 anclas cuadráticas) permite estudiar el equilibrio entre coste computacional y calidad de representación variando el número de anclas.
- Validación de adaptadores de atención: `QwenAttentionAdapter` con expansión 7x de cabezas KV y contrato de una sola `o_proj` puede reutilizarse para trasplantar otros operadores del `ATTENTION_REGISTRY` sobre Qwen2.5.
- Benchmarking de pipelines de destilación: las dos etapas (alineamiento con backbone congelado y destilación multicapa) y sus hiperparámetros (pesos 0.25 y 0.50, 454 pasos, 180.2 s) sirven como plantilla para recuperar modelos tras cirugía agresiva de atención.
- Prototipado de inferencia de bajo coste en inglés: con 0.5B parámetros y pesos de atención de 57.24 MB, el modelo puede ejecutarse en GPUs de consumo para experimentos de generación de texto en dominios cercanos a WikiText-2 (texto enciclopédico).
- Evaluación de la librería NeuralOps: el checkpoint ejercita la carga vía `neuralops.hub.load_surgeried_model` y la integración con `transformers`, útil para probar compatibilidad de la librería en entornos de investigación.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| WikiText-2 (`wikitext-2-raw-v1`, validation) | Perplejidad | 150.68 | No |
| WikiText-2 (línea base post-cirugía, Stage 0) | Perplejidad | 46013.23 | No |
| WikiText-2 (delta tras destilación) | Perplejidad | -45862.55 | No |

Los datos provienen del `model-index` declarado por el autor; la métrica de 150.68 figura como no verificada. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita; el entrenamiento alcanzó 14820 MB pico en FP16 autocast con parámetros maestros FP32. Para inferencia en FP16 de un modelo de 0.5B se espera un consumo muy inferior, pero no se documenta.
- GPU recomendadas: no disponible. El entrenamiento se ejecutó en una GPU con al menos 14820 MB de VRAM (compatible con RTX 4090, A100 o H100).
- GPU de consumo: el tamaño de 0.5B parámetros y los 57.24 MB de pesos de atención sugieren viabilidad en GPUs de consumo, aunque no se documenta ninguna prueba.
- Opciones de despliegue: carga mediante `neuralops.hub.load_surgeried_model` o `transformers` + `apply_qwen_attention_surgery`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El entrenamiento completó 454 pasos en 180.2 s con `seq_len=512` y `grad_accum=4`, dato no extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-phantom-wikitext2` | ~0.5B (solo pesos de atención) | No disponible | 150.68 (no verificado) | MIT | Hugging Face, 78 descargas |
| `Qwen/Qwen2.5-0.5B` | 0.5B | 32K (según ficha oficial de Qwen2.5) | No disponible en esta información | Apache 2.0 (según Qwen) | Hugging Face |
| Otros checkpoints NeuralOps Attention Zoo | No disponible | No disponible | No disponible | MIT (según repo NeuralOps) | No disponible |

La comparativa se limita al modelo base y a la familia NeuralOps porque no se han proporcionado datos de benchmarks de alternativas. El checkpoint aquí descrito no es un modelo completo: requiere cargar `Qwen/Qwen2.5-0.5B` y aplicar la cirugía antes de cargar `attention_weights.safetensors`.

## Limitaciones y advertencias

- El repositorio publica únicamente pesos de atención (57.24 MB); no es un modelo autónomo y exige el backbone `Qwen/Qwen2.5-0.5B` y la librería NeuralOps para funcionar.
- La métrica de perplejidad 150.68 está marcada como no verificada en el `model-index`; no hay benchmarks de tareas downstream (MMLU, HumanEval, GSM8K).
- El entrenamiento se realizó exclusivamente sobre WikiText-2 en inglés, con `seq_len=512`; el rendimiento fuera de ese dominio y en otros idiomas no está evaluado.
- `PHANTOMAttention` no soporta GQA nativo ni rotary embeddings según el perfil del módulo, lo que puede afectar a la fidelidad posicional respecto al Qwen2.5 original.
- La perplejidad post-destilación (150.68) es alta en términos absolutos para un modelo de 0.5B, lo que sugiere una recuperación parcial tras la cirugía; no se compara con la perplejidad del Qwen2.5-0.5B sin modificar.
- Riesgo de alucinación y sesgos: no documentados; al ser un modelo de 0.5B entrenado solo en WikiText-2, la generación abierta puede ser incoherente.
- Licencia MIT declarada en la ficha, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según Qwen); conviene verificar la compatibilidad para uso comercial.
- La librería `neuralops` no es estándar en el ecosistema; el código de carga depende de `scripts.benchmarks.qwen_zoo_train_mix` y del repositorio `tahamajs/NeuralOps`, lo que añade riesgo de mantenimiento.
- La model card cita el repo `tahamajs/qwen-2.5-0.5b-phantom-wikitext2` en los ejemplos, mientras que el ID publicado es `Hooshaai/qwen-2.5-0.5b-phantom-wikitext2`; hay que ajustar las rutas en los scripts.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-phantom-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
