# iamtatsuki05/Mistral-Bi-EN-0.5B-PT-stage2

## Resumen

Mistral-Bi-EN-0.5B-PT-stage2 es un modelo de embeddings de frases en ingles construido a partir del modelo base iamtatsuki05/Mistral-EN-0.5B-PT-stage2, un transformer tipo Mistral de aproximadamente 568 millones de parametros totales. El autor, iamtatsuki05, lo ha convertido en un encoder bidireccional siguiendo el enfoque LLM2Vec, de modo que un modelo originalmente generativo pasa a producir representaciones densas de frases y documentos adecuadas para tareas de recuperacion y similitud semantica.

El modelo forma parte de la coleccion MIREI y esta asociado a la publicacion academica "What Makes Decoder-Based Sentence Embeddings Strong? Rethinking Encoder and Decoder Architectures for Sentence Embeddings" (arXiv:2611.41554), que analiza el rendimiento de arquitecturas encoder y decoder para embeddings de frases bajo condiciones controladas. Su proposito practico es ofrecer un encoder ligero de unos 0,5B parametros no de embedding, con dimension de embedding de 1536 y una ventana de contexto de 8192 tokens, pensado para indexacion y busqueda semantica.

Es relevante ahora porque demuestra que modelos decoder pequenos pueden reconvertirse en encoders de recuperacion competitivos con un coste de inferencia bajo y licencia MIT, lo que facilita su integracion en pipelines de RAG y motores de busqueda vectorial sin dependencias de licencias restrictivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral (transformer decoder convertido a encoder bidireccional estilo LLM2Vec) |
| Parametros totales | 567.854.592 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, uso previsto en bfloat16) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |

Otros datos tecnicos: dimension de embedding de 1536, vocabulario de 32000 tokens con tokenizer de Mistral, codificacion posicional RoPE, metrica de similitud coseno y tamano del repositorio de 2,3 GB.

## Arquitectura y entrenamiento

El modelo parte de un transformer Mistral de aproximadamente 0,5B parametros no de embedding. Mediante el enfoque LLM2Vec se habilita la atencion bidireccional, transformando un decoder causal en un encoder capaz de producir representaciones contextuales de secuencia completa. La salida se agrega en un unico vector de 1536 dimensiones por texto, con funciones separadas `encode_query` y `encode_document` para consultas y documentos.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base se denomina "PT-stage2", lo que sugiere una fase de preentrenamiento o ajuste previo, pero no se especifican los detalles. La innovacion principal es la reconversion de un decoder en encoder bidireccional para embeddings, alineada con el analisis publicado en arXiv:2611.41554.

## Capacidades

- Generacion de embeddings de frases y documentos en ingles con dimension de 1536.
- Recuperacion de informacion y busqueda semantica mediante similitud coseno.
- Calculo de similitud semantica entre pares de textos (pipeline sentence-similarity).
- Extraccion de caracteristicas (feature-extraction) para clasificacion y clustering.
- Soporte de consultas y documentos con funciones dedicadas (`encode_query`, `encode_document`).
- Manejo de secuencias de hasta 8192 tokens, util para documentos largos.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica en bases documentales: indexar documentos con `encode_document` y consultar con `encode_query`, usando similitud coseno para recuperar los fragmentos mas relevantes.
- Generacion aumentada por recuperacion (RAG): servir como recuperador ligero en pipelines de LLM, aprovechando su bajo coste y su contexto de 8192 tokens para trocear documentos largos.
- Deduplicacion y clustering de textos: agrupar articulos, tickets o registros similares calculando embeddings y aplicando clustering sobre los vectores de 1536 dimensiones.
- Clasificacion de textos por similitud: asignar categorias comparando la representacion de un texto con representaciones de referencia de cada clase.
- Sistemas de recomendacion de contenido: medir la afinidad entre la representacion de un usuario (texto de interes) y la de articulos o productos.
- Moderacion y deteccion de duplicados en foros o resenas: identificar mensajes semanticamente equivalentes mediante umbrales de similitud coseno.
- Motor de preguntas frecuentes: emparejar la consulta del usuario con la entrada de FAQ mas proxima en el espacio de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 1,1-1,2 GB solo para pesos (568M parametros), mas memoria para activaciones y cache; en la practica cabe en GPUs consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU con soporte de FlashAttention 2, como RTX 3090, RTX 4090, A10, L4, A100 o H100; el modelo es lo bastante pequeno para GPUs de gama media.
- Cabe en GPU consumer: si, incluidas tarjetas con 4-8 GB de VRAM.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), text-embeddings-inference y endpoints de Hugging Face; requiere transformers>=4.51.0, accelerate>=1.6.0, sentencepiece>=0.2.0 y flash-attn>=2.7.3.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Idiomas |
|---|---|---|---|---|---|
| Mistral-Bi-EN-0.5B-PT-stage2 | 568M | 8192 | 1536 | MIT | ingles |
| Alternativas de embeddings tipo LLM2Vec | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado.
- No es un modelo generativo: no debe usarse para generar texto, razonar ni invocar herramientas.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo base, no documentados en la informacion disponible.
- No se detallan los datos de entrenamiento, lo que dificulta evaluar sesgos y calidad en dominios especificos.
- Requiere `trust_remote_code=True` y codigo personalizado, lo que implica revisar el codigo remoto antes de usarlo en produccion.
- Depende de FlashAttention 2 para el rendimiento previsto; sin ella puede requerir ajustes.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias.
- No hay benchmarks publicados que permitan estimar su calidad frente a encoders especializados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Mistral-Bi-EN-0.5B-PT-stage2
- Modelo base: https://huggingface.co/iamtatsuki05/Mistral-EN-0.5B-PT-stage2
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
