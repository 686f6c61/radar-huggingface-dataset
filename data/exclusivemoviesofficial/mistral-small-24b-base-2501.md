# ExclusiveMoviesOfficial/Mistral-Small-24B-Base-2501

## Resumen

Mistral-Small-24B-Base-2501 es un modelo de lenguaje de 24.000 millones de parámetros desarrollado por Mistral AI, publicado en enero de 2025 como modelo base (no instruido) de la familia Mistral Small 3. Resuelve el problema de disponer de un modelo de tamaño medio con capacidades de razonamiento y multilingüismo comparables a modelos de mayor escala, manteniendo un coste de inferencia contenido. Emplea una arquitectura transformer densa con una ventana de contexto de 32.000 tokens y un tokenizador Tekken de 131.000 entradas.

La ficha corresponde a la réplica `ExclusiveMoviesOfficial/Mistral-Small-24B-Base-2501`, una copia byte a byte de los pesos originales de Mistral AI (`mistralai/Mistral-Small-24B-Base-2501`, revisión `b0a2e4ed093c26997495ae625528f81ea04b749f`) alojada por Exclusive Movies LTD para uso interno de su registro. No se ha entrenado ni modificado ningún peso: la model card original se conserva y el repositorio añade un archivo `NOTICE` con los hashes SHA-256 de cada fichero.

Es relevante porque, con 23.572.403.200 parámetros de pesos completos, el modelo ofrece un equilibrio entre capacidad y requisitos de hardware, y admite una decena de idiomas con resultados de MMLU superiores a 70 en la mayoría de ellos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (decodificador) |
| Parámetros totales | 23.572.403.200 (≈ 23,5 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.000 tokens (32k) |
| Tipos de cuantización | No disponible en la información proporcionada (los pesos publicados son safetensors en precisión original; las cuantizaciones GGUF/AWQ serían derivadas externas) |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja, ru, ko (la model card cita además neerlandés y polaco) |
| Licencia | Apache 2.0 en el modelo upstream; el repositorio se etiqueta como `other` / `proprietary-exclusive-movies-ltd` por ser una copia gestionada por Exclusive Movies LTD |
| Formato de pesos | safetensors (tamaño del repositorio: 94,3 GB) |
| Tokenizador | Tekken, vocabulario de 131.000 entradas |
| Biblioteca de referencia | vLLM |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Mistral-Small-24B-Base-2501 es un transformer denso de 23,57 mil millones de parámetros, sin mezcla de expertos. Utiliza el tokenizador Tekken de Mistral AI con un vocabulario de 131.000 tokens y una ventana de contexto de 32.000 tokens. Es un modelo base: no ha pasado por fases de ajuste por instrucciones ni de alineación por RLHF/DPO en esta versión, por lo que genera continuaciones de texto y no respuestas conversacionales estructuradas (para ello existe la variante `Mistral-Small-24B-Instruct-2501`).

No se incluyen en la información proporcionada detalles sobre el número de tokens de entrenamiento, la composición del dataset ni innovaciones técnicas específicas más allá de las características de la model card. La copia alojada por Exclusive Movies LTD no modifica ningún peso: se tomó de la revisión `b0a2e4ed093c26997495ae625528f81ea04b749f` del repositorio upstream y se verificó fichero a fichero por object id el 15 de diciembre de 2026 (20 ficheros idénticos).

## Capacidades

- Generación de texto en modo autocompletado y continuación de contexto (es un modelo base, no instruido).
- Razonamiento y conocimiento general evaluado con MMLU (80,73 en 5-shot) y MMLU Pro (54,37 en 5-shot con cadena de pensamiento).
- Razonamiento matemático y de sentido común: GSM8K 80,73 y MATH 45,98.
- Generación de código: MBPP pass@1 de 69,64.
- Multilingüismo en diez idiomas declarados, con MMLU por idioma de 70 a 79 en la mayoría.
- Respuesta a preguntas de conocimiento y lectura comprensiva (TriviaQA 76,6–80,32, ARC-c 91,29).
- Modelo base sin modo de pensamiento explícito, sin tool calling nativo documentado y sin capacidades de visión o audio en esta versión.

## Casos de uso

- Investigación y experimentación en ajuste fino: al ser un modelo base con licencia Apache 2.0, sirve como punto de partida para SFT o LoRA en dominios concretos sin restricciones comerciales.
- Generación de texto en pipelines de vLLM: el repositorio declara `vllm` como biblioteca, de modo que puede desplegarse directamente en inferencia con servidor OpenAI-compatible para tareas de continuación masiva.
- Clasificación y anotación semiautomática de documentos: 32.000 tokens de contexto permiten procesar informes largos y producir etiquetas o resúmenes por continuación.
- Traducción y tratamiento multilingüe: con diez idiomas declarados y MMLU superior a 70 en francés, alemán, español, ruso, chino y japonés, cubre flujos de localización con un único modelo.
- Evaluación de modelos en entornos aislados: la copia propiedad de Exclusive Movies LTD permite reproducir resultados del modelo upstream desde un repositorio propio con hashes verificados.
- Generación asistida de código en herramientas internas: el rendimiento en MBPP (69,64 pass@1) permite usarlo como base antes de un ajuste específico en dominios de desarrollo.
- Benchmarking de hardware y cuantizaciones: sirve de referencia para medir latencia y throughput en GPU de consumo y profesionales antes de pasar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Métrica | Mistral-Small-24B-Base |
|---|---|---|
| MMLU | 5-shot | 80,73 |
| MMLU Pro | 5-shot, CoT | 54,37 |
| GPQA Main | 5-shot, CoT | 34,37 |
| TriviaQA | 5-shot | 80,32 (también se reporta 76,6) |
| ARC-c | 0-shot | 91,29 |
| MBPP | pass@1 | 69,64 |
| GSM8K | 5-shot, maj@1 | 80,73 |
| MATH | 4-shot, MaJ | 45,98 |
| AGIEval | — | 65,80 |
| French MMLU | — | 78,03 |
| German MMLU | — | 77,69 |
| Spanish MMLU | — | 78,86 |
| Russian MMLU | — | 75,64 |
| Chinese MMLU | — | 70,35 |
| Korean MMLU | — | 56,42 |
| Japanese MMLU | — | 74,46 |

No se han publicado en la información disponible tablas comparativas con otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 47 GB en BF16/FP16 para los 23,57 B de parámetros; en cuantizaciones de 8 bits, alrededor de 24–26 GB, y en 4 bits, en torno a 12–14 GB (estimaciones derivadas del tamaño de parámetros, no publicadas en la ficha).
- GPU profesionales: A100 80 GB y H100 80 GB admiten el modelo en precisión nativa con margen para el contexto de 32k.
- GPU de consumo: en cuantización de 4 bits puede caber en tarjetas con 16 GB (por ejemplo RTX 4090) o en configuraciones de 24 GB con 8 bits; en BF16 no cabe en una única RTX 4090.
- Reparto por GPU: admite tensor parallelism con vLLM, opción recomendada para entornos con varias GPU.
- Opciones de despliegue: vLLM (declarado por el autor), y de forma derivada llama.cpp, Ollama o TGI si se generan los formatos correspondientes.
- Latencia y throughput: no disponibles en la información suministrada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, la model card menciona la variante alineada `Mistral-Small-24B-Instruct-2501` (mismo tamaño y contexto, orientada a conversación) y describe este modelo como una opción "small" de menos de 70B con licencia Apache 2.0.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-Small-24B-Base-2501 | ≈ 23,5 B | 32k | Apache 2.0 (upstream) | Hugging Face (upstream y copia) |
| Mistral-Small-24B-Instruct-2501 | ≈ 23,5 B | 32k | Apache 2.0 (upstream, según model card) | Hugging Face |
| Copia ExclusiveMoviesOfficial | ≈ 23,5 B | 32k | Etiquetada como `proprietary-exclusive-movies-ltd` en el Hub | Hugging Face (copia) |

## Limitaciones y advertencias

- Es un modelo base: no está alineado por instrucciones, por lo que no responde preguntas de forma conversacional sin un formato de prompt adecuado ni sin ajuste posterior.
- Riesgo de alucinación típico de un modelo preentrenado; los resultados de GPQA (34,37) y MATH (45,98) indican un rendimiento limitado en razonamiento científico y matemático avanzado.
- Rendimiento multilingüe desigual: coreano MMLU 56,42 frente a 80,73 en inglés.
- Diferencia de licencia: el modelo upstream es Apache 2.0, pero el repositorio de Exclusive Movies LTD está etiquetado en el Hub como `proprietary-exclusive-movies-ltd`. Antes de reutilizar los pesos conviene consultar el archivo `LICENSE` del repositorio y verificar los términos aplicables.
- La inferencia está marcada como `inference: false` en el README citado, por lo que no hay endpoint gestionado en el Hub para esta copia.
- El repositorio ocupa 94,3 GB, lo que implica un consumo de almacenamiento considerable al descargarlo.
- No hay evidencia en la información disponible de que Exclusive Movies LTD haya ejecutado o validado la inferencia del modelo; solo se documenta la comparación por hash con el upstream.

## Enlaces

- Repositorio de la copia: https://huggingface.co/ExclusiveMoviesOfficial/Mistral-Small-24B-Base-2501
- Repositorio upstream: https://huggingface.co/mistralai/Mistral-Small-24B-Base-2501
- Variante Instruct: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Blog de Mistral Small: https://mistral.ai/news/mistral-small-3/
- Política de privacidad y términos de Mistral AI: https://mistral.ai/terms/
- Referencias de benchmarks citadas en la model card: MMLU https://arxiv.org/abs/2009.03300, MMLU Pro https://arxiv.org/abs/2406.01574, GPQA https://arxiv.org/abs/2311.12022, TriviaQA https://arxiv.org/abs/1705.03551, ARC https://arxiv.org/abs/1911.01547, MBPP https://arxiv.org/abs/2108.07732, GSM8K https://arxiv.org/abs/2110.14168, MATH https://arxiv.org/abs/2103.03874, AGIEval https://arxiv.org/abs/2304.06364, HellaSwag https://arxiv.org/abs/1905.07830, PIQA https://arxiv.org/abs/1911.11641, SIQA https://arxiv.org/abs/1904.09728, BoolQ https://arxiv.org/abs/1905.10044, WinoGrande https://arxiv.org/abs/1907.10641, CommonsenseQA https://arxiv.org/abs/1811.00937, OpenBookQA https://arxiv.org/abs/1809.02789, HumanEval https://arxiv.org/abs/2107.03374, RealToxicityPrompts https://arxiv.org/abs/2009.11462, BOLD https://arxiv.org/abs/2101.11718, Crows-Pairs https://aclanthology.org/2020.emnlp-main.154/, BBQ https://arxiv.org/abs/2110.08193v2, WinoGender https://arxiv.org/abs/1804.09301, TruthfulQA https://arxiv.org/abs/2109.07958, WinoBias https://arxiv.org/abs/1804.06876, BIG-bench https://arxiv.org/abs/2206.04615, ToxiGen https://arxiv.org/abs/2203.09509, Natural Questions https://github.com/google-research-datasets/natural-questions
