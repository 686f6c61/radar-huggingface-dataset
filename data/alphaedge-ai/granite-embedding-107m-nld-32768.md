# alphaedge-ai/granite-embedding-107m-nld-32768

## Resumen

`granite-embedding-107m-nld-32768` es un modelo de embeddings de frases (sentence-transformers) especializado en neerlandés, publicado por el usuario alphaedge-ai. No es un modelo entrenado desde cero: es una versión "trimmed" (podada en vocabulario) del modelo `ibm-granite/granite-embedding-107m-multilingual` de IBM, reduciendo el vocabulario original de 250.002 tokens a 32.768 tokens tras un proceso de minería sobre 200.000 textos en neerlandés del dataset `lbourdois/fineweb-2-trimming`. El resultado es un modelo un 77,96% más pequeño en parámetros (de 106.994.304 a 23.576.448) y un 86,89% más pequeño en vocabulario.

El problema que resuelve es el coste de almacenamiento y cómputo de los modelos de embeddings multilingües cuando solo se necesita un idioma: al eliminar los tokens no usados en neerlandés, el modelo conserva el comportamiento del original para ese idioma con una huella de memoria mucho menor. La arquitectura subyacente es un transformer tipo XLM-RoBERTa (según los tags del Hub), con licencia Apache 2.0 y pesos en safetensors, compatible con sentence-transformers y text-embeddings-inference.

Es relevante para equipos que despliegan búsqueda semántica o RAG en neerlandés y necesitan reducir VRAM y latencia sin reentrenar un modelo desde cero. Conviene señalar que el modelo tiene un volumen de descargas muy bajo (28) y ningún "like", por lo que su validación comunitaria es todavía escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo XLM-RoBERTa (según tags del Hub) |
| Parametros totales | 23.576.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (según nombre del modelo; no verificado en model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | neerlandés (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del `granite-embedding-107m-multilingual` de IBM, un encoder transformer (XLM-RoBERTa) entrenado para producir embeddings de frases y documentos con cabeceras separadas de query y document. Sobre esa base, alphaedge-ai aplica la técnica de trimming descrita en el blog de Hugging Face: se minan 200.000 textos en neerlandés del dataset `lbourdois/fineweb-2-trimming`, se identifican los tokens del vocabulario original realmente utilizados en ese corpus y se recorta la matriz de embeddings a los 32.768 tokens más frecuentes, eliminando las filas correspondientes a tokens no usados.

No se documenta en la model card ningún reentrenamiento adicional, ajuste fino ni fase de RLHF/DPO: la poda es puramente estructural sobre el vocabulario. El modelo conserva los 106M de parámetros del encoder original en las capas internas, pero la reducción de la matriz de embeddings explica la caída global a 23,5M de parámetros. Al eliminar tokens de otros idiomas, el modelo pierde capacidad multilingüe y queda restringido funcionalmente al neerlandés.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica y ranking.
- Codificación separada de queries y documentos (`encode_query`, `encode_document`), lo que permite usarlo en recuperación asimétrica (pregunta corta frente a pasaje largo).
- Búsqueda semántica y recuperación densa en neerlandés.
- Soporte de contexto largo (hasta 32.768 tokens según el nombre del modelo), adecuado para documentos completos sin trocear en exceso.
- Compatible con `sentence-transformers` y con text-embeddings-inference (tag `text-embeddings-inference` y `endpoints_compatible`).
- No soporta tool calling, agentes, visión ni audio: es un modelo exclusivamente de embeddings.
- Capacidad multilingüe: limitada; el vocabulario recortado elimina tokens de otros idiomas, por lo que no se recomienda su uso fuera del neerlandés.

## Casos de uso

- Búsqueda semántica en neerlandés: indexar un corpus de documentos neerlandeses con `encode_document` y consultar con `encode_query`, usando la similitud coseno para el ranking. La ventana de 32.768 tokens permite indexar pasajes largos sin fragmentación agresiva.
- RAG sobre documentación corporativa en neerlandés: generar embeddings de los chunks de una base de conocimiento y recuperar los más relevantes para el contexto del LLM generador. El reducido tamaño del modelo (0,1 GB en el repo) abarata el despliegue en entornos con recursos limitados.
- Deduplicación y clustering de textos: agrupar noticias, tickets o reseñas en neerlandés por similitud de embeddings para detectar duplicados o temas recurrentes.
- Motor de recomendación de contenido: calcular similitud entre artículos, productos o vídeos descritos en neerlandés para sugerir elementos relacionados.
- Clasificación zero-shot por similitud: comparar embeddings de textos con embeddings de etiquetas descriptivas para categorizar sin entrenamiento supervisado.
- Moderación y filtrado semántico: detectar mensajes similares a patrones conocidos de abuso o spam en neerlandés comparando embeddings contra un banco de ejemplos.
- Despliegue en CPU o GPUs de gama baja: al tener solo 23,5M de parámetros, es viable servirlo con text-embeddings-inference en hardware modesto para cargas de recuperación de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de reducción de tamaño (vocabulario y parámetros) y afirma que el modelo "debería rendir de forma similar al original" en neerlandés, sin cifras de MMLU, MTEB ni recuperación.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (23,5M de parámetros), y del orden de 100-200 MB en fp16/int8. El repo completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, GTX 1650 e incluso en CPU.
- Opciones de despliegue: `sentence-transformers` (Python), text-embeddings-inference (tag del Hub), y exportación a ONNX si se necesita (no documentada en la model card).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera baja latencia en CPU y muy alta en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/granite-embedding-107m-nld-32768 | 23.576.448 | 32.768 (según nombre) | nl | Apache 2.0 | Hugging Face |
| ibm-granite/granite-embedding-107m-multilingual | 106.994.304 | no disponible | multilingüe | Apache 2.0 | Hugging Face |
| Modelos de embeddings neerlandeses especializados (p. ej. variantes de multilingual-e5 o bge-m3) | no disponible | no disponible | multilingüe | según modelo | Hugging Face |

La comparación directa más relevante es con su modelo base: el trimmed ofrece la misma arquitectura y licencia con un 77,96% menos de parámetros, a cambio de perder el multilingüismo. Frente a alternativas de embeddings multilingües de mayor tamaño, gana en huella de memoria pero no hay datos de rendimiento publicados que permitan comparar calidad en MTEB neerlandés.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens de otros idiomas: el modelo no debe usarse para idiomas distintos del neerlandés, y su rendimiento en textos con abundantes extranjerismos, código o nombres propios puede degradarse.
- No hay benchmarks publicados que confirmen la afirmación de la model card de que rinde "de forma similar" al original; conviene validarlo con un conjunto propio antes de producción.
- Riesgo de sesgos heredados del corpus de minería (`fineweb-2-trimming`) y del modelo base de IBM; no se documenta ninguna mitigación.
- Riesgo de alucinación no aplica en sentido generativo (es un encoder), pero sí de recuperaciones irrelevantes si los embeddings no se validan en el dominio objetivo.
- El modelo tiene muy poca tracción comunitaria (28 descargas, 0 likes) y fue creado en febrero de 2026; no hay evidencia de mantenimiento más allá de la actualización de metadatos de diciembre de 2026.
- La longitud de contexto de 32.768 tokens solo aparece en el nombre del modelo; no se verifica en la model card, por lo que debe comprobarse empíricamente.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado conviene revisar también las condiciones del modelo base de IBM.
- El autor `alphaedge-ai` no es el desarrollador original (IBM); la calidad del proceso de trimming no está auditada por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-nld-32768
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
- Imagen de estadísticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/granite-embedding-107m-32768.png
