# cine-labs/cine-embed-mpnet-v1

## Resumen
cine-embed-mpnet-v1 es un modelo de embeddings de frases desarrollado por cine-labs, un fine-tune de `sentence-transformers/paraphrase-multilingual-mpnet-base-v2` (Apache-2.0) orientado a la similitud entre fichas de catálogos de cine y televisión. Forma parte de una familia de cinco espacios de embedding (cine-embed-bge-v1, cine-embed-e5-enrich-v1, cine-embed-mpnet-enrich-v1, cine-embed-mpnet-v1 y cine-embed-minilm-v1) que alimentan el motor de recomendación cine-rec-engine, y está pensado específicamente como especialista en consultas de texto libre en hebreo dentro de ese ecosistema.

El modelo emplea una arquitectura basada en XLM-RoBERTa/MPNet con 278.043.648 parámetros y vectores de 768 dimensiones, y se distribuye en formato safetensors con librería sentence-transformers. Su relevancia radica en que, según las mediciones del autor sobre un catálogo de demostración de TMDB de 828 títulos con un split de 80 títulos reservados, logra 8/12 aciertos en top-10 para consultas en hebreo (rango mediano 6), el mejor resultado de los cinco espacios de la familia, frente a 7/12 del modelo base original y 0/12 de codificadores solo en inglés.

La ganancia en similitud de contenido respecto a su modelo base es pequeña (+0.016, intervalo de confianza que cruza cero), por lo que el autor recomienda este espacio para consultas en hebreo y no como mejora del margen de similitud en inglés. Es un modelo de nicho, con un despliegue muy temprano (creado el 10 de noviembre de 2026 y actualizado el 27 de diciembre de 2026, con 56 descargas y 1 like en el Hub).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de XLM-RoBERTa/MPNet (base: `sentence-transformers/paraphrase-multilingual-mpnet-base-v2`) |
| Parametros totales | 278.043.648 (según metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos safetensors en fp32/fp16; admite las cuantizaciones estándar de sentence-transformers/TEI, no verificadas) |
| Idiomas soportados | Hebreo (he) e inglés (en), según la model card; el Hub no lista idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB); compatible con text-embeddings-inference y endpoints_compatible |

## Arquitectura y entrenamiento
El modelo parte de `sentence-transformers/paraphrase-multilingual-mpnet-base-v2`, un sentence encoder basado en MPNet/XLM-RoBERTa de 278 millones de parámetros que genera embeddings de 768 dimensiones sin prefijos de consulta o pasaje. El fine-tune se realizó según el autor sobre datos aportados por usuarios y fuentes abiertamente disponibles; no se detalla el número de tokens, la composición del dataset ni si se emplearon técnicas de refuerzo como RLHF o DPO.

La entrada esperada en el lado del catálogo es una ficha estructurada con campos como `Title: {title} ({year})`, `Emotional arc`, `Pacing`, `Narrative`, `Sub-genres`, `Experience` y `Overview`; los campos de etiquetas cinematográficas solo aparecen cuando se usa la variante con enriquecimiento (`mpnet-enrich`), y la alternativa sin enriquecimiento es simplemente título y sinopsis. El autor no documenta innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades
- Codificación de texto a vectores densos de 768 dimensiones para tareas de similitud semántica y recuperación por similitud (`sentence-similarity`, `feature-extraction`).
- Recuperación de títulos a partir de consultas de texto libre en hebreo, con 8/12 aciertos en top-10 y rango mediano 6 sobre el conjunto de prueba reservado de 12 consultas escritas a mano.
- Similitud de catálogo en inglés a nivel paritario con su modelo base (+0.016, intervalo que cruza cero).
- Compatible con `text-embeddings-inference` y con integración mediante `sentence-transformers`.
- Integración directa en el motor cine-rec-engine como columna de embedding intercambiable con los otros cuatro espacios de la familia.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso
- Búsqueda de películas por descripción en hebreo: el modelo permite que un usuario escriba una sinopsis o descripción breve en hebreo y recupera títulos relevantes del catálogo; es su escenario principal y el que obtiene la mejor métrica de la familia (8/12 en top-10).
- Recomendación por similitud de catálogo: a partir de un título y su ficha (título, año, sinopsis, etiquetas), se calculan vecinos semánticos para generar recomendaciones de títulos similares en un catálogo mixto hebreo/inglés.
- Deduplicación y agrupación de fichas: al codificar todas las fichas de un catálogo se pueden detectar entradas duplicadas o casi idénticas por similitud coseno, útil en procesos de limpieza de metadatos.
- Enriquecimiento de catálogos con etiquetas cinematográficas: combinado con el formato de entrada que incluye campos como `Emotional arc` o `Pacing`, permite ordenar o agrupar títulos por tono y ritmo percibido.
- Búsqueda híbrida en plataformas de streaming: se puede integrar como una columna de vectores junto a búsquedas léxicas para mejorar la recuperación de títulos en interfaces multilingües con usuarios de habla hebrea.
- Sustitución directa en el motor cine-rec-engine: dado que los cinco espacios son columnas intercambiables de la misma base, este modelo puede desplegarse sin cambios de arquitectura en el motor para servir consultas en hebreo.
- Evaluación comparativa de encoders en catálogos propios: el repositorio del autor publica `eval/compare_encoders.py`, una implementación genérica de evaluación que permite aplicar el protocolo de bootstrap emparejado a catálogos de terceros.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados por el Hub):

| Tarea / dataset | Metrica | Valor |
|---|---|---|
| Catalog similarity (held-out, n=80 títulos TMDB) | genre-Jaccard@5 | 0.281 |
| Consultas en hebreo (n=12) contra catálogo de 828 títulos | aciertos en top-10 | 8/12 |
| Consultas en hebreo (n=12) contra catálogo de 828 títulos | rango mediano | 6 |

Comparativa de catálogo (genre-Jaccard@5, held-out, n=80), según el autor:

| Encoder | Dim | genre-Jaccard@5 | Δ vs su base (IC 95%) |
|---|---|---|---|
| cine-embed-bge-v1 | 768 | 0.325 | +0.026 [−0.004, +0.055] |
| cine-embed-e5-enrich-v1 | 768 | 0.310 | +0.054 [+0.026, +0.083] |
| BAAI/bge-base-en-v1.5 | 768 | 0.299 | — |
| cine-embed-mpnet-enrich-v1 | 768 | 0.290 | +0.026 [+0.002, +0.049] |
| **cine-embed-mpnet-v1** | 768 | **0.281** | +0.016 [−0.009, +0.040] |
| BAAI/bge-m3 | 1024 | 0.274 | — |
| intfloat/multilingual-e5-large | 1024 | 0.272 | — |
| sentence-transformers/all-mpnet-base-v2 | 768 | 0.271 | — |
| sentence-transformers/paraphrase-multilingual-mpnet-base-v2 | 768 | 0.264 | — |
| beeformer/Llama-movielens-mpnet | 768 | 0.263 | −0.008 [−0.037, +0.021] |
| intfloat/multilingual-e5-base | 768 | 0.257 | — |
| cine-embed-minilm-v1 | 384 | 0.259 | +0.027 [+0.007, +0.048] |
| sentence-transformers/all-MiniLM-L6-v2 | 384 | 0.232 | — |

Comparativa en consultas de texto libre en hebreo (n=12), según el autor:

| Encoder | Top-10 hits | Rango mediano |
|---|---|---|
| **cine-embed-mpnet-v1** | **8/12** | 6 |
| cine-embed-mpnet-enrich-v1 | 7/12 | 8 |
| cine-embed-e5-enrich-v1 | 6/12 | 8 |
| paraphrase-multilingual-mpnet-base-v2 | 7/12 | 6 |
| intfloat/multilingual-e5-base | 7/12 | 7 |
| BAAI/bge-m3 | 9/12 | 1 |
| intfloat/multilingual-e5-large | 7/12 | 2 |
| beeformer/Llama-movielens-mpnet | 0/12 | 468 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 278 millones de parámetros en fp32 los pesos ocupan aproximadamente 1,1 GB, y en fp16 unos 0,56 GB. Añadiendo activaciones de batch, cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; en el rango profesional, A100 o H100 sobran y permiten procesar lotes grandes de fichas; en el rango consumidor, RTX 4090, RTX 3090 o RTX 3060 (12 GB) son más que suficientes.
- Cabe en GPU de consumo: sí, incluidas GPUs de 4-8 GB como RTX 3050 o RTX 4060; incluso puede ejecutarse en CPU para catálogos de cientos o miles de títulos.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (el modelo está marcado como `endpoints_compatible`), y el script `models/fetch_encoders.py embed --dsn "$DSN" --space mpnet` del repositorio cine-rec-engine. No se documentan explícitamente vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Dim | Contexto | genre-Jaccard@5 | Hebreo top-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| **cine-embed-mpnet-v1** | 278M | 768 | no disponible | 0.281 | 8/12 (mediana 6) | Apache-2.0 | Hub de HF |
| paraphrase-multilingual-mpnet-base-v2 | 278M | 768 | no disponible | 0.264 | 7/12 (mediana 6) | Apache-2.0 | Hub de HF |
| intfloat/multilingual-e5-base | 278M | 768 | no disponible | 0.257 | 7/12 (mediana 7) | MIT (según su model card, no confirmado aquí) | Hub de HF |
| BAAI/bge-m3 | 568M | 1024 | no disponible | 0.274 | 9/12 (mediana 1) | MIT (según su model card, no confirmado aquí) | Hub de HF |
| cine-embed-e5-enrich-v1 | no disponible | 768 | no disponible | 0.310 | 6/12 (mediana 8) | Apache-2.0 (familia cine-embed) | Hub de HF |

El modelo se sitúa como la mejor opción de la familia para consultas en hebreo, pero BAAI/bge-m3, con aproximadamente el doble de parámetros y cuatro veces más dimensión, supera su rendimiento en hebreo (9/12, rango mediano 1) y se queda a 0.007 por debajo en similitud de catálogo.

## Limitaciones y advertencias
- No se ha demostrado una mejora en similitud de contenido respecto a su modelo base (+0.016 con intervalo de confianza que cruza cero); el autor recomienda no usarlo como mejora del margen en inglés.
- En recuperación de texto libre en hebreo, BAAI/bge-m3 (cuatro veces más grande) obtiene resultados mejores (9/12, rango mediano 1).
- Las métricas se midieron sobre un único catálogo de demostración de TMDB de 828 títulos con un split de 80 títulos reservados; márgenes inferiores a ±0.03 deben tratarse como paridad.
- Solo se declara soporte de hebreo e inglés; el comportamiento en otros idiomas no está documentado.
- Las metricas del model-index llevan `verified: false`, es decir, no están verificadas por la plataforma.
- Sesgos conocidos: no documentados en la model card; al haberse entrenado con datos aportados por usuarios y fuentes abiertas, su comportamiento fuera del dominio de catálogos de cine y televisión no está evaluado.
- Riesgo de alucinación: no aplica como modelo generativo (es un modelo de embedding); el riesgo se limita a recuperaciones semánticamente imprecisas.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial; conviene conservar el aviso de licencia y la atribución.
- Para producción: al ser un modelo muy reciente y con adopción mínima (56 descargas), la madurez del ecosistema de soporte y la disponibilidad de evaluaciones externas es baja.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cine-labs/cine-embed-mpnet-v1
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-mpnet-base-v2
- Repositorio cine-rec-engine: https://github.com/cine-labs/cine-rec-engine
- Script de evaluación: https://github.com/cine-labs/cine-rec-engine/blob/main/eval/compare_encoders.py
- BAAI/bge-m3 (referencia): https://huggingface.co/BAAI/bge-m3
- intfloat/multilingual-e5-base (referencia): https://huggingface.co/intfloat/multilingual-e5-base
