# anonymous-submission2027/nq-rag-reader-qwen2.5-1.5b

## Resumen

nq-rag-reader-qwen2.5-1.5b es un modelo lector (reader o generador de respuestas) especializado en un pipeline de generación aumentada por recuperación (RAG) para el conjunto de datos Natural Questions open (NQ-open). Lo desarrolla el usuario anónimo anonymous-submission2027 y parte del modelo base Qwen/Qwen2.5-1.5B-Instruct, al que se le han fusionado dos etapas de LoRA (una de ajuste supervisado y otra de DPO con recompensa basada en F1). El resultado es un transformer decoder de 1.543.714.304 parámetros almacenado en fp16, con la arquitectura original intacta y licencia Apache 2.0.

El modelo resuelve el problema de extraer respuestas cortas y precisas a partir de cinco pasajes recuperados y reordenados. En el pipeline completo, BM25 recupera 100 pasajes, un reranker (BAAI/bge-reranker-base) los reduce a 5 y este reader genera la respuesta final. Sobre el split de desarrollo de NQ-open (1.000 preguntas, evaluación oficial) logra un span-EM de 0,587 y un F1 de 0,648, frente a 0,506 y 0,528 del mismo pipeline sin el ajuste del reader.

Su relevancia es doble: por un lado demuestra que un ajuste fino en dos fases (SFT con LoRA y DPO autogenerado con recompensa F1) sobre un modelo pequeño de 1.500 millones de parámetros mejora sustancialmente la precisión de un reader RAG; por otro, su tamaño reducido permite desplegarlo en hardware modesto. Está entrenado y evaluado únicamente en inglés y su ventana de contexto efectiva está limitada por el prompt de cinco pasajes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2), sin cambios respecto al modelo base |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usa max length 2048 |
| Tipos de cuantizacion | no se publican pesos cuantizados; los pesos del repo están en fp16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-1.5B-Instruct sin modificar: un transformer decoder denso de 1.543.714.304 parámetros. El ajuste se realizó con dos etapas de LoRA cuyos pesos se fusionaron en el modelo final. La primera etapa es un SFT con LoRA de rango 64, alpha 128 y dropout 0,05, learning rate 1e-4, warmup del 3 %, batch de 16 ejemplos, una época, longitud máxima 2048 y semilla 42, sobre 55.880 preguntas del split de entrenamiento de NQ. Cada ejemplo usa como contexto los cinco mejores pasajes del mismo pipeline BM25 → bge-reranker-base, y la pérdida se aplica solo a los tokens de la respuesta, cuyo objetivo es la cadena de respuesta dorada tal como aparece en el contexto.

La segunda etapa es un DPO autogenerado con recompensa F1, con LoRA de rango 16, alpha 32 y dropout 0, sobre el modelo SFT ya fusionado. El modelo SFT muestrea 8 respuestas por pregunta con temperatura 1,0; se elige como *chosen* la de mayor F1 de tokens contra las respuestas doradas y como *rejected* la de menor F1, conservando solo pares con una diferencia de F1 de al menos 0,5, lo que da 34.730 pares. La pérdida combina DPO (β = 0,1) más 0,2 veces la NLL de la respuesta elegida, con learning rate 2e-5, warmup del 5 %, batch de 8 pares, una época, longitud máxima 2048 y semilla 42. No se documenta el número total de tokens de entrenamiento ni innovaciones de decodificación; la inferencia recomendada es greedy con un máximo de 32 tokens nuevos.

## Capacidades

- Generación de respuestas cortas y extractivas a partir de contexto recuperado: devuelve una frase breve sin explicación, tal como indica el system message del autor.
- Lectura y comprensión de contexto multi-pasaje: procesa cinco pasajes numerados con título y texto en un único prompt.
- Respuesta a preguntas de tipo factoid (Natural Questions open), con la respuesta anclada al contexto proporcionado.
- Generación de texto conversacional heredada del modelo base Qwen2.5-1.5B-Instruct.
- Soporte de tool calling y function calling: no documentado en la model card; heredable del modelo base pero no validado tras el ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado; el ajuste está orientado a una única respuesta corta.
- Capacidades multilingües: no disponibles; el modelo está entrenado y etiquetado solo en inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Respuesta a preguntas factoides sobre documentación interna: dado un pipeline de recuperación que devuelva cinco fragmentos, el modelo extrae la respuesta exacta en menos de 32 tokens, lo que reduce la latencia y el coste de generación frente a un modelo generalista.
- Atención al cliente sobre base de conocimiento: con fragmentos de FAQ o manuales recuperados por BM25 y reranker, el reader devuelve la respuesta concreta sin divagar, un comportamiento reforzado por el DPO que penaliza respuestas con bajo F1.
- Extracción de campos en pipelines de datos: para preguntas del tipo "¿cuál es el valor de X?", el modelo devuelve la cadena tal como aparece en el contexto, lo que facilita el parseo posterior.
- Evaluación de sistemas RAG: sirve como reader de referencia para medir la contribución del ajuste fino frente al modelo base en NQ-open y en conjuntos similares de question answering extractivo.
- Despliegue en entornos con recursos limitados: con 1.543 millones de parámetros en fp16 (unos 3,1 GB de pesos) cabe en GPUs de consumo, lo que permite montar un servicio RAG completo en una sola máquina.
- Prototipado académico de técnicas de alineación: el par SFT + DPO con recompensa F1 y muestreo autogenerado es reproducible a partir de los argumentos de entrenamiento publicados en `training_args/` y del dataset de entrenamiento.
- Búsqueda semántica sobre corpus científicos o legales: con el mismo esquema de cinco pasajes, el modelo responde preguntas puntuales sobre el corpus, siempre que el idioma sea inglés.

## Benchmarks y rendimiento

Resultados publicados por el autor en NQ-open dev (1.000 preguntas, evaluación oficial):

| Sistema | span-EM | F1 |
|---|---|---|
| BM25 top-5 + Qwen2.5-1.5B-Instruct (baseline) | 0,337 | 0,368 |
| + bge-reranker-base (top-100 → top-5) | 0,506 | 0,528 |
| + este reader | 0,587 | 0,648 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 3,1 GB solo para pesos; con caché KV y overhead del runtime, aproximadamente 4-5 GB para contextos de 2.048 tokens.
- VRAM estimada en cuantización de 8 bits: unos 1,6 GB de pesos; en 4 bits, unos 0,8 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4070, L4, A10); A100 o H100 solo necesarias para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080 y RTX 4090, así como en Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: transformers con el prompt del autor y decodificación greedy; vLLM o TGI para servir en producción; llama.cpp u Ollama si se generan pesos GGUF a partir del modelo fusionado.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la generación está acotada a 32 tokens nuevos, lo que mantiene la latencia baja en cualquier runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NQ-open (EM / F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nq-rag-reader-qwen2.5-1.5b | 1.543.714.304 | no disponible (entrena a 2048) | 0,587 / 0,648 | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base, mismo pipeline) | 1.543.714.304 | 32.768 tokens (según el modelo base) | 0,337 / 0,368 | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct + bge-reranker-base (sin reader ajustado) | 1.543.714.304 | 32.768 tokens (según el modelo base) | 0,506 / 0,528 | Apache 2.0 | Hugging Face |

La comparación se limita a las variantes del mismo pipeline reportadas por el autor; no se dispone de datos de otros readers RAG comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en inglés; su rendimiento en castellano u otros idiomas no está validado y previsiblemente será inferior al del modelo base.
- Especializado en NQ-open y en el formato exacto de prompt del autor; fuera de ese esquema (otro número de pasajes, otro formato de contexto) el rendimiento puede degradarse.
- El DPO usa como recompensa el F1 de tokens contra respuestas doradas, lo que puede favorecer respuestas literales del contexto y penalizar respuestas correctas pero formuladas de otra manera.
- Riesgo de alucinación si la respuesta no está en los pasajes recuperados: el ajuste no incorpora un mecanismo explícito de abstención ni de citación de fuentes.
- Sesgos heredados del modelo base Qwen2.5-1.5B-Instruct y de los datos de Natural Questions, no evaluados por el autor.
- La model card no documenta la longitud de contexto nativa del modelo fusionado; el entrenamiento se limita a 2.048 tokens, por lo que contextos más largos no están validados.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se publica como envío anónimo y sin mantenimiento declarado.
- No se publican pesos cuantizados ni resultados de latencia, por lo que las estimaciones de despliegue deben validarse en el entorno de producción concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anonymous-submission2027/nq-rag-reader-qwen2.5-1.5b
- Dataset de entrenamiento: https://huggingface.co/datasets/anonymous-submission2027/nq-rag-reader-train
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Reranker del pipeline: https://huggingface.co/BAAI/bge-reranker-base
