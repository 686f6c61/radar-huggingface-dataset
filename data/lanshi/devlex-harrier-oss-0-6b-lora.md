# lanshi/devlex-harrier-oss-0.6b-lora

## Resumen

DevLex Harrier-OSS-v1-0.6B LoRA es un adaptador PEFT LoRA publicado por el usuario `lanshi` sobre el modelo base `microsoft/harrier-oss-v1-0.6B`, orientado a recuperación de terminología (terminology retrieval) dentro del proyecto DevLex. No es un modelo generativo, sino un modelo de extracción de características (feature-extraction) que produce embeddings para tareas de similitud y recuperación semántica.

El adaptador añade 20.185.088 parámetros entrenables sobre el modelo base de 0,6B de parámetros, y se entrenó con 3.200 ejemplos de entrenamiento, 680 de validación y 60 de benchmark. Su relevancia radica en que mejora de forma medible las métricas de recuperación del modelo base, especialmente en Recall@1 de validación (de 0,8368 a 0,9912) y en MRR@5 (de 0,9833 a 0,9917), lo que lo hace útil para sistemas de búsqueda de términos técnicos o glosarios.

El repositorio ocupa 0,1 GB y se distribuye en formato safetensors bajo la librería PEFT. La licencia y los idiomas soportados no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre modelo base transformer (microsoft/harrier-oss-v1-0.6B); arquitectura interna del base no disponible |
| Parametros totales | 20.185.088 parametros entrenables en el adaptador; tamano del modelo base 0,6B (no disponible el desglose total combinado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye mediante PEFT LoRA sobre `microsoft/harrier-oss-v1-0.6B`, un modelo de 0,6B de parámetros. El adaptador añade 20.185.088 parámetros entrenables, lo que representa una fracción pequena del modelo base y permite ajustar el comportamiento de extracción de embeddings sin reentrenar los pesos completos. La arquitectura interna concreta del modelo base (tipo de transformer, mecanismo de atención, pooling) no está detallada en la información disponible; la model card indica `pooling: ?`, por lo que la estrategia de agregación de tokens no está especificada.

El entrenamiento se realizó durante 600 pasos globales con un conjunto de 3.200 ejemplos de entrenamiento, 680 de validación y 60 de benchmark. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. La tarea objetivo es terminology retrieval, es decir, recuperación de términos mediante similitud de embeddings.

## Capacidades

- Generación de embeddings para extracción de características (pipeline `feature-extraction`).
- Recuperación de terminología (terminology retrieval) mediante similitud semántica entre consultas y términos.
- Búsqueda y ranking de candidatos con métricas de recuperación (Recall@1, Recall@3, Recall@5, MRR@5, NDCG@5).
- Integración con la librería PEFT y Transformers para cargar el adaptador sobre el modelo base.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión ni audio, al ser un modelo de embeddings.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible (no aplica a un modelo de extracción de características).
- Capacidades multilingües: no disponible.

## Casos de uso

- Búsqueda de términos técnicos en glosarios: el adaptador genera embeddings de consultas y términos, y permite recuperar el término más relevante por similitud coseno; el Recall@1 de validación de 0,9912 lo hace adecuado para este escenario.
- Deduplicación de entradas terminológicas: comparando embeddings de términos candidatos se pueden detectar duplicados o variantes cercanas en una base de conocimiento.
- Enrutamiento semántico en documentación técnica: dado un fragmento de texto, recuperar la entrada de glosario o término DevLex correspondiente para enlazarlo automáticamente.
- Construcción de índices vectoriales para motores de búsqueda: el adaptador puede alimentar un índice (por ejemplo, FAISS o similar) con embeddings de un corpus terminológico y servir consultas de recuperación.
- Clasificación por similitud en pipelines de anotación: asignar etiquetas o categorías a fragmentos de texto comparando su embedding con el de un conjunto de términos de referencia.
- Evaluación de calidad de recuperación en sistemas internos: usar el adaptador como componente de referencia para medir Recall@k y MRR@5 en conjuntos de validación propios.
- Filtrado de candidatos en sistemas de extracción de terminología: reducir una lista amplia de términos candidatos a los más cercanos a una consulta antes de un paso de revisión humana.

## Benchmarks y rendimiento

Los datos de evaluación publicados en la model card comparan el modelo base con el adaptador LoRA:

| Metrica | Modelo base | LoRA fine-tuned |
|---|---:|---:|
| Benchmark R@1 | 0,9667 | 0,9833 |
| Benchmark R@3 | 1,0000 | 1,0000 |
| Benchmark R@5 | 1,0000 | 1,0000 |
| MRR@5 | 0,9833 | 0,9917 |
| NDCG@5 | 0,9427 | 0,9648 |
| Val Recall@1 | 0,8368 | 0,9912 |

La mejora más pronunciada se observa en Val Recall@1 (+0,1544 puntos absolutos). El benchmark consta de 60 ejemplos, por lo que las métricas de benchmark tienen una base pequena. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 0,6B de parámetros y el adaptador ocupa 0,1 GB en disco, por lo que la inferencia cabe en GPUs de consumo con holgura en precisión FP16/BF16 (estimación orientativa, no confirmada en la información).
- GPU recomendadas: no especificadas; por tamano del modelo base, es viable en GPUs de consumo como RTX 3060/4060/4090, así como en A100/H100 para despliegues por lotes.
- Cabe en GPU de consumo: sí, por el tamano del modelo base (0,6B), aunque no hay confirmación explícita en la información.
- Opciones de despliegue: carga mediante `transformers` + `peft` (ejemplo de uso en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparativa más directa disponible es frente al propio modelo base `microsoft/harrier-oss-v1-0.6B`, cuyos resultados se recogen en la tabla de benchmarks anterior. No se han identificado alternativas de la misma categoría (adaptadores LoRA para terminology retrieval sobre modelos de 0,6B) en la información disponible.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del adaptador ni la del modelo base en la información disponible, lo que impide confirmar si el uso comercial está permitido.
- Idiomas no declarados: no se indica qué idiomas cubre el adaptador, por lo que el rendimiento fuera del dominio de entrenamiento es incierto.
- Tamano del benchmark reducido: el conjunto de benchmark tiene 60 ejemplos, por lo que las métricas de benchmark (R@1, MRR@5, NDCG@5) tienen una base estadística limitada.
- Dominio específico: el adaptador está entrenado para terminology retrieval en el contexto de DevLex; su comportamiento fuera de ese dominio terminológico no está evaluado.
- Estrategia de pooling no especificada (`pooling: ?`): la forma de agregar los embeddings de tokens no está documentada, lo que puede afectar a la reproducibilidad de los resultados.
- No es un modelo generativo: no debe usarse para generación de texto, razonamiento, código ni tareas conversacionales.
- Riesgo de sobreajuste al conjunto de validación: la mejora en Val Recall@1 es muy alta frente a la mejora en benchmark (0,8368 a 0,9912 en validación frente a 0,9667 a 0,9833 en benchmark), lo que sugiere que conviene validar el adaptador en datos propios antes de usarlo en producción.
- Sin datos de sesgo ni de alucinación: no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lanshi/devlex-harrier-oss-0.6b-lora
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-0.6B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
