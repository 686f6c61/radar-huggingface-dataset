# BTX24/BTX24-Bilge-Embedding-1B-INT4-G128-MLX

## Resumen

BTX24-Bilge-Embedding-1B-INT4-G128-MLX es una conversión cuantizada del modelo de embeddings BILGEM-AI/Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM (el centro de investigación tecnológica dependiente del gobierno turco). El modelo base es un codificador de frases orientado a búsqueda semántica y recuperación de documentos en turco e inglés, con una dimensión de vector de 2048. Esta versión concreta, publicada por el usuario BTX24, comprime los pesos a INT4 con agrupación de 128 (G128) y los convierte al formato MLX para su ejecución en Apple Silicon. No se ha realizado ajuste fino adicional.

La relevancia de este paquete es práctica: reduce el modelo a 642,71 MiB en disco, lo que permite ejecutar búsqueda semántica en turco de forma local en un Mac o, con la adaptación correspondiente a MLX Swift, en un iPhone. El autor reporta que esta cuantización G128 obtuvo la puntuación más alta entre cuatro variantes INT4 evaluadas en TQuAD nDCG@10 (86,2725 frente a 86,4782 del BF16 original en 892 consultas), lo que la convierte en la opción de compromiso preferida para despliegue en dispositivos con recursos limitados.

El modelo conserva la arquitectura de codificador bidireccional del original, con atención bidireccional preservada mediante un codificador MLX personalizado (bilge_mlx.py). Está pensado para integrarse en pipelines de recuperación aumentada (RAG), motores de búsqueda locales y aplicaciones de coincidencia de documentos sobre archivos PDF o corpus privados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer codificador bidireccional (base Llama adaptada a embeddings), con codificador MLX personalizado |
| Parámetros totales | 1.268.058.144 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el autor indica un límite de prueba móvil de 128 tokens y recomienda dividir documentos más largos |
| Tipos de cuantización | INT4 con agrupación G128 (affine, formato MLX); el modelo base admite BF16 |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (licencia comunitaria propia, con atribución y marca) |
| Formato de pesos | safetensors en formato MLX (INT4 G128); el modelo base también en BF16 |
| Dimensión del vector | 2048 |
| Tamaño en disco | 642,71 MiB |
| Librería | mlx |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo base Bilge-embedding-1B es un codificador de frases construido sobre una arquitectura tipo Llama (según los tags del repositorio) adaptada a la extracción de embeddings, con atención bidireccional. Esta conversión mantiene esa atención bidireccional mediante un codificador MLX específico incluido en el paquete (bilge_mlx.py), lo que es un detalle técnico relevante: muchas conversiones a MLX de modelos de embeddings pierden la bidireccionalidad al reutilizar implementaciones causales, y aquí el autor lo ha preservado explícitamente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original; la model card de esta conversión no los detalla. Esta versión es una cuantización post-entrenamiento: los pesos se comprimen a INT4 con grupos de 128 y se convierten a MLX, sin ajuste fino posterior. El autor advierte que el redondeo de los sesgos en FP16 puede introducir pequeñas diferencias numéricas respecto al original.

## Capacidades

- Generación de embeddings de frases: cada texto se codifica en un vector de 2048 dimensiones, normalizado para usar producto interno como similitud.
- Búsqueda semántica en turco e inglés: recuperación de pasajes relevantes a partir de una consulta.
- Coincidencia de documentos: localización del documento o párrafo más cercano a una pregunta dentro de un corpus.
- Soporte de prefijos de consulta y documento: el modelo distingue el rol del texto mediante un prefijo de consulta (query) definido en config_sentence_transformers.json; los documentos se codifican sin prefijo.
- Ejecución local en Apple Silicon mediante MLX, con posibilidad de portar el flujo a MLX Swift para iOS.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo exclusivamente de extracción de características.
- Capacidad multilingüe limitada a turco e inglés.

## Casos de uso

- Búsqueda semántica local en una aplicación de Mac: el modelo se integra en una app nativa que indexa un archivo de PDFs y devuelve los párrafos más cercanos a la consulta del usuario, aprovechando que el paquete ocupa menos de 650 MiB y se ejecuta en MLX sin conexión.
- RAG sobre corpus privados en turco: se generan embeddings de los fragmentos del corpus y de la consulta, y se recuperan los fragmentos con mayor producto interno para alimentar un LLM generador, todo en local.
- Asistente de consulta documental en iOS: tras portar el flujo a MLX Swift, la app puede responder preguntas sobre documentos almacenados en el dispositivo sin enviar datos a la nube.
- Deduplicación y agrupación de documentos: los vectores de 2048 dimensiones permiten detectar duplicados o agrupar documentos similares por similitud coseno en un pipeline de preprocesado.
- Motor de FAQ y atención al cliente: se indexan las respuestas de una base de conocimiento y se recupera la más relevante para cada consulta entrante, con latencia local y sin coste de API.
- Filtrado y enrutado de tickets: clasificación de consultas de soporte por similitud con categorías predefinidas, útil para dirigir tickets al equipo adecuado.
- Evaluación de calidad de recuperación: el paquete incluye test_inputs.json y expected_vectors.npy para verificar que la conversión produce vectores equivalentes al modelo de referencia antes de desplegarlo.

## Benchmarks y rendimiento

La model card reporta mediciones internas del autor, no benchmarks estándar comparables con otros modelos:

| Métrica | Resultado |
|---|---|
| TQuAD nDCG@10 (892 consultas), G128 INT4 | 86,2725 |
| TQuAD nDCG@10 (892 consultas), BF16 original | 86,4782 |
| Similitud coseno media frente a BF16 de origen | 0,974136 |
| Similitud coseno media frente a referencia G128 | 0,999999 |
| Documento correcto en primera posición (6 consultas, 8 documentos) | 6/6 |
| Mismo primer documento que BF16 (6 consultas) | 6/6 |
| MRR (prueba de 6 consultas) | 1,0000 |

El autor indica explícitamente que la prueba de validación de seis consultas es un control local de conversión y que la medición TQuAD no se repitió en este paquete. No se midieron latencia, pico de RAM ni consumo energético en dispositivo físico.

## Requisitos de hardware

- VRAM/RAM estimada: el paquete ocupa 642,71 MiB en disco; en memoria, el modelo INT4 más los estados de activación requiere aproximadamente 1 GB, aunque el autor no publica cifras medidas.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y superiores) mediante MLX. No está pensado para GPU NVIDIA ni CUDA.
- Cabe en cualquier Mac con chip Apple Silicon y en iPhone mediante MLX Swift. No se ha validado en dispositivos Android ni en hardware x86.
- Opciones de despliegue: MLX (pip install mlx==0.32.5 y tokenizers==0.22.2), ejecutando bilge_mlx.py; para iOS, adaptación a MLX Swift. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no medidos en la información disponible. El autor señala que deben medirse aparte en el dispositivo objetivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Dimensión vector | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| BTX24-Bilge-Embedding-1B-INT4-G128-MLX | 1.268 M | 2048 | no disponible (prueba móvil 128 tokens) | tr, en | bilge-community-1.0 | MLX INT4 G128 |
| BILGEM-AI/Bilge-embedding-1B (base) | 1.268 M | 2048 | no disponible | tr, en | bilge-community-1.0 | safetensors BF16 |
| BTX24-Bilge-Embedding-1B-INT4-G128 (referencia) | 1.268 M | 2048 | no disponible | tr, en | bilge-community-1.0 | INT4 G128 (no MLX) |

No se dispone de datos de benchmarks comparativos con otros modelos de embeddings en la información proporcionada; la única comparación disponible es interna entre cuantizaciones del mismo modelo.

## Limitaciones y advertencias

- Modelo de embeddings, no generativo: no produce texto, no razona, no soporta tool calling ni agentes.
- Idiomas limitados a turco e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Límite de prueba móvil de 128 tokens: los documentos más largos deben dividirse en fragmentos, lo que puede perder contexto entre fragmentos.
- La prueba de validación incluida es muy reducida (6 consultas, 8 documentos) y no sustituye a una evaluación sobre el corpus real de producción.
- El redondeo de sesgos en FP16 puede introducir pequeñas diferencias numéricas respecto al modelo original.
- Licencia bilge-community-1.0: es una licencia comunitaria propia con requisitos de atribución y marca; debe revisarse el archivo LICENSE antes de cualquier uso comercial.
- Solo funciona en Apple Silicon; no hay soporte para CUDA, ROCm ni CPU x86 en este formato.
- Riesgo de alucinación no aplica directamente (no genera texto), pero sí de recuperar pasajes irrelevantes si el corpus no está bien fragmentado o si la consulta cae fuera del dominio de entrenamiento.
- El autor no ha medido latencia, memoria pico ni consumo energético en dispositivo, por lo que el rendimiento real en producción es desconocido.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT4-G128-MLX
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Referencia de cuantización G128 (método y comparativa): https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT4-G128
- Licencia Bilge: https://bilge.gov.tr/license
