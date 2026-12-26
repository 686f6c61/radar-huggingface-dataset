# farabase/fa-en-minilm-l6-v2

## Resumen

`farabase/fa-en-minilm-l6-v2` es un modelo compacto de embeddings de frases bilingüe persa-inglés (fa ↔ en), desarrollado por Farabase y publicado bajo licencia Apache 2.0. Se presenta como un derivado de la familia MiniLM-L6-v2, con 26.204.928 parámetros y 6 capas de transformer, destinado a similitud semántica, recuperación de bitextos, clasificación de intenciones y transferencia entre idiomas.

Su interés radica en la relación entre tamaño y rendimiento: el autor reporta resultados competitivos frente a modelos de aproximadamente 600M de parámetros en tareas de STS bilingüe, FLORES-200 y Tatoeba, con soporte nativo de Matryoshka Representation Learning para truncar embeddings de 384D a 256D y 128D sin reentrenar. Está pensado para entornos con recursos limitados, incluido despliegue en CPU.

La model card indica que la metodología de entrenamiento completa, la curación del corpus y los análisis de tokenización persa se publicarán en un artículo futuro; esta versión se limita a pesos listos para `sentence-transformers` y a los benchmarks publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT / MiniLM-L6-v2 (transformer encoder, 6 capas) |
| Parametros totales | 26.204.928 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 en la release (103 MB); no se documentan formatos cuantizados adicionales |
| Idiomas soportados | Persa (fa) e inglés (en), bilingüe y cross-lingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MiniLM-L6-v2: un transformer encoder de 6 capas con parámetros totales de 26.204.928, orientado a extracción de características y generación de embeddings de frases. Integra Matryoshka Representation Learning, que permite obtener vectores de 384, 256 y 128 dimensiones mediante truncado, con 512 bytes por vector en 128D y fp32.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas como RLHF o DPO. Tampoco documenta la longitud máxima de secuencia. El autor indica que la metodología completa se publicará en un artículo pendiente, por lo que no es posible verificar estos datos con la información disponible.

## Capacidades

- Generación de embeddings de frases para similitud semántica en inglés, persa y pares cross-linguales (en ↔ fa).
- Búsqueda semántica cross-lingual, por ejemplo consultas en inglés sobre corpus en persa.
- Recuperación de bitextos y alineación de frases entre persa e inglés.
- Clasificación de intenciones y tareas de transferencia cross-lingual.
- Soporte de Matryoshka: truncado a 256D o 128D para índices vectoriales más pequeños.
- Compatible con la librería `sentence-transformers` y con Text Embeddings Inference (text-embeddings-inference, endpoints_compatible).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Búsqueda semántica cross-lingual: el modelo permite indexar documentos en persa y consultar en inglés (o viceversa), usando similitud coseno con embeddings normalizados L2, como muestra el ejemplo de `util.semantic_search` de la model card.
- Sincronización de subtítulos persa-inglés: el autor reporta una mejora de +5,1 puntos en Alignment Span F1 y +1,2 puntos en Ad F1 frente a `paraphrase-multilingual-MiniLM-L12-v2` en 14 pistas reservadas, con una ejecución 2,18 veces más rápida en CPU.
- Clasificación de intenciones en asistentes bilingües: el modelo obtiene 0,711/0,768 en MASSIVE 20-shot FA/EN según la tabla publicada, lo que lo hace adecuado para enrutado de consultas en sistemas de atención al cliente con usuarios persa e inglés.
- Recuperación de documentos en persa: con MIRACL-fa (pool reducido de 56.405 pasajes) el autor reporta +15,9 puntos sobre mMiniLM-L12-v2, útil para motores de búsqueda interna en corpus persas.
- Deduplicación y agrupación de contenidos bilingües: los embeddings de 128D (512 bytes por vector) permiten mantener índices tres veces más pequeños en bases vectoriales como pgvector, con una pérdida de rendimiento limitada según los datos del autor.
- Filtrado de pares de traducción para pipelines de datos: la tarea de bitext retrieval (FLORES-200, Tatoeba) es directamente aplicable a la curación de corpus paralelos antes de entrenar modelos de traducción.
- Detección de consultas adversariales o ruidosas: el autor reporta 0,9327 de AUROC en su suite Challenge Robustness de 380 pares persa-inglés, el mejor de los 13 modelos comparados.

## Benchmarks y rendimiento

La model card publica una batería de 13 modelos (12 líneas base abiertas más el propio modelo en tres dimensiones Matryoshka). La tabla siguiente recoge los valores disponibles en la información proporcionada; los datos de los modelos de 600M están parcialmente truncados en la fuente.

| Modelo | Params | STS-B (EN) | FarSick (FA) | PESTS dedup (FA–EN) | FLORES R@1 (FA→EN / EN→FA) | Tatoeba R@1 (FA→EN / EN→FA) | ArguAna nDCG@10 | SCIDOCS nDCG@10 | MIRACL-fa 56K nDCG@10 | FarsTail AP | MASSIVE 20-shot FA / EN | Challenge AUROC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Qwen3-Embedding-0.6B` | 595,8M | 0,8462 | 0,6326 | 0,8076 | 0,989 / 0,970 | 0,755 / 0,700 | 0,6774 | 0,2277 | 0,7039 | 0,7100 | 0,692 / 0,783 | 0,6895 |
| `Yalda-Embedding` | 595,8M | 0,8119 | 0,6517 | 0,7953 | 0,993 / 0,982 | 0,772 / 0,741 | 0,5551 | 0,2068 | 0,7167 | 0,7203 | 0,711 / 0,768 | 0,7699 |
| `BGE-M3-dense` | 567,8M | 0,8485 | 0,7175 | 0,8395 | 1,000 / 0,999 | 0,947 / 0,947 | 0,5438 | 0,1636 | 0,7 (truncado en la fuente) | No disponible | No disponible | No disponible |

Los resultados del propio `farabase/fa-en-minilm-l6-v2` no aparecen completos en la información proporcionada. La model card afirma, sin cifras verificables en el extracto, que supera a `paraphrase-multilingual-MiniLM-L12-v2` (117,7M) en 8 de 12 métricas, con +15,9 puntos en MIRACL-fa, +2,5 puntos en PESTS cross-lingual, +3,9 puntos en MASSIVE persa 20-shot y +7,5 puntos en su suite Challenge Robustness; y que a 128D todavía supera a mMiniLM-L12-v2 en 8 de 12 métricas, con 99,4% en FLORES FA→EN, 94,5% en Tatoeba y 0,930 en Robustness.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa 103 MB en fp32, por lo que cabe holgadamente en cualquier GPU con más de 1 GB de VRAM.
- GPU recomendadas: no requiere GPU dedicada; el autor reporta 20,8 ms de latencia p95 en CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es suficiente; en servidores, A100 o H100 no aportan ventaja significativa por el tamaño reducido.
- Cabe en GPU consumer: sí, en cualquier modelo actual, incluidos equipos con 4 GB de VRAM o inferencia en CPU.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (text-embeddings-inference), endpoints compatibles con Hugging Face Inference Endpoints. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: 20,8 ms p95 en CPU con batch 1; 1,78 veces mayor throughput que mMiniLM-L12-v2 en batch 32 sobre cargas mixtas FA+EN; 0,57 veces la latencia p95 en batch 1 y 0,66 veces el pico de RAM. En la tarea de sincronización de subtítulos, 2,18 veces más rápido end-to-end en CPU con 4 vCPU y fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `farabase/fa-en-minilm-l6-v2` | 26,2M | No disponible | 26,2M; Matryoshka 384/256/128D; mejor AUROC (0,9327) en Challenge Robustness según el autor | Apache 2.0 | Hugging Face (repo de 0,1 GB) |
| `paraphrase-multilingual-MiniLM-L12-v2` | 117,7M | No disponible | Superado por el modelo en 8 de 12 métricas según el autor | Apache 2.0 | Hugging Face |
| `Qwen3-Embedding-0.6B` | 595,8M | No disponible | Mejor ArguAna (0,6774) y SCIDOCS (0,2277) del conjunto | No disponible en la fuente | Hugging Face |
| `Yalda-Embedding` | 595,8M | No disponible | Mejor FarSick (0,6517) y MIRACL-fa (0,7167) del conjunto | No disponible en la fuente | Hugging Face |
| `BGE-M3-dense` | 567,8M | No disponible | Mejor FarSick (0,7175), PESTS (0,8395) y FLORES (1,000) del conjunto | No disponible en la fuente | Hugging Face |

La comparativa se basa exclusivamente en los datos de la model card; no se dispone de resultados completos del modelo propio en la tabla ni de las licencias de las líneas base de 600M en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni análisis de sesgo lingüístico; el comportamiento en dominios especializados (legal, médico, técnico) no está evaluado.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero la similitud semántica puede producir falsos positivos en recuperación con corpus muy heterogéneos.
- Cobertura lingüística limitada a persa e inglés; no se documenta rendimiento en otras lenguas ni en variedades dialectales del persa.
- Longitud máxima de contexto no disponible; el uso con documentos largos requiere troceado previo.
- La tabla de benchmarks está parcialmente truncada en la fuente y el autor declara un artículo pendiente; los resultados deben considerarse provisionales hasta su publicación.
- El pool de MIRACL-fa usado es una versión reducida (56.405 pasajes) distinta del corpus completo (2,2M), por lo que los números no son directamente comparables con evaluaciones sobre el corpus íntegro.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el origen y los derechos de los datos de entrenamiento, cuya composición no se detalla.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/farabase/fa-en-minilm-l6-v2
- Farabase: https://farabase.com
- Paper: pendiente de publicación según la model card (no disponible)
