# Axyndra-Research/Axyndra-4B-R1-Catalyzed

## Resumen

Axyndra-4B-R1-Catalyzed es un ajuste fino (SFT) del modelo base Qwen/Qwen3-4B desarrollado por Axyndra-Research. Se trata de un experimento que implementa el método "Catalyzed Finetuning" descrito en el preprint arXiv:2612.34081, aplicado a un modelo de 4.022.468.096 parámetros con arquitectura Qwen3 y licencia Apache 2.0. No utiliza RLVR ni Anchor-KL; es un ajuste supervisado puro sobre 4.800 trazas de razonamiento matemático derivadas de DeepSeek-R1.

El modelo destaca por su rendimiento en tareas de razonamiento matemático competitivo con hardware de consumo, especialidad que motiva sus etiquetas de "consumer-hardware". Según los datos declarados por el autor, alcanza 53,3% en AIME 2024, 33,3% en AIME 2025 y 82,5% en AMC 2023 con generación greedy y 8.192 tokens de salida, además de una perplejidad de 23,02 en WikiText-2. El idioma declarado es únicamente inglés.

La relevancia actual radica en que demuestra un incremento de "plasticidad" de pesos (dw de 2,38 frente a 1,44 en el control con Anchor-KL) mediante la transposición exacta de un adaptador LoRA de catálisis, sin pasos de RLVR. Los pesos se distribuyen en formato safetensors BF16, sin envoltorios LoRA, con 252 capas lineales y un tamaño de repositorio de 8,1 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (no MoE) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluaciones realizadas con ventanas de 4.096, 8.192 y 2.048 tokens según configuración) |
| Tipos de cuantización | No disponible (pesos publicados en BF16; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, sin envoltorios LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer denso de 4.022.468.096 parámetros. Sobre ese base se aplica un ajuste fino de tres fases descrito en el preprint arXiv:2612.34081 (Wu, Chavan y Raghunathan): Fase A (Catalyst) entrena un LoRA temporal con r=64, alpha=128 y lr=3e-5 durante 100 pasos sobre FineWeb-Edu descontaminado (pool de ~2,57M de tokens, cat_dw=3,026, reduciendo la perplejidad WikiText-2 de 25,07 a 16,27); Fase B (Task SFT) entrena un LoRA nuevo con r=32, alpha=64, lr=1,5e-5 y beta_anchor=0,0 sobre 4.800 trazas concisas de DeepSeek-R1 (final_sft_loss=0,4714, task_dw=2,379); Fase C (Exact Transplant) descarta el adaptador de catálisis y aplica θ = θ_post + λ(θ_sim-ft − θ_sim) con λ=1,0, con paridad unitaria < 1e-6 y fusionado idéntico en CPU x86 y ARM.

Los datos de entrenamiento proceden de nvidia/OpenMathReasoning, open-r1/Mixture-of-Thoughts y HuggingFaceFW/fineweb-edu. La auditoría de fuga indica overlap_count_after_filter=0 en todos los conjuntos de evaluación, fragmentos del catalizador y 1.609 ítems sellados de confirmación. No hay RLVR ni Anchor-KL. La exportación final contiene 252 de 252 capas lineales con 0 envoltorios LoRA; el SHA-256 de model.safetensors es 4c20dfb6ada71f8e048932e2c3bdb4917d80e53c0c8864f9bcd9a2bba605f909. La comparación controlada muestra que el tratamiento con catálisis (β=0,0) frente al control 4B-SFT1 (β=0,5) mejora AIME 2024 en +20,0 puntos (33,3% a 53,3%) con el mismo número de trazas, semilla (20261222) y esquema de 300 pasos.

## Capacidades

- Generación de texto y razonamiento paso a paso en inglés, orientado a matemáticas de competición y problemas de olimpiada.
- Cadena de razonamiento con etiquetas think, optimizada para generación greedy con hasta 8.192 tokens de salida.
- Resolución de problemas de matemáticas de nivel escolar y competitivo (MATH-500, AIME 2024/2025, AMC 2023).
- Generación de código contemplada en las evaluaciones: HumanEval 26/35 y MBPP 17/25 en modo think_2048, y HumanEval 30/35 y MBPP 18/25 en modo nothink_512.
- Capacidades conversacionales básicas mediante chat template estándar de Transformers.
- No se documentan capacidades de visión, audio, tool calling, function calling ni uso de agentes.
- No se documenta modo thinking controlable explícitamente, aunque las trazas de entrenamiento y las evaluaciones distinguen configuraciones "think" y "nothink".

## Casos de uso

- Resolución automática de problemas matemáticos de nivel bachillerato y competición: el modelo logra 85,6% en MATH-500 y 82,5% en AMC 2023 con 8.192 tokens de salida, por lo que es adecuado para motores de corrección o generación de soluciones paso a paso en herramientas educativas.
- Asistencia a estudiantes de olimpiadas matemáticas: con 53,3% en AIME 2024 y 33,3% en AIME 2025, puede emplearse como solucionador de práctica con verificación humana posterior.
- Evaluación y benchmarking de técnicas de ajuste fino: su diseño experimental con trazas, semilla y esquema idénticos a un control (4B-SFT1) lo convierte en referencia reproducible en investigación sobre plasticidad de pesos y Catalyzed Finetuning.
- Generación de problemas matemáticos sintéticos y cadenas de solución: puede producir trayectorias de razonamiento en estilo DeepSeek-R1 que después se filtran y revisan para construir conjuntos de datos de entrenamiento.
- Asistente local en hardware de consumo: con 4.022 millones de parámetros y pesos BF16 en 8,1 GB, cabe en GPUs domésticas de gama alta y sirve para aplicaciones offline de resolución matemática.
- Prototipado de código y verificación en Python: aunque no es su dominio principal, los resultados de HumanEval (30/35 en nothink_512, 26/35 en think_2048) permiten usarlo como generador auxiliar de fragmentos y comprobaciones sencillas.
- Aplicaciones educativas en inglés: dado que el modelo declara únicamente soporte en inglés, es apropiado para plataformas educativas angloparlantes de tutoría matemática.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en configuración greedy y post-etiqueta think estricta, con 8.192 tokens de salida salvo indicación:

| Benchmark | Métrica | Resultado | Base Qwen3-4B | 4B-SFT1 (control) |
|---|---|---|---|---|
| MATH-500 | Accuracy (%) | 85,6 | 79,0 | 86,0 |
| AIME 2025 (30) | Accuracy (%) | 33,3 | 16,7 | 33,3 |
| AIME 2024 (30) | Accuracy (%) | 53,3 | 23,3 | 33,3 |
| AMC 2023 (40) | Accuracy (%) | 82,5 | 62,5 | 77,5 |
| Olimpiada combinada (/100) | Puntuación | 59 | 37 | 51 |
| WikiText-2 (4.096 tok) | Perplejidad (↓) | 23,02 | 25,53 | 19,87 |
| Plasticidad (dw) | — | 2,38 (1,66×) | — | 1,44 |

Suites adicionales declaradas por el autor:
- confirm_think_4096: MATH-500 371/500 (74,2%, 2.292 tokens), AIME 2025 4/30 (13,3%), AIME 2024 5/30 (16,7%), AMC 2023 18/40 (45,0%).
- nothink_512: MATH 11/30, AIME 2024 0/30, AMC 2023 4/40, GSM8K 47/50, MBPP 18/25, HumanEval 30/35.
- think_2048: MATH 12/30, AMC 2023 11/40, GSM8K 49/50 (98,0%, 764 tokens), MBPP 17/25, HumanEval 26/35.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 8-9 GB, coherente con 4.022.468.096 parámetros y un repositorio de 8,1 GB.
- GPUs recomendadas: A100, H100 o H200 para despliegue con batches amplios; también funciona en RTX 4090 y RTX 5090 con BF16, y en GPUs de 12-16 GB con cuantizaciones de terceros no publicadas por el autor.
- Cabe en GPU de consumo: sí, en RTX 4080/4090 o equivalentes con 16-24 GB en BF16 sin problemas; en GPUs de 8-12 GB sería necesario recurrir a cuantización no documentada.
- Opciones de despliegue: Transformers (biblioteca declarada), Text Generation Inference (tag text-generation-inference) y Endpoints compatibles (tag endpoints_compatible). No se documentan instrucciones oficiales para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | MATH-500 | AIME 2024 | Idiomas | Disponibilidad |
|---|---|---|---|---|---|---|
| Axyndra-4B-R1-Catalyzed | 4.022.468.096 | Apache 2.0 | 85,6 | 53,3 | en | Hugging Face y GitHub |
| Qwen/Qwen3-4B (base) | 4B | Apache 2.0 | 79,0 | 23,3 | no disponible | Hugging Face |
| 4B-SFT1 (control del autor) | 4B | Apache 2.0 | 86,0 | 33,3 | en (declarado) | Hugging Face (Axyndra-Research) |
| Otros Path B de Axyndra-Research | 4B | Apache 2.0 | no disponible | no disponible | no disponible | Hugging Face |

Frente al modelo base Qwen3-4B, el ajuste mejora AIME 2024 en +30,0 puntos y AMC 2023 en +20,0 puntos, con un ligeramente inferior MATH-500 (85,6 frente a 79,0 del base, aunque el control 4B-SFT1 alcanza 86,0). Frente al control, sacrifica 2,45 puntos de perplejidad en WikiText-2 (23,02 frente a 19,87) a cambio de +20,0 puntos en AIME 2024.

## Limitaciones y advertencias

- Sesgos no documentados; al estar entrenado con FineWeb-Edu y trazas de DeepSeek-R1, puede heredar sesgos de sus fuentes.
- Riesgo de alucinación en problemas matemáticos fuera del dominio de entrenamiento; el modelo no tiene mecanismo de verificación formal.
- Soporte de idioma restringido al inglés; no declara capacidades multilingües.
- Longitud de contexto no documentada en la model card; las evaluaciones usan 4.096 y 8.192 tokens, y se desconoce el máximo efectivo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los conjuntos de datos de entrenamiento (NVIDIA OpenMathReasoning, Mixture-of-Thoughts y FineWeb-Edu) por si imponen condiciones adicionales.
- Los resultados de benchmarks proceden del propio autor y están marcados como no verificados en el model-index.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni soporte.
- El modelo depende de la generación greedy con 8.192 tokens para su mejor punto operativo; con configuraciones más cortas el rendimiento cae notablemente (por ejemplo, MATH-500 baja a 74,2% con 4.096 tokens y a 12/30 en think_2048).
- Aunque las etiquetas incluyen "conversational", no se documentan evaluaciones específicas de conversación multi-turno.

## Enlaces

- Hugging Face: https://huggingface.co/Axyndra-Research/Axyndra-4B-R1-Catalyzed
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Preprint arXiv: https://arxiv.org/abs/2612.34081
- DOI Zenodo: https://doi.org/10.5281/zenodo.25585237
- Repositorio de código: https://github.com/Axyndra-Research/axyndra-path-b
- Organización en Hugging Face: https://huggingface.co/Axyndra-Research
- Dataset NVIDIA OpenMathReasoning: https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Dataset Mixture-of-Thoughts: https://huggingface.co/datasets/open-r1/Mixture-of-Thoughts
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
