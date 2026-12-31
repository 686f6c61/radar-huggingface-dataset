# mradermacher/octen-embedding-8b-icd10-vi-GGUF

## Resumen

`mradermacher/octen-embedding-8b-icd10-vi-GGUF` es una coleccion de cuantizaciones en formato GGUF generadas por el usuario mradermacher a partir del modelo `hoanganhpham/octen-embedding-8b-icd10-vi`. Se trata de un modelo de embedding de aproximadamente 7.567 millones de parametros, orientado a tareas de extraccion de caracteristicas (feature-extraction) y, por el nombre del modelo base, especializado en codificacion clinica CIE-10 (ICD-10) en vietnamita.

El modelo base parece estar construido sobre una arquitectura de tipo transformer de 8B parametros adaptada para generar representaciones vectoriales de texto, con aplicacion especifica al dominio sanitario y a la terminologia ICD-10 en vietnamita. La relevancia de esta publicacion reside en que facilita el despliegue local del modelo mediante llama.cpp y herramientas compatibles con GGUF, sin necesidad de GPU de gran memoria, al ofrecer cuantizaciones desde 2 bits hasta 16 bits.

No se dispone de informacion detallada sobre el entrenamiento, la licencia ni los idiomas declarados en la model card del repositorio, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de embedding; detalles no disponibles) |
| Parametros totales | 7.567.295.488 (~7,57B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible (el nombre sugiere vietnamita, sin confirmar en metadatos) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con convert_type hf) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `hoanganhpham/octen-embedding-8b-icd10-vi`, mas alla de que se trata de un modelo de embedding de 8B parametros (7.567.295.488 pesos) y que el repositorio GGUF se genero con `convert_type: hf` y `quantize_version: 2`. No se especifica si emplea atencion completa, atencion lineal u otra variante, ni el numero de capas, dimensiones ocultas o cabezas de atencion.

Tampoco se dispone de datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF, DPO o entrenamiento contrastivo especifico para embeddings. El sufijo `icd10-vi` sugiere un ajuste orientado a terminologia CIE-10 en vietnamita, pero no hay documentacion que confirme el proceso.

## Capacidades

- Generacion de embeddings de texto para tareas de recuperacion, similitud semantica y clasificacion (pipeline feature-extraction).
- Especializacion probable en terminologia clinica CIE-10 (ICD-10) y textos en vietnamita, segun el nombre del modelo.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`) y con el ecosistema GGUF (llama.cpp y derivados).
- Soporte de cuantizaciones de 2 a 16 bits para adaptar el modelo a distintos presupuestos de memoria.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Busqueda semantica en historiales clinicos: el modelo puede indexar notas medicas y recuperar registros similares mediante similitud coseno sobre embeddings, aprovechando su ajuste al dominio ICD-10 en vietnamita.
- Codificacion automatica de diagnosticos: dado un texto clinico en vietnamita, generar embeddings y compararlos con los de codigos CIE-10 para sugerir la codificacion mas probable en un sistema de facturacion o registro sanitario.
- Deduplicacion de registros medicos: detectar entradas duplicadas o casi duplicadas en bases de datos hospitalarias comparando embeddings de descripciones de diagnosticos.
- Sistemas de recomendacion de literatura clinica: recuperar articulos o guias relacionadas con un diagnostico CIE-10 concreto a partir de la representacion vectorial de la consulta.
- Clasificacion de tickets o consultas sanitarias: agrupar mensajes de pacientes por categoria diagnostica usando embeddings como entrada a un clasificador ligero.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M o Q3_K_M permiten ejecutar el modelo en CPU o GPU consumer para prototipos de recuperacion de informacion sin infraestructura de gran escala.
- Filtrado de conjuntos de datos clinicos: identificar y separar documentos relevantes para ICD-10 dentro de corpus mas amplios mediante busqueda vectorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en x-f16, aproximadamente 15 GB solo para pesos (7,57B x 2 bytes); en Q8_0, ~8 GB; en Q4_K_M, ~4,5-5 GB; en Q2_K, ~2,5-3 GB. Hay que anadir memoria para el contexto y el almacenamiento de embeddings generados.
- GPU recomendadas: para x-f16, A100 40GB, H100 o RTX 4090 24GB; para Q8_0, RTX 4090 o A6000; para Q4_K_M, RTX 3080/4070 o superiores.
- Cabe en GPU consumer: si, en cuantizaciones Q4_K_M o inferiores cabe en GPUs de 8-12 GB; en Q8_0 requiere al menos 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia de Hugging Face.
- Latencia y throughput estimados: no disponibles. Al tratarse de un modelo de embedding, el coste por documento depende de la longitud de entrada y del batch; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/octen-embedding-8b-icd10-vi-GGUF | ~7,57B | no disponible | no disponible | GGUF | Cuantizaciones de un embedding 8B especializado en ICD-10 en vietnamita |
| hoanganhpham/octen-embedding-8b-icd10-vi | ~7,57B | no disponible | no disponible | safetensors (probable, segun convert_type hf) | Modelo base del que derivan estas cuantizaciones |
| BAAI/bge-large-en-v1.5 | ~335M | 512 tokens | MIT | safetensors, GGUF | Embedding generalista en ingles, mucho mas pequeno |
| intfloat/multilingual-e5-large | ~560M | 512 tokens | MIT | safetensors | Embedding multilingue generalista, sin especializacion clinica |

La comparativa con modelos de la misma categoria (embeddings de 8B especializados en dominio clinico vietnamita) no esta disponible en la informacion proporcionada; las alternativas listadas son referencias generalistas de menor tamano y no directamente equivalentes.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo; al estar orientado a terminologia clinica en vietnamita, es previsible un rendimiento inferior en otros idiomas y dominios.
- Riesgo de alucinacion: al ser un modelo de embedding, no genera texto, pero las representaciones pueden no capturar matices clinicos fuera del dominio ICD-10.
- Limitaciones de contexto: la longitud maxima de contexto no esta documentada, lo que impide garantizar el comportamiento con documentos largos.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial sin consultar el repositorio del modelo base.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (31 de diciembre de 2026), lo que sugiere una publicacion reciente y sin validacion comunitaria.
- El modelo base no incluye documentacion detallada en la informacion disponible, por lo que conviene revisar `hoanganhpham/octen-embedding-8b-icd10-vi` antes de usarlo en entornos reales.
- El tamano del repositorio (68,1 GB) refleja la suma de todas las cuantizaciones; descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/octen-embedding-8b-icd10-vi-GGUF
- Modelo base: https://huggingface.co/hoanganhpham/octen-embedding-8b-icd10-vi
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
