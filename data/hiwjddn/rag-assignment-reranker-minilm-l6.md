# hiwjddn/rag-assignment-reranker-minilm-l6

## Resumen

El modelo `hiwjddn/rag-assignment-reranker-minilm-l6` es un cross-encoder de reordenamiento (reranker) desarrollado por el usuario hiwjddn en el contexto de un proyecto academico de RAG (generacion aumentada por recuperacion) para el curso 2026-2, construido sobre el corpus NQ-open (Natural Questions). Su funcion es recibir pares consulta-pasaje y asignarles una puntuacion de relevancia, de modo que un sistema de recuperacion pueda reordenar los candidatos devueltos por una primera etapa (BM25) y entregar solo los mejores al modelo generador. Parte del checkpoint `cross-encoder/ms-marco-MiniLM-L6-v2` de 22,7 millones de parametros y lo afina con datos del dataset `NLPlab-skku/RAG-assignment` v2.

La relevancia practica del modelo es doble: por un lado, demuestra que un ajuste fino cuidadoso de un cross-encoder pequeno (22M) puede mejorar sustancialmente una etapa de reranking en un pipeline RAG real, pasando de un R@1 en dev de 0,511 con el modelo base a 0,590 tras el afinado. Por otro lado, el autor publica todos los datos de entrenamiento y los scripts de reproduccion, lo que lo convierte en un ejemplo reproducible y didactico de como construir y evaluar un reranker para tareas de respuesta a preguntas sobre documentos.

Se trata de un modelo especializado y de alcance limitado: solo ingles, solo ranking de texto y sin capacidades generativas. No es un modelo de proposito general, sino una pieza concreta dentro de una arquitectura RAG (BM25 + reranker + generador Qwen2.5-1.5B-Instruct afinado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM-L6), cross-encoder para ranking |
| Parametros totales | 22.713.601 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length de entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser safetensors FP32/FP16 se puede convertir a GGUF/ONNX con herramientas externas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-ranking |
| Libreria | sentence-transformers (CrossEncoder) |
| Modelo base | cross-encoder/ms-marco-MiniLM-L6-v2 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en MiniLM-L6, un transformer encoder de 6 capas y 22,7 millones de parametros. A diferencia de un bi-encoder, procesa conjuntamente la consulta y el pasaje en una sola pasada y emite un logit de relevancia, lo que permite capturar interacciones token a token entre pregunta y documento a costa de mayor coste computacional por par. La entrada de pasaje sigue el formato `"Titulo. Cuerpo"` y la longitud maxima es de 256 tokens.

El afinado se realizo exclusivamente con los splits `train_qa`, `train_qrels` y `corpus` del dataset `NLPlab-skku/RAG-assignment` v2. Se usaron 57.449 preguntas de entrenamiento (excluyendo 1.000 de validacion con semilla 42 y 431 sin negativos suficientes), generando 132.382 filas de la forma (pregunta, 1 positivo, 7 negativos). Los positivos combinan el pasaje gold de `train_qrels` con hasta dos pasajes "weak positive" que contienen la cadena de respuesta; los negativos se muestrean aleatoriamente del top-30 de BM25 (bm25s, k1=1.5, b=0.75) descartando los que contienen la respuesta. La perdida es entropia cruzada listwise (`MultipleNegativesRankingLoss`) con sampler `NO_DUPLICATES` para evitar preguntas repetidas en un mismo batch. Hiperparametros: lr 2e-5, warmup 10%, batch de 16 filas, 1 epoch, max_length 256, fp16, semilla 42, entrenado en una NVIDIA Quadro RTX 8000.

## Capacidades

- Ranking de relevancia consulta-pasaje: asigna una puntuacion escalar a cada par, apta para reordenar candidatos de una primera etapa de recuperacion.
- Reordenamiento en pipelines RAG: disenado para tomar el top-100 de BM25 y devolver el top-5 al generador.
- Respuesta a preguntas sobre documentos (extractive QA como etapa intermedia): el modelo no genera respuestas, pero selecciona los pasajes que las contienen.
- Evaluacion con metricas de recall: el autor reporta answer recall (presencia de la cadena de respuesta en el pasaje) en validacion y dev.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades multimodales (sin vision ni audio).
- Multilingue: no; solo ingles.

## Casos de uso

- Reordenamiento en un sistema RAG sobre dominios documentales en ingles: se coloca detras de un recuperador lexico o denso, se puntuan los 100 primeros candidatos y se pasan los 5 mejores al generador, reduciendo el ruido contextual y mejorando la fidelidad de la respuesta.
- Respuesta a preguntas sobre bases de conocimiento tipo Natural Questions: el modelo esta afinado especificamente con NQ-open, por lo que es adecuado para consultas factuales sobre pasajes de Wikipedia en ingles.
- Filtrado de contexto para modelos generativos pequenos: al limitar el contexto a los 5 pasajes mas relevantes, un generador de 1,5B como Qwen2.5-1.5B-Instruct recibe menos distractores y reduce alucinaciones, como muestra el salto de span-EM de 0,338 a 0,556 en el sistema completo del autor.
- Busqueda semantica en motores de documentacion tecnica: integrado en un pipeline de busqueda sobre manuales o documentacion en ingles, reordena los resultados de BM25 antes de mostrarlos al usuario.
- Evaluacion y experimentacion academica: sirve como referencia reproducible para comparar estrategias de minado de negativos (gold-only frente a gold + weak positives) en tareas de ranking.
- Prototipado rapido en consumer GPU: con 22M de parametros cabe en cualquier GPU de consumo e incluso en CPU para lotes pequenos, lo que permite iterar sobre pipelines RAG sin infraestructura dedicada.
- Componente de un sistema de soporte interno: para preguntas frecuentes en ingles sobre una base documental, se reordena la recuperacion y se entrega el contexto al generador del mismo proyecto.

## Benchmarks y rendimiento

Resultados reportados por el autor. La seleccion de modelo se hizo solo con validacion (1.000 preguntas extraidas de train); dev corresponde a NQ-open dev con 1.000 preguntas y la metrica es answer recall (la cadena de respuesta aparece en el pasaje).

| Reranker (reordena top-100 de BM25) | val R@1 | val R@5 | dev R@1 | dev R@5 |
|---|---|---|---|---|
| Sin reranker (orden BM25) | 0,299 | 0,531 | 0,267 | 0,490 |
| ms-marco-MiniLM-L6-v2 (sin afinar) | 0,536 | 0,786 | 0,511 | 0,752 |
| Afinado solo con positivos gold | 0,587 | 0,803 | 0,565 | 0,788 |
| Este modelo (gold + weak positives) | 0,613 | 0,825 | 0,590 | 0,799 |

Rendimiento del sistema RAG completo (reranker + top-5 de contexto + generador afinado): span-EM en dev de 0,556, frente a 0,338 del baseline.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP16 (22,7M de parametros, aproximadamente 45 MB de pesos mas estados de activacion y overhead del runtime); en FP32 alrededor de 90 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor entreno en una NVIDIA Quadro RTX 8000, pero la inferencia es viable en GPUs mucho menores.
- Cabe en GPU de consumo: si, en cualquier modelo moderno (RTX 3060, RTX 4060, RTX 4090, e incluso GPUs integradas o CPU para lotes pequenos).
- Opciones de despliegue: `sentence-transformers` con `CrossEncoder`, Text Embeddings Inference (TEI, el repo incluye el tag `text-embeddings-inference`), endpoints compatibles de Hugging Face, y conversion a ONNX o GGUF mediante herramientas externas (no publicadas por el autor).
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano del modelo y la longitud maxima de 256 tokens, la latencia por par es del orden de milisegundos en GPU y el throughput permite procesar cientos de pares por segundo en una GPU moderna, aunque estas cifras no estan verificadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hiwjddn/rag-assignment-reranker-minilm-l6 | 22,7M | 256 tokens | Cross-encoder | Apache 2.0 | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L6-v2 | 22,7M | 512 tokens (tipico) | Cross-encoder | Apache 2.0 | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L12-v2 | aprox. 33M | 512 tokens (tipico) | Cross-encoder | Apache 2.0 | Hugging Face |
| BAAI/bge-reranker-base | aprox. 278M | 512 tokens (tipico) | Cross-encoder | MIT | Hugging Face |

Frente a su modelo base, este checkpoint mejora el R@1 en dev de 0,511 a 0,590 y el R@5 de 0,752 a 0,799, a costa de un dominio mas estrecho (NQ-open) y un limite de 256 tokens. Frente a alternativas mas grandes como bge-reranker-base, ofrece un coste computacional mucho menor pero sin datos publicados de comparacion directa en la misma evaluacion.

## Limitaciones y advertencias

- Modelo especializado y de nicho: solo esta afinado para ranking consulta-pasaje en ingles sobre el dominio de NQ-open; su rendimiento fuera de ese dominio no esta evaluado.
- Ventana de contexto limitada a 256 tokens: los pasajes mas largos se truncan, lo que puede perder la evidencia relevante si esta al final del documento.
- Solo ingles: no soporta consultas ni pasajes en castellano ni en otros idiomas.
- No genera texto: es exclusivamente un reranker; requiere un generador separado para producir respuestas.
- Riesgo de sesgo y alucinacion: el modelo hereda los sesgos del corpus NQ-open y de MS MARCO; sus puntuaciones no son calibradas y pueden favorecer pasajes con solapamiento lexico con la consulta.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar las condiciones del dataset de entrenamiento (`NLPlab-skku/RAG-assignment`) si se redistribuye el modelo.
- Popularidad muy baja (11 descargas, 0 likes): no hay validacion independiente de los resultados reportados.
- Fecha de creacion en 2026-12-03: verificar la vigencia del checkpoint y de los enlaces antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hiwjddn/rag-assignment-reranker-minilm-l6
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Dataset de entrenamiento publicado: https://huggingface.co/datasets/hiwjddn/rag-assignment-reranker-train
- Dataset original del proyecto: https://huggingface.co/datasets/NLPlab-skku/RAG-assignment
- Generador del mismo sistema: https://huggingface.co/hiwjddn/rag-assignment-generator-qwen2.5-1.5b-sft
