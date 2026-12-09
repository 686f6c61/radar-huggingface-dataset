# maxamp/dense-320m-chat

## Resumen

Dense 320M Chat es la versión ajustada por instrucciones del modelo base maxamp/dense-320m, un transformer denso de 320,9 millones de parámetros entrenado desde cero por el desarrollador independiente maxamp. Se presenta como la mitad de un par experimental emparejado junto con un modelo MoE de 944M totales y 321M activos, entrenados con los mismos datos, el mismo número de tokens, el mismo schedule y el mismo hardware, de modo que la comparación aísla la diferencia entre arquitectura densa y mezcla de expertos con el mismo coste de cómputo por token.

El modelo sigue la arquitectura Qwen3 (Qwen3ForCausalLM): 24 capas, dimensión oculta de 1024, 16 cabezas de atención con 4 cabezas KV, dimensión de cabeza 64, FFN SwiGLU de 2816 y vocabulario de 49.152 tokens con embeddings atados. El contexto es de 2048 tokens con RoPE (theta = 100.000) y QK-norm. El preentrenamiento consumió 24,5B tokens sobre un mix de datos públicos (FineWeb-Edu, Cosmopedia-v2, FineMath, corpus de código OpenCoder).

La relevancia de este modelo es fundamentalmente investigadora: es un punto de referencia pequeño, reproducible y con licencia Apache-2.0 que permite estudiar el efecto del ajuste por instrucciones y comparar denso frente a MoE a escala reducida. No está pensado para producción: sus propios autores advierten de errores factuales frecuentes, ausencia de ajuste de seguridad y soporte exclusivo de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen3 (Qwen3ForCausalLM) |
| Parametros totales | 320.917.504 (320,9M) |
| Parametros activos | No aplica (modelo denso; todos los parámetros activos) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors; el ejemplo de la model card usa bfloat16) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso decoder-only con la topología de Qwen3: 24 capas, hidden size de 1024, 16 cabezas de consulta y 4 cabezas de clave/valor (GQA), dimensión de cabeza 64, FFN SwiGLU con dimensión intermedia de 2816, vocabulario de 49.152 tokens con el tokenizador de SmolLM2 y embeddings atados. Incorpora RoPE con theta de 100.000 y QK-norm. El preentrenamiento se realizó sobre 24,5B tokens (43.200 pasos de 524.288 tokens más un cool-down de 3.600 pasos) con optimizador Muon para matrices y AdamW para embeddings y normas, schedule de warm-up de 1.000 pasos, tasa constante de 4e-3 y cool-down 1−sqrt, en precisión bf16 con pesos maestros y estado del optimizador en fp32, sobre 2 GPUs RTX PRO 6000 Blackwell de 96 GB.

El mix de datos es íntegramente público: FineWeb-Edu-dedup al 62% y Cosmopedia-v2 al 10% (smollm-corpus), FineMath-4+ e InfiWebMath-4+ al 12%, opc-fineweb-code-corpus al 10% y opc-annealing-corpus al 6%. El ajuste por instrucciones se hizo durante 1 época sobre 40.000 ejemplos extraídos de un pool de 170K: 143K respuestas generadas por Qwen4-35B-A3B (Apache-2.0) a partir de prompts de una taxonomía sintética de temas, 7.3K soluciones de GSM8K-train del mismo modelo (conservadas solo si la respuesta final coincidía con la referencia) y 20K problemas aritméticos programáticos. El formato de chat es ChatML (etiquetas im_start/im_end), con plantilla incluida en el repositorio.

## Capacidades

- Generación de texto conversacional en inglés con formato ChatML y soporte de conversaciones multi-turno.
- Razonamiento aritmético básico, reforzado específicamente mediante 20K problemas aritméticos programáticos y soluciones de GSM8K en el ajuste.
- Generación de código a nivel básico, favorecida por el 16% de corpus de código en el preentrenamiento.
- Respuesta a preguntas factuales simples (80,0 en el probe propio de 180 preguntas).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación sobre ajuste por instrucciones a pequeña escala: el modelo sirve como punto de control reproducible para estudiar cómo el SFT con datos sintéticos afecta a un modelo de 320M, gracias a que el pool de datos, el schedule y el harness de evaluación son públicos.
- Comparación denso frente a MoE con cómputo equiparable: al compartir datos, tokens y hardware con maxamp/moe-944m-a321m, permite aislar el efecto de la arquitectura en experimentos controlados.
- Clasificación y etiquetado de texto ligero en inglés: con 320M parámetros puede ejecutarse en CPU o en GPUs de gama baja para tareas de extracción de entidades o categorización simple donde la latencia importa más que la precisión.
- Generación de texto de relleno o prototipado rápido: útil para maquetar interfaces conversacionales y validar pipelines de inferencia (TGI, transformers) antes de migrar a modelos mayores.
- Enseñanza y demostraciones de entrenamiento desde cero: el repositorio de código y evaluación asociado (lm-train) permite reproducir el pipeline completo en hardware asequible.
- Pruebas de aritmética elemental controlada: con 34,7 de acierto en el probe aritmético propio, puede emplearse como baseline en experimentos sobre razonamiento numérico en modelos pequeños, siempre con verificación posterior.

## Benchmarks y rendimiento

Resultados tras el cool-down final, con el mismo harness para todos los modelos. Las métricas de HellaSwag, ARC, PIQA, WinoGrande, MMLU, GSM8K y HumanEval son zero-shot de lm-evaluation-harness (acc_norm donde está disponible); Facts, Arithmetic y consistencia son probes propios del autor.

| Benchmark | Dense 320M | MoE 944M-A321M | SmolLM2-360M | Granite-3.0-1B-A400M | GPT-2 Medium |
|---|---|---|---|---|---|
| HellaSwag | 43,9 | 48,1 | 56,2 | 64,8 | 39,3 |
| ARC-Easy | 56,9 | 60,9 | 68,1 | 68,6 | 44,0 |
| ARC-Challenge | 29,6 | 33,6 | 37,8 | 37,3 | 25,9 |
| PIQA | 68,4 | 69,8 | 71,8 | 75,5 | 65,4 |
| WinoGrande | 51,9 | 54,4 | 58,7 | 62,0 | 52,7 |
| MMLU (A/B/C/D) | 25,4 | 25,3 | 25,4 | 25,3 | 22,9 |
| MMLU (continuation) | 28,5 | 30,2 | 34,0 | 34,8 | 26,7 |
| Facts (180) | 80,0 | 88,3 | 93,3 | 90,0 | 45,6 |
| Arithmetic (300) | 34,7 | 66,7 | 76,7 | 91,0 | 0,0 |
| Yes/no consistency (25 pares) | 12,0 | 12,0 | 28,0 | 36,0 | 20,0 |
| GSM8K (5-shot, 400) | 2,5 | 2,2 | 5,2 | 23,8 | 1,2 |
| HumanEval pass@1 | 4,9 | 7,9 | 11,0 | 21,3 | 0,0 |

Además, el autor reporta una puntuación media de juez (1–10) sobre 115 preguntas (15 fijas y 100 reservadas) con dos jueces independientes: 1,94 con el juez Qwen4 y 2,29 con el juez GLM-5.3. El propio autor advierte que, con pocos miles de ítems, las diferencias por debajo de 1–2 puntos están dentro del ruido y que MMLU está cerca del azar (25%) para todos los modelos de este tamaño.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 0,65 GB solo para los pesos (320,9M parámetros); en la práctica, con caché KV para 2048 tokens, cabe holgadamente por debajo de 2 GB.
- En cuantización de 8 bits o 4 bits el modelo ocuparía del orden de 0,35 GB y 0,2 GB respectivamente, aunque el autor no publica pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, T4, L4); también funciona en CPU para inferencia de baja concurrencia.
- Cabe en cualquier GPU de consumo actual e incluso en placas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (soporte nativo, con `dtype="bfloat16"`), text-generation-inference (el modelo lleva la etiqueta text-generation-inference y endpoints_compatible), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque no se documenta su publicación.
- Latencia y throughput: no se han publicado mediciones en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HellaSwag | MMLU (cont.) | HumanEval | Licencia |
|---|---|---|---|---|---|---|
| Dense 320M Chat | 320,9M densos | 2048 | 43,9 | 28,5 | 4,9 | Apache-2.0 |
| MoE 944M-A321M (mismo autor) | 944M totales / 321M activos | 2048 | 48,1 | 30,2 | 7,9 | Apache-2.0 (según model card del par) |
| SmolLM2-360M | 360M densos | 2048 (no confirmado en la información) | 56,2 | 34,0 | 11,0 | Apache-2.0 |
| Granite-3.0-1B-A400M | 1B totales / 400M activos | no disponible | 64,8 | 34,8 | 21,3 | Apache-2.0 |

El modelo queda por debajo de SmolLM2-360M y de Granite-3.0-1B-A400M en la mayoría de benchmarks de conocimiento y código, y por encima de GPT-2 Medium y de los checkpoints de Pythia a 25B tokens en varias tareas. Su valor comparativo principal es el par controlado con el MoE del mismo autor, que supera al denso en casi todas las métricas con el mismo cómputo por token.

## Limitaciones y advertencias

- Errores factuales frecuentes: el propio autor califica estos modelos como de investigación y pequeños, con propensión alta a la alucinación.
- Sin ajuste de seguridad: no se ha aplicado RLHF ni filtros de contenido; no es apto para aplicaciones orientadas al público sin capas adicionales de moderación.
- Solo inglés: no se ha entrenado ni evaluado en otros idiomas.
- Contexto corto de 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Rendimiento débil en matemáticas y código: GSM8K 2,5 y HumanEval 4,9, muy por debajo de modelos del mismo tamaño como SmolLM2-360M.
- Consistencia baja en preguntas de sí/no (12,0 sobre 25 pares), lo que indica fragilidad en razonamiento lógico simple.
- MMLU cerca del azar (25,4), por lo que no debe usarse como fuente de conocimiento enciclopédico.
- Licencia Apache-2.0 permite uso comercial, pero las condiciones de los datos de ajuste (generados por Qwen4-35B-A3B, Apache-2.0, y GSM8K, MIT) deben verificarse para despliegues en producción.
- Sin datos publicados sobre cuantizaciones GGUF ni sobre latencia, lo que limita la planificación de despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxamp/dense-320m-chat
- Modelo base: https://huggingface.co/maxamp/dense-320m
- Modelo MoE emparejado: https://huggingface.co/maxamp/moe-944m-a321m
- Write-up denso frente a MoE: https://curreri.cc/dense-vs-moe
- Código y kit de evaluación: https://github.com/j-curreri/lm-train
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset opc-fineweb-code-corpus: https://huggingface.co/datasets/OpenCoder-LLM/opc-fineweb-code-corpus
- Dataset opc-annealing-corpus: https://huggingface.co/datasets/OpenCoder-LLM/opc-annealing-corpus
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
