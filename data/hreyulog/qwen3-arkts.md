# hreyulog/qwen3-arkts

## Resumen

Qwen3-arkts es un modelo de embeddings especializado en la búsqueda de código escrito en ArkTS, el lenguaje de programación de la plataforma HarmonyOS de Huawei. Lo desarrolla el usuario hreyulog como un ajuste fino (fine-tuning) del modelo Qwen3-Embedding-0.6B de Alibaba, y está diseñado para la tarea de recuperación de funciones de código a partir de consultas en lenguaje natural (text-to-code retrieval). Su propósito es resolver la falta de modelos de embeddings que entiendan las particularidades sintácticas y semánticas de ArkTS, un lenguaje con adopción creciente en el ecosistema de dispositivos Huawei.

El modelo emplea una arquitectura transformer densa derivada de Qwen3, con 595.776.512 parámetros totales (aproximadamente 0,6 mil millones) y una ventana de contexto efectiva de 512 tokens para consultas y código. Se distribuye en formato safetensors bajo la librería sentence-transformers y produce embeddings normalizados mediante last-token pooling y normalización L2.

Su relevancia actual radica en que reporta un MRR@5 de 0,8194 sobre un split de test disjunto por repositorio (3.116 consultas y 3.116 funciones), un resultado que lo posiciona como una herramienta específica y evaluada para pipelines de búsqueda de código en proyectos HarmonyOS. El checkpoint se entrenó con una tasa de aprendizaje máxima de 2e-5 y está pensado para usarse en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-Embedding-0.6B) |
| Parametros totales | 595.776.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (límite de entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible (la model card recomienda FP32 para reproducir resultados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pooling | last-token pooling |
| Normalizacion | L2 |
| Dimension del embedding | no disponible |
| Tamano del repo | 3,6 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-Embedding-0.6B, un transformer denso de aproximadamente 0,6 mil millones de parámetros. La arquitectura subyacente corresponde a la familia Qwen3, adaptada para tareas de embedding mediante last-token pooling y normalización L2 de los vectores resultantes. No se trata de un modelo generativo, sino de un encoder de representaciones vectoriales para similitud semántica.

El entrenamiento se realizó sobre un corpus de código ArkTS, con una tasa de aprendizaje máxima de 2e-5. La evaluación se llevó a cabo sobre un split de test disjunto por repositorio compuesto por 3.116 consultas y 3.116 funciones, lo que evita fugas de información entre entrenamiento y test. La model card indica que para reproducir los resultados de la Tabla 1 debe usarse FP32, un límite de 512 tokens tanto para consultas como para código, y un prompt vacío en ambos casos. No se detalla el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos de embeddings). El checkpoint de pesos de la Tabla 1 tiene SHA-256 `af970b72bdaaee3b402016b6a7b57351beefa82c46d4aa4a24be7f7a37bf652f`, y existe un checkpoint candidato adicional accesible con `revision="h1-audit"`.

## Capacidades

- Generación de embeddings de código y de consultas en lenguaje natural para búsqueda semántica (text-to-code retrieval).
- Recuperación de funciones ArkTS a partir de descripciones textuales de su comportamiento.
- Similitud semántica entre fragmentos de código y entre consultas.
- Extracción de características (feature extraction) para pipelines de búsqueda vectorial.
- Compatibilidad con Text Embeddings Inference (TEI) y con endpoints compatibles según los tags del repositorio.
- Integración con sentence-transformers mediante `SentenceTransformer`.
- Soporte de normalización L2 para uso directo con similitud coseno.
- Capacidades multilingües: no disponibles (no se especifican idiomas soportados).
- Tool calling, agentes y razonamiento multi-paso: no aplica (no es un modelo generativo).

## Casos de uso

- Búsqueda de código en repositorios HarmonyOS: indexar funciones ArkTS y permitir consultas en lenguaje natural ("devuelve el número de elementos") para localizar la función adecuada, gracias a su entrenamiento específico sobre este lenguaje.
- Asistencia a desarrolladores en IDE: integrar el modelo en un plugin que sugiera funciones existentes del proyecto a partir de la descripción de lo que el desarrollador quiere implementar, reduciendo duplicación de código.
- Documentación automática: dado un fragmento de código ArkTS, recuperar funciones relacionadas y generar contexto para herramientas de documentación asistida.
- Deduplicación y análisis de repositorios: calcular embeddings de todas las funciones de un repositorio para detectar código duplicado o casi duplicado mediante similitud coseno.
- Migración y refactorización: localizar todas las funciones que implementan un comportamiento concreto para facilitar su sustitución o actualización en proyectos grandes.
- Construcción de bases de conocimiento de código: alimentar un índice vectorial (por ejemplo, con FAISS o pgvector) que sirva a sistemas de preguntas y respuestas sobre una base de código ArkTS.
- Filtrado y clasificación de fragmentos de código: usar los embeddings como características para clasificadores de calidad o de tipo de función.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ArkTS-CodeSearch (split de test disjunto por repositorio, 3.116 consultas / 3.116 funciones) | MRR@5 | 0,8194 |

No se han publicado en la información disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones numéricas con modelos alternativos. Los datos presentados corresponden únicamente a la Tabla 1 de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 2,4 GB solo para los pesos (595,7 M de parámetros × 4 bytes), más overhead de activaciones y del tokenizador; en la práctica, entre 3 y 4 GB.
- VRAM estimada en FP16/BF16: aproximadamente 1,2 GB para los pesos, más overhead; alrededor de 2 GB en total.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP32; tarjetas consumer como RTX 3060, RTX 4060, RTX 4090 son suficientes. Para despliegues de alto throughput, A100 o H100 permiten procesar lotes grandes.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas con 4 GB o más.
- Opciones de despliegue: sentence-transformers (recomendado por la model card), Text Embeddings Inference (TEI, indicado en los tags), y servidores compatibles con endpoints de embeddings.
- Latencia y throughput estimados: no disponibles. Al ser un modelo de 0,6 B de parámetros con contexto de 512 tokens, se espera una latencia baja por lote en GPU consumer, pero no se aportan cifras concretas.
- Nota: la model card especifica FP32 para reproducir los resultados de la Tabla 1; el uso en FP16 puede alterar ligeramente los embeddings.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hreyulog/qwen3-arkts | 595,8 M | 512 tokens | Búsqueda de código ArkTS | no disponible | Hugging Face |
| Qwen/Qwen3-Embedding-0.6B | ~0,6 B | no disponible en la informacion | Embeddings generales y multilingues | no disponible en la informacion | Hugging Face |
| Otros modelos de embeddings de código | no disponible | no disponible | Búsqueda de código en lenguajes generales | no disponible | no disponible |

La comparación cuantitativa de rendimiento con alternativas no está disponible en la información proporcionada. El modelo base Qwen3-Embedding-0.6B es la referencia natural, pero no se aportan métricas comparativas entre ambos sobre la tarea ArkTS.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente para código ArkTS; su rendimiento en otros lenguajes o en texto general no está documentado y probablemente sea inferior al de modelos generalistas.
- Ventana de contexto limitada a 512 tokens: funciones o consultas más largas se truncan, lo que puede degradar la recuperación en casos de código extenso.
- Licencia no disponible: no se especifica la licencia, por lo que el uso comercial no está garantizado y requiere consulta previa al autor.
- Idiomas no especificados: no se documenta qué idiomas naturales soportan las consultas, lo que limita la planificación de despliegues multilingües.
- Riesgo de alucinación: al ser un modelo de embeddings y no generativo, no genera texto, pero puede producir recuperaciones incorrectas (falsos positivos) en consultas ambiguas o fuera de distribución.
- Sesgos: no se documentan análisis de sesgos; al derivar de un modelo base entrenado con datos web, puede heredar sesgos presentes en dichos datos.
- Reproducibilidad: los resultados reportados dependen de usar FP32, 512 tokens y prompt vacío; desviarse de esta configuración puede alterar las métricas.
- Madurez: el repositorio tiene pocas descargas (54) y ningún "like", lo que sugiere validación comunitaria limitada.
- Existe un checkpoint alternativo (`h1-audit`) cuyo comportamiento puede diferir del checkpoint por defecto; conviene fijar la revisión en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hreyulog/qwen3-arkts
- Checkpoint candidato H.1: https://huggingface.co/hreyulog/qwen3-arkts/tree/a88d2fd748ae5ff6996d9da1fc60ed67a7f3a5d7
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
