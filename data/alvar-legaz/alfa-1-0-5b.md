# alvar-legaz/Alfa-1-0.5B

## Resumen

Alfa 1 (0.5B) es un modelo de lenguaje de ~520 millones de parámetros, bilingüe español/inglés, preentrenado desde cero por Minaya Research. Este repositorio contiene el modelo base al final de la fase de *annealing*: completa texto y sirve como punto de partida para ajuste fino, pero no está alineado para conversación. Para uso conversacional o de agentes, el autor remite a la variante Instruct.

Se trata de un decoder transformer de estilo Llama con 18 capas, dimensión oculta 1536, GQA (24 cabezas de consulta y 6 de clave/valor), FFN SwiGLU de 4096, RoPE con θ = 10.000, embeddings atados y una ventana de contexto de 8192 tokens. Su relevancia radica en que demuestra un preentrenamiento eficiente con solo 80.000 millones de tokens y una GPU de consumo (RTX 5090), con resultados competitivos en español frente a modelos similares entrenados con presupuestos entre 4 y 450 veces mayores.

La licencia Apache 2.0 y la disponibilidad de pesos en safetensors y GGUF (F16, Q8_0 y Q4_K_M) lo hacen utilizable tanto en pipelines de Transformers como en llama.cpp, incluyendo dispositivos de baja capacidad como una Raspberry Pi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (GQA, SwiGLU, RoPE) |
| Parametros totales | 519,7 M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | bf16 (original), GGUF F16, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | Español, inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) y GGUF (llama.cpp) |

Detalles adicionales de arquitectura: dimensión de embedding 1536, 18 capas, 24 cabezas de atención Q y 6 cabezas KV (GQA), FFN SwiGLU de 4096, vocabulario de 48.000 tokens con tokenizador BPE propio, frecuencia base de RoPE θ = 10.000, épsilon de RMSNorm 1×10⁻⁵ y *weight tying* activado.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clásica de un transformer decoder de estilo Llama, con atención agrupada por consultas (GQA) para reducir el coste de la caché KV y FFN SwiGLU. No incorpora innovaciones de atención lineal ni arquitecturas híbridas SSM; la apuesta técnica está en la eficiencia del preentrenamiento.

El entrenamiento consumió 80.000 millones de tokens: 65.000 millones en la fase estable de un esquema WSD y 15.000 millones en la fase de *annealing* con decaimiento 1-√ hasta un learning rate de 1e-6. El corpus es mayoritariamente español e inglés, con web filtrada, Wikipedia, texto académico y técnico, matemáticas y código. La longitud de bloque se escaló progresivamente (1K, 2K, 4K y 8K durante el *annealing*) con un throughput de 40.000 a 29.000 tokens/s en una RTX 5090. La pérdida de validación final fue de 1,1322. Los documentos se separan con el token `<|endofstory|>`, que actúa como EOS del modelo base.

## Capacidades

- Generación y continuación de texto en español e inglés.
- Razonamiento básico y conocimiento factual limitado, propio de un modelo de 520 M de parámetros.
- Generación de código (Python) y matemáticas elementales, con rendimiento bajo comparado con modelos de su tamaño más entrenados.
- Capacidad bilingüe español/inglés; no se declara soporte de otros idiomas.
- No dispone de tool calling, function calling ni modo agente en esta versión base.
- No dispone de visión, audio ni modo de razonamiento explícito (etiquetas think) en la versión base.
- Contexto de 8192 tokens para tareas de continuación y documentos largos moderados.

## Casos de uso

- Ajuste fino para dominios específicos: al ser un modelo base con licencia Apache 2.0 y solo 520 M de parámetros, es un punto de partida económico para SFT o LoRA en tareas como clasificación de texto, extracción de información o resumen en español, entrenando en una única GPU de consumo.
- Generación de texto en dispositivos con recursos limitados: la cuantización Q4_K_M (329 MB) permite ejecutar el modelo en Raspberry Pi o portátiles sin GPU para autocompletado, sugerencias o generación de borradores offline.
- Prototipado de pipelines de NLP en español: con 8192 tokens de contexto y carga rápida en Transformers o llama.cpp, sirve para validar prompts, tokenizadores y flujos de preprocesado antes de escalar a un modelo mayor.
- Investigación en preentrenamiento eficiente: el modelo y su informe técnico documentan el esquema WSD, la progresión de longitud de bloque y el entrenamiento en una RTX 5090, lo que lo convierte en una referencia reproducible para estudiar recetas de entrenamiento de bajo presupuesto.
- Evaluación comparativa de modelos pequeños: el benchmark BCC-ES y las comparativas publicadas con Qwen, Pythia, SmolLM2 y Salamandra permiten usarlo como línea base en estudios de modelos de menos de 1.000 millones de parámetros.
- Generación de texto en aplicaciones embebidas o edge con requisitos de privacidad: al ejecutarse localmente con llama.cpp y ocupar menos de 600 MB en Q8_0, es adecuado para completar texto o generar contenido sin enviar datos a la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor (BCC-ES es un benchmark propio de español; azar: 25 % en conocimiento y 50 % en habilidades):

| Modelo | MMLU | GSM8K | HumanEval | HellaSwag | BCC-ES conoc. | BCC-ES habil. |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| Alfa 1 (0.5B) | 30,9 % | 5,4 % | 5,5 % | 34,0 % | 48 % | 66 % |
| Qwen1.5-0.5B | 31,4 % | 17,9 % | 12,2 % | 48,0 % | 42 % | 65 % |
| Qwen2.5-0.5B | 35,3 % | 36,3 % | 28,7 % | 49,5 % | 48 % | 69 % |
| Qwen3-0.6B | 35,2 % | 39,1 % | 20,7 % | 46,5 % | 50 % | 69 % |
| Pythia-410m | 29,5 % | 1,9 % | 1,2 % | 39,5 % | 35 % | 58 % |
| SmolLM2-360M | 36,9 % | 5,0 % | 0,0 % | 53,5 % | 38 % | 59 % |
| Salamandra-2B | 36,7 % | 3,6 % | 1,8 % | 60,0 % | 65 % | 70 % |

Puntuación de juez LLM (1–10, media de 30 continuaciones en español, 30 en inglés y 15 de código Python, con muestreo):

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

| Modelo | Parámetros | Tokens de entrenamiento | × frente a Alfa 1 |
|---|--:|--:|--:|
| Alfa 1 (0.5B) | 520 M | 80 B | 1× |
| Pythia-410m | 410 M | 300 B | 3,8× |
| Qwen1.5-0.5B | 500 M | 3 T | 37× |
| SmolLM2-360M | 360 M | 4 T | 50× |
| Salamandra-2B | 2 B | 12,875 T | 161× |
| Qwen2.5-0.5B | 500 M | 18 T | 225× |
| Qwen3-0.6B | 600 M | 36 T | 450× |

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,04 GB en bf16 o F16; ~554 MB en Q8_0; ~329 MB en Q4_K_M (más la caché KV para 8192 tokens).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para bf16; el autor entrenó en una RTX 5090, pero la inferencia cabe en GPUs mucho menores.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) y en GPUs integradas con suficiente memoria; en Q4_K_M funciona en Raspberry Pi.
- Opciones de despliegue: Transformers (Python), llama.cpp, text-generation-inference (el repo está etiquetado como compatible con TGI y endpoints); no se mencionan explícitamente vLLM ni Ollama en la información disponible.
- Latencia y throughput: no disponibles para inferencia; el autor solo publica throughput de entrenamiento (29.000–40.000 tokens/s en una RTX 5090 según la fase).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | MMLU | Español (juez LLM) | Disponibilidad |
|---|--:|--:|---|:-:|:-:|---|
| Alfa 1 (0.5B) | 520 M | 8192 | Apache 2.0 | 30,9 % | 6/10 | Hugging Face (safetensors, GGUF) |
| Qwen2.5-0.5B | 500 M | no disponible | Apache 2.0 | 35,3 % | 5/10 | Hugging Face |
| SmolLM2-360M | 360 M | no disponible | Apache 2.0 | 36,9 % | 2/10 | Hugging Face |
| Salamandra-2B | 2 B | no disponible | Apache 2.0 | 36,7 % | 7/10 | Hugging Face |

Alfa 1 destaca en evaluación de español por juez LLM frente a Qwen2.5-0.5B y SmolLM2-360M, pese a un presupuesto de entrenamiento mucho menor, pero queda por detrás en MMLU, GSM8K y HumanEval. Salamandra-2B obtiene mejores puntuaciones en español y conocimiento, a costa de 4 veces más parámetros y 161 veces más tokens de entrenamiento.

## Limitaciones y advertencias

- Modelo base sin alineación: no está ajustado para conversación y puede generar contenido incorrecto o inapropiado; no debe usarse en decisiones relevantes sin supervisión humana.
- Alucinación elevada: el autor advierte explícitamente de que el modelo "inventa cosas con facilidad" y su conocimiento factual es limitado.
- Rendimiento bajo en matemáticas y código: GSM8K 5,4 % y HumanEval 5,5 %, muy por debajo de modelos del mismo tamaño con más tokens de entrenamiento.
- Solo español e inglés; no hay soporte declarado de otros idiomas.
- Contexto limitado a 8192 tokens; no se documentan técnicas de extensión de contexto.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no incluye garantías ni filtros de seguridad.
- Sesgos no documentados: la model card no detalla sesgos conocidos ni composición exacta del corpus más allá de la descripción general.
- Para chat o agentes debe usarse la variante Instruct; usar el modelo base en esos escenarios dará resultados pobres.

## Enlaces

- Hugging Face: https://huggingface.co/alvar-legaz/Alfa-1-0.5B
- Variante Instruct: https://huggingface.co/alvar-legaz/Alfa-1-0.5B-Instruct
- Informe técnico (arXiv): https://arxiv.org/abs/2612.14880
- Informe técnico (Zenodo): https://doi.org/10.5281/zenodo.24859023
- Cita BibTeX: Legaz-Aparicio, Álvar-Ginés (2026), Minaya Research, DOI 10.5281/zenodo.24859023
