# alperenkvc/coursematch-distilbert

## Resumen

CourseMatch DistilBERT es un modelo bi-encoder de recuperación semántica desarrollado por alperenkvc. Se obtiene al ajustar con fine-tuning el checkpoint `distilbert-base-uncased` de DistilBERT (66,4 millones de parámetros) para la tarea de recomendación de cursos: empareja consultas de intereses escritas en inglés coloquial con descripciones reales de cursos universitarios y MOOC mediante pooling de media enmascarado y similitud coseno.

El modelo resuelve un problema concreto de búsqueda semántica en el dominio educativo: cuando un estudiante describe lo que quiere aprender con lenguaje natural, un sistema de búsqueda léxica falla, mientras que este bi-encoder proyecta consulta y documento en un mismo espacio vectorial y permite recuperar los cursos más afines. Está entrenado sobre el dataset `azrai99/coursera-course-dataset` (apache-2.0) con una pérdida de ranking por múltiples negativos (InfoNCE) y un muestreador de lotes que evita duplicar cursos.

Su relevancia práctica reside en el tamaño reducido (66,4 millones de parámetros, repo de 0,3 GB) y en que se puede desplegar en CPU o en GPU de consumo para búsqueda vectorial a escala de catálogos de decenas de miles de cursos. La licencia apache-2.0 permite uso comercial sin restricciones adicionales. No obstante, el modelo solo está entrenado y evaluado en inglés y no ofrece generación de texto, tool calling ni capacidades multimodales.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer bi-encoder basado en DistilBERT (encoder de 6 capas, pooling de media enmascarado) |
| Parámetros totales | 66.362.880 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (DistilBERT base tiene un límite de 512 tokens, dato no confirmado en la ficha) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se declaran checkpoints cuantizados) |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | sentence-similarity |
| Tamaño del repositorio | 0,3 GB |
| Modelo base | distilbert/distilbert-base-uncased |

## Arquitectura y entrenamiento

La arquitectura es un bi-encoder simétrico: consulta y descripción de curso se codifican por separado con el mismo encoder DistilBERT y se comparan por similitud coseno. La representación de cada texto se obtiene con pooling de media enmascarado sobre las últimas capas ocultas (masked mean pooling), una técnica estándar en modelos de sentence-similarity que evita añadir una cabeza nueva y mantiene el coste de inferencia bajo. El checkpoint base es `distilbert/distilbert-base-uncased`, con vocabulario en minúsculas sin distinción de mayúsculas y un total de 66.362.880 parámetros.

El entrenamiento usa el dataset `azrai99/coursera-course-dataset` (licencia apache-2.0). La función de pérdida es Symmetric Multiple Negatives Ranking Loss (InfoNCE), con un `UniqueCourseBatchSampler` que garantiza que cada lote contenga cursos distintos para que los negativos en lote sean informativos. Se ejecutaron 4 épocas con semilla 42 y se seleccionó el mejor checkpoint en la época 3, con un MRR@10 de validación de 0,5815. No se declara el número total de tokens de entrenamiento ni detalles de composición del dataset más allá de la fuente.

## Capacidades

- Codificación de texto en inglés para similitud semántica entre consultas y documentos.
- Recuperación de documentos por similitud coseno (retrieval): ranking de cursos dado un interés del estudiante.
- Funciona como bi-encoder simétrico: sirve tanto para consultas largas como para descripciones de curso.
- Adecuado para construir índices vectoriales offline (embeddings de catálogo) con búsqueda online de baja latencia.
- Evaluado con métricas de recuperación (Recall@1/5/10, MRR@10, NDCG@10) y presentado como modelo de pipeline `sentence-similarity`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes multi-paso: es exclusivamente un encoder de representaciones.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Motor de búsqueda semántica en un catálogo de cursos: precalcular los embeddings de todos los cursos con el modelo y, en línea, codificar la consulta del estudiante para recuperar el top-K por coseno. El tamaño (66M parámetros) mantiene la inferencia en milisegundos por consulta en CPU.
- Recomendador de asignaturas en plataformas de e-learning: para cada matriculado, construir un vector de su consulta o perfil textual y compararlo contra el catálogo de MOOC; los Recall@10 de 0,8255 en el test de Coursera indican que 8 de cada 10 cursos relevantes aparecen en el top 10.
- Orientación académica en tutorías virtuales: un chat convierte el mensaje del estudiante a una consulta de búsqueda y este modelo recupera cursos relevantes sin que el chatbot generativo tenga que invocar al LLM para la búsqueda.
- Deduplicación y agrupación de cursos similares: comparar descripciones entre sí (bi-encoder simétrico) para detectar fichas duplicadas o casi duplicadas en un catálogo, usando sus embeddings y un umbral de similitud coseno.
- Enriquecimiento de contenido curricular: dadas las descripciones de una titulación, medir la cobertura frente a un catálogo externo y detectar huecos formativos mediante la similitud de cada curso del catálogo con la consulta agregada.
- Sistema de búsqueda interna para bibliotecas de recursos formativos: sustituir búsqueda por palabras clave con un servidor de embeddings (por ejemplo, un índice FAISS o pgvector) y este modelo como codificador de consulta y documento.
- Evaluación automática de pertinencia: puntuar pares (consulta, curso) con similitud coseno para filtrar resultados de un motor de recomendación antes de mostrar al usuario.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor:

| Dataset | Recall@1 | Recall@5 | Recall@10 | MRR@10 | NDCG@10 |
|---|---:|---:|---:|---:|---:|
| Coursera Test (1.249 consultas / 676 cursos) | 0,4588 | 0,7454 | 0,8255 | 0,5795 | 0,6390 |
| UIUC External (50 consultas / 3.577 cursos) | 0,4800 | 0,7800 | 0,8600 | 0,6149 | 0,6748 |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K) en la información disponible; el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia con precisión fp32: en torno a 265 MB de pesos para los 66,4 millones de parámetros, más el overhead de activaciones; con fp16 o bf16, aproximadamente 133 MB de pesos. El tamaño del repositorio en el Hub es de 0,3 GB.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son capaces, aunque el modelo está sobredimensionado para ellos en términos de memoria.
- Cabe en cualquier GPU de consumo económica y también funciona en CPU; no requiere GPU para un throughput moderado en embeddings de catálogo.
- Opciones de despliegue: `sentence-transformers` como carga principal (pipeline `sentence-similarity`), exportación a ONNX, integración en servidores de embeddings como Infinity o Hugging Face TEI. vLLM, TGI y llama.cpp no son aplicables porque no es un modelo generativo ni se busca un formato GGUF estándar.
- Latencia y throughput: no disponibles de forma explícita en la información proporcionada. Dado que el encoder DistilBERT tiene 6 capas y 66M de parámetros, se espera una latencia del orden de pocos milisegundos por texto en GPU y decenas de milisegundos en CPU, pero estos valores no están publicados en la ficha del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| CourseMatch DistilBERT (alperenkvc) | 66,4 M | no disponible en la información | Bi-encoder afinado para cursos | apache-2.0 | Hugging Face, 34 descargas |
| distilbert/distilbert-base-uncased | 66,4 M | 512 tokens (base) | Encoder genérico sin entrenamiento de similitud | apache-2.0 | Hugging Face |
| all-MiniLM-L6-v2 | ~22,7 M | 256 tokens | Bi-encoder sentence-transformers | apache-2.0 | Hugging Face |
| all-mpnet-base-v2 | ~109 M | 384 tokens | Bi-encoder sentence-transformers | apache-2.0 | Hugging Face |

La comparativa debe interpretarse con cautela: los modelos generalistas de sentence-transformers están entrenados para similitud semántica de propósito general y pueden obtener buenos resultados en dominios sin entrenamiento específico, mientras que CourseMatch DistilBERT está especializado en descripciones de cursos en inglés. No hay en la información proporcionada resultados de estos modelos sobre el dataset Coursera Test o UIUC External, por lo que no es posible una comparación numérica directa.

## Limitaciones y advertencias

- Solo inglés: el modelo está etiquetado con `language: en` y no se ha evaluado en otros idiomas; su uso en español o consultas multilingües puede degradar gravemente la calidad de la recuperación.
- Sesgos conocidos: no se documentan análisis de sesgo en la model card. Al entrenarse sobre un catálogo de Coursera, el modelo puede favorecer estilos de descripción y vocabulario propios de esa plataforma.
- Riesgo de alucinación: no aplica en el sentido de generar texto falso, porque el modelo no genera texto; sin embargo, la recuperación puede devolver cursos poco relevantes cuando la consulta es muy ambigua o contiene términos fuera de dominio.
- Limitaciones de contexto: la longitud de contexto no está declarada en la ficha del modelo; dado su backbone DistilBERT base, las entradas largas pueden truncarse, lo que perjudica la calidad de los embeddings para descripciones extensas.
- Restricciones de licencia: licencia apache-2.0, permisiva y apta para uso comercial con atribución; no se han documentado restricciones adicionales.
- Caveat de producción: el número de descargas (34) y de "likes" (0) indica baja adopción y escaso escrutinio de la comunidad; conviene validar el modelo con un conjunto de pruebas propio antes de desplegarlo.
- Es un modelo de un solo dominio: para recomendación fuera de educación (por ejemplo, productos, artículos) no hay evidencia de calidad, y la salida es un vector, no una puntuación calibrada, por lo que es necesario definir umbrales y validación propios.

## Enlaces

- Hugging Face: https://huggingface.co/alperenkvc/coursematch-distilbert
- Repositorio GitHub: https://github.com/alperenkvc/CourseMatch
- Dataset de entrenamiento: https://huggingface.co/datasets/azrai99/coursera-course-dataset
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
