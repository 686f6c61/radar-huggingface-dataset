# Hooshaai/qwen-2.5-0.5b-mqa-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-mqa-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (Hoosha AI / Mohammad Taha Majlesi) ha sustituido quirúrgicamente los bloques de atención de 18 de las 24 capas del decoder por una implementación de Multi-Query Attention (MQA) del registro `ATTENTION_REGISTRY` del framework NeuralOps. Las 6 capas restantes conservan atención cuadrática completa como anclas, siguiendo un patrón híbrido `hybrid_3_1`. El objetivo es reducir el coste del KV-cache y acelerar la inferencia manteniendo la calidad mediante destilación de conocimiento en dos etapas.

El modelo no se publica como pesos completos, sino como un artefacto de solo atención (`attention_weights.safetensors`, 82,27 MB) que debe cargarse sobre el modelo base Qwen2.5-0.5B tras aplicar la cirugía de atención. Se entrenó sobre WikiText-2 (`Salesforce/wikitext`, split de validación) y alcanza una perplejidad de 205,89 en validación, frente a una línea base post-cirugía sin destilar de 541.890,55. Es relevante como experimento reproducible de sustitución modular de mecanismos de atención y como referencia para técnicas de recuperación de calidad tras cirugía arquitectónica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atención híbrida: 18/24 capas con MQA (`MultiQueryAttention`) y 6/24 capas con atención cuadrática completa (patrón `hybrid_3_1`) |
| Parametros totales | No disponible de forma explícita; el modelo base Qwen2.5-0.5B tiene ~0,5B parámetros. El repo contiene solo pesos de atención (82,27 MB) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (el entrenamiento usó `seq_len=512`; el contexto nativo del modelo base no se declara en la información proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, 82,27 MB), más `config.json` (2,2 KB) y `tokenizer.json` (10,89 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only con 24 capas, `hidden_size=896`, 14 cabezas de consulta (`query heads`), 2 cabezas KV (`KV heads`) y `head_dim=64`. La cirugía reemplaza la atención de 18 capas por MQA, donde una única cabeza KV se comparte entre las 14 cabezas de consulta, lo que reduce el KV-cache en un factor de hasta 12x y disminuye las lecturas de memoria en inferencia. Las capas en los índices `[3, 7, 11, 15, 19, 23]` mantienen atención cuadrática completa como anclas. El `QwenAttentionAdapter` gestiona la expansión de cabezas KV (14:2) y el contrato de `o_proj` único.

El entrenamiento consistió en destilación de conocimiento en dos etapas sobre WikiText-2: Stage 1 (alineación con backbone congelado, 157 pasos, 54,3 s) con `lm_head` bypassado y pérdida MSE + coseno por capa (peso 0,25); Stage 2 (KD de representación multicapa, 360 pasos, 125,8 s) con peso 0,50. En total 517 pasos en 180,3 s con `seq_len=512`, `grad_accum=4`, `topk=64`, autocast FP16 y parámetros maestros del estudiante en FP32, con un pico de VRAM de 12.234 MB. La perplejidad pasó de 541.890,55 (Stage 0, post-cirugía sin destilar) a 205,89 tras el KD.

## Capacidades

- Generación de texto causal autorregresiva (pipeline `text-generation`).
- Atención causal, bidireccional y cross-attention soportadas por el módulo MQA (`supports_causal`, `supports_bidirectional`, `supports_cross_attention`).
- Soporte nativo de GQA y RoPE (`supports_gqa`, `supports_rope`).
- Operador de atención personalizado (`is_custom_attention`).
- Capacidad conversacional heredada del modelo base Qwen2.5-0.5B (tag `conversational`).
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento en la información proporcionada.
- Capacidad multilingüe: solo inglés declarado (`en`).

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como banco de pruebas reproducible para medir el impacto de sustituir GQA por MQA en un modelo de 0,5B y evaluar la recuperación de perplejidad mediante KD.
- Inferencia con memoria limitada: la reducción del KV-cache (hasta 12x en las capas MQA) permite servir secuencias más largas o mayor batch en GPUs con poca VRAM, útil en entornos de prototipado.
- Evaluación de frameworks de cirugía modular: permite validar el flujo de `NeuralOps` (`apply_qwen_attention_surgery`, `load_surgeried_model`) y el contrato `QwenAttentionAdapter` en un caso real con métricas de perplejidad.
- Docencia y experimentación en destilación de conocimiento: las dos etapas documentadas (alineación con backbone congelado y KD multicapa) sirven como ejemplo práctico de recuperación de calidad tras modificar la arquitectura.
- Generación de texto en inglés de bajo coste: para tareas simples de continuación o chat en inglés donde el presupuesto de cómputo es reducido y no se requiere alta calidad.
- Benchmarking comparativo de mecanismos de atención: el patrón `hybrid_3_1` permite comparar capas MQA frente a capas cuadráticas dentro del mismo modelo y analizar el compromiso calidad/eficiencia.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validación (WikiText-2) | `Salesforce/wikitext`, `wikitext-2-raw-v1`, split validation | 205,89 |

Telemetría de entrenamiento declarada:

| Etapa | Valor | Notas |
|---|---|---|
| PPL causal pre-KD (Stage 0) | 541890,55 | Línea base post-cirugía sin destilar |
| PPL causal post-KD | 205,89 | Perplejidad final de validación |
| Delta de perplejidad | -541684,67 | Recuperación tras KD |
| Stage 1 (alineación con backbone congelado) | 157 pasos (54,3 s) | `lm_head` bypassado; MSE + coseno por capa (0,25) |
| Stage 2 (KD de representación multicapa) | 360 pasos (125,8 s) | MSE + coseno por capa (0,50) |
| Pasos y tiempo totales | 517 pasos / 180,3 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| Pico de VRAM | 12234 MB | Autocast FP16 con parámetros maestros FP32 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El entrenamiento consumió un pico de 12.234 MB en FP16 con parámetros maestros FP32; la inferencia en FP16 de un modelo de 0,5B debería requerir bastante menos, pero no se declara cifra concreta.
- GPU recomendadas: no disponible. El entrenamiento documentado cabe en GPUs de ~12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, A10).
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de 0,5B, aunque no se aporta medición específica.
- Opciones de despliegue: el flujo documentado usa `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) junto con la cirugía de atención de NeuralOps y `safetensors`; también se ofrece `neuralops.hub.load_surgeried_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Atención | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-mqa-wikitext2` | ~0,5B (base) | No disponible | MQA híbrida (18/24 capas) | MIT | Pesos de atención sobre Qwen2.5-0.5B |
| `Qwen/Qwen2.5-0.5B` | ~0,5B | No disponible en esta ficha | GQA (14 query, 2 KV heads) | No disponible en esta ficha | Pesos completos en Hugging Face |
| Alternativas de 0,5B (p. ej. familias Llama, Gemma, Phi) | ~0,5B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento entre este checkpoint y alternativas en la información proporcionada.

## Limitaciones y advertencias

- El repo contiene únicamente pesos de atención (`attention_weights.safetensors`); es imprescindible cargar el modelo base `Qwen/Qwen2.5-0.5B` y aplicar la cirugía antes de cargar los pesos. No es un checkpoint autónomo.
- La perplejidad de 205,89 en WikiText-2 es alta en términos absolutos y el resultado está marcado como no verificado (`verified: false`); debe tratarse como dato declarado por el autor.
- El entrenamiento se realizó únicamente sobre WikiText-2 con `seq_len=512`; no hay evidencia de generalización a otras tareas o dominios.
- Idioma limitado a inglés (`en`); no se declara soporte multilingüe.
- No se declaran capacidades de tool calling, agentes, visión ni razonamiento avanzado.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un modelo de 0,5B, la calidad de generación es limitada.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse por separado.
- El autor y el repositorio referenciado en la model card (`tahamajs/...`) no coinciden con el ID del repo (`Hooshaai/...`); conviene verificar la procedencia antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-mqa-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organización en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
