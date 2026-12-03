# Gary-69/Elena-1.6

## Resumen

Elena-1.6 es un modelo de lenguaje de 2.946.245 parámetros (por debajo de los 3 millones) entrenado desde cero por el desarrollador independiente Gary-69. Se trata de un experimento de investigación sobre eficiencia paramétrica: en lugar de escalar el número de capas, emplea una arquitectura de transformer con bucles (looped transformer) en la que tres bloques compartidos se ejecutan cinco veces, ofreciendo 15 capas efectivas con el coste de almacenamiento de solo tres. El modelo está especializado en texto educativo y matemáticas elementales, con un tokenizador personalizado que trata cada dígito como un token independiente y los invierte para que el modelo genere primero las unidades.

El modelo se distribuye bajo licencia Apache 2.0, solo soporta inglés y tiene una ventana de contexto de 512 tokens. Su relevancia es fundamentalmente académica y divulgativa: demuestra que es posible entrenar un modelo funcional desde cero en una única GPU de consumo (RTX 4070) con técnicas de optimización como Muon, y sirve como banco de pruebas para arquitecturas con pesos compartidos y reutilización iterativa de bloques.

No obstante, con menos de 3 millones de parámetros su conocimiento factual es muy limitado y su utilidad práctica en producción es marginal; debe interpretarse como una pieza de investigación, no como un modelo listo para tareas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), 3 bloques compartidos ejecutados 5 veces (15 capas efectivas) |
| Parametros totales | 2.946.245 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

Elena-1.6 es un transformer con bucles: almacena tres bloques y los ejecuta cinco veces, generando 15 capas efectivas con el coste de almacenamiento de tres. La anchura es de 272 dimensiones, con 4 cabezas de atención, feed-forward SwiGLU de dimensión 704, RMSNorm y rotary position embeddings (RoPE). Cada pasada añade un embedding de bucle aprendido y una reinyección con compuerta de la entrada. Los embeddings están factorizados y atados (vocabulario 2048 → 128 → 272). El tokenizador usa el enfoque "units-first": cada dígito es un token propio y las secuencias de dígitos se escriben en orden inverso ("1234" → "4321") para que el modelo emita primero las unidades, acarreos incluidos; el tokenizador incluido lo gestiona de forma automática.

El entrenamiento se realizó desde cero en una RTX 4070 con precisión mixta bf16, usando Muon para las matrices ocultas y AdamW para el resto, con un schedule warmup–stable–decay. Consta de tres etapas: la etapa 1 (Elena-1.2) con 8.000 millones de tokens de texto educativo (FineWeb-Edu), matemáticas (FineMath, Cosmopedia auto-math), Q&A matemático (Orca-Math, MetaMathQA, AQuA-RAT, SVAMP, MAWPS y el split de entrenamiento de GSM8K) y aritmética generada con Python; la etapa 2 con 3.000 millones de tokens adicionales, un 30 % de ClimbMix y el resto de Cosmopedia-v2, FineWeb-Edu con puntuación educativa ≥ 4 y el split de entrenamiento de SciQ; y la etapa 3 (loop-up and heal), que amplía los bucles de 4 a 5 pasadas, inicializa el nuevo bucle desde el último y entrena 300 millones de tokens más con la mezcla de la etapa 2 a learning rate bajo. Se aplicó descontaminación de benchmarks contra todos los splits de HellaSwag, ARC-Easy, ARC-Challenge, PIQA, LAMBADA y ArithMark-3, eliminando 4.592 documentos con secuencias compartidas de 13 palabras.

## Capacidades

- Generación de texto en inglés con coherencia local limitada a contextos cortos (512 tokens).
- Razonamiento aritmético elemental y resolución de problemas verbales sencillos, favorecido por el tokenizador units-first y por el entrenamiento con datos matemáticos.
- Completado de texto educativo (explicaciones breves, definiciones simples).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo de razonamiento explícito (thinking mode), visión, audio ni otras modalidades.
- Monolingüe: únicamente inglés.

## Casos de uso

- Investigación sobre arquitecturas con bucles: sirve como banco de pruebas reproducible para estudiar el efecto del número de pasadas y de la reinyección con compuerta en la calidad del modelo, dado que el autor documenta el paso de 4 a 5 bucles y su impacto en parámetros.
- Docencia y divulgación: permite ilustrar en un artículo o taller el pipeline completo de entrenamiento desde cero (tokenización, Muon, mezcla de datos, descontaminación) con un coste de cómputo accesible en una GPU de consumo.
- Generación de ejercicios aritméticos simples: su tokenizador de dígitos y su entrenamiento en sumas y restas lo hacen útil para prototipar tareas de aritmética elemental en entornos controlados.
- Pruebas de infraestructura de despliegue: por su tamaño mínimo (menos de 3 millones de parámetros) es idóneo para validar pipelines de transformers, integración continua o entornos de inferencia antes de escalar a modelos mayores.
- Estudio de tokenizadores personalizados: el esquema units-first con dígitos invertidos puede evaluarse como caso de estudio para tareas numéricas en modelos pequeños.
- Completado de texto educativo en demos offline: puede integrarse en cuadernos o demos locales sin requisitos de hardware relevantes, siempre con expectativas de calidad muy bajas.

## Benchmarks y rendimiento

Resultados zero-shot publicados por el autor:

| Benchmark | Métrica | Elena-1.6 |
|---|---|---|
| HellaSwag | acc_norm | 27,91 |
| ARC-Easy | acc_norm | 34,51 |
| ARC-Challenge | acc_norm | 21,25 |
| PIQA | acc_norm | 55,01 |
| ArithMark-3 | acc_norm | 49,0 |
| Open SLM Intelligence Index | — | 10,56 |

HellaSwag, ARC y PIQA se obtuvieron con lm-evaluation-harness 0.4.13, zero-shot, float32 y batch 32. ArithMark-3 se midió con el script oficial y sus ajustes por defecto (bfloat16, batch 32). No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (los pesos ocupan unos 12 MB); el cuello de botella real es el código personalizado y el tokenizador, no la memoria.
- GPU recomendadas: cualquier GPU moderna, incluida una RTX 4070 (la misma usada para el entrenamiento) o incluso hardware de gama baja; también es viable en CPU.
- Cabe en cualquier GPU de consumo, incluidas las integradas y placas como Raspberry Pi para pruebas.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por la arquitectura con bucles y el tokenizador personalizado); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF limita el despliegue en esos entornos.
- Latencia y throughput: no disponibles; por el tamaño del modelo se espera una latencia muy baja, pero el autor no publica cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la información proporcionada para establecer una comparativa rigurosa con alternativas de la misma categoría (modelos de menos de 10 millones de parámetros). A modo orientativo, la categoría de modelos tiny incluye propuestas como TinyStories o modelos de menos de 10M parámetros entrenados desde cero, pero no se han encontrado resultados publicados directamente equiparables a los de Elena-1.6 en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Elena-1.6 | 2,95 M | 512 | Apache 2.0 | Hugging Face |
| Alternativas tiny comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Con menos de 3 millones de parámetros, el conocimiento factual es muy limitado; el propio autor advierte de que produce texto fluido pero incorrecto con frecuencia.
- Riesgo elevado de alucinación: no debe usarse para hechos, consejos ni decisiones.
- Ventana de contexto muy corta (512 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Monolingüe (solo inglés); no soporta castellano ni otros idiomas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar el código antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial, pero la calidad del modelo hace inviable su uso en productos reales.
- No hay pesos cuantizados ni soporte documentado en runtimes de inferencia habituales, lo que limita su integración.
- Los benchmarks publicados son del propio autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gary-69/Elena-1.6
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset SmolLM corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset ClimbMix: https://huggingface.co/datasets/nvidia/ClimbMix
- Dataset SciQ: https://huggingface.co/datasets/allenai/sciq
- Dataset Orca-Math: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
