# algorithm-intelligence-llc/BOGO-Qwen4-35B-A3B-PathVQA

## Resumen

BOGO-Qwen4-35B-A3B-PathVQA es un ajuste fino completo (full fine-tune) del modelo multimodal Qwen4-35B-A3B de Alibaba, publicado por Algorithm Intelligence LLC sobre el conjunto de datos PathVQA (preguntas visuales sobre imágenes de patología). El modelo conserva la arquitectura MoE del original: 35.000 millones de parámetros con 3.000 millones activos por token, más una tabla de embeddings de n-gramas de 20.000 millones de parámetros y un módulo de predicción multi-token de 2.000 millones, para un total de 56.823.261.843 parámetros en pesos.

El propósito declarado del modelo es demostrar la viabilidad del optimizador BOGO de Algorithm Intelligence, que permite ajustar todos los parámetros del modelo (incluido el codificador de imagen, los 256 expertos por bloque y la tabla de embeddings de n-gramas) en una única GPU NVIDIA H200 de 141 GB, sin adaptadores y sin congelar ninguna parte de la ruta de entrenamiento. El entrenamiento completo de una época sobre PathVQA (19.654 preguntas, 8,4 millones de tokens) se realizó en 85,5 minutos a un coste estimado de 7,13 dólares.

Es relevante ahora porque demuestra que el ajuste fino completo de modelos MoE multimodales de gran tamaño es factible en hardware de una sola GPU, algo tradicionalmente reservado a clústeres multi-nodo. No obstante, el propio autor advierte que se trata de un vehículo de evaluación de BOGO y no de un modelo médico ni apto para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE multimodal (transformer con capas de atención lineal y atención dispersa con indexadores, hiperconexiones de cuatro flujos, codificador de imagen de 27 bloques con merger) |
| Parametros totales | 56.823.261.843 (35B del modelo base + 20B de tabla de embeddings de n-gramas + 2B del módulo de predicción multi-token) |
| Parametros activos | 3.000 millones por token (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato del modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer multimodal con mezcla de expertos (256 expertos por bloque con sus routers) que combina 30 bloques con capas de atención lineal y 10 bloques con atención dispersa e indexadores. Incorpora hiperconexiones que mezclan un estado oculto de cuatro flujos por bloque, un codificador de imagen de 27 bloques con merger, una tabla de embeddings de n-gramas de 160 millones de filas de dimensión 128 (20.000 millones de parámetros) y un módulo de predicción multi-token empleado para decodificación especulativa.

El ajuste fino se realizó durante una época sobre PathVQA (19.654 preguntas con sus imágenes, 2.456 pasos de tamaño de lote 8, 8,4 millones de tokens contando los tokens de imagen). Se entrenaron todos los componentes en la ruta de entrenamiento: codificador de imagen y merger, capas de atención lineal y dispersa con sus indexadores, los 256 expertos por bloque y sus routers, las hiperconexiones y sus normas, la tabla de embeddings de n-gramas (555.000 filas de las 160 millones recibieron gradiente, las consultadas por las preguntas de entrenamiento), y los embeddings de token y la cabeza de salida. El módulo de predicción multi-token no se entrenó porque no está en la ruta de entrenamiento. Algunos tensores pequeños (normas, sesgos, multiplicadores de capa) quedaron idénticos al modelo base en BF16, bien porque no les llega gradiente o porque un epoch los movió menos de lo representable en BF16; el autor no ha separado ambos casos.

El entrenamiento se ejecutó en una NVIDIA H200 (141 GB) con un pico de memoria de 108.501 MiB de 143.771 MiB (75%) durante la carga y unos 91.400 MiB durante los pasos de entrenamiento. La tasa sostenida fue de 1.635 tokens por segundo (0,85 dólares por millón de tokens a 5,00 dólares por hora). El trabajo completo en un nodo alquilado, desde la descarga del modelo base (114 GB) hasta la subida del resultado, tardó 109 minutos y 46 segundos (9,15 dólares).

## Capacidades

- Generación de texto e imagen-a-texto (pipeline image-text-to-text).
- Respuesta a preguntas visuales (visual question answering) sobre imágenes de patología, con respuestas cortas directas.
- Razonamiento multimodal básico sobre imágenes y preguntas asociadas.
- Capacidad conversacional de un turno de usuario con imagen y pregunta (formato de entrenamiento).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidades multilingües limitadas al inglés.
- No se documenta modo de razonamiento (thinking) ni capacidades de audio.
- Decodificación especulativa disponible a través del módulo de predicción multi-token del modelo base (no reentrenado).

## Casos de uso

- Evaluación de optimizadores de memoria para ajuste fino completo: el modelo sirve como referencia reproducible para medir si un optimizador como BOGO permite entrenar todos los parámetros de un MoE multimodal de 56,8B en una sola GPU H200, comparando pico de memoria y tiempo de entrenamiento.
- Investigación en ajuste fino de modelos multimodales: permite estudiar cómo un epoch de datos de VQA afecta a las capas de atención lineal, dispersa, expertos y embeddings de n-gramas, con registros detallados de qué tensores cambian y cuáles no.
- Respuesta a preguntas sobre imágenes de patología en entornos de investigación: el modelo alcanza 57,4% de exact match en el test de PathVQA (6.719 preguntas), adecuado para prototipos académicos de VQA médica no clínica.
- Estudio de retención de conocimiento tras ajuste fino: la comparación en PubMedQA (75,8% base frente a 75,6% ajustado) permite analizar el olvido catastrófico en tareas de texto no relacionadas con el dominio de entrenamiento.
- Análisis de sesgo de formato en VQA: el autor señala que parte del aprendizaje corresponde al estilo de respuesta del dataset, por lo que el modelo es útil para estudiar cómo los modelos se adaptan al formato de las respuestas esperadas.
- Benchmark de despliegue con `transformers` 5.26+: el repositorio incluye un procesador estándar de la familia Qwen cargable con `AutoProcessor` sin ejecutar código del modelo, lo que facilita integrarlo en pipelines de evaluación reproducibles.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Este modelo |
|---|---|---|
| PathVQA test, todas las preguntas (6.719, exact match) | 35,8% | 57,4% |
| PathVQA test, preguntas sí/no (3.362) | 67,1% | 88,6% |
| PathVQA test, preguntas abiertas (3.357) | 4,5% | 26,2% |
| PubMedQA test (500 preguntas, solo texto, no entrenado) | 75,8% | 75,6% |

Las métricas de PathVQA se calcularon por exact match tras normalizar mayúsculas, espacios circundantes y punto final, con decodificación greedy y respuesta directa sin razonamiento. Ambos modelos se ejecutaron con `transformers` 5.27.1 en una H200. Resultados de un único entrenamiento y una única semilla. La ganancia se reparte a partes iguales entre preguntas sí/no (721 aciertos más) y preguntas abiertas (728 aciertos más).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos en BF16 ocupan 114 GB, por lo que la inferencia en BF16 requiere una GPU con al menos ~120 GB (H200 de 141 GB o similar).
- GPU recomendadas: NVIDIA H200 (141 GB) para BF16; no se documentan configuraciones con cuantización.
- Cabe en GPU de consumo: no en BF16; no se han publicado pesos cuantizados (GGUF, AWQ, GPTQ) en la información disponible.
- Opciones de despliegue: `transformers` 5.26 o superior con `AutoModelForImageTextToText` y `AutoProcessor`; el repositorio es compatible con endpoints. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se midió una tasa sostenida de 1.635 tokens por segundo en una H200; no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento PathVQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOGO-Qwen4-35B-A3B-PathVQA | 56,8B totales (3B activos) | no disponible | 57,4% exact match (test) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 56,8B totales (3B activos) | no disponible | 35,8% exact match (test) | Apache 2.0 | Hugging Face |
| Otros modelos VQA de patología | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es un vehículo de evaluación de BOGO y no un modelo médico; no debe usarse en entornos clínicos ni para diagnóstico.
- Riesgo de alucinación inherente a modelos generativos; no se han publicado evaluaciones de calibración ni de tasas de error en respuestas abiertas.
- El exact match penaliza respuestas correctas formuladas con otras palabras (por ejemplo, "histones" frente a "the histone subunits"), por lo que parte del rendimiento refleja la adaptación al estilo de respuesta del dataset.
- Entrenado con una única semilla y una única época; no hay evidencia de robustez estadística de los resultados.
- Soporte de idiomas limitado al inglés; no se documenta rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no documentada en la información disponible.
- La tabla de embeddings de n-gramas solo recibió gradiente en 555.000 de sus 160 millones de filas; el resto conserva los valores del modelo base, lo que puede afectar a dominios fuera de PathVQA.
- No se han publicado pesos cuantizados, lo que limita el despliegue en hardware de menor VRAM.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la advertencia del autor sobre uso no clínico debe respetarse en cualquier aplicación sanitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algorithm-intelligence-llc/BOGO-Qwen4-35B-A3B-PathVQA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset PathVQA: https://huggingface.co/datasets/flaviagiammarino/path-vqa
