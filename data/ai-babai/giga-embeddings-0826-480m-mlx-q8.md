# ai-babai/giga-embeddings-0826-480m-mlx-q8

## Resumen

Giga Embeddings 0826 480M MLX Q8 es una cuantización de 8 bits del modelo de embeddings `ai-sage/Giga-Embeddings-instruct-480M-0826`, publicada por el usuario independiente ai-babai y empaquetada específicamente para Apple Silicon mediante la librería MLX. El modelo original lo desarrolla ai-sage y se describe en el paper arXiv:2608.23806 como un encoder basado en mezcla de expertos (MoE) orientado a embeddings de alto rendimiento; esta versión concreta conserva el encoder `qwen3_bidirec` de 483.717.632 parámetros y lo distribuye en formato safetensors cuantizado de forma afín directa desde BF16 con tamaño de grupo 64.

El problema que resuelve es el despliegue local de búsqueda semántica y RAG en ruso e inglés sobre hardware de Apple, donde el consumo de memoria unificado es el factor limitante. Frente al modelo nativo en BF16 para MLX, el artefacto Q8 reduce la descarga de 0,978 GB a 0,525 GB (46 % menos) y el pico de memoria Metal de 1,792 GB a 1,339 GB (25 % menos) en una prueba con 16 textos de 1024 tokens, manteniendo una similitud coseno mínima de 0,992867 y media de 0,998627 respecto al BF16 nativo.

Es relevante ahora porque permite ejecutar un encoder de 1024 dimensiones y 8192 tokens de contexto máximo en un Mac sin GPU dedicada, con un tiempo típico de 0,071 s por texto de 512 tokens en un M4 Pro y un throughput de 6,38 documentos/s en lotes de 16 textos de 1024 tokens. La licencia MIT del modelo original facilita su uso comercial, aunque se trata de una conversión no oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional `qwen3_bidirec` (modelo original descrito como MoE en el paper) |
| Parametros totales | 483.717.632 |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (longitud máxima de secuencia) |
| Tipos de cuantizacion | Q8 afín directa desde BF16, group size 64 (8 bits) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 0,525 GB; existe release GGUF separada del mismo autor |

## Arquitectura y entrenamiento

El modelo base es un encoder `qwen3_bidirec`, es decir, una variante de Qwen3 con atención bidireccional adaptada a la extracción de representaciones (feature-extraction) en lugar de generación autorregresiva. El paper de ai-sage lo enmarca como un encoder de mezcla de expertos para embeddings de texto de alto rendimiento, con una dimensión de embedding de 1024. El uso previsto distingue entre consultas y documentos: las consultas requieren una instrucción explícita (por ejemplo, "Given a question, retrieve passages that answer the question"), mientras que los documentos se codifican sin prefijo.

Esta release no entrena el modelo: aplica cuantización afín de 8 bits con tamaño de grupo 64 directamente sobre los pesos BF16 y los convierte al formato MLX. El autor documenta la revisión base `2d0c1a92716eef0e5b6972df85b5883eb5b4f57a`, el commit del conversor `dfbc6a375ccdb637d1932529acbcfbf4db5025b6` y hashes SHA-256 en `manifest.json` para reproducibilidad. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de embeddings de texto de 1024 dimensiones para similitud semántica y recuperación.
- Búsqueda semántica y recuperación de pasajes (retrieval) en ruso e inglés.
- Codificación asimétrica consulta/documento con instrucción explícita en la consulta.
- Soporte de RAG (generación aumentada por recuperación) como componente de indexación y búsqueda.
- Agrupamiento (clustering) y clasificación de textos a partir de representaciones vectoriales.
- Procesamiento de secuencias de hasta 8192 tokens, adecuado para documentos largos.
- Ejecución local en Apple Silicon mediante MLX, sin dependencia de servicios en la nube.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica local en macOS: indexar una base documental en ruso o inglés y recuperar pasajes relevantes con similitud coseno, aprovechando que el modelo cabe en 1,339 GB de memoria Metal y funciona sin GPU dedicada.
- RAG sobre documentación interna: usar el modelo como recuperador en un pipeline que alimente a un LLM generativo, con codificación de documentos sin prefijo y consultas con instrucción para mejorar la precisión del retrieval.
- Clasificación de tickets de soporte: generar embeddings de cada ticket y entrenar un clasificador ligero encima, con throughput de 6,38 documentos/s en lotes de 1024 tokens suficiente para volúmenes moderados.
- Deduplicación y agrupamiento de corpus: calcular embeddings de un conjunto de textos y aplicar clustering para detectar duplicados o temas, usando la ventana de 8192 tokens para documentos completos.
- Motor de búsqueda para aplicaciones de escritorio en Mac: integrar la librería `giga-embeddings-mlx` en una app nativa y realizar búsquedas en tiempo real con latencias de ~0,071 s por texto de 512 tokens en un M4 Pro.
- Filtrado semántico previo a un reranker: usar el modelo como primera etapa de recuperación barata en memoria y disco (0,525 GB) antes de aplicar un modelo de reranking más costoso.
- Análisis de similitud entre documentos bilingües ru/en: comparar textos en ambos idiomas en el mismo espacio vectorial para tareas de alineación o detección de traducciones.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la verificación de preservación de la cuantización realizada por ai-babai, no a una repetición completa de MTEB sobre Q8. El resultado oficial de MTEB en ruso (70,98) pertenece al modelo original en BF16.

| Metrica | Valor |
|---|---|
| MTEB ruso (modelo original BF16, paper) | 70,98 |
| Cambio agregado NDCG@10 vs MLX BF16 nativo | +0,00289 |
| Coseno mínimo / medio de vectores vs BF16 nativo | 0,992867 / 0,998627 |
| Acuerdo top-1 | 98,44 % |
| Solapamiento medio top-10 | 96,72 % |
| Descarga (Q8 vs BF16 nativo) | 0,525 GB vs 0,978 GB (46 % menos) |
| Pico de memoria Metal (16 textos de 1024 tokens) | 1,339 GB vs 1,792 GB (25 % menos) |
| Tiempo por texto de 512 tokens (M4 Pro) | 0,071 s |
| Throughput en lote (16 textos de 1024 tokens) | 6,38 documentos/s |

Comparativa interna de la familia MLX Q8 publicada por el mismo autor:

| Modelo | Descarga Q8 | MTEB ruso original | Chequeo de retrieval Q8 |
|---|---:|---:|---:|
| 3B MLX Q8 | 3,755 GB | 74,56 | NDCG@10 Δ +0,00181 |
| 480M MLX Q8 | 0,525 GB | 70,98 | NDCG@10 Δ +0,00289 |
| 10B-A1.8B MLX Q8 | 11,144 GB | 74,98 | Δ agregado −0,00046 |

## Requisitos de hardware

- VRAM/memoria: pico de 1,339 GB de memoria Metal para 16 textos de 1024 tokens; descarga de 0,525 GB en disco.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El modelo está pensado para memoria unificada, no para GPUs NVIDIA o AMD.
- Cabe en cualquier Mac con Apple Silicon; el límite práctico es la memoria unificada disponible, no la del modelo.
- Despliegue: librería `giga-embeddings-mlx` (PyPI), cargando con `load_embedding_model("480m-q8")`. La importación directa en LM Studio u Ollama no está verificada; para esas aplicaciones el autor remite a la release GGUF de 480M.
- Latencia y throughput: 0,071 s por texto de 512 tokens en M4 Pro; 6,38 documentos/s en lotes de 16 textos de 1024 tokens.
- Nota: Q8 es principalmente una optimización de memoria y disco, no una mejora de velocidad garantizada frente a BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB ruso | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Giga Embeddings 0826 480M MLX Q8 (esta ficha) | 483,7 M | 8192 | 70,98 (BF16 original) | MIT | Hugging Face, MLX |
| Giga Embeddings 0826 3B MLX Q8 | no disponible | no disponible | 74,56 | MIT | Hugging Face, MLX |
| Giga Embeddings 0826 10B-A1.8B MLX Q8 | no disponible (MoE, 1,8 B activos) | no disponible | 74,98 | MIT | Hugging Face, MLX |
| Giga Embeddings 0826 480M GGUF | 483,7 M | no disponible | 70,98 (BF16 original) | MIT | Hugging Face, GGUF |

No se dispone en la información proporcionada de comparaciones con encoders de otros fabricantes (por ejemplo, familias de embeddings multilingües de terceros), por lo que esa comparación se considera no disponible.

## Limitaciones y advertencias

- Solo cubre ruso e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Es un modelo de embeddings, no generativo: no responde preguntas ni genera texto por sí mismo.
- Riesgo de recuperación sesgada o incompleta si el corpus difiere de la distribución de entrenamiento del modelo original; no se detallan sesgos específicos en la información disponible.
- La cuantización Q8 introduce pequeñas diferencias numéricas (coseno mínimo 0,992867); aunque el chequeo no muestra regresión agregada, no se ha reejecutado MTEB completo sobre Q8.
- Es una conversión independiente de ai-babai, no una release oficial de ai-sage; la licencia MIT se hereda del modelo original en la revisión indicada.
- La importación directa en LM Studio u Ollama no está verificada; para esos entornos debe usarse la release GGUF.
- Requiere hardware Apple Silicon y la librería `giga-embeddings-mlx`; no es portable a CUDA sin conversión adicional.
- Las consultas deben llevar instrucción explícita y los documentos no; omitir esta asimetría degrada la calidad del retrieval.
- Q8 no garantiza aceleración frente a BF16; el beneficio principal es memoria y disco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-babai/giga-embeddings-0826-480m-mlx-q8
- Modelo original: https://huggingface.co/ai-sage/Giga-Embeddings-instruct-480M-0826
- Paper original: https://arxiv.org/abs/2608.23806
- Paper (HTML): https://arxiv.org/html/2608.23806
- Repositorio GitHub: https://github.com/ai-babai/giga-embeddings-mlx
- Paquete PyPI: https://pypi.org/project/giga-embeddings-mlx/
- Colección MLX: https://huggingface.co/collections/ai-babai/giga-embeddings-0826-for-apple-silicon-mlx-q8-6a8eec40b26f6543f5da3244
- Release GGUF 480M: https://huggingface.co/ai-babai/giga-embeddings-0826-480m-gguf
- Modelo 3B MLX Q8: https://huggingface.co/ai-babai/giga-embeddings-0826-3b-mlx-q8
- Modelo 10B-A1.8B MLX Q8: https://huggingface.co/ai-babai/giga-embeddings-0826-10b-a1.8b-mlx-q8
- Informe de benchmarks: https://github.com/ai-babai/giga-embeddings-mlx/blob/main/docs/benchmarks/0826-results.md
