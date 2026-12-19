# altomar-br/pititinga-1

## Resumen

Pititinga-1 es un modelo de embeddings estáticos lineales para portugués de Brasil desarrollado por el usuario altomar-br. Con 12,6 millones de parámetros y vectores de 384 dimensiones, emplea una arquitectura de lookup más pooling sin ninguna capa de atención, lo que lo hace apto para inferencia puramente en CPU con latencias de microsegundos.

El modelo resuelve el problema de la indexación y búsqueda semántica a gran escala en portugués brasileño con un coste computacional mínimo. Según su model card, alcanza 0,5054 de media macro (0,5140 micro) en el benchmark oficial MTEB-BR v1 (21 tareas), ocupando la primera posición entre los 17 embeddings estáticos lineales evaluados, con una ventaja de 2,59 puntos sobre blink-multilingual-64M (5,1 veces más parámetros).

Su relevancia actual radica en la combinación de rendimiento competitivo con un tamaño de artefacto muy reducido (50,33 MB en fp32, 12,71 MB en int8 y 6,42 MB en int4) y un throughput declarado de hasta 24.842 documentos por segundo en CPU con 4 hilos para textos cortos, lo que lo sitúa como opción para despliegues en edge, dispositivos con poca memoria y pipelines de recuperación de altísimo volumen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embedding estático lineal (lookup + pooling, sin capas de atención) |
| Parametros totales | 12.582.912 (12,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32 (referencia), int8 (por defecto), int4 (ultra-ligero) |
| Idiomas soportados | Portugués (pt), orientado a portugués de Brasil |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, model_int8.safetensors, model_int4.safetensors) |
| Dimension de embedding | 384 |
| Tokenizador | Sururu-32k (altomar-br/sururu-ptbr-32k), 32.768 tokens, 0 UNK, 64 especiales, dígitos 1-3 |
| Librerias compatibles | model2vec (StaticModel), SentenceTransformers (StaticEmbedding) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

Pititinga-1 es un modelo de embeddings estáticos lineales: cada token se proyecta mediante una tabla de lookup y los vectores resultantes se combinan mediante pooling (media y normalización L2, según la metodología descrita) para producir un vector de 384 dimensiones. No contiene capas de atención ni mecanismos de contexto posicional, lo que explica su coste de inferencia casi constante y su capacidad de procesar documentos largos sin penalización cuadrática.

El entrenamiento se realizó desde cero con el tokenizador Sururu-32k y siguió un esquema de destilación multi-etapa: una fase relacional inicial, seguida de una fase contrastiva con reranker y una etapa final de model soup entre especialistas. El autor declara haber aplicado filtrado anti-contaminación contra el benchmark MTEB-BR. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de embeddings de texto para recuperación semántica y búsqueda (feature-extraction).
- Representaciones de 384 dimensiones normalizadas mediante media y L2.
- Procesamiento de documentos cortos, medios y largos con coste casi constante (sin atención).
- Ejecución puramente en CPU con alto throughput (hasta 24.842 docs/s en textos de 20 tokens con batch 32 y 4 hilos).
- Compatibilidad directa con model2vec y SentenceTransformers.
- Cuantización a int8 e int4 con degradación mínima declarada (-0,000096 y -0,000596 macro respectivamente).
- No soporta generación de texto, tool calling, agentes, visión ni razonamiento multi-paso: es exclusivamente un modelo de embeddings.
- Capacidad multilingüe limitada al portugués (etiqueta de idioma `pt`).

## Casos de uso

- Búsqueda semántica local en aplicaciones de escritorio o móviles: el modelo cabe en 6,42 MB en int4 y se ejecuta en CPU, por lo que puede integrarse en clientes sin GPU para indexar y consultar corpus en portugués con latencias de 0,32 ms por documento corto.
- Recuperación aumentada (RAG) de altísimo volumen: con 24.842 docs/s en textos cortos, permite indexar millones de fragmentos en minutos y servir consultas en microsegundos, adecuado para bases documentales en portugués brasileño.
- Deduplicación y clustering de documentos: las tareas de Clustering (0,4382) y Classification (0,6701) del MTEB-BR v1 lo hacen útil para agrupar noticias, tickets o reseñas a escala masiva sin coste de GPU.
- Filtrado de contenido y moderación: la tarea de PairClassification (0,6488) permite comparar pares de textos para detectar duplicados, spam o similitud semántica en pipelines de moderación.
- Reranking ligero en pipelines de búsqueda: con 0,3864 en Reranking en MTEB-BR v1, puede actuar como primera etapa de filtrado antes de un reranker más costoso, reduciendo el número de candidatos.
- Búsqueda en dispositivos con poca memoria (edge, Raspberry Pi, navegador): el artefacto int4 de 6,42 MB y la ausencia de capas de atención permiten desplegarlo en entornos con menos de 100 MB de RAM.
- Análisis de similitud semántica en portugués: la puntuación de 0,6578 en STS lo hace apto para tareas de comparación de frases, detección de paráfrasis y sistemas de recomendación basados en contenido.

## Benchmarks y rendimiento

Resultados declarados en el benchmark oficial MTEB-BR v1 (21 tareas, PR #5936), en F32:

| # | Modelo | Parametros | Macro (v1) | Micro (v1) |
|---:|---|---:|---:|---:|
| 1 | Pititinga-1 | 12,6M | 0,5054 | 0,5140 |
| 2 | blink-multilingual-64M | 64,0M | 0,4795 | 0,4833 |
| 3 | bekko-static-embedding-v1 | 204,8M | 0,4792 | 0,4887 |
| 4 | blink-latin-26M | 26,5M | 0,4788 | 0,4822 |
| 5 | bekko-static-v1-slim-75k | 76,8M | 0,4670 | 0,4733 |
| 6 | bekko-static-v1-slim-50k | 51,2M | 0,4588 | 0,4621 |
| 7 | bekko-static-v1-slim-32k | 32,8M | 0,4583 | 0,4614 |
| 8 | static-nomic-384-pten-v2 | 12,8M | 0,4537 | 0,4482 |
| 9 | amgix-69M | 69,1M | 0,4501 | 0,4541 |
| 10 | potion-multilingual-128M | 128,0M | 0,4389 | 0,4381 |

Desglose por familia en MTEB-BR v1 (F32):

| Tarea | Puntuacion |
|---|---:|
| Classification | 0,6701 |
| Clustering | 0,4382 |
| Multilabel | 0,2422 |
| PairClassification | 0,6488 |
| Reranking | 0,3864 |
| Retrieval | 0,4941 |
| STS | 0,6578 |

Paridad de cuantización (harness local mteb 2.27, 21 tareas):

| Variante | Tamano | Delta macro | Delta micro |
|---|---:|---:|---:|
| F32 | 50,33 MB | referencia | referencia |
| int8 | 12,71 MB | -0,000096 | -0,000048 |
| int4 | 6,42 MB | -0,000596 | -0,000650 |

Rendimiento en CPU (4 hilos):

| Escenario | Throughput |
|---|---:|
| Textos cortos (20 tokens, batch 32) | 24.842 docs/s |
| Textos medios (120 tokens) | 11.032 docs/s |
| Textos largos (450 tokens) | 4.696 docs/s |
| Latencia documento corto (batch 1, p50) | 0,32 ms |

## Requisitos de hardware

- VRAM: no requiere GPU. En CPU el consumo de memoria es mínimo: 50,33 MB en fp32, 12,71 MB en int8 y 6,42 MB en int4 para los pesos.
- GPU recomendadas: no aplica; el modelo está diseñado para ejecución en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y también en dispositivos sin GPU, ya que el artefacto más grande ocupa 50,33 MB.
- Opciones de despliegue: librería model2vec (`StaticModel`), SentenceTransformers (`StaticEmbedding`) y el runtime Atlântico del autor (que usa int8 por defecto e int4 como variante ultra-ligera).
- Latencia y throughput: 0,32 ms por documento corto en batch 1 (p50); 24.842 docs/s en textos de 20 tokens con batch 32 y 4 hilos; 11.032 docs/s en textos de 120 tokens; 4.696 docs/s en textos de 450 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Macro MTEB-BR v1 | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Pititinga-1 | 12,6M | 0,5054 | Apache-2.0 | Hugging Face (model2vec, SentenceTransformers) |
| blink-multilingual-64M | 64,0M | 0,4795 | No disponible | Hugging Face |
| blink-latin-26M | 26,5M | 0,4788 | No disponible | Hugging Face |
| bekko-static-embedding-v1 | 204,8M | 0,4792 | No disponible | Hugging Face |
| static-nomic-384-pten-v2 | 12,8M | 0,4537 | No disponible | Hugging Face |

Pititinga-1 lidera la comparativa en macro MTEB-BR v1 con 5,1 veces menos parámetros que blink-multilingual-64M, 16,3 veces menos que bekko-static-embedding-v1 y aproximadamente la mitad que blink-latin-26M. Frente a static-nomic-384-pten-v2, de tamaño similar (12,8M), la ventaja es de 5,17 puntos macro.

## Limitaciones y advertencias

- Es un modelo exclusivamente de embeddings: no genera texto, no soporta tool calling, agentes, visión ni razonamiento multi-paso.
- Cobertura lingüística limitada al portugués (etiqueta `pt`); no se declara soporte para otros idiomas.
- La longitud de contexto no está especificada en la información disponible, aunque la arquitectura sin atención permite procesar documentos largos con coste constante.
- Riesgo de sesgos y alucinaciones semánticas inherente a los modelos de embeddings: las similitudes pueden reflejar sesgos del corpus de entrenamiento, cuya composición no se detalla.
- La puntuación de Multilabel (0,2422) es notablemente baja en comparación con otras familias del benchmark, lo que sugiere un rendimiento limitado en tareas de etiquetado multietiqueta.
- El modelo tiene un número muy bajo de descargas (19) y ningún like en el momento de la consulta, lo que indica adopción incipiente y poca validación externa independiente.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los términos del tokenizador Sururu-32k y del runtime Atlântico si se integran en producción.
- Los resultados de benchmarks proceden del propio autor y del leaderboard MTEB-BR v1; no se han localizado evaluaciones independientes en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altomar-br/pititinga-1
- Informe técnico en Zenodo (DOI 10.5281/zenodo.25382155): https://doi.org/10.5281/zenodo.25382155
- Registro Zenodo: https://zenodo.org/records/25382155
- Resultados MTEB-BR v1 oficial (F32): https://huggingface.co/altomar-br/pititinga-1/blob/main/results/mteb-br-v1-f32.json
- Paridad de cuantización F32 (harness local 2.27): https://huggingface.co/altomar-br/pititinga-1/blob/main/results/mteb-br-f32.json
- Paridad de cuantización int8 (harness local 2.27): https://huggingface.co/altomar-br/pititinga-1/blob/main/results/mteb-br-int8.json
- Paridad de cuantización int4 (harness local 2.27): https://huggingface.co/altomar-br/pititinga-1/blob/main/results/mteb-br-int4.json
- Tokenizador Sururu-32k: https://huggingface.co/altomar-br/sururu-ptbr-32k
