# alvar-legaz/Alfa-1-0.5B

## Resumen

Alfa 1 (0.5B) es un modelo de lenguaje de 519,7 millones de parámetros, bilingüe español/inglés, desarrollado por Minaya Research (Álvar-Ginés Legaz-Aparicio) y publicado bajo licencia Apache 2.0. Se trata de un modelo base preentrenado desde cero, no ajustado para conversación, cuyo objetivo es demostrar que es posible entrenar un modelo competitivo en español con un presupuesto de cómputo muy reducido: 80 000 millones de tokens sobre una única GPU de consumo (RTX 5090).

El modelo emplea una arquitectura transformer decoder de estilo Llama con 18 capas, dimensión oculta de 1536, GQA con 24 cabezas de consulta y 6 de clave/valor, FFN SwiGLU de 4096 y un tokenizador BPE propio de 48 000 tokens. Su ventana de contexto final es de 8192 tokens, alcanzada mediante una progresión de block size durante el entrenamiento.

Su relevancia radica en la eficiencia: con 80B tokens de entrenamiento logra resultados en conocimiento del español (BCC-ES) comparables a modelos entrenados con hasta 225 veces más tokens, como Qwen2.5-0.5B, y supera a Qwen1.5-0.5B en la evaluación con LLM-judge en español. Es un caso de estudio sobre preentrenamiento eficiente y sobre el equilibrio entre tamaño, datos y calidad en lenguas distintas del inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (GQA, SwiGLU, RoPE, RMSNorm) |
| Parametros totales | 519.691.776 (519,7M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF); bf16 en safetensors |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (F16, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama: 18 capas, embedding de 1536 dimensiones, 24 cabezas de atención con 6 cabezas KV (GQA), FFN SwiGLU con dimensión intermedia de 4096, RoPE con frecuencia base 10 000, RMSNorm con epsilon 1×10⁻⁵ y weight tying entre embedding de entrada y capa de salida. El tokenizador es un BPE propio de 48 000 tokens, y el token de fin de secuencia es `<|endofstory|>`.

El entrenamiento utilizó 80 000 millones de tokens: 65B en la fase estable de un schedule WSD y 15B en una fase de annealing con decaimiento 1-√ hasta un learning rate de 1e-6. El corpus es mayoritariamente español e inglés e incluye web filtrada, Wikipedia, texto académico y técnico, matemáticas y código. La longitud de bloque creció progresivamente (1K → 2K → 4K → 8K) y el throughput en una RTX 5090 osciló entre 40 000 y 29 000 tokens/s según la etapa. La pérdida de validación final fue de 1,1322. No se menciona RLHF ni DPO; este repositorio contiene el modelo base, no el Instruct.

## Capacidades

- Generación y continuación de texto en español e inglés.
- Modelado de lenguaje y conocimiento factual limitado (modelo base, sin alineación).
- Razonamiento aritmético básico y generación de código sencillo, con rendimiento bajo.
- Capacidad multilingüe limitada a español e inglés.
- No dispone de tool calling ni function calling (es un modelo base).
- No soporta agentes ni razonamiento multi-paso de forma nativa.
- No tiene visión, audio ni modo thinking.
- Adecuado como punto de partida para fine-tuning (SFT, LoRA) y para experimentación en investigación.

## Casos de uso

- Investigación en preentrenamiento eficiente: sirve como referencia reproducible para estudiar schedules WSD, annealing y progresión de block size en presupuestos de cómputo reducidos.
- Fine-tuning para dominios específicos en español: al ser un modelo base Apache 2.0 de 520M, se puede ajustar con SFT o LoRA para tareas de clasificación, extracción o generación acotada con recursos mínimos.
- Prototipado en dispositivos de borde: la cuantización Q4_K_M (329 MB) permite ejecutarlo en Raspberry Pi y dispositivos con poca memoria para demos de generación de texto offline.
- Educación y docencia: su tamaño y su informe técnico lo hacen idóneo para explicar arquitecturas transformer, tokenización y evaluación en cursos de IA.
- Generación de texto asistida en local: continuación de documentos y plantillas en español en entornos sin conexión mediante llama.cpp u Ollama.
- Base para modelos instructivos: el ecosistema del autor incluye Alfa-1-0.5B-Instruct, por lo que este base sirve para reproducir o extender dicho ajuste.
- Evaluación comparativa de tokenizadores: su vocabulario BPE de 48 000 tokens y su enfoque bilingüe permiten estudiar eficiencia de tokenización español/inglés frente a modelos multilingües.

## Benchmarks y rendimiento

Resultados publicados por el autor (BCC-ES es un benchmark propio de español; conocimiento con azar del 25% y habilidades con azar del 50%):

| Modelo | MMLU | GSM8K | HumanEval | HellaSwag | BCC-ES conoc. | BCC-ES habil. |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| Alfa 1 | 30,9% | 5,4% | 5,5% | 34,0% | 48% | 66% |
| Qwen1.5-0.5B | 31,4% | 17,9% | 12,2% | 48,0% | 42% | 65% |
| Qwen2.5-0.5B | 35,3% | 36,3% | 28,7% | 49,5% | 48% | 69% |
| Qwen3-0.6B | 35,2% | 39,1% | 20,7% | 46,5% | 50% | 69% |
| Pythia-410m | 29,5% | 1,9% | 1,2% | 39,5% | 35% | 58% |
| SmolLM2-360M | 36,9% | 5,0% | 0,0% | 53,5% | 38% | 59% |
| Salamandra-2B | 36,7% | 3,6% | 1,8% | 60,0% | 65% | 70% |

Puntuación de LLM-judge (1–10, media sobre 30 continuaciones en español, 30 en inglés y 15 de código Python):

| Modelo | Español | Inglés | Código (Python) |
|---|:-:|:-:|:-:|
| Alfa 1 | 6 | 6 | 3 |
| Qwen1.5-0.5B | 3 | 6 | 4 |
| Qwen2.5-0.5B | 5 | 6 | 7 |
| Qwen3-0.6B | 3 | 4 | 7 |
| Pythia-410m | 4 | 7 | 2 |
| SmolLM2-360M | 2 | 7 | 5 |
| Salamandra-2B | 7 | 7 | 2 |

Presupuesto de entrenamiento comparado:

| Modelo | Parámetros | Tokens de entrenamiento | Veces vs. Alfa 1 |
|---|--:|--:|--:|
| Alfa 1 (0.5B) | 520M | 80B | 1× |
| Pythia-410m | 410M | 300B | 3,8× |
| Qwen1.5-0.5B | 500M | 3T | 37× |
| SmolLM2-360M | 360M | 4T | 50× |
| Salamandra-2B | 2B | 12,875T | 161× |
| Qwen2.5-0.5B | 500M | 18T | 225× |
| Qwen3-0.6B | 600M | 36T | 450× |

## Requisitos de hardware

- VRAM estimada: ~1,04 GB en bf16/F16; ~554 MB en Q8_0; ~329 MB en Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090 o superiores para mayor throughput. El entrenamiento se realizó en una RTX 5090.
- Cabe en GPU de consumo y en dispositivos de placa única; la versión Q4_K_M está pensada para Raspberry Pi.
- Despliegue: llama.cpp (llama-cli, llama-server), Ollama, transformers con text-generation-inference y endpoints compatibles.
- Throughput de entrenamiento reportado: 29 000–40 000 tokens/s en RTX 5090 según la etapa. No se publican cifras de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|--:|--:|:-:|:-:|---|---|
| Alfa 1 | 520M | 8192 | 30,9% | 5,5% | Apache 2.0 | HF (safetensors, GGUF) |
| Qwen2.5-0.5B | 500M | 32 768 | 35,3% | 28,7% | Apache 2.0 | HF |
| Qwen3-0.6B | 600M | 32 768 | 35,2% | 20,7% | Apache 2.0 | HF |
| SmolLM2-360M | 360M | 8192 | 36,9% | 0,0% | Apache 2.0 | HF |
| Salamandra-2B | 2B | 8192 | 36,7% | 1,8% | Apache 2.0 | HF |

Alfa 1 destaca en conocimiento del español (BCC-ES 48%) y en la evaluación subjetiva en español (6/10), pero queda por detrás en código, matemáticas y contexto frente a Qwen2.5-0.5B y Qwen3-0.6B, que además ofrecen ventanas de 32K tokens.

## Limitaciones y advertencias

- Modelo base sin alineación: puede generar contenido incorrecto o inapropiado; no debe usarse en decisiones con consecuencias sin supervisión humana.
- Alto riesgo de alucinación y conocimiento factual limitado, reconocido explícitamente por el autor.
- Rendimiento bajo en matemáticas (GSM8K 5,4%) y código (HumanEval 5,5%), muy por debajo de modelos contemporáneos del mismo tamaño.
- Contexto de 8192 tokens, inferior al de alternativas como Qwen2.5-0.5B (32K).
- Solo español e inglés; sin capacidades multimodales ni tool calling.
- Licencia Apache 2.0 permite uso comercial, pero la falta de alineación desaconseja su despliegue directo en producción sin fine-tuning.
- El benchmark BCC-ES es propio del autor, lo que limita la comparabilidad externa de esos resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alvar-legaz/Alfa-1-0.5B
- Modelo Instruct: https://huggingface.co/alvar-legaz/Alfa-1-0.5B-Instruct
- Informe técnico (DOI): https://doi.org/10.5281/zenodo.24859023
