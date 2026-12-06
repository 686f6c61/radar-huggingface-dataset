# iamtatsuki05/Sentence-Sarashina-Bi-0.5B-PT

## Resumen

Sentence-Sarashina-Bi-0.5B-PT es un modelo de embeddings de frases (sentence embeddings) especializado en japones, desarrollado por iamtatsuki05 dentro de la familia MIREI. Se construye afinando el modelo base iamtatsuki05/sarashina2.2-Bi-0.5b mediante aprendizaje contrastivo debilmente supervisado sobre el dataset cl-nagoya/ruri-dataset-v2-pt, con el objetivo de producir representaciones vectoriales de 1.280 dimensiones utiles para recuperacion de informacion, similitud semantica y busqueda densa en japones.

El modelo emplea una arquitectura Llama (decoder-only) adaptada a tareas de embedding mediante la tecnica llm2vec, con mean pooling sobre las representaciones del ultimo token oculto y similitud coseno como metrica. Cuenta con 661.976.320 parametros totales (530M sin contar embeddings) y una longitud maxima de secuencia de 8.192 tokens, lo que lo situa en el segmento de encoders ligeros de ~0,5B orientados a despliegue eficiente.

Su relevancia actual radica en que la mayoria de los modelos de embeddings de alta calidad estan optimizados para ingles; este modelo cubre el hueco del japones con una licencia MIT permisiva, pesos en safetensors y compatibilidad con sentence-transformers y text-embeddings-inference, lo que facilita su integracion en pipelines de RAG y motores de busqueda vectorial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (decoder-only adaptado a embeddings, llm2vec) |
| Parametros totales | 661.976.320 (661M); 530M sin embeddings |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; compatible con cuantizacion estandar via transformers, sin recetas publicadas) |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 1.280 |
| Pooling | mean pooling |
| Metrica de similitud | coseno |
| Tokenizer | SentencePiece, vocabulario de 102.400 |
| Codificacion posicional | RoPE |
| Tamano del repo | 2,7 GB |
| Modelo base | iamtatsuki05/sarashina2.2-Bi-0.5b |

## Arquitectura y entrenamiento

El modelo parte de sarashina2.2-Bi-0.5b, un transformer decoder-only de tipo Llama con codificacion posicional RoPE y tokenizer SentencePiece de 102.400 entradas. Sobre esa base se aplica la metodologia llm2vec, que convierte un modelo causal en un encoder bidireccional efectivo para generar embeddings de frase. La representacion final se obtiene mediante mean pooling y se normaliza para usar similitud coseno.

El entrenamiento consiste en aprendizaje contrastivo debilmente supervisado sobre cl-nagoya/ruri-dataset-v2-pt, usando aproximadamente dos millones de pares por subconjunto, segun la model card. No se documentan en la informacion disponible detalles sobre numero total de tokens, composicion exacta del dataset ni uso de RLHF o DPO, ya que el objetivo es un encoder y no un modelo generativo. La innovacion principal es la comparacion sistematica entre arquitecturas encoder (ModernBERT) y decoder (Llama) bajo condiciones controladas, objeto de los articulos citados (NLP2026 y arXiv 2611.41554).

## Capacidades

- Generacion de embeddings de frases en japones de 1.280 dimensiones para similitud semantica y recuperacion.
- Busqueda densa (dense retrieval) y recuperacion aumentada por generacion (RAG) sobre corpus japoneses.
- Calculo de similitud coseno entre consultas y documentos con soporte nativo en sentence-transformers.
- Extraccion de caracteristicas (feature-extraction) para clasificacion, clustering y deduplicacion de textos.
- Soporte de secuencias de hasta 8.192 tokens, adecuado para documentos largos.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, agentes, vision ni audio: es un modelo de embedding, no generativo.

## Casos de uso

- Busqueda semantica en japones: indexar un corpus de documentos con embeddings de 1.280 dimensiones y recuperar los mas similares a una consulta mediante similitud coseno; el contexto de 8.192 tokens permite indexar fragmentos largos sin truncar agresivamente.
- RAG sobre documentacion tecnica japonesa: usar el modelo como retriever en un pipeline que alimente a un LLM generativo, aprovechando la licencia MIT para uso comercial.
- Deduplicacion y clustering de articulos o tickets: agrupar textos semanticamente equivalentes calculando distancias coseno entre embeddings normalizados.
- Moderacion y filtrado por similitud: comparar mensajes entrantes contra una base de ejemplos etiquetados para detectar contenido similar a casos conocidos.
- Recomendacion de contenido: generar embeddings de items y usuarios en japones para sistemas de recomendacion basados en similitud semantica.
- Clasificacion zero-shot ligera: usar los embeddings como caracteristicas de entrada a clasificadores lineales (regresion logistica, SVM) en tareas de analisis de sentimiento o topicos.
- Evaluacion de calidad de traduccion o parafrasis: medir similitud semantica entre textos originales y generados en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,5 GB en bfloat16 para los 661M parametros, mas overhead de activaciones segun longitud de secuencia; en fp32, unos 2,7 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100 o L40S para throughput alto en lote; RTX 4090 o RTX 3090 para despliegue de produccion en una sola tarjeta.
- Cabe en GPU de consumo: si, en RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 y superiores; tambien en GPUs de 4-6 GB con cuantizacion o bfloat16.
- Opciones de despliegue: sentence-transformers (recomendado, requiere trust_remote_code=True), text-embeddings-inference, transformers con AutoModel; se recomienda flash-attn >= 2.7.3 para atencion eficiente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Dimension embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sentence-Sarashina-Bi-0.5B-PT (este) | Llama | 661M | 8.192 | 1.280 | MIT | Hugging Face |
| Sentence-Llama-Bi-JP-0.5B-PT | Llama | 661M | no disponible | no disponible | MIT (segun coleccion MIREI) | Hugging Face |
| Sentence-ModernBERT-JP-0.5B-PT | ModernBERT | 679M | no disponible | no disponible | MIT (segun coleccion MIREI) | Hugging Face |

Los tres modelos pertenecen a la misma familia MIREI, comparten el dataset de entrenamiento (cl-nagoya/ruri-dataset-v2-pt) y estan disenados para comparar arquitecturas encoder frente a decoder en embeddings de frases en japones. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en japones; su rendimiento en otros idiomas no esta garantizado ni documentado.
- Es un modelo de embedding, no generativo: no produce texto, codigo ni respuestas; no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion no aplica directamente, pero los embeddings pueden reflejar sesgos presentes en el dataset ruri-dataset-v2-pt, que no se detalla en la informacion disponible.
- El entrenamiento es debilmente supervisado, lo que puede introducir ruido en la calidad de los pares y afectar a dominios muy especializados.
- Requiere trust_remote_code=True y versiones minimas de sentence-transformers (>=4.1.0), transformers (>=4.51.0) y accelerate (>=1.6.0); versiones anteriores pueden fallar.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero conviene verificar la licencia del modelo base y del dataset de entrenamiento por si impusieran condiciones adicionales.
- No se han publicado benchmarks ni evaluaciones formales en la informacion disponible, por lo que la calidad real debe validarse en el dominio concreto de uso.

## Enlaces

- Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-0.5B-PT
- Modelo base: https://huggingface.co/iamtatsuki05/sarashina2.2-Bi-0.5b
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset: https://huggingface.co/datasets/cl-nagoya/ruri-dataset-v2-pt
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Modelo hermano ModernBERT: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-JP-0.5B-PT
- Modelo hermano Llama: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-JP-0.5B-PT
- Licencia MIT: https://opensource.org/license/mit/
