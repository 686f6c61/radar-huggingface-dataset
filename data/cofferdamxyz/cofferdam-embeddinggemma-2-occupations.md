# cofferdamxyz/cofferdam-embeddinggemma-2-occupations

## Resumen

Cofferdam EmbeddingGemma 2 Occupations es un modelo de embeddings de frases (sentence-transformers) obtenido mediante fine-tuning de google/embeddinggemma-2, desarrollado por cofferdamxyz para la competición White Circle Halo. Su funcion es mapear una frase libre en lenguaje natural (un titulo de puesto, una habilidad descrita con las propias palabras del usuario, en cualquiera de los idiomas de ESCO) al concepto de ocupacion o habilidad correspondiente, mediante busqueda del vecino mas cercano sobre las etiquetas de una clasificacion estandarizada.

El modelo resuelve un problema concreto de normalizacion semantica: alinear vocabulario libre de candidatos, ofertas o curriculos con taxonomias formales como ESCO v1.2.1 y O*NET 31.0. Con 744.371.512 parametros y una arquitectura derivada de Gemma 2 adaptada a embeddings, se entrena especificamente para similitud semantica multilingue en el dominio laboral, con un maximo de 64 tokens por entrada.

Es relevante por su rendimiento medido: sobre 5.890 consultas de test retenidas (conceptos no vistos en entrenamiento), mejora el recall@1 global del 0,880 al 0,920 y el recall@1 en habilidades del 0,892 al 0,941 respecto al modelo base, manteniendo la licencia Apache 2.0 y compatibilidad con el ecosistema sentence-transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de Gemma 2 (embedding_gemma2), pooling medio |
| Parametros totales | 744.371.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite las cuantizaciones estandar de sentence-transformers/transformers) |
| Idiomas soportados | multilingue (idiomas de la clasificacion ESCO) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-2, un encoder transformer de tipo Gemma 2 orientado a la generacion de embeddings, y se ajusta con Halo 1.3.1 (`halo launch embedding`) sobre una NVIDIA B200. El entrenamiento usa 42.488 tripletas compuestas por una consulta, la etiqueta preferida de su concepto y la etiqueta del negativo mas duro bajo el modelo original. La funcion de perdida combina multiple-negatives ranking loss dentro de una Matryoshka loss evaluada a 768, 512, 256 y 128 dimensiones, de modo que los vectores truncados siguen siendo utiles para recuperacion a menor dimensionalidad.

Los hiperparametros son batch 64, learning rate 2e-5, una epoca (664 pasos), pooling medio y longitud maxima de 64 tokens. Solo se emplean conceptos del lado de entrenamiento; los conceptos de test nunca aparecen en el entrenamiento. Los datos proceden exclusivamente de clasificaciones publicas (ESCO v1.2.1 y O*NET 31.0), sin datos personales, curriculos ni anuncios de empleo. El modelo espera los prompts propios de EmbeddingGemma 2: `task: search result | query: ` para la frase y `title: none | text: ` para las etiquetas.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion por vecino mas cercano.
- Mapeo de titulos de puesto y habilidades en lenguaje libre a conceptos de ESCO y O*NET.
- Soporte multilingue segun los idiomas cubiertos por la clasificacion ESCO.
- Vectores truncables (Matryoshka) a 768, 512, 256 y 128 dimensiones con calidad degradada de forma controlada.
- Recuperacion de conceptos de habilidad y de ocupacion (dos subconjuntos evaluados por separado).
- Integracion con sentence-transformers (`encode_query`, `encode_document`, `similarity`).
- No soporta tool calling, agentes ni generacion de texto: es un modelo puramente de embeddings.

## Casos de uso

- Normalizacion de ofertas de empleo: convertir titulos de puesto redactados libremente en codigos ESCO/O*NET mediante busqueda del vecino mas cercano sobre las etiquetas, usando `encode_query` para el titulo y `encode_document` para el catalogo de conceptos.
- Enriquecimiento de curriculos y perfiles: mapear habilidades descritas por el candidato a conceptos estandarizados de habilidad, aprovechando la mejora de recall@1 en el subconjunto de skills (0,941 frente a 0,892 del modelo base).
- Busqueda semantica en portales de empleo: indexar ofertas por concepto normalizado y permitir consultas en lenguaje natural que recuperen ofertas del mismo concepto aunque usen sinonimos o idiomas distintos.
- Analitica de mercado laboral: agregar ofertas y demandas por concepto ESCO para medir brechas de habilidades por region o sector con una taxonomia comun.
- Deduplicacion y clustering de titulos: agrupar variantes de un mismo puesto (por ejemplo, expresiones coloquiales frente a denominaciones formales) usando similitud coseno sobre los embeddings.
- Sistemas de recomendacion de formacion: dada una habilidad que el usuario declara, recuperar el concepto estandar y enlazarlo con cursos o certificaciones asociados a ese concepto.
- Despliegue en pipelines de bajo coste: con vectores de 128 o 256 dimensiones se reduce el almacenamiento y el coste de busqueda en indice vectorial manteniendo recuperacion utilizable.

## Benchmarks y rendimiento

Consultas de test retenidas (5.890, sobre conceptos no vistos en entrenamiento). Una consulta es correcta en k cuando su concepto esta entre los k primeros encontrados, excluyendo su propia etiqueta. Intervalos al 95 % remuestreando conceptos.

| Metrica | EmbeddingGemma 2 original | Este modelo | Diferencia |
|---|---|---|---|
| recall@1, global | 0,880 | 0,920 | +0,040 (+0,033 a +0,047) |
| recall@5, global | 0,973 | 0,983 | +0,010 (+0,006 a +0,013) |
| recall@1, habilidades (4.573) | 0,892 | 0,941 | +0,049 (+0,041 a +0,058) |
| recall@1, ocupaciones (1.317) | 0,837 | 0,847 | +0,010 (-0,005 a +0,026) |

La mejora en ocupaciones no es estadisticamente significativa (el intervalo incluye el cero); la mejora en habilidades y global si lo es.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 GB en fp16 para los 744 millones de parametros; en fp32 alrededor de 3 GB. Los pesos del repositorio ocupan 1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16; el entrenamiento se realizo en una NVIDIA B200.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con 8 GB o mas.
- Opciones de despliegue: sentence-transformers (referencia), transformers, y servidores de embeddings compatibles con el ecosistema (por ejemplo, Text Embeddings Inference). No se documenta soporte GGUF ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible. La longitud maxima de 64 tokens reduce el coste por secuencia en comparacion con modelos de contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cofferdam-embeddinggemma-2-occupations | 744 M | 64 tokens | Embeddings de dominio laboral (ESCO/O*NET) | Apache 2.0 | Hugging Face |
| google/embeddinggemma-2 (base) | 744 M | no disponible | Embeddings generales multilingues | no disponible en la informacion | Hugging Face |
| Otros modelos de embeddings de dominio laboral | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con alternativas especializadas en taxonomias laborales no esta documentada en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo produce embeddings; no genera texto ni razona de forma explicita. No debe usarse como sustituto de un LLM generativo.
- Longitud maxima de 64 tokens: frases o descripciones mas largas se truncan, lo que puede degradar la recuperacion.
- La mejora en recuperacion de ocupaciones no es concluyente (intervalo de confianza que incluye el cero); el beneficio principal se concentra en habilidades.
- Entrenado sobre ESCO v1.2.1 y O*NET 31.0; conceptos fuera de esas taxonomias o denominaciones muy alejadas del vocabulario de entrenamiento pueden recuperarse mal.
- Riesgo de confusion entre conceptos proximos (por ejemplo, habilidades relacionadas dentro de la misma familia) en vectores truncados a 128 dimensiones.
- La model card advierte de que ESCO ha sido modificado y adaptado sin revision ni aval de la Comision Europea; O*NET es marca de USDOL/ETA y las modificaciones no han sido aprobadas por dicha entidad.
- Licencia Apache 2.0 permite uso comercial, pero el uso de los datos ESCO/O*NET subyacentes queda sujeto a sus propios terminos (O*NET bajo CC BY 4.0; ISCO-08 con copyright de la OIT para codigos y titulos de grupo).
- No se documentan evaluaciones de sesgo; al operar sobre taxonomias laborales puede heredar sesgos de genero o culturales presentes en las etiquetas y descripciones de origen.
- No se han publicado datos de latencia ni throughput en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cofferdamxyz/cofferdam-embeddinggemma-2-occupations
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Dataset de recuperacion: https://huggingface.co/datasets/cofferdamxyz/cofferdam-retrieval-data
- Repositorio de Halo: https://github.com/whitecircle/halo
