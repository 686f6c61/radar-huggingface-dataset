# MajdiA/SANAD-Qmine

## Resumen

SANAD-Qmine es un modelo de recuperación densa (dense retriever) en inglés desarrollado por MajdiA (Majdi Shokri, SANAD Technologies). Se trata de un fine-tuning de BAAI/bge-large-en-v1.5 sobre el split de entrenamiento de SciFact, orientado a búsqueda semántica y recuperación de pasajes en literatura científica. El modelo no genera texto: produce embeddings de 1.024 dimensiones que se comparan mediante similitud coseno.

El checkpoint cuenta con 335.141.888 parámetros y una longitud máxima de entrada de 512 tokens. Su relevancia radica en que ofrece un retriever especializado en dominio científico con una métrica local reportada de nDCG@10 = 0,87284 en el test de SciFact, lo que lo hace directamente utilizable como etapa de recuperación en pipelines RAG o motores de búsqueda vectorial. El repositorio ocupa 0,7 GB y se distribuye en formato safetensors compatible con sentence-transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (base: BAAI/bge-large-en-v1.5) |
| Parametros totales | 335.141.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_seq_length) |
| Tipos de cuantizacion | no disponible de forma explicita; el checkpoint se publica en safetensors; la model card documenta inferencia en FP32 sobre CPU |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimension del embedding | 1.024 |
| Tipo de tarea | sentence-similarity / retrieval |
| Metrica de similitud | similitud coseno (producto escalar de vectores normalizados) |
| Prefijo de consulta | "Represent this sentence for searching relevant passages: " |
| Dataset de entrenamiento | mteb/scifact (split de entrenamiento) |

## Arquitectura y entrenamiento

El modelo se basa en el encoder BERT de BAAI/bge-large-en-v1.5 y se ha fine-tuneado sobre el split de entrenamiento del dataset SciFact del benchmark MTEB. El run de entrenamiento se denomina `scifact-strict-dns` en la model card, sin que se detallen hiperparámetros, número de tokens vistos ni composición exacta del dataset más allá de la referencia a SciFact.

La innovación técnica principal no reside en la arquitectura (que es la estándar de un encoder BERT de 335M de parámetros) sino en la especialización de dominio: el ajuste sobre SciFact optimiza la recuperación de pasajes científicos. La model card no documenta técnicas adicionales como decodificación especulativa, atención lineal, RLHF o DPO; es un modelo exclusivamente de retrieval sin etapa generativa. El uso recomendado implica aplicar un prefijo instruction-tuned a las consultas y encodear los documentos sin prefijo, normalizando los embeddings para comparar mediante producto escalar equivalente a coseno.

## Capacidades

- Generación de embeddings de 1.024 dimensiones a partir de texto en inglés.
- Búsqueda semántica y recuperación densa de documentos y pasajes.
- Recuperación de literatura científica especializada (dominio SciFact).
- Similitud semántica mediante similitud coseno con vectores normalizados.
- Integración como etapa de recuperación en pipelines RAG.
- Compatibilidad con índices vectoriales de producto interno (por ejemplo, FAISS).
- Compatibilidad con Text Embeddings Inference (TEI) y endpoints compatibles.
- Soporte de instruction prefix para consultas, orientado a mejorar la recuperación.
- No soporta generación de texto, tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Búsqueda en literatura científica: dado un enunciado o pregunta en inglés sobre biología o salud, recuperar los pasajes más relevantes de un corpus de artículos para revisión humana. El fine-tuning sobre SciFact lo hace especialmente adecuado para este dominio.
- Etapa de recuperación en RAG: encodear previamente la base documental con SANAD-Qmine, indexar los vectores normalizados y en tiempo de consulta aplicar el prefijo de instrucción a la pregunta para recuperar los fragmentos que se pasarán a un modelo generativo.
- Búsqueda vectorial con FAISS: precomputar embeddings de documentos en un índice de producto interno; al estar normalizados, el producto escalar equivale a la similitud coseno y permite consultas rápidas sobre grandes corpus.
- Descubrimiento documental empresarial en inglés: evaluar la recuperación sobre consultas propias de la organización antes de desplegar, dividiendo documentos largos en fragmentos de hasta 512 tokens.
- Sistemas de recomendación de lectura / deduplicación de contenidos: comparar embeddings de pasajes para detectar documentos redundantes o agrupar por similitud semántica dentro de un dominio en inglés.
- Filtrado previo en pipelines de anotación: ordenar candidatos de forma semiautomática antes de revisión humana en proyectos de anotación científica o técnica.
- Búsqueda sobre documentación interna en inglés: para equipos con documentación técnica en inglés, usar el modelo como retriever base y medir nDCG@10 sobre un conjunto de validación propio.

## Benchmarks y rendimiento

| Dataset | Tarea | Metrica | Resultado |
|---|---|---|---|
| SciFact test (MTEB 2.27.22) | Retrieval | nDCG@10 | 0,87284 |

La medición es una evaluación local in-domain tras el entrenamiento sobre el split de SciFact. La propia model card advierte de que no equivale a un promedio MTEB general ni a una validación independiente, y que no es una posición actual de leaderboard.

Adicionalmente, la model card reporta una comprobación funcional de quick-start en CPU (Colab gratuito) sobre un fixture ilustrativo de cinco documentos y tres consultas, en el que tanto SANAD-Qmine como BAAI/bge-large-en-v1.5 empataron con nDCG@10 = 1,000. La model card aclara que ese fixture no constituye un benchmark nuevo ni evidencia de superioridad general; ambos modelos obtuvieron rango 1 en las tres consultas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en FP32 para los pesos del checkpoint (335M parámetros); el repo pesa 0,7 GB. No se documentan cifras oficiales para FP16/BF16 ni para cuantizaciones int8/4-bit.
- GPU recomendadas: al ser un encoder de 335M parámetros, cualquier GPU moderna es sobrada; la model card ha verificado ejecución en CPU FP32 en un entorno gratuito de Google Colab.
- Consumer GPU: cabe holgadamente en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) sin cuantización.
- Opciones de despliegue: sentence-transformers (verificado), Hugging Face Hub, Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles; para búsqueda a gran escala, almacenar los embeddings en FAISS u otro índice de producto interno. No se documenta despliegue con llama.cpp ni Ollama (formato safetensors, no GGUF).
- Latencia y throughput: no disponibles en la información proporcionada. El modelo se ha ejecutado correctamente en CPU FP32 en Colab gratuito, pero sin cifras de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Embedding | Dominio | Licencia | Tipo |
|---|---|---|---|---|---|---|
| SANAD-Qmine | 335,141,888 | 512 tokens | 1.024 | Científico (SciFact) | no disponible | Encoder denso BERT |
| BAAI/bge-large-en-v1.5 | 335,141,888 (modelo base) | 512 tokens | 1.024 | General inglés | no disponible en la información proporcionada | Encoder denso BERT |
| SCIBERT / encoder científico | no disponible | no disponible | no disponible | Científico | no disponible | Encoder BERT |
| Retriever genérico MTEB | no disponible | no disponible | no disponible | General | no disponible | Encoder denso |

SANAD-Qmine es un fine-tuning directo de BAAI/bge-large-en-v1.5, por lo que comparte arquitectura, dimensionalidad y contexto con su base. La model card no aporta una comparación formal con lectores líderes de MTEB; la única comparación empírica publicada es el fixture ilustrativo de Colab donde ambos empatan. No se dispone de datos comparativos oficiales frente a lectores científicos como SciBERT de forma cuantitativa.

## Limitaciones y advertencias

- Modelo exclusivamente de recuperación: no genera texto, no verifica hechos y no produce puntuaciones de confianza calibradas. Los valores de similitud coseno no son probabilidades.
- La métrica de nDCG@10 = 0,87284 es in-domain sobre SciFact; la transferencia a otros dominios, idiomas y tareas no está establecida.
- Solo inglés: la model card indica que la transferencia a otros idiomas no está demostrada.
- Contexto limitado a 512 tokens: los documentos largos deben trocearse y validar la calidad de recuperación tras el troceado.
- La licencia no está especificada en los metadatos ni en la model card; no se puede asumir uso comercial sin contactar al autor.
- El fine-tuning sobre SciFact puede introducir sesgos hacia el estilo y vocabulario de los artículos de ese dataset.
- Riesgo de que el modelo no generalice fuera de la distribución científica en inglés; la model card recomienda evaluar sobre consultas propias en held-out antes de desplegar.
- La comparativa de quick-start en Colab es un fixture de cinco documentos y tres consultas, no sensible para decisiones de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MajdiA/SANAD-Qmine
- Modelo base BAAI/bge-large-en-v1.5: https://huggingface.co/BAAI/bge-large-en-v1.5
- Dataset SciFact: https://huggingface.co/datasets/mteb/scifact
- Modelo relacionado SANAD-SDDE: https://huggingface.co/MajdiA/SANAD-SDDE
- Space SANAD Research Lab: https://huggingface.co/spaces/MajdiA/SANAD-Research-Lab
- Colección SANAD: https://huggingface.co/collections/MajdiA/sanad-technologies-applied-ai-and-6g-research
- Notebook de quick-start: ./Qmine_Quickstart.ipynb (en el repositorio del modelo)
- Google Colab: https://colab.research.google.com/
