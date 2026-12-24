# hf-index-slots/distil-embedder-r004037d0

## Resumen

Distil-embedder-r004037d0 es un modelo compacto de embeddings de frases (sentence embeddings) multilingue en ingles y aleman, destilado del modelo docente `Qwen/Qwen3-Embedding-0.6B` por el usuario `hf-index-slots`. Su proposito es la recuperacion de informacion en centros de ayuda (help-centre retrieval) en aleman e ingles, tanto para consultas de busqueda web como para documentos con estructura de categoria y respuesta. La tarea declarada en el Hub es `sentence-similarity`, y los pesos se distribuyen en formato safetensors compatibles con la libreria `sentence-transformers`.

Arquitectonicamente es un encoder BERT de 3 capas, con tamano oculto de 384 y 12 cabezas de atencion. El recuento de parametros en el Hub es de 9.509.376, cifra que incluye la tabla de embeddings de 10.000 x 384. El vector de salida es de 384 dimensiones, normalizado en L2, y la longitud maxima de secuencia (entrenamiento e inferencia) es de 384 tokens. No requiere `trust_remote_code`.

La relevancia actual es doble: por un lado, es un ejemplo de destilacion de un modelo de embeddings de ~0,6B a un encoder de 3 capas, con la consiguiente reduccion de coste de inferencia; por otro, incorpora un prompt de consulta especifico (`query`) heredado del docente, lo que permite distinguir el tratamiento de queries y documentos al indexar. El repositorio tiene 0 descargas y 0 likes, y el tamano del repo figura como 0.0 GB, por lo que se trata de un artefacto recien publicado sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder BERT de 3 capas, hidden size 384, 12 cabezas de atencion |
| Parametros totales | 9.509.376 (incluye la tabla de embeddings de 10.000 x 384) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens (maximo en entrenamiento e inferencia) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Multilingue; tags de idioma: ingles y aleman |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Dimension del embedding | 384, normalizado en L2 (ranking por similitud coseno) |
| Libreria / pipeline | `sentence-transformers` / `sentence-similarity` |
| Tags adicionales | `feature-extraction`, `text-embeddings-inference`, `endpoints_compatible` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de encoder BERT de solo 3 capas con dimension oculta de 384 y 12 cabezas de atencion. La cabeza de embeddings tiene un vocabulario de 10.000 tokens, lo que explica la mayor parte de los 9,5M de parametros. La salida de 384 dimensiones se normaliza en L2, de modo que el ranking entre queries y documentos se realiza con similitud coseno. La longitud maxima de secuencia es de 384 tokens, suficiente para fragmentos de categoria mas respuesta pero no para documentos largos sin trocear.

El entrenamiento se realizo mediante destilacion por similitud del docente (`Qwen/Qwen3-Embedding-0.6B`, ~0,6B parametros) sobre los datos de help-centre proporcionados, sus variantes traducidas y parafraseadas, y datos publicos de replay de frases paralelas ingles-aleman. Para las queries se reutiliza la instruccion de busqueda web del docente, almacenada como prompt `query`; los documentos se formatean como categoria, salto de linea y respuesta. No se indica en la informacion disponible si hubo etapas de RLHF o DPO ni numero de tokens de entrenamiento.

## Capacidades

- Generacion de embeddings de frases de 384 dimensiones, normalizados en L2, para similitud semantica y recuperacion densa por similitud coseno.
- Asimetria query/documento: dispone de prompts separados para codificar consultas (`encode_query`) y documentos (`encode_document`), lo que permite reflejar la estructura categoria + respuesta.
- Multilingue en ingles y aleman, orientado a pares linguisticos de centros de ayuda.
- Extraccion de caracteristicas (`feature-extraction`) como uso alternativo al de similitud de frases.
- Compatibilidad con `text-embeddings-inference` y con endpoints del Hub, lo que facilita el despliegue como servicio de embeddings.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso, vision ni audio. Su capacidad se limita a representar texto en un espacio vectorial.

## Casos de uso

- Busqueda en centros de ayuda (FAQ) aleman/ingles: se indexan los documentos formateados como categoria + respuesta y, en consulta, se codifica la pregunta del usuario con el prompt `query`; la recuperacion se hace ordenando por similitud coseno sobre los 384 tokens de maximo.
- Clasificacion y enrutado de tickets de soporte: los embeddings de las incidencias se comparan con prototipos de cada categoria (facturacion, servicios legales, regulacion) para asignar una cola o un agente.
- Deduplicacion y agrupacion de consultas: agrupar cientos de preguntas equivalentes en aleman o ingles mediante clustering por similitud coseno antes de alimentar una base de conocimiento.
- Recomendacion de articulos relacionados en paginas de ayuda: calcular la similitud entre el articulo actual y el resto del corpus para mostrar enlaces de "contenido relacionado".
- Enrutado de consultas entre versiones linguisticas: dado que soporta ingles y aleman, detectar equivalencias entre articulos traducidos y localizar variantes desactualizadas de un par.
- Recuperacion de pocos recursos para RAG: actua como primer recuperador de un pipeline RAG donde el contexto recuperado lo consume despues un LLM generativo; su tamano de 9,5M y 384 dimensiones reduce el coste de indexacion y almacenamiento.
- Capa de memoria semantica en agentes: almacenar interacciones previas en un indice vectorial y recuperar las tres mas similares antes de generar una respuesta de ayuda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al ser un encoder de 9,5M de parametros, los pesos en fp32 ocupan aproximadamente 38 MB (9,5M x 4 bytes) y en fp16/BF16 unos 19 MB, sin contar las activaciones.
- Inferencia en CPU viable: con secuencias de hasta 384 tokens el coste por lote es bajo; puede ejecutarse con `sentence-transformers` sobre CPU para conjuntos pequenos.
- Cabe sobradamente en cualquier GPU consumer: RTX 3060, RTX 4070, RTX 4090 y GPUs integradas con al menos 1-2 GB de VRAM asignables, incluyendo el batch de consultas de ejemplo (batch_size=32).
- GPU recomendadas para produccion: GPU consumer mediana o cualquier acelerador de datacenter (A10G, L4, A100, H100); el cuello de botella sera el throughput del servicio y no la memoria, dado el tamano del modelo.
- Opciones de despliegue: `sentence-transformers` en Python, `text-embeddings-inference` (el tag del modelo lo indica) y endpoints compatibles del Hub. No se indica soporte concreto con vLLM, llama.cpp u Ollama en la informacion proporcionada, y al tratarse de un encoder BERT en safetensors no se publican pesos GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| distil-embedder-r004037d0 (este) | 9,5M | 384 tokens | Ingles, aleman | No disponible | Encoder BERT de 3 capas, destilado de Qwen3-Embedding-0.6B; 0 descargas, sin validacion publica |
| Qwen/Qwen3-Embedding-0.6B (docente) | ~0,6B | No disponible en la informacion | Multilingue | No disponible en esta ficha | Modelo docente; mayor coste de inferencia, uso recomendado como referencia de calidad |
| Encoders multilingues del ecosistema sentence-transformers | Variable (decenas a cientos de millones) | Variable | Multilingue | Variable | Alternativas de proposito general; no se dispone de datos concretos en la informacion proporcionada para comparar cifras |

No hay benchmarking publicado del modelo que permita comparar rendimiento frente a estas alternativas; la unica relacion documentada es docente-alumno con `Qwen/Qwen3-Embedding-0.6B`.

## Limitaciones y advertencias

- Licencia no disponible: sin licencia explicita no se puede asumir uso comercial; hay que contactar al autor antes de integrarlo en producto.
- Repositorio sin traccion: 0 descargas, 0 likes y creado el 2026-12-24; no existe validacion comunitaria ni historial de uso.
- Entrenado sobre muestras de help-centre y datos paralelos ingles-aleman; el dominio fuera de ese ambito (texto tecnico denso, codigo, idiomas distintos de ingles y aleman) esta sin evaluar.
- Contexto de solo 384 tokens: documentos largos deben trocearse antes de indexar, con el riesgo de perder informacion contextual entre fragmentos.
- Destilacion de un docente de ~0,6B a un alumno de 9,5M: es esperable que la calidad de recuperacion quede por debajo del docente, aunque no hay datos cuantitativos publicados.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de falsos positivos por similitud coseno en corpus con fragmentos muy parecidos; conviene calibrar un umbral de similitud.
- Sesgos de idioma: el tag linguistico declara multilingue pero la model card solo detalla ingles y aleman; en otros idiomas no hay garantias de calidad.
- El modelo depende de una instruccion de prompt `query` concreta heredada del docente; cambiar o eliminar ese prompt en produccion puede degradar la esperanza de recuperacion.
- No requiere `trust_remote_code`, lo que reduce la superficie de riesgo de ejecucion de codigo arbitrario, pero los pesos no estan auditados por terceros en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/distil-embedder-r004037d0
- Repositorio docente citado en la model card: Qwen/Qwen3-Embedding-0.6B (referencia en el Hub; no se proporciona URL directa en la informacion).
- No se han encontrado en la busqueda web otros enlaces (paper, blog, demo, repositorio) en la informacion proporcionada.
