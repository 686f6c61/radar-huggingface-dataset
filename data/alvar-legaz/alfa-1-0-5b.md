# alvar-legaz/Alfa-1-0.5B

## Resumen

Alfa 1 (0.5B) es un modelo de lenguaje pequeño, de aproximadamente 520 millones de parámetros, bilingüe español/inglés, preentrenado desde cero por Minaya Research. Se distribuye como modelo base al final de la fase de annealing, lo que significa que está optimizado para completar texto y no para mantener conversaciones; para uso conversacional o de agente existe una variante Instruct separada. Su relevancia radica en que demuestra que un presupuesto de entrenamiento muy contenido (80 000 millones de tokens) puede alcanzar cotas competitivas en conocimiento del español frente a modelos entrenados con uno o dos órdenes de magnitud más de tokens.

Arquitectura transformer decoder de estilo Llama con 18 capas, dimensión oculta de 1536, atención con GQA (24 cabezas de consulta y 6 de clave/valor), FFN SwiGLU de 4096 y contexto de 8192 tokens. Emplea RoPE con θ = 10 000, RMSNorm, embeddings atados y un tokenizador BPE propio de 48 000 entradas.

El modelo se publica con licencia Apache 2.0 y pesos en safetensors (bf16) y GGUF en tres cuantizaciones, lo que permite desplegarlo desde una Raspberry Pi hasta GPUs de consumo. Es una opción interesante para investigación en eficiencia de preentrenamiento y para aplicaciones en español con recursos de hardware muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (18 capas, GQA, SwiGLU, RoPE) |
| Parametros totales | 519.691.776 (519,7 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF); bf16 en safetensors |
| Idiomas soportados | Español (es), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (F16, Q8_0, Q4_K_M) |

Otros hiperparámetros: dimensión de embedding 1536, 24 cabezas de atención (Q), 6 cabezas KV (GQA), FFN oculto 4096, vocabulario de 48 000 (BPE propio), frecuencia base de RoPE 10 000, epsilon de RMSNorm 1×10⁻⁵, weight tying activado. Token EOS: `<|endofstory|>`.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de un transformer decoder de estilo Llama, con atención de múltiples consultas agrupadas (GQA) que reduce la memoria de la caché KV manteniendo 24 cabezas de consulta y 6 de clave/valor. Usa SwiGLU en la FFN, RMSNorm con epsilon 1×10⁻⁵, RoPE con frecuencia base 10 000, embeddings atados entre entrada y salida, y un tokenizador BPE propio de 48 000 tokens. El contexto final es de 8192 tokens, alcanzado mediante una progresión de block size durante el entrenamiento (de 1K a 8K).

El preentrenamiento consumió 80 000 millones de tokens: 65 000 millones en la fase estable de un schedule WSD y 15 000 millones en la fase de annealing con decaimiento 1-√ hasta un learning rate de 1e-6. El corpus es mayoritariamente español e inglés e incluye web filtrada, Wikipedia, texto académico y técnico, matemáticas y código. La pérdida de validación final fue de 1,1322. El entrenamiento se realizó sobre una RTX 5090, con un throughput que descendió de 40 000 tokens/s (bloque de 1K) a 29 000 tokens/s (bloque de 8K en annealing). No se menciona RLHF ni DPO: es un modelo base sin alineación.

## Capacidades

- Generación y continuación de texto en español e inglés.
- Conocimiento factual limitado pero competitivo en español para su tamaño (48 % en BCC-ES de conocimiento frente al 25 % de azar).
- Razonamiento básico y resolución de problemas sencillos (66 % en BCC-ES de habilidades frente al 50 % de azar).
- Capacidad incipiente de código (5,5 % en HumanEval) y matemáticas (5,4 % en GSM8K), muy limitada.
- Tokenizador BPE propio con separación de documentos mediante el token `<|endofstory|>`.
- No dispone de tool calling, function calling, modo agente ni capacidades multimodales por tratarse de un modelo base.
- Multilingüismo restringido a español e inglés.

## Casos de uso

- Investigación en eficiencia de preentrenamiento: sirve como referencia reproducible para estudiar schedules WSD, progresión de block size y annealing con presupuestos de cómputo reducidos, dado que el informe técnico documenta el proceso completo.
- Generación de texto asistida en español con hardware mínimo: el GGUF Q4_K_M (329 MB) cabe en una Raspberry Pi y permite completar frases, resúmenes o plantillas en entornos sin GPU.
- Fine-tuning específico de dominio: al ser un modelo base de 520 M con licencia Apache 2.0, es un punto de partida barato para ajustar tareas concretas (clasificación, extracción, generación de informes) con datasets pequeños.
- Completado de texto en editores y herramientas de escritura: con contexto de 8192 tokens puede mantener coherencia en documentos largos, aunque su calidad es limitada frente a modelos mayores.
- Filtrado y preprocesado de corpus: puede usarse para generar borradores, reformular o etiquetar texto en pipelines de datos en español antes de pasarlos a modelos mayores.
- Evaluación comparativa de modelos pequeños: su inclusión en benchmarks propios en español (BCC-ES) permite contrastar el rendimiento de otros modelos de menos de 1B en tareas de conocimiento y habilidades en castellano.
- Prototipado rápido en local con llama.cpp u Ollama: el formato GGUF Q8_0 (554 MB) permite iterar en un portátil sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados por el autor (BCC-ES es un benchmark propio de español, con azar del 25 % en conocimiento y 50 % en habilidades):

| Modelo | MMLU | GSM8K | HumanEval | HellaSwag | BCC-ES conoc. | BCC-ES habil. |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| Alfa 1 (0.5B) | 30,9 % | 5,4 % | 5,5 % | 34,0 % | 48 % | 66 % |
| Qwen1.5-0.5B | 31,4 % | 17,9 % | 12,2 % | 48,0 % | 42 % | 65 % |
| Qwen2.5-0.5B | 35,3 % | 36,3 % | 28,7 % | 49,5 % | 48 % | 69 % |
| Qwen3-0.6B | 35,2 % | 39,1 % | 20,7 % | 46,5 % | 50 % | 69 % |
| Pythia-410m | 29,5 % | 1,9 % | 1,2 % | 39,5 % | 35 % | 58 % |
| SmolLM2-360M | 36,9 % | 5,0 % | 0,0 % | 53,5 % | 38 % | 59 % |
| Salamandra-2B | 36,7 % | 3,6 % | 1,8 % | 60,0 % | 65 % | 70 % |

Puntuación de juez LLM (1-10, media sobre 30 continuaciones en español, 30 en inglés y 15 de código Python, con sampling):

| Modelo | Español | Inglés | Código (Python) |
|---|:-:|:-:|:-:|
| Alfa 1 (0.5B) | 6 | 6 | 3 |
| Qwen1.5-0.5B | 3 | 6 | 4 |
| Qwen2.5-0.5B | 5 | 6 | 7 |
| Qwen3-0.6B | 3 | 4 | 7 |
| Pythia-410m | 4 | 7 | 2 |
| SmolLM2-360M | 2 | 7 | 5 |
| Salamandra-2B | 7 | 7 | 2 |

Presupuesto de entrenamiento comparado (tokens):

| Modelo | Parámetros | Tokens de entrenamiento | Veces vs. Alfa 1 |
|---|--:|--:|--:|
| Alfa 1 (0.5B) | 520 M | 80 B | 1× |
| Pythia-410m | 410 M | 300 B | 3,8× |
| Qwen1.5-0.5B | 500 M | 3 T | 37× |
| SmolLM2-360M | 360 M | 4 T | 50× |
| Salamandra-2B | 2 B | 12,875 T | 161× |
| Qwen2.5-0.5B | 500 M | 18 T | 225× |
| Qwen3-0.6B | 600 M | 36 T | 450× |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en bf16/F16, unos 0,6 GB en Q8_0 y unos 0,35 GB en Q4_K_M (pesos); la caché KV para 8192 tokens con 6 cabezas KV y 18 capas añade una cantidad modesta adicional.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM sirve para bf16; para mayor throughput, A100, H100 o RTX 4090 no aportan ventaja significativa por el tamaño del modelo, pero permiten mayor batching.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en Raspberry Pi con Q4_K_M.
- Opciones de despliegue: transformers (safetensors), llama.cpp (GGUF F16, Q8_0, Q4_K_M), Ollama, text-generation-inference y endpoints compatibles.
- Latencia y throughput estimados: no se han publicado cifras de inferencia; el autor solo documenta throughput de entrenamiento (29 000-40 000 tokens/s en una RTX 5090). En inferencia, el modelo es lo bastante pequeño para generar a velocidades interactivas en CPU y muy altas en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|--:|--:|:-:|:-:|--|--|
| Alfa 1 (0.5B) | 520 M | 8192 | 30,9 % | 5,5 % | Apache 2.0 | HF (safetensors + GGUF) |
| Qwen2.5-0.5B | 500 M | 32 768 | 35,3 % | 28,7 % | Apache 2.0 | HF, GGUF, ecosistema amplio |
| Qwen3-0.6B | 600 M | 32 768 | 35,2 % | 20,7 % | Apache 2.0 | HF, GGUF |
| SmolLM2-360M | 360 M | 8192 | 36,9 % | 0,0 % | Apache 2.0 | HF, GGUF |
| Pythia-410m | 410 M | 2048 | 29,5 % | 1,2 % | Apache 2.0 | HF |

Alfa 1 destaca en español (mejor nota de juez entre los modelos de su tamaño, 6/10) y en conocimiento en español (48 % en BCC-ES, empatado con Qwen2.5-0.5B), pero queda por detrás en código, matemáticas y MMLU frente a Qwen2.5-0.5B y Qwen3-0.6B. Su ventaja principal es el coste de entrenamiento (80 B tokens frente a billones en los modelos de Qwen) y su enfoque explícito en español.

## Limitaciones y advertencias

- Es un modelo base: no está ajustado para conversación ni alineado; puede generar contenido incorrecto o inapropiado.
- Alucinación elevada: el autor advierte que inventa datos con facilidad y que su conocimiento factual es limitado.
- Rendimiento bajo en código y matemáticas (HumanEval 5,5 %, GSM8K 5,4 %), muy por debajo de alternativas como Qwen2.5-0.5B.
- Contexto de 8192 tokens, inferior al de modelos contemporáneos de tamaño similar (Qwen2.5-0.5B y Qwen3-0.6B ofrecen 32 768).
- Idiomas limitados a español e inglés; no se documenta soporte para otras lenguas.
- No debe usarse para decisiones con consecuencias sin supervisión humana.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base sin alinear no es apto para producción conversacional directa.
- Los benchmarks BCC-ES son propios del autor, por lo que la comparación con otros modelos debe tomarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alvar-legaz/Alfa-1-0.5B
- Variante Instruct: https://huggingface.co/alvar-legaz/Alfa-1-0.5B-Instruct
- Informe técnico: *Alfa1-0.5B: preentrenamiento eficiente de un modelo pequeño bilingüe español/inglés* (en español; enlace no disponible en la información proporcionada)
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp (referenciado en la model card)
- Minaya Research: organización autora; enlace no disponible en la información proporcionada
