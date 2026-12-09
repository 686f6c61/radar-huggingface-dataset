# Lux1997/Omni2Vec-7B

## Resumen

Omni2Vec-7B es un modelo de embeddings multimodales desarrollado por Lux1997, construido sobre el backbone Qwen2.5-Omni-7B (en su variante Thinker). Su funcion es proyectar texto, imagenes, paginas de documentos, audio y video a un espacio vectorial compartido de 3.584 dimensiones, de modo que la busqueda entre modalidades se resuelve mediante similitud coseno. Resuelve el problema del retrieval cross-modal: una consulta en texto puede recuperar una pagina escaneada, un clip de audio o un fotograma de video sin necesidad de pipelines separados por modalidad.

El modelo emplea la torre Thinker de Qwen2.5-Omni como encoder, con pooling de media sobre posiciones no rellenadas y normalizacion L2. El adaptador de entrenamiento esta fusionado en los pesos, por lo que se carga directamente con Transformers sin pasos adicionales. El repositorio ocupa 17,9 GB y los pesos en safetensors suman 8.931.813.888 parametros.

Es relevante porque unifica cinco modalidades en un unico encoder con licencia Apache 2.0, lo que simplifica arquitecturas de RAG y busqueda empresarial que de otro modo requeririan modelos especializados por tipo de contenido. El limite de inferencia es de 4.096 posiciones, incluyendo texto y medios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre Thinker de Qwen2.5-Omni) |
| Parametros totales | 8.931.813.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 posiciones de inferencia (texto y medios combinados) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF oficial) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension de embedding | 3.584 |
| Pooling | Media sobre posiciones no rellenadas + normalizacion L2 |
| Modalidades | Texto, imagen, pagina de documento, audio, video |

## Arquitectura y entrenamiento

El modelo reutiliza la torre Thinker de Qwen2.5-Omni-7B, un transformer multimodal que procesa texto, imagen, audio y video mediante proyecciones especificas por modalidad hacia el espacio del modelo de lenguaje. Sobre esa base, Omni2Vec anade un adaptador de entrenamiento que se fusiona en los pesos finales. La representacion se obtiene con pooling de media sobre las posiciones no rellenadas de la ultima capa oculta, seguida de normalizacion L2, lo que produce vectores de 3.584 dimensiones comparables por producto escalar.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Se referencia un paper con identificador arXiv:2612.09747 y un repositorio de codigo de entrenamiento y evaluacion en GitHub (EIT-NLP/Omni2Vec), pero los hiperparametros y la mezcla de datos no se especifican en la informacion disponible. La innovacion principal es la unificacion de cinco modalidades en un solo espacio de embedding con un unico encoder, evitando modelos separados por modalidad.

## Capacidades

- Generacion de embeddings multimodales para texto, imagen, pagina de documento, audio y video en un espacio compartido de 3.584 dimensiones.
- Retrieval cross-modal: consultas en texto que recuperan imagenes, audio o video, y viceversa, mediante similitud coseno.
- Procesamiento de documentos escaneados como imagenes para busqueda semantica sobre paginas.
- Embeddings de audio a partir de forma de onda mono a 16 kHz.
- Embeddings de video mediante muestreo de ocho fotogramas por clip con un presupuesto de pixeles de 1.003.520.
- Soporte de instrucciones de tarea en la consulta (por ejemplo, "Retrieve a passage that answers...").
- No es un modelo generativo: la pipeline es feature-extraction, no genera texto ni respuestas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (uso como encoder).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda semantica sobre corpus documentales escaneados: se codifican las paginas como imagenes y las consultas como texto, permitiendo recuperar facturas, informes o contratos por contenido sin OCR previo, gracias al espacio compartido texto-imagen.
- RAG multimodal en atencion al cliente: el modelo indexa manuales, capturas y grabaciones de soporte en un unico indice vectorial, de modo que una consulta textual recupera la evidencia en cualquier formato antes de pasarla a un LLM generador.
- Busqueda de audio por descripcion: se indexan grabaciones (llamadas, notas de voz) y se recuperan mediante consultas textuales como "grabacion de un perro ladrando", util en compliance y analisis de contact center.
- Recuperacion de clips de video: muestreando ocho fotogramas por video se construye un indice que permite localizar escenas por descripcion textual, aplicable a archivos audiovisuales o videovigilancia.
- Deduplicacion y clustering multimodal: los embeddings normalizados permiten agrupar imagenes, audios y textos similares en un mismo espacio para limpieza de datasets o deteccion de duplicados cross-modal.
- Motor de busqueda empresarial unificado: al sustituir varios encoders especializados por uno solo con licencia Apache 2.0, se reduce la infraestructura y se simplifica el mantenimiento de indices vectoriales heterogeneos.
- Moderacion de contenido asistida: comparar embeddings de contenido entrante contra un banco de ejemplos etiquetados en cualquier modalidad para priorizar revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18 GB solo para pesos, mas activaciones; se recomienda un minimo de 24 GB para lotes pequenos.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) viable en bfloat16 con lotes reducidos.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 (24 GB) con bfloat16 y lotes pequenos; en GPUs de 16 GB requeriria cuantizacion, no publicada oficialmente.
- Opciones de despliegue: Transformers con `Qwen2_5OmniThinkerForConditionalGeneration`, atencion SDPA, `torch==2.9.1`, `transformers==4.52.3`; decodificacion de video con `decord==0.6.0`; audio con `librosa` y `soundfile`.
- Latencia y throughput: no disponibles. El limite de 4.096 posiciones por entrada condiciona el coste; conviene precalcular embeddings de corpus fijos y reutilizarlos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni2Vec-7B | 8,93 B | 4.096 posiciones | Texto, imagen, documento, audio, video | Apache 2.0 | Hugging Face (39 descargas) |
| Alternativas de embedding multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no responde preguntas ni genera texto.
- Limite estricto de 4.096 posiciones por entrada, incluyendo texto y medios; el codigo de ejemplo lanza `ValueError` si se supera.
- El video se procesa solo con fotogramas visuales (`use_audio_in_video: False`), por lo que no captura la pista de audio del video.
- El muestreo de video se fija en ocho fotogramas por clip, lo que puede perder eventos breves.
- Idiomas soportados no documentados; el rendimiento multilingue es incierto.
- Sesgos conocidos: no documentados en la model card; al heredar el backbone Qwen2.5-Omni, puede arrastrar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: no aplica a generacion, pero la similitud coseno puede producir recuperaciones erroneas en corpus ambiguos; conviene validar umbrales.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base Qwen2.5-Omni debe verificarse por separado.
- Modelo con muy poca adopcion (39 descargas, 0 likes) y sin benchmarks publicados: no recomendable para produccion sin evaluacion propia.
- Requiere dependencias especificas y versiones fijadas de PyTorch y Transformers, lo que puede complicar la integracion en stacks existentes.

## Enlaces

- Hugging Face: https://huggingface.co/Lux1997/Omni2Vec-7B
- Codigo de entrenamiento y evaluacion: https://github.com/EIT-NLP/Omni2Vec
- Paper: https://arxiv.org/abs/2612.09747
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-7B
