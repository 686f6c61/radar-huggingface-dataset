# iamtatsuki05/InstructLM-Bi-EN-0.5B

## Resumen

InstructLM-Bi-EN-0.5B es un modelo de representaciones de frases (sentence embeddings) en inglés desarrollado por iamtatsuki05, que adapta el modelo base instruction-pretrain/InstructLM-500M mediante la tecnica LLM2Vec para convertirlo en un codificador bidireccional. El resultado es un modelo de aproximadamente 0,5B de parametros no de embedding (567.854.592 parametros totales segun los pesos en safetensors) que genera embeddings de frases y documentos de 1536 dimensiones.

El modelo resuelve tareas de recuperacion de informacion (retrieval), similitud semantica entre frases y busqueda semantica. A diferencia de un modelo generativo, expone metodos especificos `encode_query` y `encode_document` que producen representaciones vectoriales comparables mediante similitud coseno. Su relevancia radica en que aplica la arquitectura Mistral (originalmente decoder-only) como encoder bidireccional, una linea de investigacion recogida en el paper asociado arXiv:2611.41554 sobre arquitecturas encoder frente a decoder en embeddings de frases.

Con solo 0,5B de parametros, un contexto maximo de 2048 tokens y licencia MIT, esta pensado para entornos con recursos limitados que necesiten un encoder de calidad razonable sin depender de modelos de varios miles de millones de parametros. Es un modelo reciente (creado en julio de 2026) y con traccion todavia baja (65 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral adaptada a encoder bidireccional (estilo LLM2Vec) |
| Parametros totales | 567.854.592 (aprox. 0,5B no de embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar con herramientas estandar, pero el autor no documenta variantes) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code) |

Datos adicionales: dimension de embedding 1536, tokenizer Mistral con vocabulario de 32.000, codificacion posicional RoPE, metrica de similitud coseno, tamano del repo 2,3 GB.

## Arquitectura y entrenamiento

El modelo parte de instruction-pretrain/InstructLM-500M, un transformer de arquitectura Mistral, y lo transforma en un encoder bidireccional siguiendo el enfoque LLM2Vec: se habilita la atencion bidireccional y se adapta el modelo para producir representaciones de frases en lugar de tokens generados autoregresivamente. La salida se agrega en un vector de 1536 dimensiones que se compara mediante similitud coseno. Emplea RoPE como codificacion posicional y el tokenizer Mistral con vocabulario de 32.000.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La informacion disponible se limita a la adaptacion LLM2Vec y a la referencia al paper arXiv:2611.41554, que analiza por que los embeddings de frases basados en decoder son competitivos frente a los basados en encoder. Se requiere `transformers>=4.51.0`, `accelerate>=1.6.0`, `sentencepiece>=0.2.0` y `flash-attn>=2.7.3`, ademas de `trust_remote_code=True` para cargar el codigo personalizado del modelo.

## Capacidades

- Generacion de embeddings de frases y documentos en ingles (dimension 1536).
- Recuperacion de informacion y busqueda semantica mediante similitud coseno.
- Calculo de similitud semantica entre pares de frases (pipeline sentence-similarity).
- Metodos separados `encode_query` y `encode_document` para escenarios asimetricos de retrieval.
- Extraccion de caracteristicas (feature-extraction) para pipelines de NLP.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar fragmentos de documentacion como documentos con `encode_document` y las consultas de los usuarios con `encode_query`, recuperando los fragmentos mas cercanos por similitud coseno. Los 2048 tokens de contexto permiten indexar parrafos completos.
- Motor de retrieval en un sistema RAG: usar el modelo como retriever en pipelines de generacion aumentada, combinado con un LLM generativo, para localizar los pasajes relevantes antes de la generacion.
- Deduplicacion de contenidos: comparar embeddings de articulos, tickets o registros para detectar duplicados o casi duplicados en bases de datos de texto.
- Clasificacion y clustering de textos: agrupar resenas, correos o incidencias por similitud semantica sin necesidad de un modelo de clasificacion supervisado.
- Deteccion de similitud entre preguntas: en foros o sistemas de soporte, emparejar preguntas nuevas con preguntas ya respondidas para evitar respuestas redundantes.
- Filtrado de candidatos en sistemas de recomendacion de contenido: representar items y perfiles de usuario como vectores y ordenar por cercania semantica.
- Despliegue en entornos con recursos limitados: al tener 0,5B de parametros, cabe en GPUs de consumo y permite servir un encoder de retrieval sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 1,1-1,2 GB solo para pesos (567,8M de parametros x 2 bytes), mas overhead de activaciones y cache; en la practica cabe holgadamente en GPUs con 4-8 GB.
- En cuantizacion de 8 bits o 4 bits el modelo ocuparia aproximadamente 0,6 GB o 0,3 GB respectivamente, aunque el autor no publica variantes cuantizadas.
- GPUs recomendadas: cualquier GPU moderna con al menos 8 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100. El uso de `flash-attn>=2.7.3` es opcional pero recomendado para eficiencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 8 GB o mas, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers con `trust_remote_code=True`, text-embeddings-inference (soportado segun los tags) y endpoints compatibles. No se documenta soporte explicito para vLLM, llama.cpp u Ollama, y al ser un encoder bidireccional con codigo personalizado su integracion en esos motores generativos no esta garantizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Notas |
|---|---|---|---|---|---|
| InstructLM-Bi-EN-0.5B | 0,57B | 2048 | 1536 | MIT | Encoder LLM2Vec sobre Mistral, solo ingles |
| instruction-pretrain/InstructLM-500M | ~0,5B | no disponible | no disponible | no disponible | Modelo base generativo del que deriva |
| Encoders tipo BERT-base (referencia generica) | ~0,11B | 512 | 768 | variable | Menor contexto y dimension; comparacion orientativa |

No se dispone de datos de rendimiento del modelo ni de comparaciones publicadas con alternativas concretas en la informacion proporcionada, por lo que la comparativa se limita a parametros y caracteristicas estructurales.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado.
- Contexto maximo de 2048 tokens, insuficiente para documentos largos sin fragmentacion previa.
- Es un encoder de embeddings, no un modelo generativo: no puede responder preguntas ni generar texto directamente.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo base, no documentado por el autor.
- No se documentan datos de entrenamiento, evaluacion ni metricas de calidad, lo que dificulta estimar su fiabilidad en produccion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene revisarlo antes de desplegar.
- La licencia MIT permite uso comercial, pero al derivar de un modelo base conviene verificar que la licencia del modelo original lo permita.
- Traccion muy baja (65 descargas, 0 likes) y ecosistema limitado; el soporte en herramientas de terceros puede ser escaso.
- No se han publicado resultados de benchmarks, por lo que la calidad real en retrieval y similitud no esta validada de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/iamtatsuki05/InstructLM-Bi-EN-0.5B
- Modelo base: https://huggingface.co/instruction-pretrain/InstructLM-500M
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- GitHub: https://github.com/iamtatsuki05/MIREI
- Paper (arXiv): https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
