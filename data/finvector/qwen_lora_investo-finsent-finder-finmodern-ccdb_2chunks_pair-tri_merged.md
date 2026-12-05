# finvector/qwen_lora_investo-finsent-finder-finmodern-ccdb_2chunks_pair-tri_merged

## Resumen

Este repositorio contiene un modelo de embeddings de texto derivado de Qwen3-0.6B-Base, publicado por el usuario finvector bajo el identificador `qwen_lora_investo-finsent-finder-finmodern-ccdb_2chunks_pair-tri_merged`. Se trata de un fine-tuning mediante LoRA (posteriormente fusionado en los pesos base, de ahí el sufijo "merged") orientado a tareas de similitud semántica y extracción de características, empaquetado con la librería sentence-transformers. El modelo base es el transformer denso Qwen3-0.6B-Base de Alibaba, con 595.776.512 parámetros reales en safetensors.

La model card del autor reproduce íntegramente la documentación de Qwen3-Embedding-0.6B, por lo que las especificaciones técnicas (contexto de 32k, dimensión de embedding de hasta 1024, soporte de más de 100 idiomas, MRL e instrucciones) corresponden a la familia original de la que parte, no necesariamente a este fine-tuning concreto. El nombre del repositorio sugiere un ajuste orientado a dominios financieros ("finsent", "finmodern", "investo"), aunque no se documenta el dataset de entrenamiento ni la metodología.

Es relevante porque ejemplifica el patrón de fine-tunings LoRA de bajo coste sobre modelos de embeddings pequeños, útiles para recuperación semántica especializada en un dominio, con licencia Apache 2.0 y despliegue sencillo. No obstante, el repositorio no incluye evaluación propia, no tiene descargas ni likes y la información sobre el proceso de entrenamiento es inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), fine-tuning LoRA fusionado, uso como encoder de embeddings |
| Parametros totales | 595.776.512 (0,6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32k tokens (según model card del modelo base Qwen3-Embedding-0.6B) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precisión original; no se documentan GGUF ni otras) |
| Idiomas soportados | Más de 100 idiomas según la model card heredada; no verificado para este fine-tuning |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Dimension de embedding | Hasta 1024, con MRL (dimensiones configurables de 32 a 1024) según model card base |
| Capas | 28 (según tabla de la familia Qwen3-Embedding) |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso decoder-only de Qwen3 con 28 capas y aproximadamente 0,6 mil millones de parámetros, reutilizado como encoder de embeddings mediante pooling (el patrón habitual en sentence-transformers). Sobre esta base se aplicó un ajuste LoRA, que posteriormente se fusionó con los pesos originales, como indica el sufijo "merged" del identificador. El nombre del repositorio apunta a un entrenamiento con pares de frases ("pair") y posiblemente tripletas ("tri"), en fragmentos de dos chunks ("2chunks"), sobre un corpus de temática financiera ("finsent", "finmodern", "investo", "ccdb").

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni hiperparámetros del LoRA (rango, alpha, epochs). La model card no documenta el proceso de fine-tuning y se limita a copiar la documentación del modelo base Qwen3-Embedding-0.6B, que sí describe innovaciones como MRL (dimensiones de salida personalizables), consciencia de instrucciones (instrucciones específicas por tarea que aportan mejoras del 1 al 5 %) y soporte multilingüe y de código.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación (pipeline feature-extraction).
- Búsqueda semántica y recuperación de documentos (dense retrieval) en contextos de hasta 32k tokens.
- Clasificación y clustering de textos mediante representaciones vectoriales.
- Bitext mining y alineación entre idiomas, según las capacidades heredadas del modelo base.
- Recuperación de código (code retrieval), según la model card de la familia Qwen3-Embedding.
- Soporte multilingüe y cross-lingual (más de 100 idiomas según la documentación base).
- Dimensiones de embedding configurables (MRL) de 32 a 1024, si el fine-tuning preserva esta propiedad.
- Consciencia de instrucciones: permite prefijos de tarea para mejorar el rendimiento, si se conserva en el ajuste.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso de forma nativa.

## Casos de uso

- Búsqueda semántica en documentación financiera: indexar informes, memorias anuales y notas de prensa como vectores y recuperar los fragmentos más relevantes para una consulta, aprovechando el contexto de 32k tokens del modelo base.
- Motor de recomendación de contenidos: calcular similitud entre artículos, noticias o análisis de inversión para sugerir lecturas relacionadas, con embeddings de 1024 dimensiones.
- Deduplicación y clustering de documentos: agrupar comunicados o filings casi idénticos mediante clustering sobre los embeddings, útil en pipelines de ingesta de datos.
- Clasificación de sentimiento financiero ("finsent"): usar los embeddings como entrada a un clasificador ligero para etiquetar noticias o tuits como positivos, negativos o neutros respecto a un activo.
- RAG (retrieval-augmented generation): servir como retriever en un sistema RAG sobre corpus financieros, combinado con un LLM generativo para responder preguntas con citas.
- Filtrado y ranking de candidatos en búsqueda de empleo o prospección: comparar descripciones de puestos con currículos mediante similitud coseno.
- Detección de duplicados cross-lingual: alinear documentos en distintos idiomas (por ejemplo, versiones en español e inglés de un mismo informe) gracias al soporte multilingüe heredado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card heredada menciona que el modelo Qwen3-Embedding-8B alcanza la posición 1 en el leaderboard MTEB multilingüe (puntuación 70,58 a fecha de 5 de junio de 2025), pero no se aportan métricas específicas para este fine-tuning de 0,6B ni para el modelo base de 0,6B en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,2 GB de pesos más overhead de activaciones; en la práctica, entre 2 y 4 GB según el tamaño de batch y la longitud de secuencia.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,6 GB de pesos; en 4 bits, alrededor de 0,3 GB, aunque no se distribuyen pesos cuantizados en el repo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); para alto throughput, A100 o H100 con grandes batches.
- Cabe holgadamente en GPU consumer, incluso en tarjetas con 8 GB o menos; también puede ejecutarse en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers (librería nativa del repo), transformers con `feature-extraction`, Text Embeddings Inference (TEI, etiqueta `text-embeddings-inference` presente), y servidores de inferencia compatibles con endpoints.
- Latencia y throughput: no disponibles de forma específica; para un modelo de 0,6B en una RTX 4090 se esperan miles de embeddings por segundo con batches grandes, pero no hay mediciones publicadas para este repositorio.
- Requiere transformers >= 4.51.0 y sentence-transformers >= 2.7.0 según la model card; se recomienda flash_attention_2 y `padding_side="left"` para acelerar y ahorrar memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fine-tuning (finvector) | 0,6B | 32k (heredado) | Hasta 1024 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-Embedding-0.6B | 0,6B | 32k | 1024 | Apache 2.0 | Hugging Face, oficial |
| Qwen/Qwen3-Embedding-4B | 4B | 32k | 2560 | Apache 2.0 | Hugging Face, oficial |
| BAAI/bge-m3 | ~0,57B | 8k | 1024 | MIT | Hugging Face, muy usado |

La comparación directa más relevante es con el modelo base oficial Qwen3-Embedding-0.6B, del que este repositorio es un derivado no evaluado. El 4B ofrece mayor dimensión y presumiblemente mejor rendimiento a costa de más cómputo. bge-m3 es una alternativa consolidada para recuperación multilingüe con contexto menor. No hay datos de rendimiento de este fine-tuning que permitan afirmar mejoras sobre ninguno de ellos.

## Limitaciones y advertencias

- No se documenta el dataset de entrenamiento ni la metodología del LoRA; se desconoce qué dominio cubre exactamente y con qué calidad.
- La model card es una copia de la del modelo base Qwen3-Embedding-0.6B: las capacidades descritas (32k, 100+ idiomas, MRL, instrucciones) pueden no haberse preservado tras el fine-tuning.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia de que supere al modelo base en ninguna tarea.
- Riesgo de sobreajuste al dominio financiero del corpus de entrenamiento ("finsent", "finmodern", "investo"), con posible degradación en dominios generales.
- El repositorio tiene 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-05): no hay señal de uso ni validación por la comunidad.
- Riesgo de sesgos heredados del corpus de entrenamiento original y del fine-tuning, no auditados.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar que los datos de entrenamiento del fine-tuning no impongan restricciones adicionales no declaradas.
- El nombre del repositorio sugiere un uso muy específico; no se recomienda adoptarlo en producción sin una evaluación propia en el caso de uso objetivo.
- Posible error `KeyError: 'qwen3'` con transformers anteriores a 4.51.0.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finvector/qwen_lora_investo-finsent-finder-finmodern-ccdb_2chunks_pair-tri_merged
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Modelo oficial Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Modelo oficial Qwen3-Embedding-4B: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Modelo oficial Qwen3-Embedding-8B: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Modelo de reranking Qwen3-Reranker-0.6B: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Blog de Qwen3-Embedding: https://qwenlm.github.io/blog/qwen3-embedding/
- Repositorio GitHub de Qwen3-Embedding: https://github.com/QwenLM/Qwen3-Embedding
- Paper referenciado (arXiv:2506.05176): https://arxiv.org/abs/2506.05176
