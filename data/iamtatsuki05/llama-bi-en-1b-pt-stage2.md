# iamtatsuki05/Llama-Bi-EN-1B-PT-stage2

## Resumen

Llama-Bi-EN-1B-PT-stage2 es un modelo de representaciones de frases (sentence embeddings) en inglés construido a partir del modelo decoder iamtatsuki05/Llama-EN-1B-PT-stage2. El autor, iamtatsuki05, lo convierte en un encoder bidireccional siguiendo el enfoque LLM2Vec, de modo que un transformer tipo Llama puede emplearse para tareas de recuperación y similitud semántica en lugar de generación de texto. Cuenta con aproximadamente 1.224 millones de parámetros totales (1B no-embedding) y una dimensión de embedding de 1792.

El modelo resuelve el problema de obtener embeddings de alta calidad a partir de un decoder preentrenado sin entrenar un encoder desde cero: se adapta la atención a bidireccional y se entrena para producir representaciones de consulta y de documento separadas (encode_query y encode_document). Su ventana de contexto alcanza los 8192 tokens, lo que permite indexar pasajes largos en pipelines de retrieval.

Es relevante porque ofrece una alternativa MIT de tamaño ~1B para búsqueda semántica y RAG en inglés, con integración directa en transformers y text-embeddings-inference. El proyecto se enmarca en la colección MIREI y en un artículo académico (arXiv:2611.41554) sobre arquitecturas encoder/decoder para sentence embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (decoder adaptado a encoder bidireccional, estilo LLM2Vec) |
| Parametros totales | 1.224.038.144 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Datos adicionales: dimension de embedding 1792, tokenizador SentencePiece con vocabulario de 102.400, codificacion posicional RoPE, metrica de similitud coseno, tamano del repositorio 4,9 GB.

## Arquitectura y entrenamiento

El modelo parte de un transformer Llama denso de aproximadamente 1B parametros no-embedding. La innovacion principal es la conversion a encoder bidireccional mediante el paradigma LLM2Vec: se habilita la atencion bidireccional en el decoder y se entrena una cabeza/pooling que produce embeddings de frase. La model card distingue dos rutas de codificacion, encode_query y encode_document, lo que sugiere un entrenamiento asimetrico tipo bi-encoder para recuperacion.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO (tecnicas orientadas a generacion, no aplicables directamente a un modelo de embeddings). Tampoco se especifican las tecnicas de pooling exactas ni la funcion de perdida. El modelo base es iamtatsuki05/Llama-EN-1B-PT-stage2, y el trabajo se documenta en el paper arXiv:2611.41554 y en la comunicacion NLP2026 de los autores.

## Capacidades

- Generacion de embeddings de frase en ingles para similitud semantica y recuperacion de informacion.
- Codificacion separada de consultas (encode_query) y documentos (encode_document) para busqueda bi-encoder.
- Soporte de pasajes largos: hasta 8192 tokens por entrada.
- Salida de vectores de dimension 1792 comparables mediante similitud coseno.
- Integracion con transformers (AutoModel, trust_remote_code) y con text-embeddings-inference.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica sobre documentacion tecnica: indexar manuales y articulos en ingles como documentos y codificar las consultas de los usuarios para recuperar los pasajes mas relevantes por similitud coseno.
- RAG (generacion aumentada por recuperacion): usar los embeddings para seleccionar los fragmentos que se inyectan en el contexto de un LLM generativo, aprovechando la ventana de 8192 tokens para pasajes largos.
- Deduplicacion y agrupamiento de contenido: calcular similitudes entre articulos o tickets para detectar duplicados y agrupar temas en un corpus en ingles.
- Motor de recomendacion de contenido textual: comparar la representacion de un articulo leido con el resto del catalogo para sugerir lecturas afines.
- Clasificacion zero-shot por prototipos: representar las etiquetas como frases y asignar cada texto a la etiqueta con mayor similitud coseno, sin entrenamiento adicional.
- Evaluacion de calidad de traducciones o resumenes: medir la similitud semantica entre el texto de referencia y la salida del sistema como metrica auxiliar.
- Filtrado de moderacion o relevancia: puntuar la cercania semantica de mensajes respecto a una lista de temas sensibles definidos como consultas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 2,5 GB solo para pesos (1.224 M parametros x 2 bytes), mas overhead de activaciones y cache; presupuesto practico de 4-6 GB.
- En fp32: aproximadamente 4,9 GB solo para pesos.
- GPU recomendadas: A100, H100 o L40S para alto throughput; RTX 4090, RTX 3090 y RTX 4080 suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en bf16 (por ejemplo RTX 3060 Ti/4060 Ti en adelante).
- Opciones de despliegue: transformers con flash-attn 2.7.3 o superior, text-embeddings-inference, y servicios compatibles con endpoints. No se documentan variantes GGUF ni soporte explicito de llama.cpp u Ollama para este modelo de embeddings.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Enfoque |
|---|---|---|---|---|---|
| Llama-Bi-EN-1B-PT-stage2 | 1.224 M | 8192 | 1792 | MIT | LLM2Vec sobre Llama |
| Alternativas de embeddings ~1B (p. ej. familia BGE/E5 de gran tamano) | no disponible | no disponible | no disponible | variable | encoders dedicados |
| Modelos de embeddings pequenos (300-500 M) | no disponible | no disponible | no disponible | variable | encoders BERT-like |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto, licencia y enfoque arquitectonico.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado.
- Al ser un modelo de embeddings, no genera texto ni admite tool calling; no debe evaluarse como LLM generativo.
- Riesgo de sesgos heredados del corpus de preentrenamiento del modelo base Llama-EN-1B-PT-stage2, no documentados.
- Posible degradacion de la calidad de representacion en dominios muy especializados o vocabulario tecnico no visto.
- La ventana de 8192 tokens limita la indexacion de documentos mas largos, que requeriran troceado.
- Requiere trust_remote_code y versiones concretas de transformers, accelerate, sentencepiece y flash-attn; la dependencia de codigo remoto implica revisar el repositorio antes de desplegar.
- Licencia MIT: permite uso comercial, pero conviene verificar las obligaciones de atribucion y las condiciones del modelo base.
- No hay benchmarks publicados que permitan estimar su calidad frente a alternativas consolidadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Llama-Bi-EN-1B-PT-stage2
- Modelo base: https://huggingface.co/iamtatsuki05/Llama-EN-1B-PT-stage2
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
