# Baekpica/INTELLECT-4-VQ-GGUF

## Resumen

INTELLECT-4-VQ-GGUF es una conversión cuantizada de bajo bit del modelo Prime Intellect INTELLECT-4, un modelo de razonamiento de tipo Mixture-of-Experts (MoE) con 284.000 millones de parámetros totales y 13.000 millones activos, derivado de DeepSeek-V4-Flash-Base y post-entrenado para tareas agénticas de contexto largo. La cuantización, publicada por el usuario Baekpica, aplica una técnica experimental denominada hVQ (vector quantization con libros de códigos entrenados y realimentación de error) a los expertos enrutados, que concentran el 97 % de los pesos, reduciéndolos a 2,625 bits por peso.

El objetivo es que un modelo de 284B-A13B quepa en una única DGX Spark de 128 GB. El artefacto completo ocupa 99,9 GB (93,0 GiB), con los expertos enrutados en 91,1 GB y el resto del cuerpo (atención, expertos compartidos, router, embeddings y cabeza de salida) en 8,8 GB. El contexto declarado en el modelo fuente es de 1.048.576 tokens, aunque el autor indica que aún no ha medido cuánto contexto puede servir realmente en una DGX Spark.

Es relevante ahora porque explora el límite práctico de la cuantización extrema en modelos MoE de gran escala. El propio autor advierte de que se trata de investigación exploratoria y no de un sustituto directo del modelo original: el estado de la publicación indica que la conversión estaba en curso y que los pesos aún no se habían subido en el momento de crear la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-V4-Flash: 43 capas, MoE con 256 expertos enrutados por capa y 6 activos por token; solo texto |
| Parametros totales | 284B |
| Parametros activos | 13B |
| Longitud de contexto | 1.048.576 tokens en el modelo fuente; contexto servido en DGX Spark pendiente de medición |
| Tipos de cuantizacion | hVQ R13+8 en expertos enrutados (2,625 bits por peso, 21 bits por cada 8 pesos, más una ganancia F16 por fila de salida); Q8_0 en proyecciones de atención, expertos compartidos y cabeza de salida; F16 en embeddings, router, compresores, indexadores y hyper-connections; F32 en normas |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (10 shards, tipo de tensor personalizado GVE8 para los expertos enrutados) |

## Arquitectura y entrenamiento

La arquitectura corresponde a DeepSeek-V4-Flash: 43 capas con 256 expertos enrutados por capa y 6 activados por token, 284B parámetros totales y 13B activos, modalidad exclusivamente de texto. El modelo fuente es INTELLECT-4 de Prime Intellect, post-entrenado a partir de DeepSeek-V4-Flash-Base para trabajo agéntico de contexto largo, con niveles de esfuerzo de razonamiento `low`, `high` y `max` (este último por defecto). No se publican pesos MTP, por lo que no hay drafter para decodificación especulativa.

La innovación técnica de esta conversión es el esquema hVQ aplicado a los expertos enrutados. Cada matriz de experto se divide en vectores de 8 pesos por fila, y cada vector se aproxima como `w ≈ gain[row] · (C1[i1] + C2[i2])`, con `i1` de 13 bits (8.192 palabras) e `i2` de 8 bits (256 palabras). El proceso consta de cuatro pasos: recogida de segundos momentos de las entradas de cada experto sobre el conjunto de calibración; entrenamiento de los libros `C1` y `C2` en formato E4M3 (un par para gate/up y otro para down por capa); asignación secuencial de códigos por bloques de 8 columnas con realimentación del error residual a través del segundo momento; y reajuste por mínimos cuadrados de ganancias y libros, con tres pasadas en total. El resto del modelo sigue la receta MXQ de DeepSeek V4 Flash.

El conjunto de calibración tiene 1.639.984 tokens en 522 secuencias, con trazas de agentes y SWE, llamadas a herramientas, código, matemáticas, ciencia, finanzas, chat multilingüe y texto web; el 65 % de los tokens pertenece a secuencias de 4.096 o más. En un piloto sobre dos capas, hVQ R13+8 a 2,625 bits por peso obtuvo un error de salida de los expertos de 0,035 en la capa 3 y 0,027 en la capa 6, frente a 0,096 y 0,081 de Q2_K a los mismos bits y 0,122 y 0,102 de MXQ a 2,25 bits. El error se midió como `Σ‖Δy‖² / Σ‖y‖²` sobre 16 de los 256 expertos por capa y 199.838 tokens de validación.

## Capacidades

- Generación de texto en inglés con modo de razonamiento configurable en tres niveles (`low`, `high`, `max`).
- Razonamiento multi-paso y trabajo agéntico de contexto largo, según el post-entrenamiento del modelo fuente.
- Soporte de tool calling y function calling, orientado a flujos de agente.
- Capacidades de código y matemáticas, reforzadas por el conjunto de calibración y por el entrenamiento del modelo base.
- Ventana de contexto de hasta 1.048.576 tokens en el modelo fuente.
- No incluye visión ni audio: la modalidad es solo texto.
- Idiomas: únicamente inglés declarado.

## Casos de uso

- Agentes de ingeniería de software sobre repositorios completos: con 1M de tokens de contexto en el modelo fuente, el modelo puede mantener en memoria varios ficheros y trazas de ejecución y emitir llamadas a herramientas para editar código, siempre que se acepte la pérdida de fidelidad de la cuantización de 2,625 bits.
- Investigación en cuantización de modelos MoE: el artefacto sirve como banco de pruebas reproducible para comparar hVQ con Q2_K e IQ2_XXS sobre un modelo de 284B parámetros, con métricas de error publicadas en dos capas.
- Despliegue en hardware de un solo nodo: pensado para una DGX Spark de 128 GB, donde un MoE de 284B en 8 bits no cabría; útil para prototipos de agentes en local sin clúster.
- Evaluación de la degradación por bits: útil para medir en qué tareas (razonamiento, código, tool calling) el modelo empieza a fallar a 2,625 bits por peso y fijar umbrales de calidad antes de invertir en una versión de más precisión.
- Generación de código asistida en pipelines internos: con tool calling y contexto largo, puede integrarse en flujos de revisión o generación de parches, aceptando que el autor advierte de respuestas más débiles que el modelo original.
- Experimentación con runtimes alternativos: al usar un tipo de tensor GGUF personalizado (GVE8), sirve para validar la implementación de ds4-dfm-rs y comparar su rendimiento con llama.cpp, Ollama o vLLM, que no soportan este tipo de tensor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es el error de reconstrucción de los expertos enrutados en dos capas del piloto:

| Expertos enrutados | Bits por peso | Capa 3 | Capa 6 |
|---|---:|---:|---:|
| MXQ: IQ2_XXS gate/up, Q2_K down, matriz de importancia | 2,25 | 0,122 | 0,102 |
| Q2_K en todo, matriz de importancia | 2,625 | 0,096 | 0,081 |
| hVQ, R13+8 | 2,625 | 0,035 | 0,027 |

El autor indica que estas cifras corresponden a dos capas de un piloto y no a una medición del modelo terminado.

## Requisitos de hardware

- Tamaño en disco: 99,9 GB (93,0 GiB) repartidos en 10 shards GGUF; el primer shard (8,8 GB) contiene metadatos, tokenizador y todos los tensores salvo los expertos enrutados, y los shards 2 a 10 contienen los expertos, hasta cinco capas por shard y como máximo 10,6 GB cada uno.
- VRAM estimada: no disponible de forma explícita; el objetivo declarado es una DGX Spark de 128 GB, lo que implica que el conjunto de pesos más la caché KV debe caber en ese presupuesto.
- GPU recomendadas: DGX Spark (GB10, CUDA) es el único hardware mencionado por el autor. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el tamaño de 93 GiB de pesos descarta por sí solo cualquier GPU de consumo actual de 24-48 GB.
- Opciones de despliegue: el runtime previsto es ds4-dfm-rs sobre DGX Spark con CUDA, cuyo soporte para este modelo no era público en el momento de publicar la ficha. llama.cpp, Ollama, vLLM y Transformers no soportan el tipo de tensor personalizado GVE8.
- Latencia y throughput: no disponibles; el autor indica que las mediciones de velocidad, memoria y contexto cualificado en DGX Spark se añadirán más adelante.
- Muestreo recomendado: `temperature` 1,0 y `top_p` 0,95, ambos almacenados en el GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| INTELLECT-4-VQ-GGUF (esta ficha) | 284B totales / 13B activos, expertos a 2,625 bits | 1.048.576 en el fuente | MIT | Pesos GGUF pendientes de subida en el momento de crear la ficha |
| PrimeIntellect/INTELLECT-4 (fuente, MXFP8) | 284B totales / 13B activos | 1.048.576 | MIT | Disponible en Hugging Face, commit `c3971e3c25929870745a9fc18238ad3150330f52` |
| DeepSeek-V4-Flash (MXQ GGUF, receta de antirez) | No disponible | No disponible | No disponible | Disponible como GGUF en Hugging Face |

No hay datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Liberación experimental de bajo bit: el autor advierte explícitamente de que los expertos enrutados están a 2,625 bits por peso, muy por debajo de las cuantizaciones GGUF de 4 bits habituales, y de que pueden aparecer fallos poco frecuentes en el modelo fuente.
- Fallos observados o esperados: razonamiento que entra en bucle o no llega a una respuesta, texto roto a mitad de carácter (mostrado como `�`), cambio de idioma a mitad de palabra y respuestas más débiles en general.
- No es un sustituto directo del modelo original; para producción se recomienda usar el modelo fuente o una cuantización de mayor precisión.
- Los ficheros pueden cambiar: la línea de conversiones sigue en investigación y cualquier archivo puede ser reemplazado por una nueva revisión. Para fijar una versión hay que descargar un commit concreto con `hf download Baekpica/INTELLECT-4-VQ-GGUF --revision <commit>`.
- Estado de publicación: la tarjeta se publicó antes de subir los pesos; no había shards GGUF ni `SHA256SUMS` disponibles en el momento de crear la ficha.
- Soporte de runtime limitado: el tipo de tensor GVE8 es personalizado, por lo que llama.cpp, Ollama, vLLM y Transformers no pueden cargarlo; el soporte en ds4-dfm-rs no era público.
- Idiomas: solo inglés declarado; no hay garantía de calidad en castellano.
- Contexto: los 1.048.576 tokens son del modelo fuente; el contexto realmente servible en una DGX Spark está sin medir.
- Sin drafter MTP: no hay decodificación especulativa disponible, lo que afecta al throughput en comparación con variantes que sí publican pesos MTP.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad del modelo cuantizado; la degradación por cuantización puede aumentar los errores factuales.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia MIT: permite uso comercial, pero la licencia del modelo fuente debe verificarse por separado antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Baekpica/INTELLECT-4-VQ-GGUF
- Modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4/tree/c3971e3c25929870745a9fc18238ad3150330f52
- Runtime ds4-dfm-rs: https://github.com/Baekpica/ds4-dfm-rs
- Receta MXQ de DeepSeek V4 Flash: https://huggingface.co/antirez/deepseek-v4-gguf
- Pestaña de discusión del repositorio: https://huggingface.co/Baekpica/INTELLECT-4-VQ-GGUF/discussions
- Referencia arXiv indicada en las etiquetas: arxiv:2612.35428
