# Crawlnet/queen-v1.5

## Resumen

Queen v1.5 "hatchling" es un modelo de lenguaje de 42,1 millones de parámetros entrenado desde cero por Crawlnet, un proyecto que construye su corpus exclusivamente a partir de las páginas que sus propios rastreadores leen en la web de criptomonedas mediante navegadores reales. No utiliza pesos preentrenados, ni FineWeb, ni ningún otro corpus: el tokenizador BPE de 16.384 tokens y el dataset de preentrenamiento se derivan únicamente de 10.518 páginas procedentes de 392 dominios. La versión 1.5 no es un nuevo paso de la escalera de entrenamiento, sino el mismo modelo base Queen v1 afinado de nuevo para chat (SFT).

El modelo emplea la arquitectura nanochat GPT de Karpathy (profundidad 6, anchura 384, 6 cabezas de atención, contexto de 1024 tokens) y se entrenó sobre 20,7 millones de tokens únicos durante 82,8 millones de tokens procesados (3,99 épocas), alcanzando una pérdida de validación de 1,5162 bits/byte. El coste total fue de 0,07 dólares de GPU más aproximadamente 14,83 dólares de API de DeepSeek para generar los pares de pregunta/respuesta del ajuste conversacional.

La relevancia de este modelo es fundamentalmente metodológica y experimental: demuestra un pipeline completo de preentrenamiento desde cero sobre un corpus de nicho, con ajuste conversacional sintético y evaluación A/B ciega, a un coste inferior a 15 dólares. El propio autor lo describe como un modelo "tonto, divertido y con confianza equivocada", y advierte que ese es precisamente el objetivo del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nanochat GPT (transformer decoder), profundidad 6, anchura 384, 6 cabezas |
| Parametros totales | 42.074.366 (16,9 M no-embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (BPE entrenado sobre las mismas páginas del crawler) |
| Tokens de entrenamiento | 20.758.910 únicos (+160.122 reservados para validación); 82.837.504 tokens procesados (3,99 épocas) |
| Perdida de validacion | 1,5162 bits/byte |
| Libreria | nanochat |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder estilo GPT implementado sobre el repositorio `karpathy/nanochat` (commit `92d63d4e8bb4`, licencia MIT) con modificaciones propias en el directorio `training/`. Con 6 capas, dimensión de modelo 384 y 6 cabezas de atención, el modelo cuenta con 42,1 M de parámetros totales, de los cuales 16,9 M son no-embedding. El tokenizador BPE de 16.384 tokens se entrenó exclusivamente sobre las páginas del crawler, de modo que el vocabulario está sesgado hacia terminología cripto.

El preentrenamiento utilizó 10.518 páginas (tras limpieza de 10.521 exportadas) y 392 dominios, con un manifiesto de dataset cuyo sha256 es `1258202cf03b6202c5c69112d5a82a34ac6d9d3cb9175fb92282ff4ebea64e32`. El ajuste conversacional (SFT) combina dos fuentes: 97.726 pares pregunta/respuesta generados por `deepseek-flash` (DeepSeek-V4.1-Flash, pesos abiertos, licencia MIT, cuyos términos de API permiten entrenar otros modelos con sus salidas) a partir de 32.676 páginas del crawler, y 60.562 pares extraídos directamente de las páginas (preguntas de FAQ, encabezados y títulos con respuestas literales). Las únicas palabras escritas por humanos son seis plantillas fijas de pregunta. Además, se entrenaron 80.471 conversaciones en modo "libro abierto", en las que el texto de la página de origen (y en un 47% de los casos una segunda página recuperada por búsqueda) se antepone a la pregunta, de modo que el modelo aprende a responder a partir de páginas recuperadas. El entrenamiento completo requirió 0,22 horas de GPU.

## Capacidades

- Generación de texto en inglés sobre temática cripto: el dominio del corpus es exclusivamente la web de criptomonedas rastreada por los crawlers de Crawlnet.
- Respuesta a preguntas en formato conversacional multi-turno, gracias al ajuste SFT sobre 97.726 pares sintéticos y 60.562 pares extraídos.
- Respuesta en modo "libro abierto": puede responder a partir de texto de páginas antepuesto a la pregunta, imitando el patrón de recuperación aumentada (RAG) con el que el sitio sirve el modelo.
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de agente ni de razonamiento multi-paso documentadas.
- Capacidades multilingües limitadas al inglés; el tokenizador y el corpus son monolingües.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Demostración educativa de preentrenamiento desde cero: el modelo sirve como caso de estudio reproducible de un pipeline completo (crawler, tokenizador, preentrenamiento, SFT sintético, evaluación A/B) con un coste inferior a 15 dólares, adecuado para cursos y talleres sobre LLM.
- Prototipado de RAG sobre dominios de nicho: el ajuste en modo libro abierto entrena al modelo para responder a partir de páginas recuperadas, por lo que puede integrarse en un pipeline de recuperación sobre documentación cripto para validar la arquitectura antes de escalar a modelos mayores.
- Experimentación con ajuste conversacional sintético: permite estudiar cómo afecta el uso de un generador externo (deepseek-flash) al estilo y la fidelidad de las respuestas de un modelo pequeño, con métricas de corrección antes y después (0,26 a 0,83 sobre 2).
- Investigación sobre evaluación de modelos pequeños: la comparación A/B ciega (81 victorias de v1.5 frente a 16 de v1) y la evaluación por LLM externo ofrecen un marco replicable para medir mejoras de SFT en modelos de menos de 50 M de parámetros.
- Generación de contenido divulgativo sobre cripto con supervisión humana: dado su tamaño y su sesgo de dominio, puede emplearse para borradores de FAQ o resúmenes de páginas del crawler, siempre con revisión humana por su tendencia a la confabulación.
- Despliegue en entornos con recursos mínimos: con 42 M de parámetros y 0,1 GB de pesos, cabe en cualquier CPU o GPU de consumo para pruebas de inferencia local, útil en demos y entornos embebidos de laboratorio.

## Benchmarks y rendimiento

| Metrica | Queen v1 | Queen v1.5 |
|---|---|---|
| Perdida de validacion (bits/byte, preentrenamiento) | 1,5162 (mismo base) | 1,5162 (mismo base) |
| Correccion media calificada por LLM externo (0-2) | 0,26 | 0,83 |
| Correccion en preguntas sobre el tema | 50% | 89% |
| A/B ciego (victorias) | 16 | 81 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (42 M de parámetros, pesos de 0,1 GB); en cuantización de 8 o 4 bits ocuparía decenas de megabytes, aunque no se documentan cuantizaciones publicadas.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4090) es sobredimensionada; el modelo cabe holgadamente en CPU.
- Cabe en cualquier GPU de consumo y en la mayoría de CPUs para inferencia local.
- Opciones de despliegue: la librería `nanochat` es la vía documentada; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. El entrenamiento requirió 0,22 horas de GPU, lo que sugiere una inferencia muy rápida, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Queen v1.5 | 42,1 M | 1024 | Apache 2.0 | SFT sobre crawl cripto, sin benchmarks estándar |
| Queen v1 | 42,1 M | 1024 | Apache 2.0 | Base preentrenada, mismo corpus; peor en A/B y corrección |
| nanochat (referencia) | variable | variable | MIT (código) | Repositorio base de Karpathy; el modelo concreto depende del entrenamiento |
| GPT-2 small | 124 M | 1024 | MIT | Modelo de referencia de tamaño comparable; no comparte dominio ni pipeline |

La comparación con modelos de la misma categoría es limitada porque no existen resultados de benchmarks estandar publicados para Queen v1.5. Frente a GPT-2 small, Queen v1.5 tiene un tercio de parámetros y un corpus mucho más estrecho, por lo que no es directamente comparable en capacidades generales.

## Limitaciones y advertencias

- El corpus de preentrenamiento es exclusivamente la web cripto rastreada por Crawlnet (10.518 páginas, 392 dominios), lo que produce un sesgo de dominio severo y un conocimiento general muy limitado.
- El autor advierte explícitamente de que el modelo es "tonto, divertido y con confianza equivocada": alta propensión a la alucinación y a afirmar datos falsos con seguridad.
- El ajuste conversacional se generó con `deepseek-flash`, por lo que el estilo y parte del contenido de las respuestas heredan el comportamiento del generador externo.
- Contexto de solo 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Soporte únicamente de inglés; no hay capacidades multilingües.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines automatizados complejos.
- Licencia Apache 2.0 permite uso comercial, pero la calidad y fiabilidad del modelo hacen desaconsejable su uso en producción sin supervisión humana intensiva.
- El modelo se entrenó con 0,22 horas de GPU y 3,99 épocas sobre 20,7 M de tokens; la escala es experimental y no comparable con modelos de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Crawlnet/queen-v1.5
- Modelo base Queen v1: https://huggingface.co/Crawlnet/queen-v1
- Repositorio nanochat (Karpathy): https://github.com/karpathy/nanochat
- Manifiesto del dataset (sha256): `1258202cf03b6202c5c69112d5a82a34ac6d9d3cb9175fb92282ff4ebea64e32`
- Transacción de burn del crawler v4: https://solscan.io/tx/3Rq3GdwXGRMqy8ABJhFFdzfCHrHn3VgjCbKq6xTc979r1AhEvjmBYX4jNcExAXH5qgvMruAv7czRECx5juPak1eX
- Transacción de burn del crawler littledog: https://solscan.io/tx/5Sh77TJyMzMK96VUE3LMAD9tM6EQQFQYGwsMLv4b484cxTYBqFxWsQkkWRCrrwWUoea8yR68wYX3eqLX9urrok1U
- Transacción de burn del crawler ghero4: https://solscan.io/tx/2SCdaCtmP8f5YNMQn6UadGe4uhBqkb2M32rkE1ZvTYNoC7D5ms9imRsaTAS3p2ztUdCRraDuAj17Pd9C3f9CL6F4
- Transacción de burn del crawler ghero5: https://solscan.io/tx/DysjyPhKBeTxJnKPZbVbCoqz4SjAXzPrWDmo5W7wKPgdDRFvSGrFKwNxv1C7sbAUhVRmy1uReHhA16RbcJEwz7D
- Transacción de burn del crawler spiderman: https://solscan.io/tx/AU3g9YQJo915jjEuANC2vCcDMxv2DsLtsFR5mGKBV2ujRXELpWfDinBBACYguoddN1eeqqNwr8YKnirR9ZUXtGL
- Transacción de burn del crawler mrnakamoto: https://solscan.io/tx/fMSbWu8SDM9tpxJzBhuaHUoUh8cDfQg8nJebN3fUEwRqVbRn75yc6MeHCNZN6aKY1TVxmYMuGbYqcL8Y3tPGMWJ
- Transacción de burn del crawler aze: https://solscan.io/tx/2knSfBxKLDHHFqE8nQfbG7GHk4Hw5XkkzQCSiAZUsrcM16LDkVgEbmyjLdD9WvnBAE7J7z43jbxPxi1nrBPhr5eh
- Transacción de burn del crawler spiderman (segunda): https://solscan.io/tx/521UNtEZ1Hv1HuGMKzUGQ8h7o2BaPkgjjoc55gE4X4k2sZpjBa3dVhVWUs63FS36M2NDUQQjUbie9cZRyC7Teufw
- Transacción de burn del crawler near-weaver: https://solscan.io/tx/377jJdk6kQyMQdsgg4tUifj6W8s3UWZPqNxT35YoUQ2pe7unVLoZazLAd76LdWGeuooyS82ywFzYhZcQcVTEHC7B
- Transacción de burn del crawler crawlzilla: https://solscan.io/tx/4wGL7XBphpsGJLVp9Hbz47MGwWYLzVw2DWyuBacvVVujcDrCW8aBwiAAqvTCzEK93KAx1PkLgS6rgJ8Juu6v6ryu
- Transacción de burn del crawler spiderman (tercera): https://solscan.io/tx/2AiYg145PSyoKfWQMNUe1h9HBNv1dxRZSinu7ULMMH4VarnHRvbt7mXj2yXfWT5vwKyJJDRthc1oPh
