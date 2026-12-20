# Hooshaai/qwen-2.5-0.5b-svd-linear-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-svd-linear-attention-wikitext2` es un checkpoint experimental publicado por Hoosha AI (Mohammad Taha Majlesi) que parte de `Qwen/Qwen2.5-0.5B` y sustituye quirúrgicamente 18 de sus 24 capas de atención por un módulo de atención lineal factorizada por SVD (`svd_linear_attention`) perteneciente al registro de atención de NeuralOps. El objetivo es validar la viabilidad de reemplazar atención cuadrática por alternativas subcuadráticas en un transformer ya entrenado, manteniendo un subconjunto de capas de atención completa como anclas.

El modelo no es un modelo de propósito general listo para producción: es un artefacto de investigación sobre cirugía de atención y destilación de conocimiento en dos etapas. Tras la sustitución, la perplejidad en WikiText-2 se dispara a 1.207.852,35 y la destilación la reduce a 3.158,09 en 421 pasos (180,4 segundos de entrenamiento), lo que sigue siendo un valor muy alto comparado con el modelo base. Su interés radica en la metodología y en la topología híbrida 3:1, no en la calidad final del texto generado.

El repositorio ocupa 0,1 GB y contiene únicamente los pesos de atención (`attention_weights.safetensors`, 76,62 MB), no un modelo completo: para ejecutarlo hay que cargar el Qwen2.5-0.5B original, aplicar la cirugía con `apply_qwen_attention_surgery` y cargar después los pesos destilados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 con atención híbrida 3:1 (18/24 capas con `svd_linear_attention`, 6/24 capas con atención cuadrática completa en índices 3, 7, 11, 15, 19, 23) |
| Parametros totales | 0,5B (heredados de Qwen2.5-0.5B; el repo solo distribuye pesos de atención de 76,62 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó `seq_len=512`; el contexto nativo de Qwen2.5-0.5B no se declara en la información proporcionada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el ejemplo de carga usa `torch.float16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 76,62 MB) más `config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen2 de 0,5B: 24 capas, `hidden_size=896`, 14 cabezas de query, 2 cabezas KV (GQA 7:1), `head_dim=64`. Sobre esa base se aplica una cirugía de atención con patrón `hybrid_3_1`: se sustituyen 18 de las 24 capas por el módulo `SVDLinearAttention` (atención lineal factorizada por SVD con gating de decaimiento exponencial opcional) mediante el adaptador `QwenAttentionAdapter`, que expande las cabezas KV 7x cuando es necesario y respeta el contrato de `o_proj` único. Las 6 capas restantes conservan atención cuadrática completa como anclas. El módulo declara soporte causal, bidireccional, cross-attention y GQA nativo, y no usa RoPE (`supports_rope: N/A`).

El entrenamiento es una destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`). La etapa 1 (alineación con backbone congelado) duró 128 pasos (54,3 s) con `lm_head` desactivado y pérdida MSE + coseno sobre estados ocultos por capa con peso 0,25. La etapa 2 (destilación de representaciones multicapa) duró 293 pasos (125,8 s) con peso 0,50. En total, 421 pasos en 180,4 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 16.839 MB en FP16 autocast y parámetros maestros en FP32. La perplejidad causal pasó de 1.207.852,35 (baseline cero-shot tras la cirugía) a 3.158,09 tras la destilación.

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada de Qwen2.5-0.5B pero degradada por la cirugía de atención.
- El módulo `SVDLinearAttention` soporta atención causal, bidireccional, cross-attention y GQA nativo a nivel de implementación.
- Conversacional y text-generation según el pipeline declarado (`text-generation`).
- No se declara soporte de tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio ni modo thinking.
- Multilingüismo: solo inglés declarado.
- Capacidad de investigación: sirve como banco de pruebas para evaluar atención subcuadrática sobre un backbone preentrenado.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint permite reproducir la cirugía `hybrid_3_1` sobre Qwen2.5-0.5B y medir el coste de reemplazar atención cuadrática por atención lineal factorizada por SVD, usando la perplejidad en WikiText-2 como métrica de referencia.
- Estudio de destilación de conocimiento: las métricas de las dos etapas (128 y 293 pasos, pérdidas MSE + coseno) permiten analizar cuánto recupera la destilación por capas tras una cirugía destructiva, con un baseline de PPL 1.207.852,35 frente a 3.158,09 final.
- Benchmarking de módulos de atención: al estar integrado en el registro `ATTENTION_REGISTRY` de NeuralOps, sirve para comparar `svd_linear_attention` frente a otras alternativas del zoo en igualdad de backbone y dataset.
- Validación de adaptadores GQA: el `QwenAttentionAdapter` con expansión 7x de cabezas KV y contrato de `o_proj` único puede probarse en este checkpoint para verificar compatibilidad con arquitecturas GQA.
- Docencia y experimentación con arquitecturas híbridas: el patrón 3:1 con anclas cuadráticas en índices fijos es un ejemplo concreto y reproducible de diseño híbrido para cursos o talleres de arquitecturas eficientes.
- Pruebas de infraestructura de carga modular: la API `load_surgeried_model` de NeuralOps y la carga manual con `apply_qwen_attention_surgery` permiten validar pipelines de carga de pesos parciales (`strict=False`) en entornos de investigación.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad (validación) | WikiText-2 (`wikitext-2-raw-v1`, split validation) | 3158.09 |
| Perplejidad pre-destilación (Stage 0) | WikiText-2 | 1207852.35 |
| Delta de perplejidad | WikiText-2 | -1204694.26 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 ronda 1 GB de pesos (0,5B parámetros); el repo solo aporta 76,62 MB de pesos de atención, por lo que hay que cargar además Qwen2.5-0.5B.
- VRAM de entrenamiento observada: 16.839 MB de pico con FP16 autocast y parámetros maestros en FP32, `seq_len=512` y `grad_accum=4`.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente para inferencia en FP16; para reproducir el entrenamiento se necesita al menos una GPU de 24 GB (RTX 3090/4090) o superior (A100, H100).
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares para inferencia.
- Opciones de despliegue: carga manual con `transformers` + `apply_qwen_attention_surgery` + `safetensors`, o la API `neuralops.hub.load_surgeried_model`. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el módulo de atención es personalizado (`is_custom_attention: Yes`) y no está en los kernels estándar.
- Latencia y throughput: no disponibles. El tiempo de entrenamiento (180,4 s para 421 pasos) no es extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-svd-linear-attention-wikitext2 | 0,5B | No disponible | 3158.09 | MIT | Hugging Face (pesos de atención) |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | No disponible en la información proporcionada | No disponible | No disponible en la información proporcionada | Hugging Face |
| Otros módulos del NeuralOps Attention Zoo | 0,5B (mismo backbone) | No disponible | No disponible | MIT (según repo NeuralOps) | Hugging Face / GitHub |

La comparación directa con el modelo base no es posible con los datos disponibles: la model card no reporta la perplejidad de Qwen2.5-0.5B en WikiText-2, solo la del checkpoint cirugizado antes y después de la destilación.

## Limitaciones y advertencias

- La perplejidad final (3.158,09) es muy alta para un modelo de 0,5B en WikiText-2, lo que indica que la calidad de generación está gravemente degradada respecto al backbone original; no es apto para producción.
- El repositorio no contiene un modelo completo: solo pesos de atención (76,62 MB). Sin el Qwen2.5-0.5B base y el código de NeuralOps (`apply_qwen_attention_surgery`, `QwenAttentionAdapter`) el checkpoint no es ejecutable.
- El módulo declara `supports_rope: N/A`, lo que puede afectar a la extrapolación de contexto más allá de la longitud de entrenamiento (`seq_len=512`).
- Entrenado únicamente en inglés y sobre WikiText-2, un corpus enciclopédico; el dominio y el multilingüismo son muy limitados.
- Riesgo alto de alucinación y texto incoherente dado el nivel de perplejidad.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.
- La licencia MIT cubre el artefacto, pero el uso del backbone Qwen2.5-0.5B está sujeto a la licencia del modelo base, que no se detalla en la información proporcionada.
- El código de ejemplo de la model card referencia un repo distinto (`tahamajs/qwen-2.5-0.5b-svd-linear-attention-wikitext2`) frente al ID publicado (`Hooshaai/qwen-2.5-0.5b-svd-linear-attention-wikitext2`), lo que puede causar errores de descarga si se copia tal cual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-svd-linear-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
