# maayans/all-mpnet-base-v2__ratio-all

## Resumen

`all-mpnet-base-v2__ratio-all` es un modelo de embeddings de frases desarrollado por el autor de Hugging Face `maayans`, obtenido mediante fine-tuning de `sentence-transformers/all-mpnet-base-v2` (110M parámetros, arquitectura MPNet) sobre el conjunto de datos RATIO (Retrieval Across Typed Ideation Operations). El modelo resuelve un problema específico de recuperación de literatura científica: dado un enunciado científico, devolver pasajes que lo *aborden* (Address), lo *generalicen* (Broaden) o lo *concreticen* (Specify), según una instrucción incluida al inicio de la consulta. Es relevante porque unifica en un único retriever las tres operaciones de ideación que normalmente requerirían tres modelos separados, y porque demuestra que una instrucción textual en la consulta permite controlar el tipo de recuperación sin cambiar de pesos.

El modelo mantiene la dimensión de embedding de 768 del modelo base y una longitud máxima de secuencia de 384 tokens. Está entrenado exclusivamente en inglés y se distribuye con licencia Apache 2.0, lo que facilita su integración en pipelines de búsqueda semántica y sistemas de apoyo a la ideación científica. Su formato de pesos es safetensors y es compatible con Text Embeddings Inference (TEI) y con la librería sentence-transformers (versión 5.4.0 o superior para guardado; probado con 6.3.0).

La relevancia actual del modelo radica en su enfoque de recuperación condicionada por instrucción aplicada a dominios científicos, un área donde los retrievers genéricos suelen fallar al no distinguir entre relaciones semánticas de generalización, concreción o solución de problemas. No obstante, el propio autor indica que el retriever ModernBERT-embed-large del mismo proyecto supera a este modelo en las tres operaciones, por lo que este MPNet fine-tuneado se posiciona como una alternativa ligera (110M parámetros) frente a opciones de mayor tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MPNet (transformer encoder), fine-tuned para sentence-transformers |
| Parámetros totales | 109.486.464 (≈110M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens (`max_seq_length`) |
| Tipos de cuantización | no disponible (pesos safetensors en fp32; cuantización no especificada por el autor) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimensión de embedding | 768 |
| Modelo base | sentence-transformers/all-mpnet-base-v2 |
| Dataset de entrenamiento | maayans/RATIO |
| Pipeline | sentence-similarity |
| Tamaño del repositorio | 0.4 GB |

## Arquitectura y entrenamiento

El modelo parte de `all-mpnet-base-v2`, un encoder MPNet de 110M parámetros preentrenado con objetivos de modelado de lenguaje enmascarado y permutación, y adaptado originalmente para similitud semántica de frases. Sobre esa base, el autor aplica un fine-tuning con pares (consulta, documento) del split de entrenamiento de RATIO, que abarca artículos publicados entre 2015 y el 30 de septiembre de 2025. El entrenamiento cubre las tres operaciones de ideación simultáneamente: Address (195.605 pares, todos usados), Specify (2.605.515 pares, con un subconjunto usado para entrenamiento) y Broaden (el fragmento de la model card proporcionada se corta antes de indicar el número exacto de pares usados, por lo que ese dato no está disponible en la información facilitada).

La innovación técnica principal es el uso de instrucciones de operación en la consulta: cada consulta se prefija con `query: Instruct: <instrucción de la operación>\nQuery: <enunciado>`, y cada documento candidato con `document: <frase>`. El modelo aprende así a proyectar la misma consulta en espacios de recuperación distintos según la instrucción, sin necesidad de pesos separados por operación. El autor reporta que este único modelo supera a los tres retrievers separados por operación basados en all-mpnet-base-v2 en cada una de las tres operaciones. No se especifica en la información disponible si hubo RLHF, DPO ni detalles sobre la composición exacta del dataset más allá de los recuentos de pares.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación densa (pipeline `sentence-similarity`).
- Recuperación condicionada por instrucción: la misma consulta devuelve pasajes de tipo Address, Broaden o Specify según el prefijo de instrucción.
- Recuperación especializada en literatura científica: entrenado sobre pares extraídos de artículos publicados entre 2015 y septiembre de 2025.
- Soporte de instrucciones de operación fijas definidas en el apéndice C del paper (Address, Broaden, Specify).
- Capacidad multilingüe: no, únicamente inglés.
- Tool calling / function calling: no aplica (es un modelo de embeddings, no generativo).
- Agentes y razonamiento multi-paso: no aplica directamente; puede usarse como componente de recuperación en pipelines de agentes.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- **Búsqueda semántica en repositorios de artículos científicos**: indexar un corpus de pasajes con el prefijo `document: ` y consultar con el prefijo de la operación deseada para recuperar fragmentos que aborden un problema, lo generalicen o lo concreticen, aprovechando el fine-tuning sobre RATIO.
- **Sistemas de apoyo a la ideación científica**: dado un enunciado de problema del investigador, usar la operación Address para recuperar soluciones o mitigaciones publicadas, y Broaden para encontrar marcos más generales que contextualicen el problema.
- **Clasificación y agrupación de relaciones semánticas**: emplear las tres operaciones como criterios de recuperación para construir grafos de relaciones entre enunciados (problema-solución, general-específico) en corpus científicos.
- **Reranking ligero en pipelines de RAG científico**: con 110M parámetros y embeddings de 768 dimensiones, el modelo puede actuar como primera etapa de recuperación o como reranker sobre candidatos obtenidos por BM25, reduciendo coste computacional frente a modelos de mayor tamaño.
- **Deduplicación y detección de redundancia en literatura**: codificar pasajes con `document: ` y calcular similitudes coseno para identificar enunciados que expresan la misma idea con distinto nivel de generalidad.
- **Construcción de datasets de pares científicos**: usar las recuperaciones del modelo para generar pares candidatos (Address, Broaden, Specify) que luego se validen manualmente, acelerando la anotación de corpus de ideación.
- **Integración en APIs de embeddings**: desplegar con Text Embeddings Inference (TEI) o sentence-transformers para servir embeddings en aplicaciones de búsqueda semántica con requisitos de latencia moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card indica cualitativamente que el modelo supera a los tres retrievers separados por operación basados en all-mpnet-base-v2 en cada una de las tres operaciones, y que el retriever `maayans/modernbert-embed-large__ratio-all` obtiene puntuaciones superiores en las tres operaciones, pero no se proporcionan las cifras concretas de la Tabla 1 del paper en el material facilitado.

## Requisitos de hardware

- **VRAM estimada para inferencia**: al tratarse de un modelo de 110M parámetros en fp32, los pesos ocupan aproximadamente 0,44 GB; con overhead de activaciones y tokenizador, cabe holgadamente en menos de 2 GB de VRAM.
- **GPU recomendadas**: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); para serving de alto throughput, A100 o H100 no son necesarias pero permiten mayor paralelismo.
- **Cabe en GPU consumer**: sí, en cualquier GPU con al menos 2 GB de VRAM; también puede ejecutarse en CPU para cargas moderadas.
- **Opciones de despliegue**: sentence-transformers (versión 5.4.0 o superior para guardado; probado con 6.3.0), Text Embeddings Inference (TEI), endpoints compatibles según los tags del Hub. No se menciona soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensión | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| `maayans/all-mpnet-base-v2__ratio-all` | ≈110M | 384 tokens | 768 | en | Apache 2.0 | Fine-tuned sobre RATIO, tres operaciones con instrucción |
| `maayans/modernbert-embed-large__ratio-all` | no disponible | no disponible | no disponible | en | no disponible | Recomendado por el autor; supera a este modelo en las tres operaciones |
| `sentence-transformers/all-mpnet-base-v2` (base) | ≈110M | 384 tokens | 768 | en | Apache 2.0 | Modelo base sin fine-tuning sobre RATIO; sin instrucciones de operación |
| Retrievers separados por operación (all-mpnet-base-v2) | ≈110M cada uno | 384 tokens | 768 | en | Apache 2.0 | Tres modelos independientes; el modelo unificado los supera en cada operación según el autor |

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos específicos en la información disponible; al entrenarse sobre literatura científica publicada entre 2015 y 2025, puede heredar sesgos de selección del corpus (idioma inglés, sesgo de publicación, dominios sobrerrepresentados).
- **Riesgo de alucinación**: no aplica en el sentido generativo, pero la recuperación puede devolver pasajes semánticamente próximos que no satisfagan la relación de operación solicitada; la calidad depende del corpus indexado.
- **Limitaciones de contexto e idioma**: longitud máxima de 384 tokens, insuficiente para pasajes largos; solo inglés, por lo que no es adecuado para corpus multilingües.
- **Formato de entrada estricto**: el modelo fue entrenado con prefijos exactos (`query: Instruct: ...\nQuery: ` y `document: `); usar formatos distintos degrada el rendimiento. El prefijo de instrucción debe copiarse byte a byte, incluido el salto de línea y el espacio final.
- **Compatibilidad de versiones**: guardado con sentence-transformers 5.4.0 (transformers 4.48.2); versiones anteriores pueden no cargarlo.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del dataset RATIO y del modelo base.
- **Caveat para producción**: el autor recomienda el retriever ModernBERT-embed-large del mismo proyecto por obtener mejores resultados; este modelo es una alternativa ligera, no la opción principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maayans/all-mpnet-base-v2__ratio-all
- Modelo base: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
- Dataset RATIO: https://huggingface.co/datasets/maayans/RATIO
- Retriever recomendado por el autor: https://huggingface.co/maayans/modernbert-embed-large__ratio-all
- Paper (referencia arXiv indicada en los tags): arxiv:2608.27394 (no se dispone de URL directa en la información proporcionada)
