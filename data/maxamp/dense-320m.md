# maxamp/dense-320m

## Resumen

Dense 320M es un modelo de lenguaje base de 320,9 millones de parámetros con arquitectura Qwen3, entrenado desde cero por el desarrollador independiente maxamp. Forma parte de un par experimental emparejado junto a un modelo MoE de 944M totales y 321M activos, entrenados ambos sobre exactamente los mismos datos, tokens, schedule y hardware, de modo que la comparación aísla la diferencia entre denso y mezcla de expertos con el mismo coste de cómputo por token.

Se trata de un modelo preentrenado (no instruido ni alineado), con 24,5 mil millones de tokens de entrenamiento sobre un mix de datos públicos (FineWeb-Edu, Cosmopedia-v2, FineMath, corpus de código de OpenCoder). Su interés es doble: por un lado, sirve como referencia reproducible para estudiar el escalado de modelos pequeños; por otro, su licencia Apache 2.0 y su reducido tamaño lo hacen utilizable como base para fine-tuning en entornos con recursos limitados.

El contexto es de 2048 tokens, el vocabulario es de 49.152 entradas con embeddings atados (tokenizer de SmolLM2) y el modelo está disponible únicamente en inglés. No es un modelo para producción conversacional: es una pieza de investigación y una base de partida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, Qwen3 (`Qwen3ForCausalLM`) |
| Parametros totales | 320.917.504 (320,9M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens (RoPE theta = 100.000, QK-norm) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en bf16 se puede cuantizar con herramientas estandar (GGUF, GPTQ, AWQ) sin receta oficial publicada |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso decoder-only de 24 capas, dimensión oculta 1024, 16 cabezas de atención con 4 cabezas KV (GQA), dimensión de cabeza 64 y FFN SwiGLU de 2816. Usa RoPE con theta 100.000, normalización QK y embeddings atados con un vocabulario de 49.152 tokens (tokenizer de SmolLM2). El entrenamiento se realizó en bf16 con pesos maestros y estado del optimizador en fp32, sobre 2 GPUs RTX PRO 6000 Blackwell de 96 GB.

Se entrenaron 24,5 mil millones de tokens en 43.200 pasos de 524.288 tokens más un cool-down de 3.600 pasos. El optimizador combina Muon para matrices y AdamW para embeddings y normas, con warm-up de 1.000 pasos, tasa constante de 4e-3 y decaimiento 1−sqrt. El mix de datos es completamente público: FineWeb-Edu-dedup 62% y Cosmopedia-v2 10% (smollm-corpus), FineMath-4+ / InfiWebMath-4+ 12%, opc-fineweb-code-corpus 10% y opc-annealing-corpus 6%. No se aplicó RLHF ni DPO: es un modelo base sin alineamiento.

## Capacidades

- Generación de texto en inglés: continuación de texto y modelado de lenguaje general.
- Razonamiento básico de sentido común y comprensión lectora a nivel de modelo de ~300M (ARC-Easy, HellaSwag, PIQA).
- Conocimiento factual limitado (probe propio de 180 hechos con 80,0 de acierto).
- Aritmética simple (probe de 300 ítems con 34,7 de acierto).
- Generación de código a nivel básico (HumanEval pass@1 de 4,9).
- No soporta tool calling ni function calling de forma nativa.
- No tiene modo de razonamiento (thinking), visión, audio ni capacidades multimodales.
- No es multilingüe: solo inglés.
- No está instruido ni alineado; no sigue instrucciones de forma fiable.

## Casos de uso

- Investigación sobre escalado de modelos pequeños: sirve como checkpoint de referencia denso para comparar contra el MoE emparejado (944M totales / 321M activos) con el mismo cómputo por token, aislando el efecto de la arquitectura.
- Base para fine-tuning supervisado: al ser un modelo base Apache 2.0 de 320M, se puede adaptar con SFT o LoRA a tareas concretas (clasificación, extracción, resumen) en una sola GPU consumer.
- Experimentos de destilación: su tamaño reducido y su tokenizer de 49.152 entradas lo hacen un alumno manejable para destilar modelos mayores en inglés.
- Evaluación de técnicas de entrenamiento: el repositorio de código y el kit de evaluación asociados permiten reproducir el pipeline (Muon + AdamW, schedule 1−sqrt) y probar variantes.
- Prototipado rápido de pipelines de generación de texto: con 0,6 GB de pesos en bf16 se carga en cualquier entorno y permite validar integraciones de transformers o text-generation-inference antes de pasar a modelos mayores.
- Estudio de la brecha denso vs MoE: los benchmarks publicados (HellaSwag, ARC, PIQA, HumanEval) permiten analizar empíricamente cómo se reparte la capacidad entre parámetros totales y activos en regímenes de ~25B tokens.

## Benchmarks y rendimiento

Resultados tras el cool-down final, con el mismo harness para todos los modelos (lm-evaluation-harness, zero-shot, acc_norm cuando está disponible; Facts, Arithmetic y consistencia son probes propios):

| Benchmark | Dense 320M | MoE 944M-A321M | SmolLM2-360M | Pythia-410M @25B tok | Granite-3.0-1B-A400M |
|---|---|---|---|---|---|
| HellaSwag | 43,9 | 48,1 | 56,2 | 32,7 | 64,8 |
| ARC-Easy | 56,9 | 60,9 | 68,1 | 43,0 | 68,6 |
| ARC-Challenge | 29,6 | 33,6 | 37,8 | 22,1 | 37,3 |
| PIQA | 68,4 | 69,8 | 71,8 | 63,6 | 75,5 |
| WinoGrande | 51,9 | 54,4 | 58,7 | 50,7 | 62,0 |
| MMLU (A/B/C/D) | 25,4 | 25,3 | 25,4 | 23,1 | 25,3 |
| MMLU (continuación) | 28,5 | 30,2 | 34,0 | 25,7 | 34,8 |
| Facts (180) | 80,0 | 88,3 | 93,3 | 28,9 | 90,0 |
| Arithmetic (300) | 34,7 | 66,7 | 76,7 | 0,0 | 91,0 |
| Yes/no consistency (25 pares) | 12,0 | 12,0 | 28,0 | 12,0 | 36,0 |
| GSM8K (5-shot, 400) | 2,5 | 2,2 | 5,2 | 2,5 | 23,8 |
| HumanEval pass@1 | 4,9 | 7,9 | 11,0 | 0,6 | 21,3 |

El propio autor advierte que con pocos miles de ítems las diferencias por debajo de 1-2 puntos están dentro del ruido y que MMLU está cerca del azar (25%) para todos los modelos de este tamaño. El modelo queda por debajo de SmolLM2-360M y Granite-3.0-1B-A400M en la mayoría de tareas, y por encima de Pythia-410M al mismo número de tokens en comprensión lectora y hechos.

## Requisitos de hardware

- Inferencia en bf16: aproximadamente 0,64 GB de VRAM solo para pesos, más overhead de activaciones y KV cache; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- Cuantizado a 8 bits: ~0,35 GB; a 4 bits: ~0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso CPU para uso puntual; no requiere A100 ni H100.
- Cabe en GPU consumer sin problema, incluidas GPUs de gama baja y portátiles.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (el repo declara compatibilidad con endpoints), llama.cpp/Ollama vía conversión a GGUF, y vLLM para servir en lote.
- Latencia y throughput: no se han publicado cifras en la información disponible; por el tamaño del modelo se espera throughput alto en GPU consumer, pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HellaSwag | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Dense 320M | 320,9M densos | 2048 | 43,9 | 4,9 | Apache 2.0 | Hugging Face |
| MoE 944M-A321M (mismo autor) | 944M totales / 321M activos | 2048 | 48,1 | 7,9 | Apache 2.0 (según par emparejado) | Hugging Face |
| SmolLM2-360M | 360M densos | 2048 (modelo base) | 56,2 | 11,0 | Apache 2.0 | Hugging Face |
| Pythia-410M @25B tok | 410M densos | 2048 | 32,7 | 0,6 | Apache 2.0 | Hugging Face |
| Granite-3.0-1B-A400M | 1B totales / 400M activos | 4096 | 64,8 | 21,3 | Apache 2.0 | Hugging Face |

La comparación directa más informativa es con su par MoE: con el mismo cómputo por token, el MoE supera al denso en HellaSwag (+4,2), ARC-Easy (+4,0), HumanEval (+3,0) y Arithmetic (+32,0), mientras que el denso solo iguala o supera ligeramente en MMLU A/B/C/D. Frente a SmolLM2-360M y Granite-3.0-1B-A400M, el Dense 320M queda por detrás en casi todas las tareas.

## Limitaciones y advertencias

- Modelo base sin instruir: no sigue instrucciones ni mantiene formato conversacional de forma fiable; requiere fine-tuning para uso en tareas.
- Solo inglés: no hay capacidades multilingües declaradas.
- Contexto corto: 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo alto de alucinación: el probe de consistencia sí/no da 12,0 sobre 25 pares y el conocimiento factual es limitado (80,0 en 180 hechos).
- Razonamiento matemático y de código muy débil: GSM8K 2,5 y HumanEval 4,9; no apto para tareas de producción en esos dominios.
- MMLU cerca del azar (25,4): no debe interpretarse como conocimiento general fiable.
- Sin datos publicados sobre sesgos; al entrenarse sobre corpus web en inglés es esperable heredar sesgos de esas fuentes.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; es un experimento de investigación.
- Sin cifras de latencia ni throughput publicadas, y sin receta oficial de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxamp/dense-320m
- Modelo MoE emparejado: https://huggingface.co/maxamp/moe-944m-a321m
- Write-up denso vs MoE: https://curreri.cc/dense-vs-moe
- Código y kit de evaluación: https://github.com/j-curreri/lm-train
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset opc-fineweb-code-corpus: https://huggingface.co/datasets/OpenCoder-LLM/opc-fineweb-code-corpus
- Dataset opc-annealing-corpus: https://huggingface.co/datasets/OpenCoder-LLM/opc-annealing-corpus
