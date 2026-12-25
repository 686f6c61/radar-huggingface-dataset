# alvar-legaz/Alfa-1-0.5B

## Resumen

Alfa 1 (0.5B) es un modelo de lenguaje de ~520 millones de parámetros, bilingüe español/inglés, preentrenado desde cero por Minaya Research. Se distribuye como modelo base (no ajustado para conversación) al final de la fase de *annealing*, y su interés principal es que demuestra un preentrenamiento completo con un presupuesto de solo 80 000 millones de tokens ejecutado en una GPU de consumo (RTX 5090), algo poco habitual en modelos con vocabulario y datos centrados en español.

Arquitectura decoder tipo Llama con 18 capas, dimensión oculta 1536, GQA (24 cabezas de consulta y 6 de clave/valor), FFN SwiGLU de 4096, RoPE con θ = 10 000, embeddings atados y un tokenizador BPE propio de 48 000 tokens. La ventana de contexto final es de 8192 tokens, ampliada progresivamente durante el entrenamiento (1K → 2K → 4K → 8K).

Es relevante porque cubre un hueco poco poblado: modelos pequeños realmente bilingües con español como idioma de primera clase, con pesos en safetensors y GGUF (F16, Q8_0, Q4_K_M) y licencia Apache 2.0, lo que permite ejecutarlo en portátiles, Raspberry Pi y dispositivos de borde sin restricciones de uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder tipo Llama (transformer denso, no MoE) |
| Parámetros totales | 519 691 776 (~520 M) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantización | bf16 (safetensors), GGUF F16, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | Español (es), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

Hiperparámetros adicionales: dimensión de embedding 1536, 18 capas, 24 cabezas de atención con 6 cabezas KV (GQA), FFN SwiGLU de 4096, vocabulario de 48 000 tokens (BPE propio), frecuencia base de RoPE 10 000, epsilon de RMSNorm 1×10⁻⁵, embeddings atados (weight tying).

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso de estilo Llama, sin mezcla de expertos. Usa atención con GQA para reducir el coste de la caché KV, RMSNorm, activación SwiGLU en la FFN y RoPE para la codificación posicional. El tokenizador es un BPE propio de 48 000 tokens entrenado específicamente para el corpus bilingüe, con el token `<|endofstory|>` como EOS. El contexto se entrenó con una progresión de *block size*: 1K hasta el 40 % del entrenamiento, 2K hasta el 60 %, 4K hasta el inicio del *annealing* y 8K durante la fase final.

Se entrenó con 80 000 millones de tokens: 65 000 millones en la fase estable de un schedule WSD y 15 000 millones en una fase de *annealing* con decaimiento 1−√ hasta un learning rate de 1e-6. El corpus es mayoritariamente español e inglés e incluye web filtrada, Wikipedia, texto académico y técnico, matemáticas y código. Todo el preentrenamiento se ejecutó en una RTX 5090, con un rendimiento declarado de 40 000 tokens/s en la fase de 1K, 38 000 en 2K, 34 000 en 4K y 29 000 tokens/s durante el *annealing* de 8K. La pérdida de validación final fue 1.1322. No se menciona RLHF, DPO ni ningún ajuste de alineamiento en el modelo base.

## Capacidades

- Generación de texto autorregresiva en español e inglés, con calidad de continuación notablemente superior en español que en modelos coetáneos de tamaño similar, según la evaluación con LLM-judge del informe técnico.
- Es un modelo **base**: no está ajustado para chat ni para seguir instrucciones; para conversación y agentes el autor remite a Alfa-1-0.5B-Instruct.
- Capacidad de continuación de documentos separados por el token EOS `<|endofstory|>`.
- Conocimiento limitado de cultura y hechos en español, medido en el benchmark propio BCC-ES (48 % en conocimiento frente a 25 % de azar; 66 % en habilidades frente a 50 % de azar).
- Razonamiento matemático y generación de código muy limitados (GSM8K 5,4 %, HumanEval 5,5 %).
- No hay soporte documentado de tool calling, function calling, modo *thinking*, visión ni audio en la información disponible.
- Capacidades multilingües restringidas a español e inglés.

## Casos de uso

- Generación y autocompletado de texto en español en aplicaciones de escritorio o móvil: el modelo ocupa ~329 MB en Q4_K_M y ~554 MB en Q8_0, por lo que puede ejecutarse localmente con llama.cpp sin conexión y con contexto de 8192 tokens para continuar artículos, descripciones o documentación.
- Prototipado e investigación sobre preentrenamiento: el informe técnico documenta schedule WSD, progresión de *block size* y rendimiento en una RTX 5090; el modelo sirve como punto de partida reproducible para estudiar dinámicas de entrenamiento en GPU de consumo.
- Ajuste fino posterior (SFT/LoRA) para tareas concretas en español: al ser un modelo base de 520 M con licencia Apache 2.0 y embeddings atados, es viable reentrenarlo en una sola GPU para clasificación, extracción o generación de dominio específico.
- Evaluación de tokenizadores y benchmarks en español: su tokenizador BPE de 48 000 tokens y el benchmark BCC-ES del informe lo hacen útil como referencia para medir eficiencia de tokenización y calidad lingüística frente a modelos entrenados mostly en inglés.
- Experimentos de destilación y decodificación especulativa: al ser un modelo pequeño y con pesos abiertos, se usa habitualmente como modelo borrador o como alumno en pipelines de destilación desde modelos mayores.
- Despliegue en dispositivos de borde: el GGUF Q4_K_M de 329 MB está pensado explícitamente para Raspberry Pi y equipos con poca memoria, donde el modelo puede ofrecer generación de texto en español en tiempo razonable sin GPU dedicada.
- Generación de texto en inglés y español en pipelines de datos: continuación de documentos, aumento de datos sintéticos o generación de borradores de bajo coste donde no se requiera alta precisión factual.

## Benchmarks y rendimiento

Comparativa de presupuesto de entrenamiento declarada por el autor:

| Modelo | Parámetros | Tokens de entrenamiento | × frente a Alfa 1 |
|---|---:|---:|---:|
| Alfa 1 (0.5B) | 520 M | 80 B | 1× |
| Pythia-410m | 410 M | 300 B | 3,8× |
| Qwen1.5-0.5B | 500 M | 3 T | 37× |
| SmolLM2-360M | 360 M | 4 T | 50× |
| Salamandra-2B | 2 B | 12,875 T | 161× |
| Qwen2.5-0.5B | 500 M | 18 T | 225× |
| Qwen3-0.6B | 600 M | 36 T | 450× |

Resultados de benchmarks (BCC-ES es el benchmark propio del autor en español; azar 25 % en conocimiento y 50 % en habilidades):

| Modelo | MMLU | GSM8K | HumanEval | HellaSwag | BCC-ES conoc. | BCC-ES habil. |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| Alfa 1 | 30,9 % | 5,4 % | 5,5 % | 34,0 % | 48 % | 66 % |
| Qwen1.5-0.5B | 31,4 % | 17,9 % | 12,2 % | 48,0 % | 42 % | 65 % |
| Qwen2.5-0.5B | 35,3 % | 36,3 % | 28,7 % | 49,5 % | 48 % | 69 % |
| Qwen3-0.6B | 35,2 % | 39,1 % | 20,7 % | 46,5 % | 50 % | 69 % |
| Pythia-410m | 29,5 % | 1,9 % | 1,2 % | 39,5 % | 35 % | 58 % |
| SmolLM2-360M | 36,9 % | 5,0 % | 0,0 % | 53,5 % | 38 % | 59 % |
| Salamandra-2B | 36,7 % | 3,6 % | 1,8 % | 60,0 % | 65 % | 70 % |

Puntuación de LLM-judge (escala 1-10, media sobre 30 continuaciones en español, 30 en inglés y 15 de código Python con muestreo):

| Modelo | Español | Inglés | Código (Python) |
|---|:-:|:-:|:-:|
| Alfa 1 | 6 | 6 | 3 |
| Qwen1.5-0.5B | 3 | 6 | 4 |
| Qwen2.5-0.5B | 5 | 6 | 7 |
| Qwen3-0.6B | 3 | 4 | 7 |
| Pythia-410m | 4 | 7 | 2 |
| SmolLM2-360M | 2 | 7 | 5 |
| Salamandra-2B | 7 | 7 | 2 |

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,1 GB en bf16/F16 (pesos de 1,04 GB más caché KV y activaciones para 8192 tokens); ~600 MB en Q8_0; ~370 MB en Q4_K_M.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM para bf16, y GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090 sin problema. El propio autor entrenó el modelo en una RTX 5090.
- Cabe en GPUs de consumo: sí, incluso en iGPU con memoria compartida y en dispositivos como Raspberry Pi usando Q4_K_M (329 MB).
- Opciones de despliegue: llama.cpp (vía `llama-cli` con `-hf alvar-legaz/Alfa-1-0.5B:Q8_0`), Hugging Face Transformers en Python, text-generation-inference y endpoints compatibles; el repositorio incluye GGUF F16, Q8_0 y Q4_K_M.
- Latencia y throughput: durante el entrenamiento se registraron 40 000 tokens/s en la fase de 1K, 38 000 en 2K, 34 000 en 4K y 29 000 tokens/s en la fase de 8K sobre una RTX 5090. No se publican cifras de latencia en inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | GSM8K | HumanEval | Licencia | Disponibilidad |
|---|--:|--:|:-:|:-:|:-:|---|---|
| Alfa 1 (0.5B) | 520 M | 8192 | 30,9 % | 5,4 % | 5,5 % | Apache 2.0 | HF (bf16 + GGUF) |
| Qwen2.5-0.5B | 500 M | No indicado en la información disponible | 35,3 % | 36,3 % | 28,7 % | No indicado en la información disponible | No indicado en la información disponible |
| Qwen3-0.6B | 600 M | No indicado en la información disponible | 35,2 % | 39,1 % | 20,7 % | No indicado en la información disponible | No indicado en la información disponible |
| SmolLM2-360M | 360 M | No indicado en la información disponible | 36,9 % | 5,0 % | 0,0 % | No indicado en la información disponible | No indicado en la información disponible |
| Salamandra-2B | 2 B | No indicado en la información disponible | 36,7 % | 3,6 % | 1,8 % | No indicado en la información disponible | No indicado en la información disponible |

Alfa 1 es el modelo más eficiente en tokens de preentrenamiento de la comparativa (80 B frente a 3 T o más en Qwen y SmolLM2), pero paga esa eficiencia en rendimiento absoluto en matemáticas y código. Su punto fuerte declarado es la generación de texto en español según el LLM-judge, donde obtiene 6 frente a 3 en Qwen1.5-0.5B y Qwen3-0.6B, y solo lo supera Salamandra-2B (7), con 16 veces más parámetros.

## Limitaciones y advertencias

- Es un modelo pequeño: el autor advierte explícitamente de que "inventa cosas con facilidad", tiene conocimiento factual limitado y no está alineado.
- Es un modelo base, no un modelo de chat: no sigue instrucciones de forma fiable; de hecho, el autor remite a la versión Instruct para conversación y agentes.
- Riesgo alto de alucinación en hechos, fechas, entidades y contenidos factuales, dado su bajo MMLU (30,9 %) y su presupuesto de entrenamiento reducido.
- Rendimiento muy bajo en razonamiento matemático (GSM8K 5,4 %) y generación de código (HumanEval 5,5 %); no debe emplearse para tareas de cómputo o programación de precisión.
- Soporte multilingüe limitado a español e inglés; no hay evidencia de capacidades en otros idiomas.
- Ventana de contexto efectiva de 8192 tokens, ampliada solo en la fase final del entrenamiento; es posible degradación en el extremo superior del contexto.
- No está alineado con RLHF ni DPO: puede generar contenido incorrecto o inapropiado; no debe usarse en decisiones con consecuencias sin supervisión humana.
- Licencia Apache 2.0: permite uso comercial y modificación sin restricciones adicionales, atribuyendo y citando el informe técnico.

## Enlaces

- Hugging Face: https://huggingface.co/alvar-legaz/Alfa-1-0.5B
- Modelo Instruct: https://huggingface.co/alvar-legaz/Alfa-1-0.5B-Instruct
- Informe técnico (arXiv): https://arxiv.org/abs/2612.14880
- Informe técnico (Zenodo, DOI): https://doi.org/10.5281/zenodo.24859023
- LinkedIn de Minaya Research: https://www.linkedin.com/company/minaya-research/
- X (Twitter) de Minaya Research: https://x.com/MinayaResearch
