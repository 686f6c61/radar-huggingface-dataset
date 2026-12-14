# alphaedge-ai/multilingual-e5-small-tgk-32768

## Resumen

multilingual-e5-small-tgk-32768 es un modelo de embeddings de frases (sentence-similarity) derivado de intfloat/multilingual-e5-small mediante la técnica de *trimming* de vocabulario, especializado en el idioma tayiko (código ISO `tg`). Lo publica el usuario alphaedge-ai y reduce el vocabulario original de 250.037 tokens a 32.768, lo que recorta el tamaño del modelo un 70,91 % (de 117.653.760 a 34.222.464 parámetros) y deja el repositorio en unos 0,1 GB. La arquitectura subyacente es BERT (transformer encoder bidireccional) con pooling para generar embeddings normalizados.

El objetivo es ofrecer un encoder de recuperación y similitud semántica mucho más ligero para tayiko, manteniendo un rendimiento cercano al del modelo original en ese idioma. Es relevante para despliegues con recursos limitados o para indexar grandes volúmenes de texto tayiko en sistemas de búsqueda semántica, RAG o deduplicación, donde el coste de memoria y el tamaño del vocabulario importan.

La contrapartida es explícita en la model card: al eliminar los tokens poco frecuentes en tayiko, el modelo pierde competencia multilingüe y no debe usarse para otros idiomas. La licencia MIT facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional) con pooling de embeddings |
| Parametros totales | 34.222.464 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | tayiko (`tg`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | no disponible |
| Vocabulario | 32.768 tokens (original: 250.037) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-small, un encoder BERT multilingüe entrenado con objetivos de contrastive learning para embeddings de texto (pares consulta-documento). Sobre esa base, alphaedge-ai aplica la técnica de trimming descrita en el blog de Hugging Face: se seleccionan los tokens del vocabulario más relevantes para tayiko a partir de un corpus de minería de 200.000 textos del dataset lbourdois/fineweb-2-trimming, se recorta la matriz de embeddings y las capas asociadas, y se obtiene un modelo de 32.768 tokens de vocabulario.

No se documenta en la información disponible si hubo reentrenamiento posterior al recorte, cuántas épocas, ni qué datos adicionales se usaron. La model card indica que el modelo recortado "debería comportarse de forma similar al original" en tayiko, pero no aporta métricas que lo respalden.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación de información en tayiko.
- Codificación separada de consultas (`encode_query`) y documentos (`encode_document`), siguiendo el esquema de E5.
- Búsqueda semántica y ranking por similitud coseno sobre corpus en tayiko.
- Deduplicación y agrupamiento de textos tayikos por cercanía vectorial.
- Integración con sentence-transformers y con text-embeddings-inference (endpoints compatibles).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- Capacidad multilingüe muy limitada: solo tayiko de forma fiable.

## Casos de uso

- Búsqueda semántica en tayiko: indexar documentos tayikos y recuperar los más relevantes para una consulta mediante similitud de embeddings; el tamaño reducido permite índices vectoriales más pequeños y menor coste de memoria.
- RAG sobre corpus tayikos: usar el modelo como retriever en pipelines de generación aumentada, alimentando un LLM generativo con fragmentos recuperados; su bajo footprint permite ejecutarlo junto al generador en la misma GPU.
- Deduplicación de datasets tayikos: calcular embeddings de millones de registros y agrupar por similitud para eliminar duplicados antes del entrenamiento, aprovechando el reducido tamaño del vocabulario.
- Moderación y clustering de contenido: agrupar mensajes o artículos tayikos por temática para análisis de tendencias o filtrado.
- Búsqueda en atención al cliente: motor de recuperación de FAQs o artículos de ayuda en tayiko dentro de un chatbot, con latencia baja por el tamaño del modelo.
- Sistemas de recomendación de contenido textual: similitud entre artículos o publicaciones en tayiko para sugerir lecturas relacionadas.
- Despliegue en entornos con recursos limitados: servir el modelo en CPU o GPUs de gama baja mediante text-embeddings-inference para APIs de embeddings a bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (34,2 M de parámetros); en fp16 alrededor de 70 MB de pesos.
- Cabe holgadamente en cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para cargas moderadas.
- GPU recomendadas: no requiere GPU dedicada; para alto throughput, A10, L4 o T4 son suficientes.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (compatible con endpoints), y exportación a ONNX si se necesita.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera un throughput alto en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| multilingual-e5-small-tgk-32768 | 34,2 M | 32.768 | tayiko | MIT | no disponible |
| intfloat/multilingual-e5-small (original) | 117,7 M | 250.037 | multilingüe (incluye tayiko) | MIT | 512 tokens (según model card original) |
| intfloat/multilingual-e5-base | no disponible | no disponible | multilingüe | MIT | 512 tokens (según model card original) |

El modelo recortado ofrece un 70,91 % menos de parámetros que el original a cambio de perder cobertura multilingüe; para tayiko exclusivamente es la opción más ligera de la familia E5. Para otros idiomas, el original sigue siendo la referencia.

## Limitaciones y advertencias

- Solo está optimizado para tayiko; el rendimiento en otros idiomas puede degradarse notablemente al haberse eliminado tokens de sus vocabularios.
- No hay benchmarks publicados que confirmen la equivalencia de rendimiento con el original en tayiko.
- Es un modelo de embeddings, no generativo: no produce texto ni razona.
- Riesgo de sesgos heredados del corpus fineweb-2 y del modelo base multilingüe; no se documenta ninguna mitigación.
- La longitud máxima de contexto no se especifica en la información disponible; conviene asumir la del modelo base (512 tokens) hasta verificación.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El modelo tiene pocas descargas (29) y ningún like en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-small-tgk-32768
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Multilingual E5: https://arxiv.org/abs/2402.05672
