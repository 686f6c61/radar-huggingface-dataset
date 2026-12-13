# afsharid/turkactuary-embed-0.6b-GGUF

## Resumen

TurkActuary Embed 0.6B es un modelo de embeddings especializado en recuperación de información (retrieval) sobre legislación turca de seguros y actuaría. Lo desarrolla el usuario afsharid como fine-tuning de Qwen/Qwen3-Embedding-0.6B, y se distribuye exclusivamente en formato GGUF cuantizado Q8_0. Su función es generar representaciones vectoriales de 1024 dimensiones para alimentar la búsqueda híbrida (BM25 + similitud coseno densa) del servidor MCP TurkActuary, una herramienta que expone calculadoras actuariales deterministas y acceso a normativa consolidada.

El modelo resuelve un problema muy concreto: la recuperación semántica de artículos y documentos normativos en turco, un dominio donde los embeddings genéricos multilingües rinden por debajo de lo deseable. Con 595.776.512 parámetros (aproximadamente 0,6B) y una licencia Apache 2.0, ofrece un equilibrio entre calidad de recuperación y huella de despliegue: el fichero Q8_0 ocupa 610 MB y puede ejecutarse en CPU o en GPU de consumo.

Es relevante ahora porque forma parte de un ecosistema local-first: el paquete turkactuary-mcp ya incluye los 896 vectores del corpus precalculados, de modo que el modelo solo se invoca en tiempo de consulta. El autor reporta mejoras medibles frente al modelo base y frente a BAAI/bge-m3 en Recall@4 sobre un conjunto de evaluación de 198 casos dorados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivada de Qwen3-Embedding-0.6B), pooling de último token (`qwen3.pooling_type = 3`) |
| Parametros totales | 595.776.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0 (único fichero publicado) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`turkactuary-embed-0.6b-Q8_0.gguf`, 639.150.784 bytes) |
| Dimension de embedding | 1024 |
| Modelo base | Qwen/Qwen3-Embedding-0.6B (revision 97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Embedding-0.6B, un encoder transformer de la familia Qwen3 orientado a representaciones densas, y conserva su configuración de pooling de último token. El fine-tuning se realizó con la función de pérdida contrastiva `MultipleNegativesRankingLoss`, un esquema estándar en recuperación densa que aprovecha los negativos del propio batch.

Los datos de entrenamiento son 1.329 pares construidos exclusivamente a partir de legislación oficial turca consolidada y apuntes docentes con la etiqueta `training_permission == "approved"`. El autor indica controles de fuga: cero textos de decisiones del Yargıtay (Tribunal de Casación turco) y cero solapamiento de 5-gramas con las consultas de evaluación. No se menciona en la información disponible el uso de RLHF, DPO ni datos sintéticos adicionales. El corpus de recuperación objetivo consta de 896 fragmentos.

## Capacidades

- Generación de embeddings de texto de 1024 dimensiones para búsqueda semántica y recuperación densa.
- Recuperación especializada en terminología de seguros y actuaría en turco (mevzuat, pólizas, cálculos actuariales).
- Soporte bilingüe turco-inglés, con foco declarado en el turco.
- Integración con búsqueda híbrida BM25 + vectores (modo `v5` de TurkActuary MCP).
- Compatible con servidores de embeddings de llama.cpp (`llama-server --embedding`) y con LM Studio.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso por sí mismo; esas funciones recaen en el modelo companion `afsharid/turkactuary-caller-8b-GGUF`.
- Endpoints compatibles según los tags del repositorio.

## Casos de uso

- Búsqueda normativa en seguros: indexar la legislación turca consolidada y recuperar los artículos relevantes para una consulta en lenguaje natural, usando la similitud coseno sobre los vectores de 1024 dimensiones.
- Asistente actuarial con MCP: activar el modo híbrido `v5` de turkactuary-mcp para que un LLM local consulte la normativa antes de invocar las 19 calculadoras deterministas de `Decimal`.
- Cumplimiento normativo interno: construir un motor de preguntas y respuestas sobre reglamentos y circulares de seguros, con recuperación previa y generación posterior por un modelo de chat.
- Deduplicación y clustering de documentos regulatorios: agrupar circulares y apuntes docentes por similitud semántica para mantener un repositorio ordenado.
- Enrutado de consultas: clasificar si una pregunta del usuario corresponde a normativa, a un cálculo actuarial o a documentación general, comparando el embedding de la consulta con centroides por categoría.
- Despliegue en entornos sin conectividad: al ocupar 610 MB en Q8_0, puede ejecutarse íntegramente en local en una oficina o en un portátil, sin enviar textos legales a servicios externos.
- Evaluación de recuperación: servir como referencia para medir Recall@4 en corpus turcos especializados frente a embeddings genéricos.

## Benchmarks y rendimiento

Datos publicados por el autor sobre un corpus de 896 fragmentos. Recall@4 medido sobre 198 casos dorados (891 hechos) y sobre 12 consultas de nueva legislación:

| Modelo | Dim | Recall@4 denso (198 casos) | Recall@4 híbrido v5 (198 casos) | Recall@4 denso (12 consultas) | Tamano |
|---|---:|---:|---:|---:|---:|
| Qwen3-Embedding-4B-Q8_0 | 2560 | 0.7744 | 0.7980 | 0.9167 | ~4,3 GB |
| turkactuary-embed-0.6b-Q8_0 | 1024 | 0.7250 | 0.7811 | 0.9167 | 610 MB |
| BAAI/bge-m3 | 1024 | 0.6936 | 0.7710 | 0.8333 | ~1,1 GB |
| Qwen3-Embedding-0.6B-Q8_0 (base) | 1024 | 0.5993 | 0.7609 | 0.6667 | 610 MB |

El fine-tuning mejora al modelo base en 12,6 puntos de Recall@4 denso (0,7250 frente a 0,5993) y en 25 puntos en las 12 consultas nuevas (0,9167 frente a 0,6667), con el mismo tamaño de fichero. No se han publicado resultados en benchmarks generales como MMLU o MTEB en la información disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 1 GB para el fichero Q8_0 en memoria, más el espacio de activaciones y la caché KV según el contexto configurado.
- Cabe en cualquier GPU de consumo con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); también funciona en CPU.
- GPU recomendadas para producción con alto throughput: A10, L4, A100 o H100, aunque para un encoder de 0,6B suelen ser sobredimensionadas.
- Despliegue: `llama-server` de llama.cpp con `--embedding`, LM Studio (Local Server en `http://127.0.0.1:1234`), y cualquier runtime compatible con GGUF. El autor no menciona soporte nativo en vLLM o TGI para este fichero.
- Configuración de referencia del autor: `-c 8192 -b 8192 -ub 8192 -ngl 99`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Recall@4 denso (198 casos) | Licencia | Formato |
|---|---|---:|---|---:|---|---|
| turkactuary-embed-0.6b | ~0,6B | 1024 | no disponible | 0,7250 | Apache 2.0 | GGUF Q8_0 |
| Qwen3-Embedding-0.6B (base) | ~0,6B | 1024 | no disponible | 0,5993 | Apache 2.0 | safetensors, GGUF |
| BAAI/bge-m3 | ~0,57B | 1024 | no disponible | 0,6936 | MIT | safetensors |
| Qwen3-Embedding-4B | ~4B | 2560 | no disponible | 0,7744 | Apache 2.0 | safetensors, GGUF |

Frente a bge-m3, el modelo especializado gana 3,1 puntos de Recall@4 denso con un fichero más pequeño. Frente a Qwen3-Embedding-4B pierde 4,9 puntos en denso, pero ocupa aproximadamente una séptima parte del espacio y logra el mismo resultado en las 12 consultas de nueva legislación. La comparación solo es válida en el dominio turco de seguros; en recuperación general no hay datos.

## Limitaciones y advertencias

- Dominio muy restringido: el fine-tuning se hizo sobre 1.329 pares de normativa turca de seguros; su rendimiento fuera de ese ámbito no está evaluado y probablemente sea inferior al de un embedding generalista.
- Corpus de evaluación pequeño: 896 fragmentos y 198 casos dorados, más 12 consultas nuevas. Las diferencias de pocas centésimas pueden no ser estadísticamente significativas.
- Sesgo de fuente: solo se usó material con permiso de entrenamiento aprobado y se excluyeron textos jurisprudenciales, por lo que la recuperación de decisiones judiciales puede ser deficiente.
- Riesgo de alucinación: el modelo no genera texto, pero un LLM que consuma sus recuperaciones puede inventar si el fragmento recuperado no contiene la respuesta; conviene citar siempre la fuente.
- Idioma: aunque declara tr y en, el entrenamiento es fundamentalmente turco; el rendimiento en inglés no está cuantificado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-Embedding-0.6B también es Apache 2.0; conviene verificar los términos de los datos normativos si se redistribuyen.
- Solo se publica Q8_0: no hay variantes Q4_K_M ni F16, lo que limita el ajuste fino entre tamaño y calidad.
- El checksum SHA256 indicado por el autor (`4ad4ea67...`) debe verificarse antes del despliegue para garantizar la correspondencia con la caché de vectores incluida en turkactuary-mcp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/afsharid/turkactuary-embed-0.6b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Repositorio TurkActuary MCP: https://github.com/afsharid/turkactuary-mcp
- Paquete en PyPI: https://pypi.org/project/turkactuary-mcp/
- Modelo companion de tool calling: https://huggingface.co/afsharid/turkactuary-caller-8b-GGUF
