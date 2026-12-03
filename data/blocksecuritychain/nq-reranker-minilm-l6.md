# blocksecuritychain/nq-reranker-minilm-l6

## Resumen

El modelo `blocksecuritychain/nq-reranker-minilm-l6` es un cross-encoder de reordenación (reranker) obtenido mediante fine-tuning del checkpoint `cross-encoder/ms-marco-MiniLM-L6-v2` sobre el conjunto de datos de relevancia de Natural Questions (`NLPlab-skku/RAG-assignment`, split `train_qrels`). Su función es recibir pares consulta-documento y emitir una puntuación de relevancia que permite reordenar los candidatos recuperados por un sistema de búsqueda léxica o densa, en este caso los 100 primeros resultados de BM25.

Se trata de un modelo de tamaño reducido, con 22.713.601 parámetros reales según los pesos en safetensors, y un repositorio de apenas 0,1 GB. Está pensado para integrarse en pipelines de generación aumentada por recuperación (RAG), donde el reordenamiento fino de candidatos mejora la precisión del contexto que finalmente recibe el generador. Su arquitectura es la de un transformer encoder de tipo BERT, con una cabeza de clasificación que produce una única puntuación por par.

La relevancia actual del modelo es limitada: no tiene descargas ni interacciones registradas, la licencia no está declarada y la model card es muy escueta, escrita parcialmente en coreano. Aun así, los resultados reportados por el autor en un conjunto de validación de 500 consultas (MRR 0,8346 y acc@1 0,74) son razonables para un reranker de este tamaño en el dominio de preguntas naturales, lo que lo hace potencialmente útil como referencia o como punto de partida para experimentos de recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM-L6) con cabeza de clasificación para cross-encoding |
| Parametros totales | 22.713.601 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Libreria | transformers |
| Modelo base | cross-encoder/ms-marco-MiniLM-L6-v2 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `cross-encoder/ms-marco-MiniLM-L6-v2`, un cross-encoder basado en MiniLM con 6 capas y 22,7 millones de parámetros, diseñado originalmente para el reordenamiento de pasajes en MS MARCO. Sobre esa base se aplicó un fine-tuning con una cabeza de clasificación que puntúa la relevancia de un par consulta-documento. El entrenamiento se realizó sobre el split `train_qrels` del dataset `NLPlab-skku/RAG-assignment`, derivado de Natural Questions, con 30.000 preguntas y 1.875 pasos de optimización.

La configuración de entrenamiento reportada incluye grupos de un positivo y siete negativos duros por consulta, función de pérdida softmax de entropía cruzada en modo listwise, tasa de aprendizaje de 2e-5, batch de 16 consultas, una época y longitud máxima de 256 tokens. Los negativos duros se obtuvieron presumiblemente de los 100 primeros candidatos de BM25, lo que alinea el entrenamiento con el uso previsto: reordenar la salida de un recuperador léxico. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa, algo esperable en un modelo de clasificación de este tipo.

## Capacidades

- Puntuación de relevancia consulta-documento mediante cross-encoding, adecuada para reordenar listas de candidatos.
- Reordenamiento de los 100 primeros resultados de BM25 en pipelines de recuperación.
- Integración en sistemas RAG como segunda etapa de ranking tras un recuperador léxico o denso.
- Clasificación de pares texto-texto con una única salida escalar por par.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints de Hugging Face.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades de visión, audio o modo thinking: no disponibles.

## Casos de uso

- Reordenamiento en pipelines RAG sobre dominio de preguntas naturales: el modelo recibe la consulta del usuario y cada uno de los 100 candidatos de BM25, y devuelve una puntuación que permite seleccionar los 5-10 pasajes más relevantes para el generador. Es adecuado porque fue entrenado exactamente con esa configuración de negativos duros.
- Búsqueda documental interna: en un buscador corporativo con índice léxico, el reranker actúa como segunda etapa para mejorar la precisión de los primeros resultados sin necesidad de infraestructura de embeddings densos.
- Preguntas y respuestas sobre bases de conocimiento: dado un corpus de artículos y una pregunta del usuario, el modelo ordena los fragmentos candidatos y reduce el contexto irrelevante que se envía al LLM generador.
- Evaluación de sistemas de recuperación: sirve como componente de referencia para medir la mejora de MRR y acc@1 al añadir una etapa de reordenamiento sobre BM25 en experimentos académicos o de ingeniería.
- Filtrado de contexto en asistentes conversacionales: en conversaciones multi-turno, el reranker puede seleccionar qué fragmentos de la memoria o del historial son relevantes para la consulta actual antes de pasarlos al modelo generador.
- Prototipado rápido en CPU: con 22,7 millones de parámetros y pesos de 0,1 GB, el modelo puede ejecutarse en CPU para validar una arquitectura de recuperación en dos etapas antes de invertir en un reranker de mayor tamaño.
- Clasificación de pares en tareas de similitud: aunque no es su objetivo principal, la cabeza de clasificación permite puntuar pares de frases para tareas de emparejamiento o deduplicación aproximada.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los reportados por el autor en un conjunto de validación de 500 consultas del propio dataset de entrenamiento (held-out de 500 preguntas del split de train):

| Metrica | Valor |
|---|---|
| MRR | 0,8346 |
| acc@1 | 0,74 |
| Numero de consultas evaluadas | 500 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BEIR, MS MARCO dev) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (fp32) para los 22,7 millones de parámetros; menos de 0,5 GB en fp16. El repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no requiere A100 ni H100. Una RTX 4090, RTX 3060 o incluso una GTX 1650 pueden ejecutarlo con holgura.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, y también en CPU.
- Opciones de despliegue: transformers con PyTorch, Text Embeddings Inference (tag `text-embeddings-inference`), endpoints de Hugging Face. No se confirma soporte de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles. Por el tamaño del modelo, se espera una latencia baja por par en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| blocksecuritychain/nq-reranker-minilm-l6 | 22,7 M | 256 tokens | no disponible | Fine-tune sobre NQ train_qrels; MRR 0,8346 en validación propia |
| cross-encoder/ms-marco-MiniLM-L6-v2 | 22,7 M | 512 tokens (típico en el base) | no disponible en la información proporcionada | Modelo base original, entrenado en MS MARCO; referencia estándar de reranking ligero |
| cross-encoder/ms-marco-MiniLM-L12-v2 | no disponible | no disponible | no disponible | Variante de 12 capas del mismo family; mayor coste computacional |

La comparación con alternativas de mayor tamaño (por ejemplo, rerankers basados en BERT-large o en modelos de 7B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; es un riesgo legal relevante para producción.
- Idiomas no declarados: aunque el modelo base es principalmente inglés, no hay confirmación oficial; el rendimiento en castellano es incierto.
- Contexto limitado a 256 tokens: los documentos más largos deben truncarse, lo que puede perder información relevante.
- Entrenado sobre un único dataset (Natural Questions vía `NLPlab-skku/RAG-assignment`): puede generalizar mal a otros dominios (documentación técnica, textos legales, conversaciones).
- Sin descargas ni validación externa: los resultados reportados por el autor no han sido replicados de forma independiente.
- Riesgo de sesgos heredados del corpus de Natural Questions y de MS MARCO, no evaluado en la model card.
- Riesgo de alucinación: al ser un clasificador de relevancia, no genera texto, pero una puntuación errónea puede introducir contexto irrelevante en el generador y propiciar respuestas incorrectas.
- La model card está parcialmente en coreano y es muy breve; faltan detalles sobre preprocesado, tokenizador y evaluación fuera del conjunto de validación.
- No se declaran cuantizaciones disponibles; el despliegue en formatos GGUF requeriría conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blocksecuritychain/nq-reranker-minilm-l6
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Dataset de entrenamiento referenciado: `NLPlab-skku/RAG-assignment` (no se proporciona URL directa en la información disponible)
- Paper de MiniLM: no disponible en la información proporcionada
- Repositorio o demo del autor: no disponible en la información proporcionada
