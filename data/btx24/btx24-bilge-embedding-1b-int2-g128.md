# BTX24/BTX24-Bilge-Embedding-1B-INT2-G128

## Resumen

BTX24-Bilge-Embedding-1B-INT2-G128 es una cuantizacion experimental de 2 bits del modelo de embeddings turco Bilge-embedding-1B, desarrollado originalmente por TUBITAK BILGEM y cuantizado por el usuario BTX24. El modelo transforma texto en turco en vectores densos de 2048 dimensiones, normalizados en L2, y esta pensado para tareas de recuperacion de informacion y busqueda semantica en ese idioma. Su interes principal es el tamano: los pesos ocupan 321,36 MiB, un 86,71 % menos que la version BF16 de origen (2418,64 MiB).

La cuantizacion aplica 2 bits por peso con codigos que seleccionan entre cuatro niveles (-3, -1, +1, +3) y una escala FP16 compartida por grupos de 128 valores consecutivos (G128). Solo se cuantizan las capas lineales y la tabla de embeddings de tokens; el resto de tensores se mantienen en la precision original. El modelo se distribuye con codigo personalizado (`custom_code`) que descomprime las matrices a coma flotante en tiempo de ejecucion.

Es relevante ahora porque demuestra un compromiso extremo entre compresion y calidad en el ambito de los embeddings multilingues, aunque con una perdida de rendimiento notable: en la propia evaluacion del autor, solo acierta el primer documento correcto en 2 de 4 consultas, frente a 4 de 4 del modelo BF16. Se trata de una version experimental, no de un sustituto directo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para embeddings (derivada de Bilge-embedding-1B); pesos lineales y tabla de embeddings cuantizados a INT2, resto en precision original |
| Parametros totales | 1B (modelo base Bilge-embedding-1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT2 con grupos de 128 valores (G128), escala FP16 por grupo; el autor publica tambien variantes G32, G64 y G256 |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (license: other) |
| Formato de pesos | safetensors con codigo personalizado (`bilge_lowbit.TextEncoder`); tamano de repo 0,3 GB |
| Dimension del embedding | 2048, normalizado L2 |
| Tareas de codificacion | `query` y `document` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint BILGEM-AI/Bilge-embedding-1B (revision `fe3d333f21dca7dc28d62bffc9d9a8660f2efd16`). La arquitectura subyacente es un transformer encoder de aproximadamente 1000 millones de parametros orientado a generar embeddings de frases en turco, con salida de 2048 dimensiones y normalizacion L2. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset del modelo base.

La innovacion tecnica esta en el esquema de cuantizacion. Cada peso se representa con un codigo de 2 bits que elige uno de cuatro niveles simetricos (-3, -1, +1, +3). El convertidor determina la escala de cada grupo mediante cuatro actualizaciones de minimos cuadrados. Con G128, cada fila de una matriz de pesos comparte una escala FP16 por cada 128 valores consecutivos; por ejemplo, una fila de 2048 columnas contiene 16 escalas. En un grupo completo, los codigos ocupan 32 bytes y la escala 2 bytes. En inferencia, el valor aproximado de un peso se obtiene multiplicando el nivel elegido por la escala del grupo. La cuantizacion se aplica a las capas lineales y a la tabla de embeddings de tokens; el runtime de PyTorch descomprime cada matriz lineal a coma flotante bajo demanda y, en la tabla de embeddings, solo materializa las filas utilizadas.

## Capacidades

- Generacion de embeddings de texto en turco: convierte frases y documentos en vectores de 2048 dimensiones normalizados en L2.
- Recuperacion de informacion y busqueda semantica: soporta codificacion diferenciada por tarea (`query` frente a `document`) para sistemas de ranking por similitud coseno.
- Similitud semantica y deduplicacion de textos en turco.
- Agrupamiento y clasificacion no supervisada de documentos mediante vectores.
- No soporta generacion de texto, razonamiento generativo, codigo ni matematicas: es un modelo exclusivamente de extraccion de caracteristicas.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al turco segun la model card.

## Casos de uso

- Busqueda semantica en turco con recursos muy limitados: el modelo permite montar un indice vectorial de 2048 dimensiones en entornos con poca memoria, ya que los pesos ocupan unos 321 MiB, y codificar consultas y documentos con las tareas `query` y `document`.
- Recuperacion en asistentes de atencion al cliente en turco: el autor demuestra su uso sobre un pequeno corpus de FAQs de logistica y cuentas, aunque con aciertos parciales; es adecuado solo como prototipo o con reranking posterior.
- Deduplicacion de articulos y noticias en turco: comparar embeddings de pares de textos y aplicar un umbral de similitud coseno para detectar contenido repetido.
- Clasificacion y agrupamiento de tickets de soporte: generar embeddings de cada ticket y aplicar clustering (k-means) o un clasificador ligero sobre los vectores.
- Filtrado previo en pipelines de RAG en turco: usar el modelo como primera etapa de recuperacion barata en memoria y refinar con un cross-encoder o un modelo de mayor precision.
- Despliegue en dispositivos de borde o entornos sin GPU: al ocupar 0,3 GB, puede ejecutarse en CPU o en GPUs de consumo modestas para indexar corpus de tamano medio.
- Experimentacion en investigacion sobre cuantizacion extrema: sirve como referencia para estudiar la degradacion de calidad de embeddings a 2 bits con distintos tamanos de grupo (G32, G64, G128, G256).

## Benchmarks y rendimiento

El autor publica una evaluacion propia de recuperacion en turco con cuatro consultas y cinco documentos, codificando consultas con `task="query"` y documentos con `task="document"`, y ordenando por similitud coseno:

| Version | Pesos (MiB) | Primer documento correcto | Mismo primer documento que BF16 | Similitud coseno de consultas | Similitud coseno de documentos | MRR@5 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 2418,64 | 4/4 | 4/4 | 1,000000 | 1,000000 | no disponible |
| INT2-G32 | 378,04 | 3/4 | 3/4 | 0,389536 | 0,497616 | 0,875000 |
| INT2-G64 | 340,26 | 2/4 | 2/4 | 0,307231 | 0,435654 | no disponible |
| INT2-G128 | 321,36 | 2/4 | 2/4 | 0,290951 | 0,409074 | 0,750000 |
| INT2-G256 | 311,91 | 2/4 | 2/4 | 0,238826 | 0,416953 | 0,708333 |

El autor advierte de que se trata de una prueba pequena (cuatro consultas) y que no se incluyen mediciones completas sobre TQuAD ni SciFact-TR. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo cual es esperable en un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 321,36 MiB en disco; el runtime descomprime matrices lineales a coma flotante bajo demanda, por lo que el pico de memoria es superior al tamano del fichero, aunque muy por debajo del modelo BF16 (2418,64 MiB).
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el modelo puede ejecutarse en GPUs de consumo como RTX 3060, RTX 4060 o superiores sin problemas.
- Cabe en GPU de consumo: si, con holgura; tambien es viable en CPU para cargas moderadas.
- Opciones de despliegue: el autor proporciona un runtime propio en PyTorch (`bilge_lowbit.TextEncoder`) que requiere `transformers==4.57.1`, `accelerate`, `safetensors` y `huggingface_hub<1`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Pesos | Licencia | Notas |
|---|---|---|---|---|---|---|
| BTX24-Bilge-Embedding-1B-INT2-G128 | 1B | no disponible | 2048 | 321,36 MiB | bilge-community-1.0 | Cuantizacion experimental INT2; 2/4 aciertos en la prueba del autor |
| BILGEM-AI/Bilge-embedding-1B (BF16) | 1B | no disponible | 2048 | 2418,64 MiB | bilge-community-1.0 | Modelo base; 4/4 aciertos en la misma prueba |
| BTX24-Bilge-Embedding-1B-INT2-G32 | 1B | no disponible | 2048 | 378,04 MiB | bilge-community-1.0 | Variante con grupos mas pequenos; 3/4 aciertos y MRR@5 de 0,875 |

No se dispone de datos sobre otros modelos de embeddings en turco comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad significativa: en la prueba del autor, el modelo solo acierta el primer documento correcto en 2 de 4 consultas, frente a 4 de 4 del BF16; la similitud coseno media con los vectores BF16 cae a 0,29 en consultas y 0,41 en documentos.
- Version experimental: el propio autor la califica como tal y advierte de fallos de ranking; no debe usarse como sustituto directo del modelo base en produccion sin validacion adicional.
- Evaluacion muy limitada: solo cuatro consultas y cinco documentos; no hay mediciones sobre TQuAD ni SciFact-TR.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de recuperacion incorrecta de documentos relevantes.
- Cobertura idiomatica restringida al turco; no se garantiza un comportamiento adecuado en otros idiomas.
- Licencia `bilge-community-1.0`: es una licencia propia con condiciones especificas de uso y atribucion; es necesario revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de un uso comercial.
- Requiere codigo personalizado (`custom_code`) y versiones concretas de dependencias (`transformers==4.57.1`, `huggingface_hub<1`), lo que complica la integracion en stacks estandar.
- El pico de memoria en inferencia es mayor que el tamano en disco por la descompresion bajo demanda de las matrices lineales.
- Sin descargas ni likes en Hugging Face en el momento de la consulta: ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT2-G128
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Revision del modelo base utilizada: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/tree/fe3d333f21dca7dc28d62bffc9d9a8660f2efd16
- Resultados de recuperacion del autor: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT2-G128/blob/main/retrieval_results.json
- Licencia Bilge: https://bilge.gov.tr/license/
- Licencia del modelo: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT2-G128/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT2-G128/blob/main/NOTICE
- Marcas registradas: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT2-G128/blob/main/TRADEMARK.md
