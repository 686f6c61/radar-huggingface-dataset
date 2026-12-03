# Adiutant/unified-text-encoder-768

## Resumen

Unified text encoder 768 es un modelo de embeddings de texto desarrollado por Adiutant como la rama textual de su encoder multimodal unificado. Se construye sobre Alibaba-NLP/gte-multilingual-base (305 millones de parámetros) y añade una cabeza ridge entrenada que proyecta las representaciones de texto a un espacio de 768 dimensiones compartido con los encoders de imagen, documento y audio de la misma familia. El resultado es un único vector por objeto, comparable mediante similitud coseno dentro de un mismo índice.

El modelo resuelve el problema de la fragmentación de espacios vectoriales en sistemas de búsqueda multimodal: en lugar de mantener índices separados por modalidad, permite que una consulta textual se compare directamente con vectores de páginas de imagen o clips de audio generados por los otros encoders de la familia. Se empaqueta como un SentenceTransformer estándar, lo que facilita su evaluación con MTEB y su integración en cualquier pipeline compatible con Sentence Transformers.

Es relevante por su enfoque de bajo coste: en lugar de reentrenar un encoder completo, aplica una transformación lineal en forma cerrada (ridge) sobre un encoder multilingüe ya existente, conservando gran parte de la calidad del modelo base y del profesor Gemma en tareas de recuperación. Su licencia Apache-2.0 y su tamaño moderado lo hacen desplegable en hardware modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (GTE multilingual base) + Pooling CLS + Normalize + Dense ridge (768→768) + Normalize |
| Parámetros totales | 305.368.320 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | ru, en, pt |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (vía sentence-transformers) |

## Arquitectura y entrenamiento

La arquitectura sigue la cadena definida en `modules.json`: un `Transformer` basado en Alibaba-NLP/gte-multilingual-base, seguido de `Pooling` con estrategia CLS, `Normalize`, una capa `Dense` de 768 a 768 y un `Normalize` final. La capa Dense contiene el mapa ridge en forma cerrada ajustado para alinear el espacio del torre de texto con el espacio de embeddings de Gemma; el sesgo de la capa absorbe el término de centrado. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición del dataset para el ajuste de la cabeza.

El modelo base GTE multilingual aporta las capacidades multilingües y la extracción de features; el ajuste se limita a la proyección lineal. EmbeddingGemma 2 se empleó únicamente como profesor durante el entrenamiento de la cabeza, no como componente en inferencia. La model card no detalla si hubo RLHF, DPO ni otras fases de alineamiento, y no se mencionan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de embeddings de texto normalizados de 768 dimensiones para recuperación y similitud semántica.
- Extracción de features de texto multilingüe en ruso, inglés y portugués.
- Alineación con un espacio multimodal compartido: los vectores de texto son comparables con vectores de imagen, documento y audio de la familia unified-multimodal-encoder-768.
- Soporte de búsqueda cross-modal texto-a-imagen, texto-a-documento y texto-a-audio mediante similitud coseno en un único índice.
- Evaluación estandarizada con MTEB y con el paquete de tareas mteb_pt.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, visión directa ni audio directo; el modelo es exclusivamente un encoder de texto.

## Casos de uso

- Búsqueda semántica multilingüe: indexar documentos en ruso, inglés y portugués con un único modelo y recuperar por similitud coseno, aprovechando la cobertura multilingüe del base GTE.
- Recuperación cross-modal texto-a-imagen: usar los vectores de texto generados por este modelo para consultar un índice de vectores de páginas de imagen producidos por el encoder multimodal de la misma familia, sin necesidad de un índice separado.
- Búsqueda en archivos de audio: comparar consultas textuales con vectores de clips de audio del mismo espacio compartido para localizar fragmentos relevantes.
- Sistemas RAG (retrieval-augmented generation): generar embeddings de chunks de documentación para alimentar un pipeline de recuperación antes de la generación con un LLM.
- Deduplicación y clustering de textos: agrupar documentos o mensajes por proximidad semántica en el espacio de 768 dimensiones, útil en moderación o gestión de conocimiento.
- Clasificación y filtrado por similitud: usar los embeddings como features de entrada para clasificadores ligeros o para filtrar contenido por cercanía a prototipos definidos.
- Evaluación comparativa de recuperación: servir como baseline reproducible en MTEB, especialmente en el conjunto de tareas en portugués, al estar empaquetado como SentenceTransformer estándar.

## Benchmarks y rendimiento

Resultados publicados en la model card para MTEB-BR (por, v1), 21 tareas, evaluado con mteb 2.27.27 y el paquete mteb_pt sobre una V100, batch size 64:

| Modelo | macro (media sobre 21 tareas) | rank / 130 |
|---|---:|---:|
| google/embeddinggemma-300m | 0.6393 | 11 |
| google/embeddinggemma-2 (profesor) | 0.6127 | 35 |
| **este modelo** | **0.5929** | **54** |
| Alibaba-NLP/gte-multilingual-base (base sin ajustar) | 0.5883 | 57 |

Otros benchmarks del espacio principal compartido con el encoder multimodal:

| Benchmark | Este modelo | Profesor Gemma | Proporción |
|---|---:|---:|---:|
| SciFact nDCG@10 | 0.734 | 0.851 | 86% |
| NFCorpus nDCG@10 | 0.368 | 0.370 | 99% |
| Arguana nDCG@10 | 0.426 | 0.432 | 99% |
| MIRACL-ru nDCG@10 | 0.942 | 0.965 | 98% |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K, que no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB para los 305 millones de parámetros; en fp16 alrededor de 0,6 GB; en int8 en torno a 0,3 GB (estimación a partir del recuento de parámetros, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32; una V100 fue suficiente para evaluar 21 tareas MTEB en 7,7 minutos con batch size 64.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o más; también en GPUs integradas con suficiente memoria compartida para lotes pequeños.
- Opciones de despliegue: sentence-transformers (nativo), mteb para evaluación, y cualquier framework compatible con modelos Hugging Face Transformers; el tag endpoints_compatible indica compatibilidad con Inference Endpoints.
- Latencia y throughput: no se publican cifras de latencia por consulta ni de throughput; el único dato de rendimiento es el tiempo de evaluación MTEB mencionado (7,7 minutos para 21 tareas en V100).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MTEB-BR macro | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Adiutant/unified-text-encoder-768 | 305 M | no disponible | 0.5929 | Apache-2.0 | Hugging Face |
| Alibaba-NLP/gte-multilingual-base | 305 M | no disponible | 0.5883 | Apache-2.0 | Hugging Face |
| google/embeddinggemma-300m | 300 M | no disponible | 0.6393 | no disponible en la información | Hugging Face |
| google/embeddinggemma-2 (profesor) | no disponible | no disponible | 0.6127 | no disponible en la información | Uso como profesor en este entrenamiento |

El modelo se sitúa por encima de su base sin ajustar en MTEB-BR y por debajo de embeddinggemma-300m y del profesor Gemma. Su ventaja diferencial no es el rendimiento absoluto, sino la integración en un espacio multimodal compartido con los otros encoders de la familia.

## Limitaciones y advertencias

- El ajuste es una proyección ridge lineal sobre el base; la ganancia frente al base sin ajustar es modesta (0.5929 frente a 0.5883 en MTEB-BR), por lo que no debe esperarse una mejora sustancial en tareas de recuperación puramente textuales.
- Cobertura lingüística limitada a ruso, inglés y portugués según la model card; otros idiomas pueden degradar la calidad aunque el base GTE sea multilingüe.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar el troceado de documentos largos con precisión.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un encoder de embeddings, el riesgo principal es la recuperación de vecinos semánticamente próximos pero irrelevantes, no la generación de texto.
- El uso comercial está permitido por la licencia Apache-2.0 del head y del empaquetado, y el base conserva su propia licencia Apache-2.0; conviene verificar las condiciones de EmbeddingGemma 2 si se reutiliza el proceso de destilación.
- La calidad del espacio compartido depende de que los otros encoders de la familia (imagen, documento, audio) se usen con la misma configuración; mezclar con encoders de otras familias rompe la comparabilidad.
- El modelo tiene un número muy bajo de descargas (38) y una sola marca de like, por lo que la validación comunitaria es escasa; conviene reproducir los benchmarks antes de adoptarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Adiutant/unified-text-encoder-768
- Encoder multimodal de la misma familia: https://huggingface.co/Adiutant/unified-multimodal-encoder-768
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Modelo profesor (referencia): https://huggingface.co/google/embeddinggemma-300m
- MTEB: https://github.com/embeddings-benchmark/mteb
- Sentence Transformers: https://www.sbert.net/
