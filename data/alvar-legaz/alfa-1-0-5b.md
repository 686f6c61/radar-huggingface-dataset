# alvar-legaz/Alfa-1-0.5B

## Resumen

Alfa 1 (0.5B) es un modelo de lenguaje de ~520 millones de parámetros, bilingüe español/inglés, preentrenado desde cero por Minaya Research (autor: Álvar-Ginés Legaz-Aparicio). Se distribuye como modelo base, es decir, al final de la fase de *annealing* del preentrenamiento, sin ajuste para conversación; para uso conversacional o de agente existe una variante Instruct separada. Su relevancia radica en que demuestra que es viable entrenar un modelo bilingüe decente con un presupuesto muy reducido (80B tokens) y en una única GPU de consumo (RTX 5090), lo que lo convierte en un caso de estudio interesante para investigación de preentrenamiento eficiente y para despliegue en hardware muy limitado.

La arquitectura es un decoder estilo Llama con 18 capas, dimensión oculta 1536, GQA con 24 cabezas de consulta y 6 de clave/valor, FFN SwiGLU de 4096, embeddings atados y un tokenizador BPE propio de 48.000 tokens. Soporta una ventana de contexto de 8192 tokens, ampliada progresivamente durante el entrenamiento (de 1K a 8K). Se publica en safetensors (bf16) y en tres cuantizaciones GGUF (F16, Q8_0 y Q4_K_M) bajo licencia Apache 2.0.

El modelo está claramente orientado al ecosistema hispanohablante: incluye un benchmark propio en español (BCC-ES) y obtiene su mejor resultado relativo en generación en castellano según el LLM-judge del autor. No obstante, al ser un modelo base pequeño y sin alineación, sus cifras absolutas en razonamiento, matemáticas y código son bajas, y debe tratarse como una base para fine-tuning, no como un asistente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (GQA, SwiGLU, RoPE, RMSNorm, embeddings atados) |
| Parametros totales | 519.691.776 (~520M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF); bf16 en safetensors |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (F16, Q8_0, Q4_K_M) |

Especificaciones adicionales de arquitectura:

| Hiperparametro | Valor |
|---|---|
| Dimensión de embedding | 1536 |
| Capas | 18 |
| Cabezas de atención (Q) | 24 |
| Cabezas KV (GQA) | 6 |
| Tamaño oculto FFN (SwiGLU) | 4096 |
| Vocabulario | 48.000 (BPE propio) |
| Frecuencia base RoPE (θ) | 10.000 |
| Épsilon de RMSNorm | 1×10⁻⁵ |
| Peso atado (weight tying) | Sí |
| Token EOS | `<|endofstory|>` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder de tipo Llama, con 18 capas, dimensión oculta 1536 y atención con query grouping (24 cabezas de consulta y 6 de clave/valor), lo que reduce el coste de memoria de la caché KV. Emplea FFN SwiGLU de 4096, normalización RMSNorm con épsilon 1e-5, RoPE con frecuencia base 10.000 y embeddings atados entre entrada y salida. El tokenizador es un BPE propio de 48.000 tokens, y los documentos se separan con el token `<|endofstory|>`, que actúa como EOS.

El entrenamiento consumió 80B tokens: 65B en la fase estable de un esquema de learning rate WSD y 15B adicionales de *annealing* con decaimiento 1−√ hasta un LR de 1e-6. El corpus es mayoritariamente español e inglés, con web filtrada, Wikipedia, texto académico y técnico, matemáticas y código. La longitud de bloque (contexto) se incrementó progresivamente durante el entrenamiento: 1K hasta el 40%, 2K hasta el 60%, 4K hasta el inicio del *annealing* y 8K durante esta última fase. Todo el entrenamiento se realizó en una RTX 5090, con un throughput que descendió de 40.000 tokens/s (bloque 1K) a 29.000 tokens/s (bloque 8K). La pérdida de validación final fue de 1,1322. No se menciona RLHF ni DPO: es un modelo puramente preentrenado.

## Capacidades

- Generación y continuación de texto en español e inglés (modelo base, no conversacional).
- Razonamiento básico y conocimiento factual limitado, propio de un modelo de ~520M parámetros.
- Generación de código muy limitada (5,5% en HumanEval).
- Capacidades aritméticas y de matemáticas elementales muy limitadas (5,4% en GSM8K).
- Soporte de tool calling / function calling: no disponible en el modelo base (requeriría la variante Instruct o fine-tuning).
- Soporte de agentes y razonamiento multi-paso: no disponible en el modelo base.
- Capacidades multilingües: bilingüe es/en; no se documentan otros idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponible.
- Contexto de 8192 tokens útil para documentos largos o continuaciones extensas.

## Casos de uso

- Investigación en preentrenamiento eficiente: sirve como referencia reproducible de cómo entrenar un modelo bilingüe de ~520M con 80B tokens en una sola GPU de consumo, útil para estudiar el efecto del *annealing* y de la progresión de longitud de bloque.
- Fine-tuning para dominios verticales en español: al ser un modelo base con licencia Apache 2.0 y solo 520M de parámetros, es una base económica para ajustar con SFT/DPO en tareas concretas (clasificación, extracción, resumen) sin grandes requisitos de cómputo.
- Despliegue en dispositivos de bajos recursos: la cuantización Q4_K_M (329 MB) permite ejecutarlo en Raspberry Pi o dispositivos embebidos con llama.cpp para tareas de autocompletado o generación corta offline.
- Generación de texto asistida y autocompletado: con contexto de 8192 tokens puede continuar documentos largos, plantillas o borradores en español dentro de herramientas de escritura.
- Prototipado rápido de pipelines de NLP: sirve para validar arquitecturas de generación, tokenización o evaluación antes de escalar a modelos mayores, gracias a su reducido coste de inferencia (Q8_0 de 554 MB).
- Educación y docencia: permite ilustrar el funcionamiento interno de un transformer (GQA, RoPE, tokenizador BPE propio) en cursos, con pesos abiertos y trazabilidad completa del entrenamiento vía el informe técnico.
- Evaluación de benchmarks en español: el modelo y el benchmark BCC-ES del autor pueden usarse para comparar el rendimiento de modelos pequeños en castellano.

## Benchmarks y rendimiento

Resultados publicados por el autor (BCC-ES es un benchmark propio en español; conocimiento con azar del 25% y habilidades con azar del 50%):

| Modelo | MMLU | GSM8K | HumanEval | HellaSwag | BCC-ES conoc. | BCC-ES habil. |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| Alfa 1 | 30,9% | 5,4% | 5,5% | 34,0% | 48% | 66% |
| Qwen1.5-0.5B | 31,4% | 17,9% | 12,2% | 48,0% | 42% | 65% |
| Qwen2.5-0.5B | 35,3% | 36,3% | 28,7% | 49,5% | 48% | 69% |
| Qwen3-0.6B | 35,2% | 39,1% | 20,7% | 46,5% | 50% | 69% |
| Pythia-410m | 29,5% | 1,9% | 1,2% | 39,5% | 35% | 58% |
| SmolLM2-360M | 36,9% | 5,0% | 0,0% | 53,5% | 38% | 59% |
| Salamandra-2B | 36,7% | 3,6% | 1,8% | 60,0% | 65% | 70% |

Puntuación de LLM-judge (1–10, media sobre 30 continuaciones en español, 30 en inglés y 15 de código Python, con muestreo):

| Modelo | Español | Inglés | Código (Python) |
|---|:-:|:-:|:-:|
| Alfa 1 | 6 | 6 | 3 |
| Qwen1.5-0.5B | 3 | 6 | 4 |
| Qwen2.5-0.5B | 5 | 6 | 7 |
| Qwen3-0.6B | 3 | 4 | 7 |
| Pythia-410m | 4 | 7 | 2 |
| SmolLM2-360M | 2 | 7 | 5 |
| Salamandra-2B | 7 | 7 | 2 |

Presupuesto de entrenamiento comparado (tokens de preentrenamiento):

| Modelo | Parámetros | Tokens de entrenamiento | × vs. Alfa 1 |
|---|--:|--:|--:|
| Alfa 1 (0.5B) | 520M | 80B | 1× |
| Pythia-410m | 410M | 300B | 3,8× |
| Qwen1.5-0.5B | 500M | 3T | 37× |
| SmolLM2-360M | 360M | 4T | 50× |
| Salamandra-2B | 2B | 12,875T | 161× |
| Qwen2.5-0.5B | 500M | 18T | 225× |
| Qwen3-0.6B | 600M | 36T | 450× |

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,1 GB en bf16/F16, ~0,6 GB en Q8_0, ~0,4 GB en Q4_K_M (más caché KV según contexto; con 8192 tokens y GQA el coste adicional es moderado).
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM; el autor entrenó en una RTX 5090, pero la inferencia cabe en GPUs de gama baja (GTX 1650, RTX 3050, etc.).
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU consumer modernas e incluso en iGPU con suficiente memoria compartida.
- CPU y dispositivos embebidos: la cuantización Q4_K_M (329 MB) está pensada para Raspberry Pi y dispositivos de bajos recursos vía llama.cpp.
- Opciones de despliegue: transformers (Python), llama.cpp (`llama-cli`), y por los tags del repo también text-generation-inference y endpoints compatibles; Ollama y vLLM no se mencionan explícitamente.
- Latencia y throughput: no se publican cifras de inferencia; solo se documenta el throughput de entrenamiento (29.000–40.000 tokens/s en RTX 5090).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | MMLU | HumanEval | Disponibilidad |
|---|--:|--:|---|:-:|:-:|---|
| Alfa 1 (0.5B) | 520M | 8192 | Apache 2.0 | 30,9% | 5,5% | HF (safetensors + GGUF) |
| Qwen2.5-0.5B | 500M | 32.768 (según modelo) | Apache 2.0 | 35,3% | 28,7% | HF |
| Qwen3-0.6B | 600M | 32.768 (según modelo) | Apache 2.0 | 35,2% | 20,7% | HF |
| SmolLM2-360M | 360M | 8192 (según modelo) | Apache 2.0 | 36,9% | 0,0% | HF |

Alfa 1 destaca en generación en español según el LLM-judge del autor (6 frente a 5 de Qwen2.5-0.5B y 3 de Qwen3-0.6B), pero queda por detrás en código y matemáticas y en benchmarks generales como MMLU o HellaSwag. Su ventaja es el coste de entrenamiento (80B tokens frente a billones en los Qwen o SmolLM2) y su orientación explícita al español, con un tokenizador propio y un benchmark específico.

## Limitaciones y advertencias

- Es un modelo base, no alineado: no está pensado para conversación ni para seguir instrucciones; para ello debe usarse la variante Instruct o aplicar fine-tuning.
- Alucinación elevada: el propio autor advierte que "inventa cosas con facilidad" y que su conocimiento factual es limitado.
- Rendimiento bajo en tareas de razonamiento, matemáticas y código (GSM8K 5,4%, HumanEval 5,5%), muy por debajo de modelos del mismo tamaño con más tokens de entrenamiento.
- No debe usarse para decisiones con consecuencias sin supervisión humana.
- Idiomas limitados a español e inglés; no se garantiza calidad en otros idiomas.
- Contexto de 8192 tokens, inferior al de alternativas como Qwen2.5 o Qwen3.
- Licencia Apache 2.0 permite uso comercial, pero la falta de alineación y la calidad limitada hacen desaconsejable su uso directo en producción sin evaluación y ajuste previos.
- Sesgos: no se documentan análisis específicos de sesgo; al entrenarse con web filtrada, es probable que herede sesgos del corpus, pero no hay datos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alvar-legaz/Alfa-1-0.5B
- Variante Instruct: https://huggingface.co/alvar-legaz/Alfa-1-0.5B-Instruct
- Informe técnico (DOI): https://doi.org/10.5281/zenodo.24859023
- Cita BibTeX: incluida en la model card (Legaz-Aparicio, 2026, Minaya Research)
