# Axyndra-Research/Axyndra-4B-R1-Catalyzed

## Resumen
Axyndra-4B-R1-Catalyzed es un ajuste fino por SFT del modelo Qwen/Qwen3-4B, publicado por Axyndra-Research (24 de diciembre de 2026, actualizado el 27 de diciembre de 2026). Implementa una variante experimental de "Catalyzed Finetuning" en tres fases (catalizador LoRA temporal, SFT de tarea con LoRA y transplante exacto de actualizaciones) descrita en el preprint arXiv:2612.34081. Su objetivo es maximizar el rendimiento en razonamiento matemático competitivo con un modelo de 4.022 millones de parámetros y sin emplear RLVR ni Anchor-KL.

El modelo se centra en tareas de matemáticas de competición y razonamiento de un solo turno o multi-turno conversacional, con una ventana de evaluación operativa de hasta 8192 tokens de nuevo texto. Según su model card, con `max_new_tokens=8192` alcanza el 85,6 % en MATH-500, el 53,3 % en AIME 2024, el 33,3 % en AIME 2025 y el 82,5 % en AMC 2023, lo que el autor reclama como récord combinado para modelos de 4B en su configuración de referencia ("Path B"). Su relevancia actual radica en que muestra una metodología reproducible de ajuste fino con LoRA y transplante de pesos exacto, con verificación de exportación en BF16 y auditoría de fuga de datos cero.

La licencia es Apache 2.0 y los pesos se distribuyen en safetensors en BF16 sin envoltorios LoRA, lo que facilita su integración en el ecosistema transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (base Qwen/Qwen3-4B), ajuste fino por SFT |
| Parametros totales | 4.022.468.096 (≈4,02 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explícita en la model card; las evaluaciones se realizan con 8192 tokens de nuevo texto (`8192`) y 4096 en la suite `confirm_think_4096` |
| Tipos de cuantizacion | El repositorio se publica en BF16; no se documentan cuantizaciones específicas propias (compatibles vía llama.cpp/GGUF o vLLM/AWQ según el ecosistema Qwen3) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 8,1 GB de repo, sin envoltorios LoRA) |

## Arquitectura y entrenamiento
Se parte de Qwen3-4B, un transformer causal denso de 4.022.468.096 parámetros en BF16. El entrenamiento sigue el método "Catalyzed Finetuning" en tres fases descrito en arXiv:2612.34081:

- Fase A (Catalizador): LoRA temporal con `r=64`, `alpha=128`, tasa de aprendizaje `3e-5`, 100 pasos sobre FineWeb-Edu descontaminado (grupo de ~2,57 M de tokens, `cat_dw=3.026`, perplexidad en WikiText-2 que pasa de 25,07 a 16,27).
- Fase B (SFT de tarea): LoRA nueva con `r=32`, `alpha=64`, `lr=1.5e-5` y `beta_anchor=0.0`, entrenada sobre 4.800 trazas concisas de DeepSeek-R1 (`final_sft_loss=0.4714`, `task_dw=2.379`).
- Fase C (Transplante exacto): se descarta la actualización del catalizador y se aplica la actualización de la LoRA de tarea como transplante directo con parámetro `λ=1.0`, verificado con paridad unitaria menor que `1e-6` y un merge CPU bit-idéntico en x86 y ARM.

El modelo no usa RLVR ni Anchor-KL: es SFT puro. El autor reporta un aumento de la plasticidad de pesos (`dw`) hasta `2.38` frente a `1.44` en un control SFT igualado, además de una auditoría de fuga (`overlap_count_after_filter=0`) entre los datos de entrenamiento y todas las suites de evaluación. La exportación se verificó con 252/252 capas lineales en safetensors BF16 y `0` envoltorios LoRA, con SHA-256 `4c20dfb6ada71f8e048932e2c3bdb4917d80e53c0c8864f9bcd9a2bba605f909`.

## Capacidades
- Generación de texto conversacional en inglés, con plantilla de chat de Qwen3.
- Razonamiento matemático de competición: MATH-500, AIME 2024/2025, AMC 2023.
- Razonamiento "think": el modelo está entrenado para emitir etiquetas think y una respuesta final, evaluada con "strict post-`think`".
- Código básico y ejecución de problemas matemáticos programáticos (datos no oficiales: GSM8K, MBPP y HumanEval en suites de desarrollo).
- Conversación multi-turno en inglés.
- No se documenta tool calling ni function calling.
- No se documenta soporte de agentes, visión, audio o multimodalidad.
- Modo sin razonamiento (suite `nothink_512` documentada por el autor): menor rendimiento matemático, pero operativo.

## Casos de uso
- Resolución de problemas matemáticos de competición: para tareas de AIME/AMC/MATH-500, el modelo en `max_new_tokens=8192` ofrece un techo declarado del 53,3 % en AIME 2024 y del 82,5 % en AMC 2023, lo que lo hace útil como referencia o componente de pipelines de evaluación matemática.
- Generación de explicaciones didácticas: a partir de un enunciado matemático en inglés, el modelo produce una traza de razonamiento y una respuesta final que puede formatearse como explicación paso a paso para plataformas educativas.
- Chat de tutoría matemática en inglés: la plantilla de chat de Qwen3 permite conversaciones multi-turno con contexto suficiente para resolver ejercicios encadenados (hasta 8192 tokens en generación, no así de entrada — ver limitaciones).
- Benchmark interno de técnicas de ajuste fino: al ser una reproducción verificada de Catalyzed Finetuning con control SFT igualado, resulta adecuado como referencia reproducible en investigación de SFT puro frente a alternativas con RLVR o Anchor-KL.
- Evaluación de métodos de inferencia (greedy vs. muestreo, `8192` vs. `4096`): el modelo publica resultados comparables en suites confirmadas, por lo que sirve de punto de control para estudiar el impacto de la longitud de generación en el rendimiento matemático.
- Generación de datos sintéticos matemáticos: con las instrucciones y prompts adecuados, puede generar trazas de razonamiento que otros modelos o jueces pueden filtrar y reutilizar en currículums de entrenamiento.
- Experimentación en hardware de consumo: el tamaño de ~4 B en BF16 (≈8 GB de pesos) permite ejecución en GPU con 16–24 GB, útil en prototipos de laboratorio o docencia universitaria.

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index (greedy, "strict post-`think`", longitud de generación 8192 salvo indicación). Comparación con Qwen3-4B base y con el control SFT de igual número de traces, mismo seed y mismo schedule (según la tabla del README):

| Modelo | Anchor-KL | RLVR | MATH-500 (500) | AIME 2025 (30) | AIME 2024 (30) | AMC 2023 (40) | Olimpiada /100 | Plasticidad (`dw`) | WikiText-2 PPL (↓) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen3-4B | — | — | 79,0 % (395) | 16,7 % (5) | 23,3 % (7) | 62,5 % (25) | 37 | — | 25,53 |
| 4B-SFT1 (control igualado) | β=0.5 | 0 | 86,0 % (430) | 33,3 % (10) | 33,3 % (10) | 77,5 % (31) | 51 | 1,44 | 19,87 |
| **Axyndra-4B-R1-Catalyzed** | β=0.0 | 0 | **85,6 % (428)** | 33,3 % (10) | **53,3 % (16)** | **82,5 % (33)** | **59** | **2,38 (1,66×)** | 23,02 |

Suites adicionales informadas en la model card:
- `confirm_think_4096`: MATH-500 371/500 (74,2 %, 2292 t); AIME 2025 4/30 (13,3 %); AIME 2024 5/30 (16,7 %); AMC 2023 18/40 (45,0 %).
- `nothink_512`: MATH 11/30; AIME 2024 0/30; AMC 2023 4/40; GSM8K 47/50; MBPP 18/25; HumanEval 30/35.
- `think_2048`: MATH 12/30; AMC 2023 11/40; GSM8K 49/50 (98,0 %, 764 t); MBPP 17/25; HumanEval 26/35.
- WikiText-2 (4096 tokens): perplexidad 23,02.

Nota: la métrica wikiText-2 empeora respecto al control SFT (`23,02` frente a `19,87`), lo que sugiere un compromiso entre plasticidad y capacidad de modelado general.

## Requisitos de hardware
- VRAM estimada (inferencia): ~8,0 GB de pesos en BF16, ~9–10 GB considerando caché KV y overhead para 8192 tokens de generación en contexto plano; con cuantización int8/4-bit (fuera del repositorio, vía herramientas externas) bajaría aproximadamente a 4–5 GB y 2–3 GB respectivamente.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para BF16; RTX 3090/4080 16 GB para BF16 con contexto reducido; GPUs de 8–12 GB con cuantización.
- Cabe en GPU de consumo: sí, en BF16 en RTX 4090, RTX 3090, RTX 4080 (16 GB) y similares; en RTX 4060 Ti 16 GB con margen; en GPUs de 8 GB solo con cuantización.
- Opciones de despliegue: `transformers` (documentado en la model card), Text Generation Inference (`text-generation-inference`, tag presente) y endpoints compatibles; no se documentan vLLM, llama.cpp u Ollama específicamente para este checkpoint, aunque por arquitectura Qwen3 son candidatos habituales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento matemático declarado | Notas |
|---|---|---|---|---|---|
| Axyndra-4B-R1-Catalyzed | 4,02 B denso | Hasta 8192 tokens de generación en sus evaluaciones | Apache 2.0 | MATH-500 85,6 %; AIME24 53,3 %; AIME25 33,3 %; AMC23 82,5 % | SFT puro con Catalyzed Finetuning; inglés |
| Qwen/Qwen3-4B (base) | 4,02 B denso | Contexto base según su model card (no documentado aquí) | Apache 2.0 | MATH-500 79,0 %; AIME24 23,3 %; AIME25 16,7 %; AMC23 62,5 % | Punto de partida del ajuste; disponible en Hugging Face |
| 4B-SFT1 (control del autor) | 4,02 B denso | Igual que el base | Apache 2.0 | MATH-500 86,0 %; AIME24 33,3 %; AIME25 33,3 %; AMC23 77,5 % | Mismos 4.800 traces que el modelo principal, con Anchor-KL β=0.5 |
| Otros modelos 4B de razonamiento matemático | No disponible | No disponible | No disponible | No disponible | No se han aportado comparativas externas en la información disponible |

## Limitaciones y advertencias
- Riesgo elevado de alucinación en matemáticas de olimpiada: en AIME 2025 solo resuelve 33,3 % y en AIME 2024 un 53,3 % con 8192 tokens de generación; en modo 4096 el rendimiento cae a 16,7 % en AIME 2024 y 45,0 % en AMC 2023.
- Idioma: entrenado y evaluado en inglés (`en`); no hay evidencia de rendimiento en castellano u otros idiomas.
- El modelo es de SFT puro sin RLVR ni Anchor-KL; la perplexidad de WikiText-2 (23,02) es peor que la del control SFT (19,87), por lo que la mejora en plasticidad puede compensarse con menor calidad de modelado general fuera del dominio matemático.
- Ventana de contexto: la información disponible no documenta la longitud máxima de contexto efectiva; las métricas ofrecen 8192 tokens de generación, pero el comportamiento con entradas largas no se ha descrito.
- Benchmarks declarados por el autor con `verified: false` en el model-index; no hay verificación independiente.
- Riesgo de sesgo en datos: entrenado con FineWeb-Edu, OpenMathReasoning, Mixture-of-Thoughts y trazas de DeepSeek-R1; puede heredar sesgos y errores de esas fuentes y de Qwen3-4B.
- El modelo base de DeepSeek-R1 no es el mismo: aquí solo se usan trazas del distilled/raw R1 como datos de SFT, no se destila un modelo R1.
- Para uso en producción: conviene fijar `max_new_tokens=8192` si se quiere el mejor resultado matemático reportado, con el coste computacional y de latencia asociado.
- Aunque la licencia es Apache 2.0, deben revisarse las licencias de los datasets de entrenamiento (OpenMathReasoning, FineWeb-Edu, Mixture-of-Thoughts) para cumplimiento empresarial estricto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Axyndra-Research/Axyndra-4B-R1-Catalyzed
- Repositorio de código y registro del proyecto (Path B, v1.0.0): https://github.com/Axyndra-Research/axyndra-path-b
- Resto de modelos del autor: https://huggingface.co/Axyndra-Research
- Paper #8 (Zenodo): https://doi.org/10.5281/zenodo.25585237
- Preprint Catalyzed Finetuning: https://arxiv.org/abs/2612.34081
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Datasets utilizados (referencias):
  - https://huggingface.co/datasets/nvidia/OpenMathReasoning
  - https://huggingface.co/datasets/open-r1/Mixture-of-Thoughts
  - https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Papers adicionales referenciados en los tags (LoRA y afines): https://arxiv.org/abs/2106.09685, https://arxiv.org/abs/2109.01903, https://arxiv.org/abs/2203.05482, https://arxiv.org/abs/2212.04089, https://arxiv.org/abs/2310.14152, https://arxiv.org/abs/2404.00228, https://arxiv.org/abs/2402.03300, https://arxiv.org/abs/2503.14476
