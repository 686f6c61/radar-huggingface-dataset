# iamtatsuki05/sarashina2.2-Bi-1b

## Resumen

sarashina2.2-Bi-1b es un modelo de embeddings de frases en japones obtenido al convertir el modelo causal sbintuitions/sarashina2.2-1b en un codificador bidireccional siguiendo el enfoque LLM2Vec. Lo desarrolla iamtatsuki05 dentro del proyecto MIREI, y sustituye la atencion causal por atencion bidireccional para que cada token pueda atender a todo el contexto, algo imprescindible para generar representaciones densas de calidad en tareas de recuperacion y similitud semantica.

El modelo cuenta con 1.224.038.144 parametros (1.040M sin contar embeddings), arquitectura Llama, tokenizador SentencePiece con vocabulario de 102.400 entradas, codificacion posicional RoPE y una longitud maxima de secuencia de 8.192 tokens. La representacion final se obtiene mediante mean pooling sobre una dimension de embedding de 1792.

Es relevante porque actua como punto de partida de la familia Sentence-Sarashina-Bi-* y porque demuestra que un decoder de 1B puede reconvertirse en encoder competitivo para japones con licencia MIT, lo que facilita su uso comercial y su despliegue en pipelines de RAG, busqueda semantica y clustering de documentos en ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder convertido a bidireccional, estilo LLM2Vec) |
| Parametros totales | 1.224.038.144 (1224M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de sbintuitions/sarashina2.2-1b, un transformer de tipo Llama con RoPE y tokenizador SentencePiece de 102.400 tokens. La conversion consiste en reemplazar la mascara de atencion causal por una mascara bidireccional completa, de modo que la representacion de cada token integre informacion de toda la secuencia. Sobre esa base se aplica mean pooling para obtener un unico vector de 1792 dimensiones por texto, y se expone una API con metodos separados `encode_query` y `encode_document`, habitual en modelos de recuperacion asimetrica.

No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del corpus, ni si hubo etapas de RLHF, DPO o contrastive learning posteriores a la conversion. La model card remite a los articulos del proyecto MIREI (NLP2026 y arXiv 2611.41554) para el analisis comparativo entre arquitecturas encoder y decoder en embeddings de frases, pero no se reproducen cifras de entrenamiento en la ficha. El modelo se presenta explicitamente como punto de partida de los encoders de frases Sentence-Sarashina-Bi-*, lo que sugiere que las variantes finales incorporan entrenamiento adicional no descrito aqui.

## Capacidades

- Generacion de embeddings de frases en japones para similitud semantica y recuperacion de informacion.
- Codificacion asimetrica mediante `encode_query` y `encode_document`, adecuada para RAG y busqueda.
- Representacion densa de 1792 dimensiones con mean pooling y similitud coseno.
- Procesamiento de secuencias de hasta 8.192 tokens, util para documentos largos o conversaciones extensas.
- Extraccion de caracteristicas (feature-extraction) para clasificacion, clustering y deduplicacion de textos.
- Compatibilidad con text-embeddings-inference y endpoints, segun los tags del repositorio.
- No soporta generacion de texto: al ser un encoder bidireccional, no es un modelo causal para completar secuencias.
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Busqueda semantica en japones: indexar un corpus de documentos con `encode_document` y codificar las consultas de usuario con `encode_query` para recuperar los fragmentos mas relevantes por similitud coseno, aprovechando la ventana de 8.192 tokens para pasajes largos.
- RAG sobre documentacion interna: generar embeddings de manuales, politicas o bases de conocimiento en japones y alimentar un recuperador que seleccione contexto para un LLM generador, con la ventaja de la licencia MIT para uso comercial.
- Deduplicacion y clustering de articulos: calcular embeddings de noticias o tickets y agrupar por similitud para detectar duplicados o temas recurrentes en soporte tecnico.
- Moderacion y clasificacion de contenido: usar las representaciones como entrada a un clasificador ligero que etiquete mensajes de usuarios por tematica o riesgo, sin necesidad de un modelo generativo.
- Recomendacion de contenido: comparar embeddings de articulos, productos o publicaciones con el perfil del usuario para ordenar resultados por afinidad semantica.
- Evaluacion de calidad de traducciones o resumenes: medir similitud coseno entre el texto original y su version generada para detectar desviaciones semanticas en pipelines de control de calidad.
- Sistemas de preguntas frecuentes: emparejar la consulta del usuario con la FAQ mas cercana en japones, con latencia baja al tratarse de un modelo de 1B parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 2,5 GB solo para pesos (1224M parametros), mas memoria para activaciones y cache; con secuencias de 8.192 tokens el consumo crece de forma apreciable.
- En cuantizacion de 8 bits cabria en aproximadamente 1,3-1,5 GB de pesos; en 4 bits, en torno a 0,7-0,9 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 3070, 4060, 4070) es suficiente para inferencia en bfloat16 con secuencias moderadas; para lotes grandes o contexto completo de 8.192 tokens conviene una RTX 4090 (24 GB) o una A100/H100 en entornos de servidor.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas, especialmente con `device_map="auto"` y precision bfloat16.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `attn_implementation="flash_attention_2"`, text-embeddings-inference y endpoints compatibles. No se documenta soporte nativo de llama.cpp u Ollama para este modelo bidireccional.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Enfoque |
|---|---|---|---|---|---|
| iamtatsuki05/sarashina2.2-Bi-1b | 1224M | 8.192 | japones | MIT | Encoder bidireccional LLM2Vec |
| iamtatsuki05/sarashina2.2-Bi-0.5b | 661M | no disponible | japones | MIT | Encoder bidireccional LLM2Vec |
| iamtatsuki05/sarashina2.2-Bi-3b | 3093M | no disponible | japones | MIT | Encoder bidireccional LLM2Vec |
| sbintuitions/sarashina2.2-1b | 1224M | no disponible | japones | no disponible en la informacion | Decoder causal (modelo base) |

La comparativa se limita a la propia familia del proyecto, ya que la informacion proporcionada no incluye datos de rendimiento frente a otros modelos de embeddings en japones. La diferencia principal entre las variantes Bi-0.5b, Bi-1b y Bi-3b es el tamano, manteniendo la misma arquitectura Llama y el mismo enfoque de conversion bidireccional.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en japones: su rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera pobre.
- No es un modelo generativo: no debe usarse para completar texto, dialogar ni razonar de forma autonoma.
- Riesgo de sesgos heredados del corpus de entrenamiento de sarashina2.2-1b, no evaluado en la informacion disponible.
- La calidad de los embeddings depende del uso correcto de `encode_query` frente a `encode_document`; mezclar ambos metodos puede degradar la recuperacion.
- No se publican resultados de benchmarks ni evaluaciones de robustez, por lo que la eleccion frente a alternativas debe validarse con datos propios.
- Aunque la licencia MIT permite uso comercial, conviene revisar las condiciones del modelo base sbintuitions/sarashina2.2-1b por si impusieran restricciones adicionales no reflejadas en esta ficha.
- El uso de `trust_remote_code=True` implica ejecutar codigo del autor; en produccion conviene auditar el repositorio antes de desplegarlo.
- Requiere transformers >= 4.51.0, accelerate >= 1.6.0, sentencepiece >= 0.2.0 y flash-attn >= 2.7.3 para el ejemplo oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/sarashina2.2-Bi-1b
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-1b
- Variante 0.5b: https://huggingface.co/iamtatsuki05/sarashina2.2-Bi-0.5b
- Variante 3b: https://huggingface.co/iamtatsuki05/sarashina2.2-Bi-3b
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
