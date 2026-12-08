# iamtatsuki05/ModernBERT-EN-1B-PT-stage2

## Resumen

ModernBERT-EN-1B-PT-stage2 es un modelo de lenguaje enmascarado (masked language model) de tipo encoder, desarrollado por el autor independiente iamtatsuki05 dentro del proyecto MIREI. Continúa el preentrenamiento del checkpoint stage1 y se ha entrenado sobre el corpus google/wiki40b, observando aproximadamente 2.400 millones de tokens con ventanas de contexto de 8.192 tokens. Su función principal es servir como backbone de comprensión del lenguaje en inglés: representaciones contextuales, fill-mask y, tras el correspondiente fine-tuning, tareas de clasificación, NER o similitud semántica.

El modelo emplea la arquitectura ModernBERT, una evolución del transformer encoder clásico que incorpora codificación posicional rotatoria (RoPE), atención con FlashAttention-2 y una dimensión de embedding de 1.792 con tokenizador SentencePiece de 102.400 entradas. Con 1.487.924.736 parámetros totales, se sitúa en la gama del billón de parámetros para encoders, un tamaño poco habitual fuera de los modelos de recuperación densa.

Es relevante ahora porque el proyecto MIREI publica comparativas controladas entre arquitecturas encoder (ModernBERT) y decoder (Llama) bajo recetas de entrenamiento idénticas, lo que permite analizar qué aporta cada familia a las representaciones de frases. La licencia MIT y el formato safetensors facilitan su integración en pipelines de producción sin restricciones comerciales adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, bidireccional) |
| Parametros totales | 1.487.924.736 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion a 8/4 bits posible via herramientas externas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 1.792 |
| Tokenizador | SentencePiece, vocabulario de 102.400 |
| Codificacion posicional | RoPE |
| Tamano del repositorio | 3,0 GB |
| Modelo base | iamtatsuki05/ModernBERT-EN-1B-PT-stage1 |
| Dataset de entrenamiento | google/wiki40b |
| Tokens observados | ~2.400 millones |
| Pipeline | fill-mask |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, es decir, una variante modernizada de BERT que sustituye la codificacion posicional absoluta por RoPE, emplea atencion con FlashAttention-2 y soporta secuencias largas de hasta 8.192 tokens. La dimensión oculta es de 1.792 y el tokenizador SentencePiece cubre un vocabulario de 102.400 entradas, lo que reduce la fragmentacion en textos tecnicos y de dominio. Al ser un encoder bidireccional, el objetivo de entrenamiento es masked language modeling: se enmascaran tokens y el modelo predice el token original usando contexto a izquierda y derecha.

El entrenamiento se realiza en dos etapas. La stage2 parte del checkpoint stage1 y continua el preentrenamiento sobre google/wiki40b, un corpus de articulos de Wikipedia en ingles, acumulando aproximadamente 2.400 millones de tokens vistos con contexto de 8.192. La model card no detalla la composicion exacta del dataset, el numero total de pasos, la tasa de aprendizaje ni si hubo fases de ajuste con datos adicionales; esos datos figuran como no disponibles. Tampoco se documenta el uso de RLHF o DPO, algo esperable en un encoder de preentrenamiento puro. El proyecto MIREI compara esta receta con un modelo Llama de tamano equivalente entrenado en las mismas condiciones, lo que constituye el principal interes metodologico del checkpoint.

## Capacidades

- Relleno de mascaras (fill-mask): predice tokens enmascarados a partir del contexto bidireccional, tarea para la que esta etiquetado el pipeline.
- Generacion de representaciones contextuales de tokens y secuencias, base para embeddings de frases tras fine-tuning o pooling.
- Comprension de lenguaje natural en ingles: clasificacion de texto, analisis de sentimiento, NER y extraccion de relaciones tras ajuste supervisado.
- Similitud semantica y recuperacion de informacion, aprovechando la ventana de 8.192 tokens para documentos largos.
- Respuesta a preguntas extractiva sobre pasajes extensos.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No dispone de tool calling, function calling, modo de razonamiento explicito ni capacidades de vision o audio.
- No es un modelo generativo autoregresivo: no produce texto libre ni mantiene conversaciones multi-turno.

## Casos de uso

- Clasificacion de documentos largos: con 8.192 tokens de contexto, el modelo puede procesar contratos, articulos o informes completos en una sola pasada tras anadir una cabeza de clasificacion, evitando el truncado que exigen encoders de 512 tokens.
- Busqueda semantica y RAG: fine-tuning con pares pregunta-respuesta o con tecnicas contrastivas para generar embeddings de fragmentos y consultas, alimentando un indice vectorial en un sistema de recuperacion aumentada.
- Extraccion de entidades y relaciones: ajuste con datos etiquetados para pipelines de NER en dominios como legal, financiero o cientifico, aprovechando el vocabulario amplio del tokenizador para terminos especializados.
- Moderacion de contenido y filtrado: clasificacion de textos de entrada en categorias de riesgo; el tamano de 1B ofrece mayor capacidad de representacion que encoders de 100-300M manteniendo un coste de inferencia contenido.
- Analisis de resenas y voz del cliente: sentimiento y clasificacion tematica sobre resenas largas o hilos de comentarios, con la ventaja de procesar el documento completo sin segmentacion.
- Deteccion de similitud y deduplicacion: calculo de embeddings de pares de documentos para detectar duplicados o plagio en corpus extensos, usando la ventana larga para comparar fragmentos completos.
- Preentrenamiento base para dominio especifico: punto de partida para continuar el preentrenamiento con masked LM sobre corpus propios (medicina, derecho, codigo) antes de tareas downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de GLUE, SuperGLUE, MMLU, SQuAD ni evaluaciones de similitud semantica para este checkpoint, y el articulo citado (arXiv 2611.41554) se orienta al analisis comparativo de arquitecturas encoder frente a decoder en embeddings de frases, no a la publicacion de una tabla de resultados por checkpoint.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 3 GB solo para pesos (1,49B parametros x 2 bytes), mas activaciones y cache de atencion; con lotes pequenos y contexto corto, un total de 4-6 GB es realista.
- VRAM estimada en fp32: aproximadamente 6 GB para pesos, mas overhead de activaciones.
- GPU consumer: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; tambien en GPUs de 8 GB con cuantizacion a 8 bits o bf16 y lotes pequenos.
- GPU de datacenter: A100 40/80 GB, H100 y L40S para entrenamiento y fine-tuning con lotes grandes y contexto de 8.192 tokens.
- Despliegue: compatible con transformers (>=4.51.0), accelerate (>=1.6.0), sentencepiece (>=0.2.0) y flash-attn (>=2.7.3). Para servir en produccion, opciones como Text Embeddings Inference (TEI), vLLM (soporte de encoders segun version) o un servidor FastAPI con transformers; llama.cpp y Ollama no son la via natural para un encoder de fill-mask.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia estructural, un encoder de 1,5B con FlashAttention-2 y contexto corto suele procesar lotes con throughput alto en A100/H100, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModernBERT-EN-1B-PT-stage2 (este) | 1,49B | 8.192 | ModernBERT encoder | MIT | Hugging Face |
| iamtatsuki05/Llama-EN-1B-PT-stage2 | ~1B (no detallado) | 8.192 (misma receta) | Llama decoder | no disponible en la informacion | Hugging Face |
| ModernBERT-base (referencia de la familia) | ~149M | 8.192 | ModernBERT encoder | Apache 2.0 | Hugging Face |
| BERT-large | ~340M | 512 | BERT encoder | Apache 2.0 | Hugging Face |

La comparativa directa mas relevante es con el checkpoint Llama-EN-1B-PT-stage2 del mismo autor, entrenado con la misma receta sobre wiki40b y el mismo contexto, lo que permite aislar el efecto de la arquitectura encoder frente a decoder en tareas de representacion. Frente a ModernBERT-base y BERT-large, este modelo multiplica por 4-10 el numero de parametros, a costa de mayor VRAM y latencia. No se dispone de datos de rendimiento comparado para cuantificar la diferencia.

## Limitaciones y advertencias

- Solo ingles: no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Es un modelo de preentrenamiento (masked LM), no un asistente instruido: no sigue instrucciones ni mantiene dialogos sin fine-tuning adicional.
- Riesgo de alucinacion en tareas generativas si se fuerza su uso fuera de su diseno; como encoder, el riesgo se traslada a predicciones de fill-mask incorrectas con alta confianza.
- Sesgos inheridos de Wikipedia en ingles: sesgo de cobertura geografica y cultural, infrarrepresentacion de variedades no estandar y posibles sesgos de genero o etnicos en las representaciones.
- Entrenamiento limitado: ~2,4B tokens es un volumen modesto para un modelo de 1,5B parametros, por lo que las representaciones pueden ser menos robustas que las de encoders entrenados con cientos de miles de millones de tokens.
- Sin datos publicados de evaluacion: no es posible verificar su calidad frente a alternativas establecidas antes de desplegarlo.
- Licencia MIT: permite uso comercial y modificacion sin restricciones adicionales, pero el autor no ofrece garantias ni soporte.
- Sin cuantizaciones oficiales publicadas (GGUF, GPTQ, AWQ); habria que generarlas con herramientas externas.
- La fecha de creacion del repositorio (2026) y el numero de descargas (51) indican un modelo muy reciente y con poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/ModernBERT-EN-1B-PT-stage2
- Checkpoint base stage1: https://huggingface.co/iamtatsuki05/ModernBERT-EN-1B-PT-stage1
- Checkpoint hermano Llama: https://huggingface.co/iamtatsuki05/Llama-EN-1B-PT-stage2
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset google/wiki40b: https://huggingface.co/datasets/google/wiki40b
- Articulo arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
