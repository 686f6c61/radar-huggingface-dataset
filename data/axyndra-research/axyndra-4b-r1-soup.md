# Axyndra-Research/Axyndra-4B-R1-Soup

## Resumen

Axyndra-4B-R1-Soup es un modelo de lenguaje de 4.022.468.096 parametros derivado de Qwen/Qwen3-4B mediante un "model soup" en espacio de pesos: la media aritmetica 50/50 en FP32 (reconvertida a BF16) de los 398 tensores de dos variantes entrenadas por Axyndra-Research, Axyndra-4B-R1 (SFT con Anchor-KL + RLVR con presupuesto adaptativo) y Axyndra-4B-R1-CatRLVR (catalyzed finetuning + RLVR con presupuesto adaptativo). El resultado es un checkpoint autocontenido en safetensors BF16, sin envoltorios LoRA, con la arquitectura exacta Qwen3ForCausalLM.

El modelo esta especializado en razonamiento matematico, competicion matematica y generacion de codigo, con soporte de modo thinking controlable mediante las etiquetas think del chat template de Qwen3. Su relevancia practica es que combina ambos linajes de entrenamiento en un unico checkpoint sin coste adicional de inferencia y sin barrera de modos aparente, reduciendo truncamientos en ventanas de 8192 tokens y mejorando el rendimiento con presupuestos ajustados de pensamiento.

Publicado el 24 de diciembre de 2026 y actualizado el 27 de diciembre de 2026, el checkpoint acumula 57 descargas y 0 likes en el Hub, con un tamano de repositorio de 8.1 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen3ForCausalLM, familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; los benchmarks se ejecutan con ventanas de 4096 y 8192 tokens |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en BF16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | ingles (tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, sin envoltorios LoRA); repo de 8.1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B: un transformer causal denso de 4B parametros con atencion y capas de la familia Qwen3, empaquetado como `Qwen3ForCausalLM` y sin modulos LoRA adjuntos. El checkpoint no se entrena de cero: es una fusion en espacio de pesos de dos modelos obtenidos por Axyndra-Research a partir del mismo base, promediando los 398 tensores de ambos en FP32 y convirtiendo el resultado a BF16. La receta exacta es `0.5 * Axyndra-4B-R1 (Anchor-KL SFT + Adaptive-Budget RLVR) + 0.5 * Axyndra-4B-R1-CatRLVR (Catalyzed Finetuning + Adaptive-Budget RLVR)`.

Los datasets citados en la model card son nvidia/OpenMathReasoning, open-r1/Mixture-of-Thoughts y HuggingFaceFW/fineweb-edu, lo que situa el entrenamiento en el eje de razonamiento matematico, cadenas de pensamiento y datos web educativos filtrados. El autor documenta el uso de RLVR (reinforcement learning con recompensa verificable) y de un presupuesto adaptativo de pensamiento; tambien se referencian tecnicas de weight averaging (model soup), catalyzed finetuning y el articulo asociado en Zenodo (DOI 10.5281/zenodo.25585237). La model card afirma que la media lineal entre dos objetivos SFT distintos presenta "zero mode barrier", es decir, que la fusion no degrada el rendimiento de ninguno de los dos linajes. El SHA-256 del fichero `model.safetensors` es `499ecd9539b5b6cb3fc27b92ae7850c84a2cabea98e75f571c11d10bd10d5d6b`, lo que permite verificar la reproducibilidad del artefacto.

## Capacidades

- Generacion de texto conversacional en ingles con chat template de Qwen3.
- Razonamiento matematico con modo thinking activable (`enable_thinking=True`) y control del presupuesto de tokens de pensamiento (por ejemplo, `think_2048` o `nothink_512`).
- Resolucion de problemas de competicion matematica (AIME, AMC, MATH).
- Generacion de codigo en Python, con evaluacion pass@1 en HumanEval y MBPP.
- Razonamiento multi-paso en cadena de pensamiento con salida final tras las etiquetas think.
- Inferencia determinista en modo greedy reproducible.
- No se documentan capacidades de vision, audio, tool calling ni uso como agente en la informacion proporcionada.

## Casos de uso

- Monitorizacion de ejercicios matematicos y evaluacion formativa: el modelo puede generar soluciones paso a paso en ingles, registrando la cadena de razonamiento en las etiquetas think y la respuesta en texto plano; los 38 truncamientos en 500 problemas a 8192 tokens permiten estimar la tasa de respuestas incompletas en produccion.
- Generacion de codigo asistida con presupuesto de pensamiento ajustado: con `max_new_tokens=2048` obtiene 85.7% pass@1 en HumanEval Dev (30/35) y 76% en MBPP (19/25), adecuado para asistentes de autocompletado donde la latencia debe permanecer por debajo de los 2048 tokens de salida.
- Tutor academico de competicion: para preguntas al estilo AIME o AMC, la combinacion de modo thinking y 8192 tokens de ventana permite resolver problemas de nivel olimpiada con rendimiento declarado del 50% en AIME 2024 y 82.5% en AMC 2023.
- Servicio de generacion textual educativa en ingles: el modelo cosecha una perplejidad de 21.16 sobre WikiText-2 con ventana de 4096 tokens, util como base para completions o resumenes de contenidos tecnicos de dominio educativo.
- Evaluacion comparativa de tecnicas de fusion de modelos: con el DOI y el SHA-256 documentados, el checkpoint sirve como referencia reproducible para experimentos de weight averaging, catalyzed finetuning y RLVR en modelos de 4B.
- Despliegue en entornos autogestionados: al estar bajo licencia Apache 2.0 y en formato safetensors BF16 sin envoltorios, puede servirse mediante transformers, vLLM o TGI en infraestructura propia sin necesidad de re-registrar adaptadores LoRA.
- Investigacion sobre modos de razonamiento latentes: la combinacion de dos linajes SFT distintos en un unico checkpoint permite estudiar si la fusion conserva capacidades de ambos sin coste adicional de inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card, no verificados por terceros; inferencia con vLLM v0.27.1, decoding greedy, evaluacion "Strict Post-<think>" en matemáticas):

| Dataset (ventana) | Metrica | Valor declarado |
|---|---|---:|
| MATH-500 (8192) | Accuracy | 86.0% |
| AIME 2024 (8192) | Accuracy | 50.0% |
| AMC 2023 (8192) | Accuracy | 82.5% |
| HumanEval Dev (35), `think_2048` | Pass@1 | 85.7% |
| WikiText-2 (4096 tokens) | Perplexity | 21.16 |

La model card tambien publica una tabla adicional comparando con Base Qwen3-4B (datos del propio autor):

| Modelo | Budget | MATH-500 (500) | Tok / Trunc. | AIME 2025 (30) | AIME 2024 (30) | AMC 2023 (40) | Olympiad /100 | WT2 PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen3-4B | 4096 | 276 (55.2%) | 3102 / 209 | 0 (0.0%) | 0 (0.0%) | 13 (32.5%) | 13 | 25.53 |
| Axyndra-4B-R1-Soup | 4096 | 385 (77.0%) | 2188 / 90 | 5 (16.7%) | 5 (16.7%) | 24 (60.0%) | 34 | 21.16 |
| Base Qwen3-4B | 8192 | 395 (79.0%) | 4156 / 83 | 5 (16.7%) | 7 (23.3%) | 25 (62.5%) | 37 | 25.53 |
| Axyndra-4B-R1-Soup | 8192 | 430 (86.0%) | 2708 / 38 | 9 (30.0%) | 15 (50.0%) | 33 (82.5%) | 57 | 21.16 |

Comprobacion adicional con presupuestos ajustados (según la model card):

- `think_2048`: GSM8K 49/50 (98.0%, 676 tokens), MBPP 19/25 (76.0%), HumanEval 30/35 (85.7%).
- `nothink_512`: GSM8K 47/50 (94.0%), MBPP 19/25 (76.0%), HumanEval 30/35 (85.7%).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB solo para los pesos (4.022.468.096 parametros x 2 bytes), mas overhead de cache KV; el repo ocupa 8.1 GB en disco.
- GPU recomendadas: cualquier GPU con >= 12 GB de VRAM para BF16 con GPU unica (RTX 3090, RTX 4090, L40S, A10G, A100 40GB, H100). Con RTX 4080/4070 Ti Super (16 GB) cabe con margen amplio en BF16 y sin cuantizacion.
- Si cabe en GPU de consumo: si, en BF16 en GPUs de 16 GB o mas; en GPUs de 8 GB no cabe en BF16 y requeriria cuantizacion, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers (con `torch_dtype=torch.bfloat16` y `device_map="auto"`), vLLM (el autor usa vLLM v0.27.1 para los benchmarks) y TGI (la model card esta etiquetada con `text-generation-inference` y `endpoints_compatible`). No se documentan versiones GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponible en la informacion proporcionada; la model card solo reporta tokens medios por respuesta (por ejemplo, 2188 tokens con truncamiento en 90/500 a 4096 y 2708 tokens con truncamiento en 38/500 a 8192), no cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Remarks |
|---|---:|---|---|---|
| Axyndra-4B-R1-Soup | 4.02B | 8192 tokens evaluados (ventana nativa no disponible) | Apache 2.0 | Fusion 50/50 de dos modelos RLVR; HumanEval 85.7% a 2048 tok; MATH-500 86.0% a 8192 |
| Base Qwen3-4B | 4B | 8192 tokens evaluados | Apache 2.0 | Mismo base sin fine-tuning RLVR; MATH-500 79.0% a 8192; AIME 2024 23.3%; WT2 PPL 25.53 |
| Axyndra-4B-R1 | ~4B | no disponible | Apache 2.0 | Variante individual (Anchor-KL + RLVR) fusionada en este checkpoint |
| Axyndra-4B-R1-CatRLVR | ~4B | no disponible | Apache 2.0 | Variante individual (Catalyzed + RLVR) fusionada en este checkpoint |
| Otros modelos de 4B | no disponible | no disponible | no disponible | No se han aportado datos comparativos adicionales |

No se han aportado resultados de benchmarks frente a modelos de otros proveedores (por ejemplo, Llama, Gemma o Phi) en la informacion disponible.

## Limitaciones y advertencias

- Idiomas: solo ingles (`language: en`); no se declara soporte multilingue y los benchmarks son todos en ingles. En produccion para castellano habria que evaluar antes de usar.
- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3-4B y de datasets de matematicas, es razonable asumir sesgos similares al base, pero no hay evaluacion disponible.
- Riesgo de alucinacion: el modo thinking puede producir cadenas de razonamiento plausibles pero incorrectas si la recompensa no penaliza el contenido intermedio; los resultados de AIME 2024 (50%) implican que la mitad de los problemas de competicion no se resuelven correctamente.
- Truncamiento: en MATH-500 con ventana de 8192 el autor documenta 38/500 truncamientos; con ventana de 4096 asciende a 90/500, por lo que conviene fijar presupuestos de salida en funcion del caso.
- Restricciones de licencia: Apache 2.0, lo que permite uso comercial y modificacion; conviene, sin embargo, revisar las condiciones de atribucion y de los datasets de terceros citados (OpenMathReasoning, Mixture-of-Thoughts, fineweb-edu) si el producto redistribuye derivados.
- Caveat de produccion: los resultados de benchmarks estan declarados por el autor con `"verified": false`; no existe evaluacion independiente ni aviso de compatibilidad con cuantizacion para hardware limitado.
- No se han documentado capacidades de tool calling, agentes, vision ni audio; no usar el modelo en flujos que dependan de esas funciones sin evaluacion propia.
- La fusion en espacio de pesos es estadistica: no se documenta que conserve todas las capacidades de los dos modelos origen fuera de las tareas medidas en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Axyndra-Research/Axyndra-4B-R1-Soup
- Base: https://huggingface.co/Qwen/Qwen3-4B
- Variantes hermanas: https://huggingface.co/Axyndra-Research/Axyndra-4B-R1, https://huggingface.co/Axyndra-Research/Axyndra-4B-R1-CatRLVR, https://huggingface.co/Axyndra-Research/Axyndra-4B-R1-Catalyzed, https://huggingface.co/Axyndra-Research/Axyndra-14B-R1
- Organizacion: https://huggingface.co/Axyndra-Research
- Preprint y DOI: https://doi.org/10.5281/zenodo.25585237
- Codigo y ledger: https://github.com/Axyndra-Research/axyndra-path-b
- Datasets citados: https://huggingface.co/datasets/nvidia/OpenMathReasoning, https://huggingface.co/datasets/open-r1/Mixture-of-Thoughts, https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Referencias bibliograficas (tags arXiv): arXiv 2612.34081, 2106.09685, 2109.01903, 2203.05482, 2212.04089, 2310.14152, 2404.00228, 2402.03300, 2503.14476
