# hackaiprospects/researcher-matcher-bge-base-v5

## Resumen

Researcher-matcher-bge-base-v5 es un modelo de embeddings bi-encoder desarrollado por el usuario hackaiprospects, especializado en la tarea de emparejar perfiles de investigadores con consultas de usuarios que buscan colaboración, supervisión o empleo. Se trata de un fine-tuning del modelo BAAI/bge-base-en-v1.5, un transformer BERT de 109 millones de parámetros, sobre el que se ha aplicado un ajuste específico para el dominio de matching académico. El modelo proyecta tanto el perfil del usuario como los perfiles de investigadores almacenados en un mismo espacio vectorial, de forma que las coincidencias más relevantes se obtienen mediante búsqueda de vecinos más cercanos.

La relevancia del modelo radica en su especialización: frente a un modelo de embeddings genérico, este bi-encoder ha sido entrenado con pares reales y negativos duros (hard negatives) para capturar las particularidades del lenguaje académico y las intenciones de búsqueda de colaboradores. El modelo reporta métricas de recall sobre un conjunto de test congelado de 380 eventos reales y 4.823 investigadores, lo que permite evaluar su utilidad en un escenario de producción concreto.

El modelo tiene un tamaño de repositorio de 1,3 GB, lo que sugiere la presencia de múltiples artefactos además de los pesos del transformer. Su uso está condicionado a un pipeline de preprocesado específico del proyecto original, lo que limita su aplicabilidad directa fuera de ese contexto sin trabajo adicional de integración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bi-encoder (BERT base) |
| Parametros totales | 109.482.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo base en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | BAAI/bge-base-en-v1.5 |
| Dimension de embedding | no disponible |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en la arquitectura BERT base de BAAI/bge-base-en-v1.5, con 109,5 millones de parámetros. La arquitectura bi-encoder codifica de forma independiente la consulta del usuario y el perfil del investigador, generando embeddings normalizados que se comparan mediante producto escalar (similitud coseno). Esta arquitectura permite precalcular los embeddings de los investigadores y realizar búsquedas eficientes por vecinos más cercanos en producción.

El entrenamiento se realizó sobre 5.846 filas del fichero `train_v5_llm_synsup.jsonl`, durante 8 épocas con una tasa de aprendizaje de 2e-05, empleando la función de pérdida CachedMNRL (Multiple Negatives Ranking Loss con caché) con negativos duros. El nombre del modelo sugiere el uso de datos sintéticos de supervisión generados con un LLM (`llm_synsup`), aunque la model card no detalla la composición exacta del dataset ni el proceso de generación. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo de embeddings.

Una innovación destacable es la dependencia de funciones de renderizado específicas del proyecto (`embedding/stored_profiles.py::render_stored` para investigadores y `embedding/views.py::render_query` para usuarios). Esto implica que el modelo espera un formato de entrada concreto y que su uso fuera de ese pipeline requeriría replicar dicho preprocesado.

## Capacidades

- Generación de embeddings de texto para similitud semántica y búsqueda por vecinos más cercanos.
- Emparejamiento especializado de perfiles de investigadores con consultas de usuarios en tres modalidades: colaboración, supervisión y empleo.
- Codificación independiente de consulta y documento (bi-encoder), lo que permite precalcular embeddings de investigadores y escalar la búsqueda.
- Normalización de embeddings integrada para usar producto escalar como medida de similitud.
- No soporta tool calling ni function calling (es un modelo de embeddings, no generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el modelo base es monolingüe en inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda de colaboradores académicos: el modelo permite indexar los perfiles de investigadores de una institución y, dada una consulta de un usuario que describe su línea de investigación y objetivos, recuperar los candidatos más afines mediante búsqueda vectorial. Es adecuado porque ha sido entrenado específicamente con pares usuario-investigador y negativos duros del dominio académico.
- Recomendación de supervisores de tesis: un estudiante describe su área de interés y el modelo recupera investigadores con líneas de supervisión compatibles. La métrica recall@15 de 0,58 en el conjunto de test de supervisión respalda su utilidad para esta tarea.
- Matching de ofertas de empleo científico: dado un perfil de candidato, el modelo identifica investigadores o grupos que buscan personal. El recall@100 de 0,65 en la modalidad de empleo indica que la recuperación amplia es razonable, aunque requiere re-ranking posterior.
- Construcción de un motor de recomendación interno para una plataforma de investigación: el modelo puede integrarse como capa de recuperación en un sistema de dos etapas (recuperación con bi-encoder y re-ranking con cross-encoder).
- Enriquecimiento de directorios de investigadores: agrupar perfiles similares o detectar áreas de especialización mediante clustering sobre los embeddings generados.
- Prototipado rápido de sistemas de matching académico: al estar disponible en sentence-transformers y ser compatible con text-embeddings-inference, permite desplegar un endpoint de embeddings con relativa facilidad, siempre que se replique el preprocesado de entrada.

## Benchmarks y rendimiento

Conjunto de test congelado: 380 eventos reales, 4.823 investigadores. Métricas de recall@15 y recall@100 por modalidad:

| Objetivo (n) | recall@15 | recall@100 |
|---|---|---|
| Colaboración (310) | 0,50 | 0,80 |
| Supervisión (36) | 0,58 | 0,81 |
| Empleo (34) | 0,44 | 0,65 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible. La model card advierte que los valores de rol e índice h almacenados son valores actuales, por lo que las puntuaciones históricas del test son algo optimistas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo BERT base de 109 millones de parámetros, los pesos en fp32 ocupan aproximadamente 440 MB; en fp16, unos 220 MB. La VRAM total dependerá del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar el modelo en fp16 con lotes pequeños. Para indexación masiva de investigadores se recomienda una GPU con mayor throughput (A100, H100, RTX 4090, L4).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, siempre que se ajuste el tamaño de lote.
- Opciones de despliegue: sentence-transformers (nativo), text-embeddings-inference (el modelo está etiquetado como compatible con endpoints), y potencialmente ONNX o TensorRT previa conversión. No se documenta soporte de llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| researcher-matcher-bge-base-v5 | 109,5 M | no disponible | Matching académico (colaboración, supervisión, empleo) | no disponible | Hugging Face |
| BAAI/bge-base-en-v1.5 | 109,5 M | 512 tokens | Embeddings generales en inglés | MIT | Hugging Face |
| BAAI/bge-large-en-v1.5 | 335 M | 512 tokens | Embeddings generales en inglés | MIT | Hugging Face |
| intfloat/e5-base-v2 | 109 M | 512 tokens | Embeddings generales en inglés | MIT | Hugging Face |

La comparativa se basa en características conocidas de los modelos alternativos; no se dispone de resultados de benchmarks comparativos directos entre researcher-matcher-bge-base-v5 y los modelos citados en la información proporcionada. El modelo especializado debería superar a los genéricos en la tarea concreta de matching académico, pero no hay datos públicos que lo confirmen más allá del test congelado reportado por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al derivar de un modelo entrenado principalmente con texto en inglés, puede heredar sesgos lingüísticos y culturales del corpus original.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero los rankings pueden producir falsos positivos si los perfiles contienen información ambigua o incompleta.
- Limitaciones de contexto o idioma: la longitud máxima de contexto no está documentada; el modelo base bge-base-en-v1.5 soporta 512 tokens, por lo que es probable que herede esa restricción, aunque no se confirma. Los idiomas soportados no están disponibles; el modelo base es monolingüe en inglés.
- Dependencia de preprocesado: el modelo requiere que las entradas se rendericen con funciones específicas del proyecto original (`render_stored` y `render_query`). Sin ese preprocesado, el rendimiento puede degradarse significativamente.
- Restricciones de licencia: la licencia no está disponible, lo que impide confirmar si el uso comercial está permitido. Es un riesgo importante para producción.
- Caveat del test: la model card advierte que los valores de rol e índice h son actuales, por lo que las métricas históricas son algo optimistas y no reflejan fielmente el rendimiento en un escenario temporal real.
- Tamaño del conjunto de test: 380 eventos, con solo 36 y 34 muestras en las modalidades de supervisión y empleo, lo que reduce la significancia estadística de esas métricas.
- Sin soporte generativo: no puede utilizarse para tareas de generación, razonamiento o agentes; su uso está acotado a recuperación y similitud semántica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hackaiprospects/researcher-matcher-bge-base-v5
- Modelo base BAAI/bge-base-en-v1.5: https://huggingface.co/BAAI/bge-base-en-v1.5
- Librería sentence-transformers: https://www.sbert.net/
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
