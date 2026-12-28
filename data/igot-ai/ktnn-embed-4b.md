# igot-ai/ktnn-embed-4b

## Resumen

ktnn-embed-4b es un modelo de embeddings de texto derivado de Qwen/Qwen3-Embedding-4B, desarrollado por igot-ai y publicado en Hugging Face con acceso restringido (gated). Está orientado a tareas de recuperación de información y similitud semántica en vietnamita, con capacidades de representación Matryoshka (dimensiones de embedding truncables) y compatibilidad con sentence-transformers y text-embeddings-inference. El modelo cuenta con 4.021.774.336 parámetros y un tamaño de repositorio de 24,2 GB.

El problema que resuelve es la búsqueda semántica y el ranking de documentos en contextos vietnamitas, incluyendo dominios especializados como documentación legal y registros internos (nhật ký, báo cáo). Su relevancia actual radica en que el ecosistema de modelos de embeddings multilingües de alto rendimiento rara vez ofrece ajustes específicos para vietnamita con evaluación en dominios legales y corporativos, y este modelo reporta métricas de nDCG@10 en datasets propios y públicos vietnamitas.

Al estar basado en Qwen3-Embedding-4B, hereda la arquitectura transformer de Qwen3 y el soporte nativo de sentence-transformers, pero los datos disponibles no detallan la longitud de contexto exacta ni la licencia, que aparecen como no disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-Embedding-4B) |
| Parametros totales | 4.021.774.336 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3-Embedding-4B, según los metadatos del Hub (`base_model:finetune`). Se trata, por tanto, de una arquitectura transformer densa de 4.021.774.336 parámetros orientada a la generación de embeddings de frases, empaquetada en la librería sentence-transformers y con soporte de text-embeddings-inference. La model card menciona la capacidad Matryoshka, lo que permite truncar las dimensiones del embedding para equilibrar coste de almacenamiento y precisión en la recuperación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni sobre el uso de técnicas de alineación como RLHF o DPO. El dataset asociado es igot-ai/ktnn-embed-data, que parece contener pares consulta-documento en vietnamita de dominios como registros (nhật ký), informes (báo cáo) y documentación legal, pero no se detallan sus proporciones ni el proceso de construcción.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información (pipeline sentence-similarity).
- Recuperación de documentos en vietnamita, con evaluación reportada en datasets propios y en benchmarks públicos legales vietnamitas (Zalo Legal, TVPL).
- Representaciones Matryoshka, que permiten truncar la dimensión del embedding para reducir el coste de indexación y búsqueda.
- Compatibilidad con sentence-transformers y text-embeddings-inference, lo que facilita su integración en pipelines de búsqueda vectorial.
- Soporte de endpoints compatibles según los tags del Hub.
- No se dispone de información sobre tool calling, agentes, visión, audio ni modos de razonamiento explícito.

## Casos de uso

- Búsqueda semántica en documentación legal vietnamita: el modelo reporta nDCG@10 de 0,8074 en Zalo Legal y 0,849 en TVPL, por lo que es adecuado para indexar y recuperar artículos legales por similitud semántica en lugar de coincidencia exacta de palabras.
- Recuperación sobre registros internos (nhật ký): con nDCG@10 de 0,8708 en kt_chung/nhật ký y 0,9159 en kt_chung/báo cáo, encaja en sistemas de búsqueda sobre documentación operativa de empresas vietnamitas.
- Sistemas RAG (generación aumentada por recuperación) en vietnamita: al ser compatible con text-embeddings-inference, se puede desplegar como servicio de embeddings para alimentar un pipeline RAG con un LLM generativo.
- Clasificación y agrupación de documentos por similitud: los embeddings permiten agrupar informes o registros por temas afines y detectar duplicados en corpus vietnamitas.
- Evaluación de calidad de recuperación en dominios específicos: los datasets propios (kt_chung, kt_nsdp, kt_tcnh) permiten usar el modelo como referencia interna para comparar estrategias de chunking o indexado.
- Deduplicación de contenido legal y corporativo: la similitud semántica ayuda a detectar versiones redundantes de documentos legales o registros repetidos antes de indexarlos.
- Búsqueda multilingüe limitada: aunque el idioma declarado es solo vietnamita, el modelo base Qwen3-Embedding-4B es multilingüe, por lo que puede explorarse la recuperación entre consultas en otros idiomas y documentos vietnamitas, aunque no hay métricas que lo respalden.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (no verificados, `verified: false`) son los siguientes. Todos corresponden a la métrica nDCG@10 en tareas de recuperación de texto:

| Dataset | Tipo | nDCG@10 |
|---|---|---|
| kt_chung, nhật ký | igot-ai/ktnn-embed-data | 0,8708 |
| kt_chung, báo cáo | igot-ai/ktnn-embed-data | 0,9159 |
| kt_nsdp, nhật ký | igot-ai/ktnn-embed-data | 0,6394 |
| kt_tcnh, nhật ký | igot-ai/ktnn-embed-data | 0,4887 |
| Golden 1k | igot-ai/ktnn-embed-data | 0,8455 |
| Zalo Legal (pháp luật) | público | 0,8074 |
| TVPL (pháp luật) | público | 0,849 |

La información disponible se interrumpe en el dataset "Bảng biểu", por lo que no se puede confirmar si existen resultados adicionales en esa entrada. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que por otra parte no son aplicables a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general para un modelo de 4.021 millones de parámetros, en precisión fp16 serían necesarios aproximadamente 8 GB de VRAM solo para pesos, y en cuantizaciones de 8 bits o 4 bits se reduciría a unos 4 GB y 2-3 GB respectivamente; estas cifras no están confirmadas por el autor.
- GPU recomendadas: no disponible. El tamaño del repositorio (24,2 GB) sugiere que contiene pesos en varios formatos o precisiones (además de safetensors), pero no se detallan.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por tamaño de parámetros, debería caber en GPUs de consumo con 8-16 GB de VRAM en cuantización adecuada, pero el modelo no documenta formatos GGUF ni cuantizaciones.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference y endpoints compatibles según los tags del Hub. No se indica soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| igot-ai/ktnn-embed-4b | 4.021.774.336 | no disponible | vietnamita | no disponible | nDCG@10 de 0,4887 a 0,9159 en datasets propios y legales vietnamitas |
| Qwen/Qwen3-Embedding-4B (modelo base) | 4B (misma familia) | no disponible | multilingüe | no disponible | no disponible en la información proporcionada |
| Alternativas vietnamitas de embeddings | no disponible | no disponible | vietnamita | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos de embeddings vietnamitas en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite el uso comercial, por lo que debe contactarse con el autor antes de emplearlo en producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la automatización de descargas.
- Idiomas limitados: el idioma declarado es únicamente vietnamita; el rendimiento en otros idiomas no está evaluado ni respaldado.
- Resultados no verificados: todos los benchmarks declarados tienen `verified: false`, lo que implica que no han sido comprobados de forma independiente.
- Rendimiento desigual entre dominios: el nDCG@10 cae a 0,4887 en kt_tcnh/nhật ký y 0,6394 en kt_nsdp/nhật ký, frente a más de 0,9 en kt_chung/báo cáo, lo que indica sensibilidad al dominio y al tipo de documento.
- Dataset de evaluación propio: la mayoría de métricas se reportan en el dataset del propio autor (igot-ai/ktnn-embed-data), lo que introduce un posible sesgo de evaluación.
- Sin información sobre cuantizaciones ni contexto: no se conocen la longitud máxima de entrada ni los formatos cuantizados disponibles, lo que dificulta planificar el despliegue.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero sí existe riesgo de recuperar documentos semánticamente próximos pero irrelevantes en dominios no representados en el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/igot-ai/ktnn-embed-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Dataset asociado: https://huggingface.co/datasets/igot-ai/ktnn-embed-data
