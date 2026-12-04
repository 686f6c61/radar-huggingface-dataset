# DannieAI/bge-base-Apple-matryoshka

## Resumen

DannieAI/bge-base-Apple-matryoshka es un modelo de embeddings de frases (sentence transformer) obtenido mediante fine-tuning de BAAI/bge-base-en-v1.5 sobre un corpus de documentos de sostenibilidad de Apple. Lo desarrolla DannieAI y está pensado para tareas de similitud semántica y recuperación de información (retrieval) dentro de ese dominio concreto: informes medioambientales, métricas de emisiones, programas de energía renovable y contenidos corporativos similares.

El modelo mantiene la arquitectura BERT-base del modelo base, con 109.482.240 parámetros y una dimensión de embedding nativa de 768, pero incorpora entrenamiento con MatryoshkaLoss, lo que permite truncar los embeddings a dimensiones menores conservando parte de la calidad. Se entrenó con MultipleNegativesRankingLoss sobre un conjunto de 3.924 ejemplos, lo que lo orienta a pares consulta-documento.

Es relevante porque ilustra el patrón de especialización de embeddings sobre un corpus vertical: en lugar de usar un modelo generalista, se ajusta un encoder compacto para un dominio estrecho y se despliega en pipelines de RAG o búsqueda semántica interna. Los resultados publicados por el autor son, sin embargo, muy bajos, lo que debe tenerse en cuenta antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (encoder transformer) con pooling para sentence-transformers |
| Parametros totales | 109.482.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BAAI/bge-base-en-v1.5 admite 512 tokens; el autor no lo declara) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Dimension de embedding | 768 (nativa), truncable por Matryoshka |
| Modelo base | BAAI/bge-base-en-v1.5 |
| Tamano del repositorio | 0,4 GB |
| Funcion de perdida | MatryoshkaLoss + MultipleNegativesRankingLoss |
| Tamano del dataset de entrenamiento | 3.924 ejemplos |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de BAAI/bge-base-en-v1.5, un encoder BERT-base de 12 capas y 768 dimensiones de representación oculta. Sobre esa base se aplica el pipeline estándar de sentence-transformers: pooling de la salida del encoder para producir un vector denso por frase o pasaje, optimizado para similitud coseno. No hay cambios arquitectónicos estructurales respecto al modelo base; la innovación está en el régimen de entrenamiento.

El entrenamiento combina MatryoshkaLoss con MultipleNegativesRankingLoss sobre 3.924 ejemplos. MatryoshkaLoss permite que las primeras dimensiones del embedding concentren la información más relevante, de modo que truncar el vector a 512, 256 o 128 dimensiones degrade la calidad de forma gradual y controlada, lo que abarata almacenamiento y acelera la búsqueda vectorial. MultipleNegativesRankingLoss es la pérdida estándar para retrieval con pares positivos y negativos en el batch. No se documentan detalles sobre composición exacta del dataset, número de tokens vistos, ni si hubo etapas de destilación o hard negatives.

## Capacidades

- Generación de embeddings densos para similitud semántica entre frases y pasajes.
- Recuperación de información (retrieval) consulta-documento en dominio de sostenibilidad corporativa.
- Feature extraction para pipelines de búsqueda semántica y clustering.
- Embeddings truncables (Matryoshka) a dimensiones menores para indexación eficiente.
- Compatible con text-embeddings-inference y con endpoints de Hugging Face.
- Integración directa con sentence-transformers para codificación por lotes.
- No soporta tool calling, agentes, visión ni audio: es un encoder, no un modelo generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Búsqueda semántica interna sobre informes de sostenibilidad: indexar los PDF anuales de una empresa y recuperar pasajes relevantes ante consultas en lenguaje natural, usando el embedding de 768 dimensiones o una versión truncada para reducir el índice.
- RAG sobre documentación corporativa medioambiental: alimentar un pipeline de generación aumentada donde el retriever filtra fragmentos de informes ESG antes de pasarlos a un LLM.
- Deduplicación y clustering de pasajes: agrupar secciones repetidas o temáticamente próximas en grandes corpus de informes, aprovechando la similitud coseno.
- Clasificación zero-shot de textos por similitud con descripciones de categoría: etiquetar párrafos como energía renovable, materiales reciclados o emisiones sin entrenar un clasificador dedicado.
- Enrutamiento de consultas en atención al cliente: decidir a qué base de conocimiento o equipo derivar una pregunta comparando su embedding con prototipos de cada categoría.
- Evaluación de cobertura documental: medir qué consultas frecuentes tienen pasajes suficientemente próximos en el corpus y cuáles quedan sin cobertura.
- Prototipado rápido de motores de búsqueda vertical: al ser un modelo de 0,4 GB, cabe en CPU y permite iterar sobre un dominio concreto antes de invertir en un encoder mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (task: information retrieval, dataset: "dim 768"). No están verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Cosine Accuracy@1 | 0,0069 |
| Cosine Accuracy@3 | 0,0138 |
| Cosine Accuracy@5 | 0,0138 |
| Cosine Accuracy@10 | 0,0550 |
| Cosine Precision@1 | 0,0069 |
| Cosine Precision@3 | 0,0046 |
| Cosine Precision@5 | 0,0028 |
| Cosine Precision@10 | 0,0055 |
| Cosine Recall@1 | 0,0069 |
| Cosine Recall@3 | 0,0138 |
| Cosine Recall@5 | 0,0138 |
| Cosine Recall@10 | 0,0550 |

Los valores son muy bajos en términos absolutos: un Recall@10 del 5,5 % implica que en la gran mayoría de consultas el pasaje relevante no aparece entre los diez primeros. Esto sugiere un desajuste entre el régimen de entrenamiento y la tarea de evaluación, o un conjunto de evaluación particularmente exigente. No se han publicado resultados de benchmarks adicionales (MMLU, MTEB u otros) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 0,45 GB solo de pesos, más activaciones; en la práctica menos de 2 GB para lotes pequeños.
- VRAM en fp16: alrededor de 0,25 GB de pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB (RTX 3060, RTX 4060, T4). Para indexación a gran escala, A10G o L4 ofrecen buen throughput por vatio.
- CPU: viable para inferencia en tiempo real con lotes pequeños; el modelo es un BERT-base y corre en CPU con latencias de decenas de milisegundos por frase.
- Despliegue: sentence-transformers, text-embeddings-inference (soportado según los tags), Hugging Face Inference Endpoints, o exportación a ONNX. No se declara soporte explícito de llama.cpp u Ollama, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Notas |
|---|---|---|---|---|---|
| DannieAI/bge-base-Apple-matryoshka | 109,5 M | no disponible | 768 (truncable) | apache-2.0 | Fine-tuning vertical sobre corpus Apple; métricas declaradas muy bajas |
| BAAI/bge-base-en-v1.5 | 109,5 M | 512 tokens | 768 | MIT | Modelo base generalista, referencia sólida en MTEB para su tamano |
| BAAI/bge-small-en-v1.5 | 33 M | 512 tokens | 384 | MIT | Version compacta, menor calidad pero mucho mas rapida |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 tokens | 384 | apache-2.0 | Estandar de facto para embeddings ligeros en CPU |

La comparación con el modelo base es la más informativa: cualquier uso en producción debería validarse frente a BAAI/bge-base-en-v1.5 sin fine-tuning, dado que las métricas publicadas de esta variante no permiten justificar su adopción por sí solas.

## Limitaciones y advertencias

- Métricas de retrieval declaradas muy bajas (Recall@10 del 5,5 %), lo que cuestiona su utilidad directa en producción sin una evaluación propia.
- Entrenado únicamente en inglés; no cubre consultas en castellano ni otros idiomas.
- Dominio muy estrecho (informes de sostenibilidad de Apple); el rendimiento fuera de ese corpus es incierto.
- Riesgo de sobreajuste al vocabulario y estilo del corpus de entrenamiento, con 3.924 ejemplos.
- No es un modelo generativo: no produce texto, solo embeddings; no admite tool calling ni razonamiento multi-paso.
- La longitud máxima de contexto no está declarada por el autor; se hereda presumiblemente del modelo base (512 tokens), pero conviene verificarlo.
- Licencia apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales que conviene revisar.
- El modelo tiene 24 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni informes independientes de calidad.
- No se declaran sesgos específicos, pero al derivar de un corpus corporativo puede reflejar el sesgo editorial de ese material.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DannieAI/bge-base-Apple-matryoshka
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Paper de Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de Matryoshka Representation Learning (arXiv:2205.13147): https://arxiv.org/abs/2205.13147
- Paper de Multiple Negatives Ranking (arXiv:1807.03748): https://arxiv.org/abs/1807.03748
