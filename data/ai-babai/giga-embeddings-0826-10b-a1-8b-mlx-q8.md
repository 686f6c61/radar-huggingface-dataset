# ai-babai/giga-embeddings-0826-10b-a1.8b-mlx-q8

## Resumen

Giga Embeddings 0826 10B-A1.8B en formato MLX Q8 es una cuantización de 8 bits del modelo de embeddings `ai-sage/Giga-Embeddings-instruct-10B-A1.8B-0826`, publicada de forma independiente por el usuario `ai-babai`. Se trata de un encoder de recuperación de texto basado en una arquitectura de mezcla de expertos dispersa (MoE) con 10.475.534.400 parámetros totales y aproximadamente 1.800 millones activos por token, derivada de la familia DeepSeek V3 con atención bidireccional (`deepseek_v3_bidirec`). Su propósito es generar representaciones vectoriales densas de 1536 dimensiones para búsqueda semántica, RAG, similitud de textos, clustering y clasificación.

La relevancia de esta publicación radica en que permite ejecutar localmente en Apple Silicon un modelo de embeddings de gama alta (74,98 en el MTEB ruso, el mejor resultado de la familia Giga Embeddings según el paper de los autores) reduciendo la descarga de 20,963 GB a 11,144 GB y el pico de memoria Metal de 23,853 GB a 14,423 GB. Los routers MoE y los pesos de normalización se mantienen en BF16, mientras que el resto de pesos elegibles usan cuantización afín Q8 con tamaño de grupo 64.

El autor clasifica explícitamente este artefacto como modelo de investigación con una advertencia sobre búsqueda de código: la calidad agregada de recuperación pasa su umbral de aceptación (variación de NDCG@10 de −0,00046 frente a BF16 nativo en MLX), pero la búsqueda de código empeora 0,01297 puntos de NDCG@10. Por ello recomienda el modelo de 3B como opción por defecto salvo que se haya evaluado este compromiso con datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder MoE disperso con atención bidireccional (`deepseek_v3_bidirec`) |
| Parametros totales | 10.475.534.400 |
| Parametros activos | ~1.800 millones (A1.8B) |
| Longitud de contexto | 8192 tokens (longitud máxima de secuencia) |
| Tipos de cuantizacion | Q8 afín (8 bits) con routers MoE y pesos de normalización en BF16; tamaño de grupo 64 |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `giga-embeddings-mlx`) |
| Dimension de embedding | 1536 |
| Tamano del artefacto | 11,144 GB (repo: 11,1 GB) |
| Pico de memoria Metal | 14,423 GB (16 textos largos) |
| Modelo base | `ai-sage/Giga-Embeddings-instruct-10B-A1.8B-0826` |
| Pipeline | sentence-similarity / feature-extraction |

## Arquitectura y entrenamiento

El modelo original es un encoder de la familia DeepSeek V3 adaptado a atención bidireccional, lo que lo convierte en un encoder de embeddings y no en un modelo generativo autorregresivo. Emplea mezcla de expertos dispersa: de los 10.475 millones de parámetros totales solo se activan aproximadamente 1800 millones por token, lo que reduce el coste computacional por inferencia a cambio de un mayor tamaño en disco. La dimensión de salida es 1536 y la longitud máxima de secuencia es 8192 tokens, adecuada para fragmentos de documento largos en pipelines RAG.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información corresponde al paper original (arXiv:2608.23806), que no se incluye en la información proporcionada. La innovación técnica destacable de esta publicación concreta es el proceso de cuantización: cuantización afín Q8 para los pesos elegibles, preservación en BF16 de los routers MoE y de los pesos de normalización para no degradar el enrutamiento, y validación mediante comparación de vectores (coseno mínimo/medio de 0,993838/0,999272 frente a BF16 nativo en MLX) y acuerdo top-1 del 97,66% con solapamiento top-10 medio del 98,09%.

## Capacidades

- Generación de embeddings de texto densos de 1536 dimensiones para similitud semántica y recuperación.
- Codificación asimétrica: las consultas requieren una instrucción explícita (por ejemplo, "Given a question, retrieve passages that answer the question"); los documentos no llevan prefijo.
- Búsqueda semántica monolingüe y cruzada ruso-inglés.
- Recuperación aumentada por generación (RAG) sobre corpus largos gracias a la ventana de 8192 tokens.
- Clustering y clasificación de textos mediante representaciones vectoriales.
- Procesamiento por lotes de documentos largos (hasta 1024 tokens por texto en las pruebas del autor).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica local en ruso e inglés: el modelo indexa documentos y consultas en el mismo espacio vectorial de 1536 dimensiones; con 8192 tokens de contexto puede indexar fragmentos largos sin truncar y ejecutarse íntegramente en un Mac con Apple Silicon.
- RAG sobre documentación interna: se codifican los fragmentos una vez con `encode_documents` y se recuperan los más relevantes con `encode_queries` aplicando la instrucción de recuperación; el pipeline queda autocontenido en local sin enviar datos a la nube.
- Deduplicación y clustering de corpus: la similitud coseno entre embeddings permite agrupar noticias, tickets o registros duplicados; el modelo de 10B ofrece la mayor calidad de la familia (74,98 MTEB ruso) cuando el presupuesto de memoria lo permite.
- Clasificación de textos por vecino más cercano: se generan embeddings de un conjunto etiquetado y se clasifican textos nuevos por proximidad; la model card reporta una variación de exactitud de clasificación de +0,000541 frente a BF16 en la comprobación Q8.
- Búsqueda multilingüe ruso-inglés: útil en bases de conocimiento bilingües donde la consulta se formula en un idioma y los documentos están en otro.
- Prototipado e investigación en recuperación sobre macOS: el artefacto está pensado para experimentación local en Apple Silicon con la librería `giga-embeddings-mlx`, sin dependencia de GPU dedicada.
- Filtrado previo en pipelines de búsqueda de código: con reservas, dado el aviso del autor sobre la caída de 0,01297 en NDCG@10 para búsqueda de código; solo recomendable si se valida con datos propios.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| MTEB ruso (modelo original BF16) | 74,98 |
| Variacion NDCG@10 agregada Q8 vs BF16 MLX | −0,00046 |
| Variacion NDCG@10 en busqueda de codigo Q8 vs BF16 MLX | −0,01297 |
| Acuerdo top-1 (Q8 vs BF16) | 97,66% |
| Solapamiento top-10 medio | 98,09% |
| Coseno minimo / medio de vectores | 0,993838 / 0,999272 |
| Variacion RuSTS | +0,000350 |
| Variacion exactitud de clasificacion | +0,000541 |
| Descarga BF16 → Q8 | 20,963 → 11,144 GB (−47%) |
| Pico memoria Metal BF16 → Q8 | 23,853 → 14,423 GB (−40%) |
| Tiempo por texto de 512 tokens (M4 Pro) | 0,597 s |
| Velocidad por lotes (16 textos de 1024 tokens) | 0,76 documentos/s |

No se han publicado en la información disponible resultados desglosados por tarea de MTEB (MMLU, HumanEval, GSM8K u otras) para este artefacto; el dato de 74,98 corresponde al modelo original BF16 según el paper de los autores y no fue reejecutado sobre Q8.

## Requisitos de hardware

- VRAM/pico de memoria unificada estimado: 14,423 GB para 16 textos largos en el artefacto Q8; el BF16 nativo requiere 23,853 GB.
- Espacio en disco: 11,144 GB para los pesos Q8.
- Hardware objetivo: Apple Silicon con macOS; las pruebas se realizaron en un M4 Pro. Se requiere un Mac con al menos 16 GB de memoria unificada, preferiblemente 24 GB o más para margen operativo.
- No verificado en GPU NVIDIA ni en CUDA; el formato es específico de MLX.
- Despliegue: librería `giga-embeddings-mlx` (PyPI), con `load_embedding_model("10b-a1.8b-q8")`. La importación directa en LM Studio u Ollama no ha sido verificada y no existe contrapartida GGUF de 10B publicada.
- Latencia: 0,597 s por texto de 512 tokens en M4 Pro; throughput de 0,76 documentos/s con 16 textos de 1024 tokens. El autor señala que Q8 fue más lento que BF16 en las cargas mostradas, pese a reducir disco y memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB ruso (original) | Descarga Q8 | Licencia | Notas |
|---|---|---:|---:|---:|---|---|
| Giga Embeddings 0826 10B-A1.8B MLX Q8 | 10,48B totales / ~1,8B activos | 8192 | 74,98 | 11,144 GB | MIT | Mayor calidad de la familia; aviso en busqueda de codigo |
| Giga Embeddings 0826 3B MLX Q8 | ~3B | no disponible | 74,56 | 3,755 GB | MIT | Opcion por defecto recomendada por el autor; Δ NDCG@10 +0,00181 |
| Giga Embeddings 0826 480M MLX Q8 | ~480M | no disponible | 70,98 | 0,525 GB | MIT | La mas pequena y rapida; Δ NDCG@10 +0,00289 |

Las tres variantes pertenecen a la misma familia y comparten licencia MIT y formato MLX. La información disponible no incluye comparaciones con encoders de otros autores (por ejemplo, de la familia BGE, E5 o GTE).

## Limitaciones y advertencias

- Modelo de investigación: el propio autor desaconseja usarlo por defecto frente al 3B salvo que se evalúe el compromiso en datos propios.
- Regresión en búsqueda de código: −0,01297 de NDCG@10 frente a BF16 nativo, con acuerdo top-1 del 92,19% en esa tarea.
- La cuantización Q8 resultó más lenta que BF16 en las cargas de trabajo mostradas, aunque ocupe menos disco y memoria.
- No es un modelo generativo: no admite tool calling, agentes, razonamiento multi-paso ni generación de texto.
- Cobertura lingüística limitada a ruso e inglés; el rendimiento en otros idiomas no está documentado.
- Los resultados MTEB de 74,98 corresponden al modelo original BF16 y no se reejecutaron sobre Q8; las variaciones positivas pequeñas (RuSTS, clasificación) no deben interpretarse como mejoras.
- Es una cuantización independiente de `ai-babai`, no una publicación oficial de `ai-sage`; la revisión base es `1cb3ad3374dbf0eb9130546ca38b262de5f60287`.
- Solo probado en Apple Silicon/macOS; sin verificación en CUDA, LM Studio u Ollama, y sin GGUF de 10B disponible.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de recuperaciones irrelevantes en dominios alejados del entrenamiento; conviene validar con un conjunto propio antes de producción.
- La licencia MIT permite uso comercial, pero debe citarse tanto el software MLX como el trabajo original de Giga-Embeddings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-babai/giga-embeddings-0826-10b-a1.8b-mlx-q8
- Modelo base original: https://huggingface.co/ai-sage/Giga-Embeddings-instruct-10B-A1.8B-0826
- Paper original: https://arxiv.org/abs/2608.23806
- Version HTML del paper: https://arxiv.org/html/2608.23806#S4
- Repositorio GitHub: https://github.com/ai-babai/giga-embeddings-mlx
- Paquete PyPI: https://pypi.org/project/giga-embeddings-mlx/
- Coleccion de modelos MLX: https://huggingface.co/collections/ai-babai/giga-embeddings-0826-for-apple-silicon-mlx-q8-6a8eec40b26f6543f5da3244
- Informe de benchmarks 0826: https://github.com/ai-babai/giga-embeddings-mlx/blob/main/docs/benchmarks/0826-results.md
- Variante 3B MLX Q8: https://huggingface.co/ai-babai/giga-embeddings-0826-3b-mlx-q8
- Variante 480M MLX Q8: https://huggingface.co/ai-babai/giga-embeddings-0826-480m-mlx-q8
