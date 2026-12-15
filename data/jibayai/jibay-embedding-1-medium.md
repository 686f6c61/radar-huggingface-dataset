# JibayAi/jibay-embedding-1-medium

## Resumen

Jibay Embedding 1 Medium es un modelo de embeddings de texto multilingue desarrollado por JibayAI, un equipo independiente de desarrollo de IA. Convierte texto en vectores densos normalizados de 256 dimensiones para tareas de similitud semantica, busqueda y recuperacion. Soporta ingles y persian (farsi), lo que lo hace relevante para escenarios de recuperacion bilingue poco cubiertos por los modelos de embeddings habituales.

El modelo emplea una arquitectura propia denominada Jibay Transformer Encoder, con 8,4 millones de parametros, 4 capas, atencion bidireccional con RoPE, normalizacion RMSNorm y activacion SwiGLU. Su ventana maxima es de 512 tokens con tokenizador Byte-Level BPE de 16.384 entradas. Es la version intermedia de la familia Jibay Embedding 1, entre Mini (31.200 parametros) y Large (en desarrollo).

Su relevancia actual radica en que es un modelo muy ligero, con licencia Apache-2.0 y compatible con el ecosistema sentence-transformers, lo que permite desplegarlo en entornos con recursos muy limitados o en aplicaciones de recuperacion aumentada (RAG) centradas en contenido persa e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Jibay Transformer Encoder (encoder bidireccional) |
| Parametros totales | 8.404.224 (8,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | Ingles (en) y persian (fa) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales de configuracion: vocabulario de 16.384 tokens (Byte-Level BPE), dimension de embedding 256, hidden size 256, 4 capas, 4 cabezas de atencion de 64 dimensiones cada una, dimension feed-forward 1.024, pooling por media enmascarada (masked mean pooling) y normalizacion L2 de la salida.

## Arquitectura y entrenamiento

Jibay Embedding 1 Medium utiliza un encoder Transformer bidireccional propio. La pila consta de 4 capas con atencion multi-cabeza de 4 cabezas (64 dimensiones por cabeza), red feed-forward SwiGLU de 1.024 dimensiones, codificacion posicional rotatoria (RoPE) y RMSNorm. La representacion de frase se obtiene mediante masked mean pooling sobre la salida del encoder y se normaliza con L2, de modo que los vectores resultantes tienen norma unitaria y son adecuados para similitud coseno.

La model card no detalla el volumen de datos de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de ajuste como RLHF, DPO o contrastive learning. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal. La unica informacion disponible sobre el entrenamiento es que la arquitectura fue desarrollada de forma independiente por JibayAI y que el modelo esta disenado para representaciones semanticas densas.

## Capacidades

- Generacion de embeddings de texto de 256 dimensiones normalizadas L2 para frases y documentos de hasta 512 tokens.
- Similitud semantica entre frases (sentence similarity).
- Busqueda semantica y recuperacion de informacion (information retrieval).
- Coincidencia semantica entre idiomas (cross-lingual matching) entre ingles y persian.
- Agrupamiento de textos (clustering) y deteccion de duplicados.
- Soporte para RAG (retrieval-augmented generation) como modelo de recuperacion.
- Representacion multilingue limitada a ingles y persian.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de extraccion de caracteristicas (feature-extraction), no generativo.
- No dispone de modo de razonamiento (thinking) ni capacidades de vision o audio.

## Casos de uso

- Busqueda semantica bilingue ingles-persian: el modelo permite indexar documentos en ambos idiomas y recuperar por similitud coseno independientemente del idioma de la consulta, gracias a su entrenamiento cross-lingual.
- RAG sobre bases de conocimiento en persian: al ser un encoder de solo 8,4 M de parametros, puede ejecutarse en CPU o en GPU de gama baja para generar embeddings de fragmentos de documentos y alimentar un pipeline de recuperacion.
- Deteccion de duplicados y near-duplicates en corpus persas: la representacion normalizada de 256 dimensiones permite comparar documentos mediante umbral de similitud coseno con coste computacional minimo.
- Clustering de tickets o comentarios de usuario: agrupar automaticamente feedback en ingles y persian para analisis de temas sin necesidad de modelos grandes.
- Clasificacion zero-shot por similitud: comparar embeddings de textos con embeddings de etiquetas para clasificar contenido sin entrenamiento supervisado adicional.
- Deduplicacion en pipelines de ingesta de datos: filtrar documentos repetidos en conjuntos de datos multilingues antes de entrenar otros modelos, aprovechando la ventana de 512 tokens y el bajo coste de inferencia.
- Motor de busqueda en aplicaciones moviles o embebidas: su reducido tamano (8,4 M de parametros, repo de menos de 0,1 GB) permite desplegarlo en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, MTEB, etc.) en la informacion disponible. La model card incluye unicamente pruebas funcionales preliminares de similitud coseno:

| Prueba | Similitud coseno |
|---|---|
| Persa-ingles, programacion | 0,8474 |
| Persa-ingles, meteorologia | 0,7419 |
| Persa-ingles, automocion | 0,7288 |
| Frases persas no relacionadas | 0,2795 |

El propio autor advierte de que estas cifras son pruebas funcionales preliminares y no puntuaciones de benchmark estandarizadas. No hay datos comparativos con otros modelos de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (8,4 M de parametros en fp32 suponen aproximadamente 34 MB de pesos, mas overhead de activaciones y tokenizador). Cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en dispositivos embebidos.
- Opciones de despliegue: sentence-transformers (libreria nativa), Hugging Face Transformers con codigo personalizado (`trust_remote_code=True`), y potencialmente exportacion a ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo de embeddings y no generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo se espera una latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jibay Embedding 1 Medium | 8,4 M | 512 | en, fa | Apache-2.0 | Hugging Face |
| Jibay Embedding 1 Mini | 31.200 | 64 | no especificado | Apache-2.0 | Hugging Face |
| Jibay Embedding 1 Large | no disponible | no disponible | no disponible | no disponible (en desarrollo) | no disponible |

No se dispone de datos de rendimiento comparativo frente a otros modelos de embeddings multilingues de referencia (como los de la familia multilingual-e5 o similares) en la informacion proporcionada. La unica comparativa documentada es interna a la familia Jibay, donde Medium supera a Mini en capas (4 frente a 1), hidden size (256 frente a 32), vocabulario (16.384 frente a 512), dimension de embedding (256 frente a 128) y longitud maxima (512 frente a 64 tokens).

## Limitaciones y advertencias

- Modelo no generativo: solo produce embeddings; no puede usarse para generacion de texto, razonamiento ni tareas conversacionales.
- Cobertura linguistica reducida: solo ingles y persian; el rendimiento en otros idiomas no esta documentado y previsiblemente sera pobre.
- Ventana de contexto limitada a 512 tokens: documentos mas largos deben fragmentarse antes de la codificacion.
- Sin evaluacion estandarizada: no hay resultados en benchmarks reconocidos (MTEB, etc.), por lo que la calidad real en produccion no esta validada mas alla de las pruebas preliminares del autor.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si existe riesgo de recuperacion irrelevante si los umbrales de similitud no se calibran adecuadamente.
- Sesgos desconocidos: no se documenta analisis de sesgos ni composicion del corpus de entrenamiento.
- Requiere codigo personalizado: el modelo usa `custom_code` (`configuration_jibay.py`, `modeling_jibay.py`), por lo que es necesario confiar en el codigo del repositorio (`trust_remote_code=True`) y revisarlo antes de desplegarlo en produccion.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales conocidas.
- Adopcion muy baja: 56 descargas y 2 likes en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.
- Modelo reciente: creado en diciembre de 2026, sin historial de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/JibayAi/jibay-embedding-1-medium
- Jibay Embedding 1 Mini: https://huggingface.co/JibayAi/jibay-emmbedding-1-mini (enlace tal como aparece en la model card)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
