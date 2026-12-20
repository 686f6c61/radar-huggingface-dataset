# Hooshaai/qwen-2.5-0.5b-landmark-local-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-landmark-local-attention-wikitext2` es un checkpoint experimental de Qwen2.5-0.5B publicado por Hoosha AI (Mohammad Taha Majlesi) dentro del proyecto NeuralOps Attention Zoo. El modelo parte de `Qwen/Qwen2.5-0.5B` y sustituye quirúrgicamente los bloques de atención de 18 de sus 24 capas por un operador propio denominado `LandmarkLocalAttention` (LEKAv2, Linear-time Efficient Kernel Attention with Landmark Distillation), un mecanismo de atención subcuadrática de coste lineal. Las 6 capas restantes conservan atención cuadrática completa como anclas, siguiendo un patrón híbrido 3:1.

El checkpoint se ha destilado sobre WikiText-2 (`wikitext-2-raw-v1`) mediante un proceso de knowledge distillation en dos etapas, partiendo de una perplejidad de 49.261,89 tras la cirugía y alcanzando 242,57 en validación. Es relevante porque documenta de forma transparente el coste real de reemplazar atención cuadrática por operadores lineales en un transformer ya entrenado, y sirve como referencia reproducible para investigar atención subcuadrática y técnicas de recuperación post-cirugía.

El modelo es pequeño (0,5B parámetros), está orientado a generación de texto causal en inglés y se distribuye con licencia MIT. No es un modelo de propósito general listo para producción: es un artefacto de investigación sobre arquitecturas de atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 con atención híbrida 3:1 (18/24 capas con `LandmarkLocalAttention`, 6/24 capas con atención cuadrática completa) |
| Parametros totales | 0,5B (heredados de Qwen2.5-0.5B; el autor no desglosa el recuento exacto tras la cirugía) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible explícitamente; el entrenamiento de destilación usó `seq_len=512` |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en FP16/BF16; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (920,90 MB) y `attention_weights.safetensors` (73,14 MB) |

## Arquitectura y entrenamiento

La arquitectura base es Qwen2.5-0.5B: un transformer decoder-only con 24 capas, `hidden_size=896`, 14 cabezas de consulta y 2 cabezas KV (GQA), con `head_dim=64`. Sobre esa base, NeuralOps aplica una "cirugía" de atención mediante `QwenAttentionAdapter`, que sustituye las proyecciones `Qwen2Attention` por el operador `LandmarkLocalAttention` en 18 capas y preserva atención cuadrática en los índices `[3, 7, 11, 15, 19, 23]`. El adaptador realiza una expansión automática de cabezas KV (14:2 GQA) y respeta el contrato de `o_proj` único. El operador soporta atención causal, bidireccional, cross-attention y GQA nativo; el soporte de RoPE figura como no aplicable.

El entrenamiento consiste en una destilación de conocimiento en dos etapas desde el modelo base hacia el modelo operado. La etapa 1 (alineación con backbone congelado) ejecutó 89 pasos en 54,2 s con `lm_head` desactivado y pérdida MSE + coseno por capa (peso 0,25). La etapa 2 (destilación multi-capa de representaciones) ejecutó 205 pasos en 126,0 s con MSE + coseno (peso 0,50). En total, 294 pasos y 180,6 s con `seq_len=512`, `grad_accum=4` y `topk=64`. El pico de VRAM fue de 21.885 MB en FP16 autocast con parámetros maestros en FP32. La perplejidad causal pasó de 49.261,89 (baseline zero-shot tras la cirugía) a 242,57 tras la destilación, una delta de -49.019,32.

## Capacidades

- Generación de texto causal autorregresiva en inglés.
- Atención lineal/subcuadrática en 18 de las 24 capas mediante `LandmarkLocalAttention` (LEKAv2), con 6 capas de atención cuadrática completa como anclas.
- Soporte nativo de atención causal, bidireccional y cross-attention a nivel de operador.
- Soporte nativo de GQA (14 cabezas de consulta, 2 cabezas KV, con expansión automática en el adaptador).
- Capacidad conversacional heredada del pipeline `text-generation` de Qwen2.5-0.5B, aunque el ajuste se ha realizado exclusivamente sobre WikiText-2.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint permite medir empíricamente el coste de sustituir atención cuadrática por un operador lineal en un transformer preentrenado, comparando la perplejidad antes (49.261,89) y después (242,57) de la destilación.
- Reproducción de cirugía de atención: el código de `apply_qwen_attention_surgery` con patrón `hybrid_3_1` permite replicar el reemplazo de bloques de atención en otros checkpoints Qwen2.5 y estudiar la transferibilidad del operador.
- Benchmark de destilación de conocimiento: las dos etapas (alineación con backbone congelado y destilación multi-capa) sirven como receta reproducible para recuperar modelos dañados tras modificaciones arquitectónicas.
- Experimentos de ablación sobre patrones híbridos: la preservación de 6 capas cuadráticas en índices concretos permite estudiar qué capas son críticas para mantener la calidad tras la sustitución.
- Prototipado de modelos ligeros en entornos con recursos limitados: con 0,5B parámetros y pesos de 920,90 MB en `pytorch_model.bin`, cabe en GPUs de consumo para pruebas de concepto, aunque la calidad de generación está muy degradada respecto al base.
- Docencia y formación: ejemplo didáctico de cómo se modifica un transformer a nivel de bloques de atención y cómo se evalúa el impacto con perplejidad en WikiText-2.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| WikiText-2 (`wikitext-2-raw-v1`, validation) | Perplejidad | 242,57 |

Telemetría de destilación declarada por el autor:

| Etapa | Metrica | Valor |
|---|---|---|
| Stage 0 (post-cirugía, zero-shot) | Perplejidad causal | 49.261,89 |
| Post-KD | Perplejidad causal | 242,57 |
| Delta | Perplejidad | -49.019,32 |
| Stage 1 | Pasos / tiempo | 89 / 54,2 s |
| Stage 2 | Pasos / tiempo | 205 / 126,0 s |
| Total | Pasos / tiempo | 294 / 180,6 s |
| Pico VRAM | Memoria | 21.885 MB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en FP16 para los pesos (920,90 MB de `pytorch_model.bin` más 73,14 MB de `attention_weights.safetensors`), con overhead adicional de activaciones y KV cache según longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM efectiva para inferencia en FP16; el entrenamiento de destilación requirió un pico de 21.885 MB, lo que apunta a una GPU de 24 GB (por ejemplo, RTX 3090/4090 o A10/A5000) o superior.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares; también en GPUs integradas con suficiente memoria compartida, aunque con latencia alta.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El autor proporciona dos vías: (1) cargar `Qwen/Qwen2.5-0.5B` con `transformers` y aplicar `apply_qwen_attention_surgery` antes de cargar los pesos del checkpoint; (2) usar `neuralops.hub.load_surgeried_model` desde el Hub de Hugging Face.
- Latencia y throughput: no disponibles. El autor solo reporta tiempos de entrenamiento (180,6 s totales para 294 pasos con `seq_len=512`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-landmark-local-attention-wikitext2` | 0,5B | No disponible (entrenado con `seq_len=512`) | 242,57 (validation, autor) | MIT | Hugging Face |
| `Qwen/Qwen2.5-0.5B` (base) | 0,5B | 32.768 tokens (según especificación de Qwen2.5) | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Otros modelos de 0,5B con atención lineal | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el modelo base no es posible con los datos disponibles: la model card no reporta la perplejidad de `Qwen/Qwen2.5-0.5B` sin cirugía en WikiText-2, por lo que no se puede cuantificar la pérdida neta atribuible al operador `LandmarkLocalAttention` frente a la recuperación lograda por la destilación.

## Limitaciones y advertencias

- Calidad de generación muy degradada: una perplejidad de 242,57 en WikiText-2 es muy alta para un modelo de 0,5B; el checkpoint no está pensado para uso en producción ni para tareas de generación abierta.
- Entrenado exclusivamente sobre WikiText-2: el ajuste se limita a un corpus enciclopédico en inglés, lo que reduce la generalización a otros dominios (código, diálogo, matemáticas).
- Solo inglés: la model card declara `language: en`; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación elevado: la perplejidad alta y el ajuste estrecho sobre WikiText-2 implican una generación poco fiable y propensa a incoherencias.
- Sin cuantizaciones publicadas: no hay GGUF, GPTQ, AWQ ni versiones cuantizadas; el despliegue en `llama.cpp` u Ollama no está soportado de forma documentada.
- Dependencia de código externo: la carga requiere el repositorio NeuralOps (`apply_qwen_attention_surgery` o `neuralops.hub.load_surgeried_model`), lo que añade una dependencia no estándar frente a `transformers` puro.
- Soporte de RoPE marcado como "N/A" en la tabla de capacidades del módulo: conviene verificar el comportamiento posicional real antes de usarlo con secuencias largas.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-0.5B se distribuye bajo Apache 2.0; el usuario debe cumplir ambas.
- Sin benchmarks de tareas downstream (MMLU, HumanEval, GSM8K): no hay evidencia de capacidades de razonamiento, código o matemáticas.
- Repositorio de bajo uso (78 descargas, 0 likes en el momento de la consulta): no hay validación comunitaria independiente de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-landmark-local-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia MIT en GitHub: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
