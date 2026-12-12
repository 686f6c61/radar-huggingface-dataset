# AxiomicLabs/GPT-S3.2-3M

## Resumen

GPT-S3.2-3M es un modelo de lenguaje de 2.973.666 parámetros desarrollado por AxiomicLabs, una versión reentrenada de su arquitectura propietaria GPT-S3. Se trata de un modelo deliberadamente minúsculo (por debajo de los 3 millones de parámetros) orientado a la investigación de arquitecturas híbridas de atención lineal y a la experimentación con técnicas de entrenamiento a muy pequeña escala. El modelo se entrena desde cero sobre aproximadamente 26.000 millones de tokens, una ratio de tokens por parámetro extraordinariamente alta (más de 8.700 tokens por parámetro), lo que lo convierte en un caso de estudio sobre eficiencia de datos.

La relevancia técnica del modelo reside en su arquitectura híbrida: combina capas de Gated DeltaNet-2 (atención lineal con compuertas) con capas de atención GQA con compuertas, e incorpora un mecanismo denominado Full Attention Residuals que sustituye el flujo residual convencional por agregaciones softmax aprendidas a lo largo de la profundidad. Emplea además un tokenizador propio byte-level BPE con división de dígitos y un vocabulario de solo 4.096 entradas.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y código de arquitectura personalizado (requiere `trust_remote_code`). Su contexto es de 1.024 tokens y está entrenado únicamente en inglés. Por su tamaño, no está pensado para uso en producción real, sino como banco de pruebas para investigar arquitecturas eficientes y comparar variantes dentro de la familia GPT-S3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 6 capas Gated DeltaNet-2 (atención lineal) + 2 capas de atención GQA con compuertas; Full Attention Residuals; SwiGLU; RoPE parcial |
| Parametros totales | 2.973.666 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (el repo no publica variantes GGUF ni cuantizadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, código personalizado) |

## Arquitectura y entrenamiento

La arquitectura sigue un patrón repetido dos veces de tres capas GDN-2 seguidas de una capa de atención gated GQA, para un total de 8 capas (6 + 2). Las capas GDN-2 emplean 3 cabezas de dimensión 48, con compuertas de borrado (`b`) y escritura (`w`) por canal, proyecciones de decaimiento y de compuerta de salida a rango completo, una convolución causal corta de kernel 4 y normalización L2 de q y k. Las capas de atención usan 3 cabezas de consulta y 1 de clave/valor (ratio 3:1), dimensión de cabeza 48, QK-norm y compuerta de salida sigmoide. La codificación posicional es RoPE parcial sobre 24 de las 48 dimensiones de atención (theta = 10.000), y las capas GDN-2 no requieren codificación posicional.

El flujo residual se sustituye por Full Attention Residuals: 17 agregaciones softmax aprendidas a lo largo de la profundidad, que permiten a cada capa ponderar dinámicamente las representaciones de capas anteriores. La normalización es RMSNorm con upcast a float32, el feed-forward es SwiGLU con dimensión intermedia 352 (ratio 2,44x) y el embedding está atado a la cabeza LM (weight tying). El vocabulario es de 4.096 entradas con un tokenizador byte-level BPE de división de dígitos.

El entrenamiento se realizó desde cero con la herramienta interna TrainWork sobre aproximadamente 26.000 millones de tokens, principalmente un subconjunto filtrado del dataset DCLM-X. El tag `muon` sugiere el uso del optimizador Muon. No se detalla en la información disponible la composición exacta del dataset, la presencia de fases de RLHF o DPO, ni la metodología de filtrado.

## Capacidades

- Generación de texto autoregresiva en inglés, con contexto limitado a 1.024 tokens.
- Razonamiento básico y respuesta a preguntas de conocimiento general a escala muy reducida (resultados en HellaSwag, ARC y PIQA en torno al 23-61 %).
- Aritmética simple: el benchmark interno ArithMark-4 reporta un 24,30 % de acierto.
- Modelado de lenguaje con tokenizador propio de vocabulario pequeño (4.096 entradas).
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento extendido (thinking mode), visión, audio ni multimodalidad.
- Capacidad multilingüe limitada al inglés; no hay evidencia de otros idiomas.

## Casos de uso

- Investigación de arquitecturas de atención lineal: replicar y modificar el híbrido GDN-2/GQA para estudiar el equilibrio entre atención lineal y atención completa en modelos pequeños.
- Estudio de Full Attention Residuals: analizar empíricamente cómo las 17 agregaciones softmax aprendidas afectan a la propagación de gradiente y a la calidad frente a residuales convencionales.
- Experimentos de eficiencia de datos: servir como referencia de entrenamiento con ratio extrema de tokens por parámetro (más de 8.700) en un presupuesto de cómputo mínimo.
- Pruebas de tokenizadores de vocabulario reducido: evaluar el impacto de un vocabulario de 4.096 entradas con división de dígitos en tareas aritméticas y de comprensión.
- Benchmarking de juguete en hardware de consumo: ejecutar el modelo completo en CPU o en cualquier GPU modesta para validar pipelines de evaluación antes de escalar.
- Educación y divulgación: ilustrar de forma ejecutable conceptos de atención con compuertas, RoPE parcial y weight tying en cursos o artículos técnicos.
- Comparación de variantes de la familia GPT-S3: usar los resultados del leaderboard interno para trazar la evolución entre GPT-S3, GPT-S3.1 y GPT-S3.2.

## Benchmarks y rendimiento

Resultados publicados por el autor en su evaluación interna (Open SLM Leaderboard, categoría <3M):

| Modelo | Parametros | Int Index | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-S3.2-3M | 2,97M | 9,07 | 28,45 % | 37,75 % | 23,12 % | 61,43 % | 24,30 % |
| GPT-S3.1-3M | 2,97M | 7,83 | 28,25 % | 38,09 % | 22,61 % | 59,19 % | 24,53 % |
| GPT-S3-3M | 2,97M | 6,22 | 27,71 % | 34,55 % | 23,12 % | 57,13 % | 25,34 % |

El autor afirma que GPT-S3.2-3M alcanza el primer puesto en la categoría <3M de su leaderboard interno, posición que ocupaba previamente su predecesor GPT-S3.1-3M. No se han publicado resultados de benchmarks externos independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (los pesos ocupan aproximadamente 12 MB en fp32 y unos 6 MB en fp16); el cuello de botella es el contexto y el runtime, no el modelo.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100, H100 ni RTX 4090. Una GTX 1650, una iGPU o incluso CPU son suficientes.
- Cabe holgadamente en cualquier GPU de consumo, incluida la gama de entrada y placas integradas.
- Opciones de despliegue: transformers con `trust_remote_code=True` (arquitectura personalizada); no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI, dado que requiere código de arquitectura propio y no se publican pesos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera que sean muy bajos en latencia y altos en throughput, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| GPT-S3.2-3M | 2,97M | 1.024 | Apache 2.0 | Hugging Face, código personalizado | Híbrido GDN-2/GQA, Full Attention Residuals |
| GPT-S3.1-3M | 2,97M | no disponible | Apache 2.0 | Hugging Face (AxiomicLabs) | Predecesor directo, misma arquitectura base |
| GPT-S3-3M | 2,97M | no disponible | Apache 2.0 | Hugging Face (AxiomicLabs) | Versión original de la familia |

No se dispone en la información proporcionada de comparaciones con modelos de otros autores de tamaño equivalente (por ejemplo, modelos de juguete tipo TinyStories o variantes de menos de 10M parámetros); por tanto, la comparativa se limita a la propia familia GPT-S3.

## Limitaciones y advertencias

- Escala mínima: con menos de 3 millones de parámetros, la calidad factual y de razonamiento es muy baja; los resultados en HellaSwag (28,45 %) y ARC-Challenge (23,12 %) están cerca del azar en tareas de opción múltiple.
- Contexto muy corto: 1.024 tokens impiden conversaciones multi-turno largas, resumen de documentos o cualquier tarea que requiera memoria extensa.
- Solo inglés: no hay evidencia de competencia en castellano ni en otros idiomas.
- Riesgo elevado de alucinación y de incoherencia en generaciones largas; no apto para producción.
- Sesgos: no se documenta ninguna evaluación de sesgos; al entrenarse sobre un subconjunto filtrado de DCLM-X, puede heredar sesgos del corpus web.
- Licencia Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code` para cargar código de arquitectura personalizado, lo que implica revisar y auditar dicho código antes de ejecutarlo.
- No se publican pesos cuantizados ni integraciones con runtimes de inferencia estándar, lo que limita su despliegue fuera de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AxiomicLabs/GPT-S3.2-3M
- Dataset DCLM-X: https://huggingface.co/datasets/AxiomicLabs/DCLM-X
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
