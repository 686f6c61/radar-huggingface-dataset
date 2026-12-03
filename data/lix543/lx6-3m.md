# lix543/LX6-3M

## Resumen

LX6-3M es un modelo de lenguaje causal de 2.985.492 parámetros entrenado desde cero por el autor independiente lix543. Se trata de un experimento de investigación a escala muy reducida que combina tres componentes de arquitectura originales inspirados en neurociencia y teoría de la probabilidad: un mezclador local con barrido inverso, una atención basada en árboles de excursión y una FFN de coincidencia apical. No es un modelo derivado de ningún transformer comercial ni de una familia conocida.

Su relevancia no reside en el rendimiento absoluto, sino en la exploración de dos ideas concretas: una tokenización que invierte los dígitos para que el modelo procese primero las unidades (el orden natural de los acarreos aritméticos) y una arquitectura de bloques alternativa al transformer estándar. El autor reporta que, en un par de ejecuciones controladas de 300 millones de tokens, la tokenización «units-first» elevó la puntuación en ArithMark-3 de 51,4 a 59,8.

El modelo tiene un vocabulario de 4096 tokens, dimensión de modelo 192, 6 capas y fue entrenado con un contexto de 256 tokens. Está publicado con licencia Apache 2.0 y solo soporta inglés. El checkpoint liberado corresponde a la EMA de pesos al 75 % de la ejecución (unos 2.400 millones de tokens vistos), no al final del entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con bloques personalizados: mezclador local de barrido inverso de bajo rango (48) sobre ventana de 16 tokens, atención por árbol de excursión (3 cabezas globales, 3 query / 1 KV) y FFN de coincidencia apical de dos pasadas (hidden 416, señal de rango 32) |
| Parámetros totales | 2.985.492 (embeddings de entrada y salida atados, contados una vez) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (entrenamiento) |
| Tipos de cuantización | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

Cada bloque del modelo combina tres mecanismos. El primero es un mezclador local de barrido inverso inspirado en la reactivación de ondas agudas del hipocampo: una proyección de bajo rango (48) que recorre hacia atrás una ventana de 16 tokens. El segundo es una atención por árbol de excursión: 3 cabezas globales con relación 3 query / 1 KV, donde el enrutamiento de atención pasa por el ancestro común más bajo de un árbol de paseo aleatorio. El tercero es una FFN de dos pasadas (hidden 416) en la que una señal de rango 32 de la primera pasada compuerta la segunda, con una pérdida auxiliar de peso 0,3 aplicada a la primera pasada durante el entrenamiento.

El entrenamiento se ejecutó sobre 4× RTX 4090 en bf16 con AdamW (lr 3e-3, weight decay 0,1, β 0,9/0,95) y 65.536 tokens por paso, con un plan de 3.200 millones de tokens: 1 % de warmup, LR constante y decaimiento lineal a cero en el último 15 %. La mezcla de la fase estable fue 24 % FineWeb-Edu, 18 % libros de texto de Cosmopedia, 10 % WikiHow de Cosmopedia, 7 % auto-math de Cosmopedia, 6 % historias de Cosmopedia, 8 % TinyStories, 8 % preguntas y respuestas matemáticas (Orca-Math, subconjunto GSM de MetaMathQA y el split de entrenamiento de GSM8K) y 19 % problemas aritméticos generados proceduralmente con respuesta exacta. El checkpoint liberado es la EMA (decaimiento 0,9995) al 75 % de la ejecución (paso 36.621, unos 2.400 millones de tokens), todavía en fase de LR constante; la mezcla de la fase de decaimiento (con SciQ, QASC y OpenBookQA de entrenamiento) no está en los pesos publicados. Se aplicó descontaminación eliminando cualquier documento que compartiera una secuencia de 13 palabras con los textos de evaluación puntuados.

## Capacidades

- Generación de texto en inglés a escala de juguete: produce texto fluido a nivel de frase corta.
- Aritmética de escuela primaria: la tokenización «units-first» (dígitos individuales, invertidos antes de codificar) está diseñada para facilitar el cálculo de acarreos.
- Resolución de problemas matemáticos de estilo GSM8K en formato `Question:`/`Answer:`.
- Razonamiento de teoría de la mente a escala mínima (evaluado con Tiny Theory of Mind).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso fiable.
- Sin capacidades de visión, audio ni modo de razonamiento explícito.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Investigación sobre tokenización numérica: sirve como banco de pruebas reproducible para medir el efecto de la tokenización «units-first» frente a la tokenización estándar en tareas aritméticas, con la comparación controlada de 300 millones de tokens que reporta el autor.
- Estudio de arquitecturas alternativas: los tres componentes (mezclador de barrido inverso, atención por árbol de excursión, FFN apical) pueden replicarse y ablacionarse en entornos de bajo coste, ya que el modelo entero cabe en una sola GPU de consumo.
- Docencia y divulgación: permite mostrar de principio a fin el ciclo de vida de un modelo de lenguaje (tokenizador, entrenamiento, EMA, evaluación con lm-evaluation-harness) sin necesidad de infraestructura grande.
- Generación de texto muy corto y controlado: con contexto de 256 tokens puede usarse para completar frases o párrafos breves en demostraciones y prototipos de interfaz.
- Pruebas de pipelines de evaluación: al ser determinista (el autor afirma que repetir la misma configuración reproduce cada puntuación exactamente), es útil para validar harnesses de evaluación propios.
- Generación de problemas aritméticos sintéticos: el formato de preguntas y respuestas con respuesta exacta que usó en entrenamiento puede aprovecharse para experimentos de destilación o aumentación de datos a pequeña escala.

## Benchmarks y rendimiento

Evaluación zero-shot ejecutada por el propio autor con lm-evaluation-harness 0.4.13 en float32, acc_norm para HellaSwag, ARC-Easy, ARC-Challenge y PIQA; ArithMark-3 con el script oficial por defecto; Tiny Theory of Mind y BananaMind Base Bench 1.1 con el runner oficial BETU.

| Checkpoint | ARC-E | ARC-C | HellaSwag | PIQA | ArithMark-3 | Tiny ToM | BananaMind 1.1 | Open SLM Index | BETU Quality / Overall |
|---|---|---|---|---|---|---|---|---|---|
| Liberado (75 % ejecución, EMA) | 32,15 | 22,35 | 27,53 | 53,54 | 63,3 | 31,65 | 35,71 (Elo 880) | 12,78 | 15,16 / 16,68 |
| Final de ejecución, EMA | 35,19 | 22,27 | 26,98 | 53,86 | 58,3 | 31,00 | 36,57 (Elo 883) | 12,11 | 14,70 / 16,11 |
| Final de ejecución, bruto | 34,81 | 22,70 | 26,93 | 54,13 | 54,8 | 31,55 | no ejecutado | 11,42 | no disponible |

ArithMark-3 con el script oficial por defecto (bfloat16 en GPU) da 63,3; en float32 da 63,2 (índice de inteligencia 12,76). No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en float32 (unos 12 MB de pesos más activaciones y caché KV para 256 tokens); en la práctica cualquier GPU con 2 GB o más es suficiente.
- GPU recomendadas: RTX 4090 (la usada en entrenamiento), cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso CPU para inferencia por lotes pequeños.
- Cabe en cualquier GPU de consumo y en la mayoría de entornos integrados.
- Opciones de despliegue: transformers con `trust_remote_code=True` (probado con 4.57.1 y 5.24.1); el código es PyTorch puro sin dependencias extra. No hay confirmación de soporte en vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada hace improbable que funcionen sin adaptación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LX6-3M | 2,99 M | 256 | Apache 2.0 | Hugging Face | Arquitectura personalizada, solo inglés |
| TinyStories-1M (Ronin) | ~1 M | 512 | MIT | Hugging Face | Transformer estándar, orientado a historias infantiles |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | Hugging Face | Tres órdenes de magnitud mayor; no comparable en coste |
| Modelos de juguete tipo BabyLM | 1-100 M | variable | variable | Hugging Face | Ecosistema de referencia para experimentos a pequeña escala |

No se dispone de comparaciones de rendimiento publicadas frente a estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Escala de investigación: con 2,99 millones de parámetros el modelo produce con frecuencia texto fluido pero incorrecto; no debe usarse para hechos ni consejos.
- Contexto de solo 256 tokens, insuficiente para conversaciones multi-turno o documentos.
- Solo inglés; no hay soporte multilingüe.
- Riesgo alto de alucinación y de incoherencia más allá de frases cortas.
- Sesgos: no documentados por el autor; al entrenarse sobre todo con FineWeb-Edu y Cosmopedia, hereda los sesgos de esas fuentes.
- La licencia Apache 2.0 permite uso comercial, pero el rendimiento no es apto para producción real.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el código antes de cargarlo.
- El checkpoint liberado no incluye la fase de decaimiento ni los datos de SciQ, QASC y OpenBookQA; los resultados publicados corresponden a ese checkpoint intermedio.
- Las puntuaciones de benchmarks son autoinformadas y no verificadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lix543/LX6-3M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset Orca-Math: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
