# AndrOidBB7/hams-reranker-ft

## Resumen

hams-reranker-ft es un cross-encoder de reordenamiento (reranking) entrenado por AndrOidBB7 como parte del sistema Hams RAG, una infraestructura de generacion aumentada por recuperacion (RAG) autoalojada para arabe e ingles. Se construye sobre BAAI/bge-reranker-v2-m3, un modelo de 568 millones de parametros con arquitectura XLM-RoBERTa, y se afina mediante full fine-tuning con la libreria sentence-transformers para mejorar la precision del reordenamiento de pasajes recuperados en un dominio de conocimiento especifico.

El modelo resuelve el problema de la precision en la segunda fase de un pipeline de recuperacion: dado un conjunto de candidatos obtenidos por busqueda hibrida (embeddings densos mas BM25), asigna una puntuacion de relevancia a cada par consulta-pasaje. Su aportacion diferencial es el ajuste fino con negativos dificiles generados a partir del propio embedder afinado y BM25, lo que incrementa de forma medible el nDCG@10 en consultas cruzadas entre idiomas (de 0,705 a 0,811 en el conjunto de test).

Es relevante ahora porque demuestra un flujo de trabajo reproducible y de bajo coste (8,9 minutos en una sola Tesla T4) para especializar un reranker multilingue en un dominio concreto, con calibracion de probabilidades y umbral de abstención incluidos, y con licencia Apache-2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (cross-encoder), base BAAI/bge-reranker-v2-m3 |
| Parametros totales | 567.755.777 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (384 usados en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en FP16; compatible con text-embeddings-inference) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en XLM-RoBERTa que procesa conjuntamente la consulta y el pasaje para producir una puntuacion de relevancia. Se parte de BAAI/bge-reranker-v2-m3 y se realiza full fine-tuning con el CrossEncoderTrainer de sentence-transformers. La funcion de perdida es BinaryCrossEntropyLoss con pos_weight = 7, reflejando la proporcion de siete negativos por cada positivo.

Los datos de entrenamiento consisten en 8.960 pares consulta-pasaje del split de entrenamiento del dataset AndrOidBB7/hams-kb-rag. Los negativos se seleccionan entre los 30 mejores candidatos hibridos del embedder afinado mas BM25, priorizando confusores disenados y excluyendo por fact-id. Los hiperparametros son 2 epocas, batch de 8, tasa de aprendizaje 1e-5, warmup 0.1, weight decay 0.01, longitud maxima 384, FP16 y semilla 42. El entrenamiento completo tarda 8,9 minutos en una Tesla T4. Tras el entrenamiento se aplica calibracion de Platt sobre validacion (a = 0,667, b = -2,275), reduciendo el ECE de 0,072 a 0,010, y se fija un umbral de abstención tau = 0,019 sobre la puntuacion calibrada.

## Capacidades

- Reordenamiento de pasajes para pipelines de recuperacion (text-ranking).
- Puntuacion de relevancia consulta-pasaje mediante cross-encoder.
- Recuperacion bilingue arabe-ingles y consultas cruzadas entre ambos idiomas.
- Calibracion de probabilidades integrada (Platt scaling) para umbrales operativos.
- Abstención ante consultas sin respuesta en el corpus (umbral calibrado, F1 de no-encontrado 0,78 en validacion).
- Integracion con sentence-transformers y con text-embeddings-inference.
- No dispone de tool calling, generacion de texto ni capacidades multimodales: es exclusivamente un modelo de ranking.

## Casos de uso

- Segunda fase de un pipeline RAG arabe-ingles: tras la recuperacion hibrida, el modelo reordena los 20-30 mejores candidatos y mejora el nDCG@10 de 0,819 a 0,873, lo que se traduce en respuestas mas precisas del generador.
- Busqueda documental bilingue en empresas: consultas en ingles sobre corpus en arabe (o viceversa) se benefician de la mejora de 0,705 a 0,811 en nDCG@10 cross-lingual.
- Atencion al cliente con base de conocimiento propia: el umbral de abstención (tau = 0,019, 0,8 % de falsas abstenciones) permite derivar a un agente humano cuando ningun pasaje supera el umbral de relevancia calibrado.
- Filtrado de contexto para reducir coste de inferencia: al reordenar y truncar a los mejores pasajes antes de enviarlos al LLM generador, se reduce el numero de tokens de contexto y el coste por consulta.
- Evaluacion y monitorizacion de calidad de recuperacion: las puntuaciones calibradas permiten construir metricas de confianza y detectar degradacion del indice documental.
- Especializacion rapida en un dominio nuevo: el flujo de entrenamiento (8,9 minutos en una T4, 8.960 pares) es replicable para otros corpus con negativos dificiles generados por el propio embedder.
- Despliegue en infraestructura modesta: con 1,1 GB en FP16 y aproximadamente 1,1 GB de VRAM mas activaciones, cabe en GPUs de consumo y en entornos autoalojados.

## Benchmarks y rendimiento

Resultados en el split de test con la configuracion servida (hibrido + rerank):

| Metrica | Reranker base | Fine-tuned |
|---|---|---|
| nDCG@10, todas las consultas | 0,819 | 0,873 |
| nDCG@10, cross-lingual (IC 95 % de la diferencia [0,070, 0,144], p = 0,0005) | 0,705 | 0,811 |
| Recall@1 | 0,677 | 0,784 |
| Recall@5 | 0,913 | 0,937 |

En validacion tras el entrenamiento: nDCG@10 de 0,862 y MRR@10 de 0,814. Calibracion: ECE de 0,072 sin calibrar a 0,010 calibrado. Abstención: F1 de no-encontrado 0,78 y 0,8 % de falsas abstenciones en validacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,1 GB en FP16 para los pesos, mas activaciones para lotes de 20 pares de 384 tokens.
- GPU recomendadas: Tesla T4 (usada para el entrenamiento), A100, H100 para alto throughput; RTX 4090 y RTX 3090 sobradas para inferencia.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas de VRAM en FP16.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (etiqueta endpoints_compatible), vLLM no aplica (no es un modelo generativo); llama.cpp y Ollama no estan indicados en la informacion disponible.
- Latencia y throughput: no disponibles; el entrenamiento completo requirio 8,9 minutos en una T4, lo que da una idea del coste computacional por par.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hams-reranker-ft | 568M | 512 | 0,873 (todas), 0,811 (cross-lingual) | Apache-2.0 | Hugging Face |
| BAAI/bge-reranker-v2-m3 (base) | 568M | 512 | 0,819 (todas), 0,705 (cross-lingual) | Apache-2.0 | Hugging Face |
| Otros rerankers comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con el modelo base es la unica disponible en la informacion proporcionada; no se aportan datos de otros rerankers de la misma categoria.

## Limitaciones y advertencias

- Ventana de contexto de 512 tokens, con solo 384 usados durante el entrenamiento; pasajes mas largos se truncan.
- Las puntuaciones estan calibradas unicamente en el dominio del dataset hams-kb-rag; fuera de ese dominio la calibracion y el umbral de abstención pueden no ser validos.
- El ajuste fino se realizo sobre 8.960 pares de un dominio concreto, por lo que el rendimiento puede degradarse en corpus con distribucion diferente.
- Solo cubre arabe e ingles; no hay evaluacion en otros idiomas.
- Riesgo de sesgo heredado del corpus de entrenamiento y del modelo base XLM-RoBERTa.
- No genera texto: cualquier expectativa de respuesta generativa requiere un LLM adicional en el pipeline.
- Uso comercial permitido por la licencia Apache-2.0, sin restricciones adicionales indicadas.
- El modelo tiene 36 descargas y 0 likes en el momento de la consulta, lo que limita la validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AndrOidBB7/hams-reranker-ft
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Dataset de entrenamiento: https://huggingface.co/datasets/AndrOidBB7/hams-kb-rag
- Codigo, datos y benchmarks del sistema Hams RAG: https://github.com/andrew-adel-labib/hams-rag
- Resultados antes/despues: https://github.com/andrew-adel-labib/hams-rag/blob/main/results/before_after.md
- Ablacion de componentes: https://github.com/andrew-adel-labib/hams-rag/blob/main/results/ablation.md
