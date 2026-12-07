# iamtatsuki05/Qwen2.5-Bi-EN-0.5B

## Resumen

Qwen2.5-Bi-EN-0.5B es un modelo de embeddings de frases en ingles construido a partir de Qwen/Qwen2.5-0.5B mediante una adaptacion de estilo LLM2Vec, que convierte un decoder transformer causal en un encoder bidireccional. Lo desarrolla iamtatsuki05 dentro del proyecto MIREI, orientado al analisis comparativo de arquitecturas encoder y decoder para la generacion de representaciones vectoriales de frases. El modelo resuelve la tarea de similitud semantica y recuperacion de informacion (retrieval), no la generacion de texto libre.

El modelo cuenta con 494.032.768 parametros totales (aproximadamente 0,5B sin contar embeddings), una dimension de embedding de 896 y una longitud maxima de secuencia de 32.768 tokens. Usa el tokenizador de Qwen2.5 con un vocabulario de 151.936 entradas y codificacion posicional RoPE. Su interes actual reside en que ofrece representaciones de frases de contexto largo con un coste computacional muy bajo, lo que lo hace adecuado para pipelines de busqueda semantica y clasificacion donde el presupuesto de inferencia es limitado.

La licencia MIT facilita su integracion en productos comerciales, y su compatibilidad con text-embeddings-inference y endpoints simplifica el despliegue como servicio de embeddings. La contrapartida es su alcance limitado al ingles y su tamano reducido, que lo situa por debajo de encoders dedicados de mayor escala en tareas de retrieval exigentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5 adaptada a encoder bidireccional (estilo LLM2Vec) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 896 |
| Tokenizador | Qwen2.5, vocabulario de 151.936 |
| Codificacion posicional | RoPE |
| Metrica de similitud | coseno |
| Libreria | transformers (>= 4.51.0) |
| Dependencias | accelerate >= 1.6.0, sentencepiece >= 0.2.0, flash-attn >= 2.7.3 |
| Tamano del repositorio | 2,0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder causal con atencion por RoPE, y lo transforma en un encoder bidireccional siguiendo el enfoque LLM2Vec: se habilita la atencion bidireccional y se aplica un pooling sobre las representaciones para obtener un unico vector de frase de 896 dimensiones. La model card expone dos metodos de codificacion diferenciados, `encode_query` y `encode_document`, lo que indica un entrenamiento asimetrico orientado a recuperacion, donde consultas y documentos se proyectan en el mismo espacio vectorial pero con instrucciones o prefijos distintos.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La referencia bibliografica asociada (arXiv 2611.41554, "What Makes Decoder-Based Sentence Embeddings Strong? Rethinking Encoder and Decoder Architectures for Sentence Embeddings") sugiere que el entrenamiento se enmarca en un estudio comparativo de arquitecturas encoder frente a decoder para embeddings de frases, pero los hiperparametros concretos no se publican en la model card. El modelo requiere `trust_remote_code=True`, lo que implica que incorpora codigo personalizado para las funciones de codificacion y el pooling.

## Capacidades

- Generacion de embeddings de frases en ingles para similitud semantica y recuperacion densa.
- Codificacion asimetrica mediante `encode_query` y `encode_document`, disenada para escenarios de busqueda.
- Manejo de secuencias de hasta 32.768 tokens, adecuado para documentos largos en una sola pasada.
- Representaciones normalizables y comparables por similitud coseno, integrables en indices vectoriales.
- Extraccion de caracteristicas (`feature-extraction`) para clasificacion, clustering y deduplicacion semantica.
- Compatibilidad con text-embeddings-inference y endpoints, lo que permite exponerlo como API de embeddings.
- No soporta generacion de texto: al ser un encoder bidireccional, no debe emplearse como modelo causal.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (fuera del alcance del modelo).
- Capacidades multilingues: no, solo ingles.
- Capacidades de vision o audio: no.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar manuales y articulos de hasta 32.768 tokens con `encode_document` y consultar con `encode_query`, aprovechando la ventana larga para no fragmentar en exceso.
- Deduplicacion de registros en bases de datos: calcular embeddings de titulos y descripciones y agrupar por similitud coseno para eliminar entradas redundantes en pipelines ETL.
- Clasificacion de tickets de soporte: convertir el texto de cada ticket en un vector de 896 dimensiones y entrenar un clasificador ligero encima, con coste de inferencia minimo por su tamano de 0,5B.
- Motor de recomendacion de contenido: representar articulos y preferencias del usuario en el mismo espacio vectorial y recuperar los candidatos mas proximos por similitud coseno.
- Filtrado previo en sistemas RAG: actuar como recuperador de primera etapa sobre un corpus en ingles, dejando el reranking a un modelo mayor, gracias a su bajo coste y su contexto de 32K.
- Deteccion de plagio o similitud entre documentos: comparar pares de textos largos con una sola pasada por documento y umbral de similitud ajustable.
- Servicio de embeddings en produccion: desplegarlo con text-embeddings-inference detras de una API compatible con endpoints, con requisitos de VRAM muy reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 1 GB para los pesos (494M parametros), con overhead adicional por activaciones que crece con la longitud de secuencia; en la practica, 2-4 GB cubren la mayoria de escenarios.
- En cuantizacion de 8 bits, la huella de pesos baja a aproximadamente 0,5 GB; en 4 bits, a unos 0,25 GB (no se publican artefactos cuantizados oficiales).
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4060, RTX 4090 y superiores son suficientes. En entornos de servidor, A100 o H100 solo tienen sentido para alto throughput agregado.
- Cabe holgadamente en GPU consumer, incluidas GPU de portatil con 6-8 GB de VRAM.
- Opciones de despliegue: transformers con `trust_remote_code=True`, text-embeddings-inference (segun los tags del repositorio) y endpoints compatibles. El uso de flash-attn 2.7.3 o superior es recomendado por el autor; vLLM y llama.cpp no estan documentados para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen2.5-Bi-EN-0.5B | 494M | 32.768 | Ingles | MIT | Encoder bidireccional LLM2Vec |
| Qwen3-Embedding-0.6B | ~600M | 32.768 | Multilingue | Apache 2.0 | Embeddings multilingues |
| BGE-small-en-v1.5 | 33M | 512 | Ingles | MIT | Encoder BERT pequeno |
| E5-base-v2 | 109M | 512 | Ingles | MIT | Encoder BERT |

La comparativa con Qwen3-Embedding-0.6B y BGE/E5 se ofrece como referencia de categoria; los datos de rendimiento de esos modelos no se han verificado en la informacion disponible y no se incluyen cifras. La ventaja diferencial de Qwen2.5-Bi-EN-0.5B es la combinacion de contexto de 32K con licencia MIT y un tamano que permite ejecucion en CPU o GPU de gama baja; su desventaja es la ausencia de soporte multilingue y la falta de benchmarks publicados.

## Limitaciones y advertencias

- Solo soporta ingles; su uso con texto en castellano u otros idiomas producira representaciones de baja calidad.
- No es un modelo generativo: emplearlo para generar texto dara resultados incoherentes por la atencion bidireccional.
- No se han publicado benchmarks, por lo que su calidad relativa frente a encoders consolidados no esta cuantificada.
- Riesgo de sesgos heredados de los datos de entrenamiento de Qwen2.5-0.5B, no evaluado en la model card.
- Posible degradacion del rendimiento en secuencias muy largas pese a la ventana de 32K; no se documenta el comportamiento mas alla de ese limite.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo en produccion.
- Dependencia de flash-attn y de versiones concretas de transformers y accelerate; incompatibilidades de version pueden romper la carga del modelo.
- Aunque la licencia MIT permite uso comercial, el modelo base Qwen2.5-0.5B tiene su propia licencia Apache 2.0; conviene verificar el cumplimiento de ambas.
- Con solo 56 descargas y 0 likes en el momento de la consulta, la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Qwen2.5-Bi-EN-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Paper asociado: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
