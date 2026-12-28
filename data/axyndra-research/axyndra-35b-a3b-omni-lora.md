# Axyndra-Research/Axyndra-35B-A3B-Omni-LoRA

## Resumen
Axyndra-35B-A3B-Omni-LoRA es un adaptador PEFT (LoRA) desarrollado por Axyndra Research que se aplica sobre el modelo base multimodal Qwen/Qwen4-35B-A3B-FP8. Combina mediante composición ortogonal exacta dos adaptadores entrenados de forma independiente: uno orientado a razonamiento matemático y generación de código (PB-E010-L050) y otro especializado en GUI grounding de escritorio (PC-E003-L075). El resultado es un único adaptador nativo de rango 32 (r = 32, lora_alpha = 64,0) que cubre 100 capas del modelo de lenguaje más 2 capas del merger visual, con un tamaño de solo 89 MB.

El adaptador resuelve la necesidad de disponer de un modelo capaz de razonar sobre interfaces gráficas (localizar elementos en capturas de pantalla) sin degradar el rendimiento en tareas de matemáticas y código. Según la evaluación publicada por el autor, supera a ambos adaptadores originales y al modelo base en ScreenSpot-v2 Desktop (96,71 %), perplejidad en WikiText-2 4K (12,0050) y NLL en chat retenido (1,31873). Está publicado con licencia Apache 2.0 en Hugging Face y su pipeline declarado es image-text-to-text, orientado a casos de uso de computer-use y agentes de escritorio.

El modelo base Qwen4-35B-A3B-FP8 tiene 35B parámetros totales con 3B activos (arquitectura MoE) y cuantización FP8, aunque los valores exactos de contexto, tipos de cuantización adicionales y formatos soportados por el adaptador no están detallados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base multimodal Qwen/Qwen4-35B-A3B-FP8 (MoE según el nombre del base, detalles no disponibles) |
| Parametros totales | Adaptador de 89 MB; el modelo base tiene 35B totales (según denominación) |
| Parametros activos | 3B en el modelo base (según denominación) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El base se publica en FP8; el adaptador es un LoRA en safetensors (no disponible el resto) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT; librería peft) |

## Arquitectura y entrenamiento
El adaptador emplea una composición ortogonal exacta de dos LoRA de rango 16 entrenados de forma independiente mediante la técnica Dual-LoRA Catalyzed Finetuning. Ambos comparten 100 capas del lenguaje (atención y Gated DeltaNet), y el adaptador de grounding añade 2 capas de merger visual (`visual.merger.linear_fc1` y `linear_fc2`). Al apilarlos como A = [A_B; A_C] y B = [B_B, B_C] con r = 32 y α = 64,0, se obtiene exactamente ΔW = ΔW_B + ΔW_C. La ortogonalidad medida entre ambos deltas es casi perfecta: el coseno medio entre ΔW_B y ΔW_C en las 100 capas compartidas es +0,002118 (ángulo de 89,88°), con un error máximo de reconstrucción absoluto de 1,16e-10 y relativo de 4,38e-8.

El entrenamiento se basa en el paradigma de Catalyzed Finetuning (Wu, Chavan y Raghunathan, 2026, arXiv:2612.34081), que simula modelos pretrenados para mejorar el aprendizaje continuo, combinado con LoRA clásico (Hu et al., 2021). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El adaptador se construyó con coste adicional cero en GPUs locales de consumo o estación de trabajo. El SHA-256 del safetensors del adaptador es c13aad2b4842ca86c37698818aaac3be1f68d512ff565ffadb904dbea95a7334.

## Capacidades
- Razonamiento matemático y generación de código con modo de pensamiento extendido: en GSM8K, HumanEval y MBPP con `think_2048` alcanza 100 % (50/50), 97,14 % (34/35) y 92,0 % (23/25), respectivamente.
- GUI grounding de escritorio: detección y localización de elementos de interfaz en capturas de pantalla, con 96,71 % de precisión en ScreenSpot-v2 Desktop y error medio de centro L2 de 0,02995.
- Comportamiento multimodal image-text-to-text: el adaptador incorpora 2 capas del merger visual del modelo base, lo que permite procesar imágenes además de texto.
- Soporte de razonamiento en dos modos: `nothink_512` (sin pensamiento, ventana 512) y `think_2048` (con pensamiento, ventana 2048), con resultados diferenciados en cada uno.
- Capacidad de computer-use y agentes de escritorio, orientada a tareas de automatización de interfaz.
- Idioma único inglés (`en`).

## Casos de uso
- Automatización de escritorio y computer-use: el adaptador está especializado en GUI grounding con 96,71 % de precisión en ScreenSpot-v2 Desktop, por lo que puede usarse para localizar botones, campos y menús en capturas de pantalla como paso previo a acciones de ratón o teclado en pipelines agenticos.
- Asistentes de escritorio con razonamiento visual: al combinar grounding y razonamiento matemático, sirve para agentes que interpretan una interfaz y además calculan o generan código en el mismo flujo.
- Agentes multi-paso de automatización de tareas: el manejo de los modos `nothink_512` y `think_2048` permite elegir entre respuestas rápidas y razonamiento más profundo según la etapa del agente.
- Generación de código asistida en pipelines de desarrollo: HumanEval de 34/35 y MBPP de 23/25 en `think_2048` lo hacen adecuado para autocompletado de funciones y resolución de problemas de programación básicos.
- Resolución de problemas matemáticos de nivel escolar: GSM8K 50/50 (100 %) con 247 tokens de salida media y 0 truncamientos según la model card.
- Evaluación de calidad de adaptadores LoRA ortogonales: como ejemplar de composición exacta de adaptadores, sirve para investigación sobre merge y continual learning en modelos multimodales.
- Prototipado de modelos en hardware local: el adaptador de 89 MB se aplica sobre un base cuantizado en FP8, lo que facilita probar muchas variantes en una estación de trabajo sin coste de nube (según el autor, $0,00 adicional).

## Benchmarks y rendimiento

| Métrica | Base Qwen4-35B | PB-E010-L050 | PC-E003-L075 | Axyndra-35B-Omni |
|---|---:|---:|---:|---:|
| ScreenSpot-v2 Desktop (n=334) | 94,31 % | — | 96,11 % | 96,71 % |
| SSv2 Mean Center L2 Error | 0,04560 | — | — | 0,02995 |
| ScreenSpot-Pro dev300 | 35,33 % | — | 38,33 % | 38,00 % |
| WikiText-2 4K PPL | 12,2054 | 12,1927 | 12,0700 | 12,0050 |
| Chat NLL retenido | 1,54862 | 1,38189 | 1,48432 | 1,31873 |
| `nothink_512` Overall (n=210) | 117/210 (55,7 %) | 125/210 (59,5 %) | 103/210 (49,0 %) | 119/210 (56,7 %) |
| `think_2048` GSM8K | 49/50 | 49/50 | 49/50 | 50/50 (100 %) |
| `think_2048` HumanEval | 34/35 | 35/35 | 34/35 | 34/35 (97,14 %) |
| `think_2048` MBPP | no disponible | 25/25 | 22/25 | 23/25 (92,0 %) |
| `think_2048` Overall (n=210) | 175/210 (83,3 %) | 169/210 (80,5 %) | 164/210 (78,1 %) | 164/210 (78,1 %) |

Los datos provienen del model-index y de la model card del autor y no están verificados externamente. En la propia model card se reconoce que en matemáticas olímpicas profundas (`think_2048`, AIME24, AMC23, MATH-500 L3-5) Omni muestra una pérdida de 5,2 pp frente al base: AIME24 9/30, AMC23 26/40, MATH-500 L3-5 22/30.

## Requisitos de hardware
- El adaptador pesa 89 MB y se aplica sobre Qwen/Qwen4-35B-A3B-FP8, por lo que el requisito real de VRAM lo marca el modelo base, de 35B parámetros en FP8 (aproximadamente 35-40 GB solo de pesos). No se han publicado medidas exactas de VRAM para inferencia.
- Según la model card, la evaluación se realizó en Spark GB10.
- Cabe en GPUs de estación de trabajo y de centro de datos (familia H100/A100 y equivalentes); en consumer GPU solo en configuraciones con suficiente VRAM o mediante cuantización adicional del base (no disponible el detalle).
- Opciones de despliegue: PEFT con `transformers` (PeftModel sobre `AutoModelForImageTextToText`), según el ejemplo de la model card; soporte con vLLM, llama.cpp, Ollama o TGI no está documentado en la información disponible.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Postura de evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axyndra-35B-A3B-Omni-LoRA | LoRA 89 MB sobre base 35B (3B activos) | no disponible | SSv2 96,71 %; GSM8K 100 %; HumanEval 97,14 % | Apache 2.0 | Hugging Face (20 descargas, 0 likes) |
| Axyndra-35B-A3B-CUA-LoRA | Adaptador sobre el mismo base | no disponible | Evaluación sellada, no disponible en detalle | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B totales, 3B activos | no disponible | SSv2 94,31 %; `think_2048` 175/210 | Apache 2.0 | Hugging Face |
| Otros modelos de grounding de GUI | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos y alucinaciones: no se han publicado análisis de sesgo ni evaluación específica de alucinación; el adaptador hereda los sesgos y riesgos del modelo base Qwen4-35B-A3B.
- Solo idioma inglés (`en`): no se ha validado su uso en castellano ni en otros idiomas.
- Pérdida de rendimiento en matemáticas olímpicas: −5,2 pp en `think_2048` (AIME24 9/30, AMC23 26/40, MATH-500 L3-5 22/30) frente al base, y 164/210 frente a 175/210 en el agregado `think_2048`.
- El resultado de ScreenSpot-Pro dev300 (38,00 %) es ligeramente inferior al del adaptador PC-E003 (38,33 %), por lo que la composición no mejora todas las métricas de sus padres.
- Los benchmarks publicados están declarados por el autor y no están verificados (`verified: false` en el model-index); conviene reconsiderarlos con cuidado en decisiones de producción.
- Requiere cargar el modelo base Qwen/Qwen4-35B-A3B-FP8 (con `trust_remote_code=True`) y aplicar el adaptador con `peft`; esto implica la licencia y términos del base, aunque aquí figuran como Apache 2.0.
- Sin información sobre el número de tokens de entrenamiento, composición del dataset o proceso de alineación: no se puede evaluar el riesgo de sobreajuste a los sets de evaluación.
- No hay indicaciones sobre soporte de tool calling o function calling, ni de llamadas nativas a agentes más allá de las capacidades observadas en los benchmarks.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/Axyndra-Research/Axyndra-35B-A3B-Omni-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Adaptador relacionado: https://huggingface.co/Axyndra-Research/Axyndra-35B-A3B-CUA-LoRA
- Catalyzed Finetuning (arXiv:2612.34081): https://arxiv.org/abs/2612.34081
- LoRA (arXiv:2106.09685): https://arxiv.org/abs/2106.09685
- Kaggle o LoRA (arXiv:2109.01903): https://arxiv.org/abs/2109.01903
- Referencia arXiv:2203.05482: https://arxiv.org/abs/2203.05482
- Referencia arXiv:2212.04089: https://arxiv.org/abs/2212.04089
- Referencia arXiv:2310.14152: https://arxiv.org/abs/2310.14152
- Referencia arXiv:2404.00228: https://arxiv.org/abs/2404.00228
