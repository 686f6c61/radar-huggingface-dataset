# iamtatsuki05/Sentence-ModernBERT-JP-1B-PT

## Resumen

Sentence-ModernBERT-JP-1B-PT es un modelo de embeddings de frases en japones desarrollado por iamtatsuki05 (Tatsuki Okada y colaboradores), construido sobre el encoder ModernBERT-JP-1B-PT-stage2 mediante entrenamiento contrastivo con supervision debil sobre el dataset cl-nagoya/ruri-dataset-v2-pt. Resuelve la tarea de generar representaciones vectoriales densas de frases y parrafos en japones para busqueda semantica, recuperacion de informacion y similitud textual, un nicho donde la mayoria de modelos punteros estan optimizados para ingles.

El modelo produce embeddings de 1.792 dimensiones mediante mean pooling y admite secuencias de hasta 8.192 tokens, una ventana considerable para un encoder y util para documentos largos en japones. Con 1.301 millones de parametros totales (1.120 millones sin contar la capa de embeddings), se situa en la gama de encoders grandes, compitiendo con alternativas como los modelos Ruri de Cl-nagoya.

Es relevante ahora porque forma parte de la coleccion MIREI, un estudio sistematico que compara arquitecturas encoder (ModernBERT) y decoder (Llama, Sarashina) bajo recetas de entrenamiento identicas para embeddings de frases en japones, con publicacion asociada en NLP2026 y en arXiv. La licencia MIT facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con RoPE) |
| Parametros totales | 1.301.108.480 (1.304 M) |
| Parametros activos | no aplica (no es MoE) |
| Parametros sin embeddings | 1.120 M |
| Longitud de contexto | 8.192 tokens |
| Dimension de embedding | 1.792 (mean pooling) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no verificada en la model card) |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tokenizador | SentencePiece, vocabulario de 102.400 |
| Metrica de similitud | coseno |
| Tamano del repositorio | 5,2 GB |
| Dataset de entrenamiento | cl-nagoya/ruri-dataset-v2-pt |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT, la arquitectura de BERT modernizada que incorpora RoPE (rotary position embeddings), atencion con FlashAttention-2 y sesgos de atencion alternados. Sobre la base ModernBERT-JP-1B-PT-stage2, el autor aplica un entrenamiento contrastivo con supervision debil (weakly supervised contrastive training) usando hasta dos millones de pares por subconjunto del dataset cl-nagoya/ruri-dataset-v2-pt. La cabeza de embedding se obtiene por mean pooling sobre las representaciones del encoder, generando vectores de 1.792 dimensiones normalizados para similitud coseno.

La innovacion principal no reside en una tecnica aislada, sino en el diseno experimental de la serie MIREI: entrenar encoders y decoders (ModernBERT, Llama, Sarashina) bajo condiciones identicas para aislar el efecto de la arquitectura en la calidad de los embeddings de frases en japones. El paper asociado (arXiv:2611.41554) analiza que hace fuertes a los embeddings basados en decoder frente a encoder. La receta usa supervision debil, lo que evita depender de datasets de pares anotados manualmente y permite escalar a millones de pares. No se detalla en la model card el numero exacto de tokens de entrenamiento ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de embeddings).

## Capacidades

- Generacion de embeddings de frases y parrafos en japones para similitud semantica y recuperacion.
- Extraccion de caracteristicas (feature-extraction) y representaciones densas de 1.792 dimensiones.
- Soporte de secuencias largas de hasta 8.192 tokens, adecuado para documentos y parrafos extensos.
- Recuperacion de informacion (retrieval) y busqueda semantica en corpus japoneses.
- Similitud de frases (sentence-similarity) mediante coseno.
- Compatible con Text Embeddings Inference (TEI) y endpoints de Hugging Face (etiqueta endpoints_compatible).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un encoder puro, no un modelo generativo.
- Capacidad multilingue limitada al japones; no se declaran otros idiomas.

## Casos de uso

- Busqueda semantica en corpus japoneses: indexar documentos con embeddings de 1.792 dimensiones y recuperar por similitud coseno; la ventana de 8.192 tokens permite indexar secciones largas sin truncar agresivamente.
- Sistemas de preguntas y respuestas sobre documentacion (RAG): usar el modelo como retriever en pipelines de generacion aumentada, codificando chunks de documentacion tecnica en japones.
- Deduplicacion y clustering de textos: agrupar articulos, tickets o resenas japonesas por similitud de embeddings para detectar duplicados o temas recurrentes.
- Moderacion y clasificacion de contenido: comparar mensajes de usuarios contra un conjunto de referencia de politicas para detectar contenido proximo a categorias prohibidas.
- Motor de recomendacion de contenido: calcular similitud entre descripciones de productos, articulos o medios en japones para sugerir items relacionados.
- Evaluacion de calidad de traduccion o parafrasis: medir similitud semantica entre una referencia y una hipotesis en japones como metrica automatica.
- Atencion al cliente: recuperar respuestas de una base de conocimiento japonesa comparando la consulta del usuario con entradas indexadas, con latencia baja al ser un encoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de JMTEB, MIRACL, JSQuAD ni metricas de recuperacion; solo referencia el paper arXiv:2611.41554 para el analisis comparativo de arquitecturas, cuyos resultados numericos no se detallan en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2,6 GB solo para pesos (1.301 M parametros x 2 bytes), mas activaciones; en la practica, entre 4 y 8 GB segun longitud de secuencia y tamano de lote.
- En fp32: unos 5,2 GB solo para pesos.
- GPU recomendadas: A100, H100 o L40S para alto throughput; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPUs de consumo: si, en tarjetas con 8 GB o mas en bf16/fp16; en cuantizacion de 8 bits cabria en 4-6 GB.
- Opciones de despliegue: sentence-transformers (recomendado, requiere sentence-transformers>=4.1.0, transformers>=4.51.0, accelerate>=1.6.0, sentencepiece>=0.2.0, flash-attn>=2.7.3), Text Embeddings Inference (TEI) y endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: la model card recomienda FlashAttention-2 (attn_implementation="flash_attention_2") y torch_dtype bfloat16 para el ejemplo de uso.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Dimension embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sentence-ModernBERT-JP-1B-PT (este) | ModernBERT | 1.304 M (1.120 M sin emb.) | 8.192 | 1.792 | MIT | Hugging Face |
| Sentence-Llama-Bi-JP-1B-PT | Llama (bidireccional) | 1.224 M (1.040 M sin emb.) | no disponible | no disponible | MIT (serie MIREI) | Hugging Face |
| Sentence-Sarashina-Bi-JP-1B-PT | Llama (bidireccional) | 1.224 M (1.040 M sin emb.) | no disponible | no disponible | MIT (serie MIREI) | Hugging Face |

Los tres modelos comparten la misma receta de supervision debil sobre cl-nagoya/ruri-dataset-v2-pt con hasta dos millones de pares por subconjunto, lo que los hace directamente comparables en el estudio MIREI. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente en japones: no se declara soporte para otros idiomas, por lo que su uso en castellano u otras lenguas no esta garantizado.
- Es un encoder de embeddings, no un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de sesgos heredados del corpus de entrenamiento (ruri-dataset-v2-pt) y del modelo base ModernBERT-JP; no se documentan evaluaciones de sesgo.
- Riesgo de representaciones pobres en dominios muy especializados (juridico, medico, codigo) no cubiertos por la supervision debil.
- La ventana de 8.192 tokens es amplia, pero el mean pooling sobre secuencias muy largas puede diluir la informacion relevante; conviene trocear documentos.
- No se han publicado benchmarks en la informacion disponible, por lo que la calidad relativa frente a alternativas como los modelos Ruri no esta cuantificada aqui.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; no impone restricciones adicionales conocidas.
- Requiere versiones concretas de sentence-transformers y transformers; versiones antiguas pueden fallar al cargar la arquitectura ModernBERT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-JP-1B-PT
- Modelo base: https://huggingface.co/iamtatsuki05/ModernBERT-JP-1B-PT-stage2
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/cl-nagoya/ruri-dataset-v2-pt
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Modelo hermano (Llama): https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-JP-1B-PT
- Modelo hermano (Sarashina): https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-JP-1B-PT
- Licencia MIT: https://opensource.org/license/mit/
