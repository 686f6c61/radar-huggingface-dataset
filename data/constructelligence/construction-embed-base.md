# constructelligence/construction-embed-base

## Resumen

`construction-embed-base` es un modelo de embeddings de texto orientado a recuperación de información en documentos de construcción, desarrollado por Constructelligence. Se trata de un ajuste fino (fine-tune) de BAAI/bge-base-en-v1.5, un transformer BERT de 109,4 millones de parámetros que genera vectores de 768 dimensiones, especializado en manuales de proyecto, especificaciones, adendas, contratos, cláusulas federales (FAR) y normativa OSHA de construcción en Estados Unidos.

El modelo resuelve el problema de la búsqueda semántica en un dominio muy técnico y con vocabulario propio, donde los embeddings generalistas rinden de forma mediocre. Frente al modelo base, mejora el nDCG@10 de 0,7588 a 0,862 en documentos de proyecto y de 0,8736 a 0,9108 en normativa y especificaciones, con un coste mínimo fuera del dominio (0,7268 frente a 0,7367 en SciFact).

Es relevante ahora porque la construcción es uno de los sectores con mayor volumen de documentación contractual y normativa, y este modelo se ofrece con licencia MIT, pesos safetensors de 420 MB y compatibilidad directa con sentence-transformers y text-embeddings-inference, lo que facilita su integración en pipelines de RAG y búsqueda documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), fine-tune de BAAI/bge-base-en-v1.5 |
| Parametros totales | 109.482.240 (109,4 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (máximo de lectura); pasajes de entrenamiento de hasta unas 160 palabras |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantización posterior con herramientas estándar) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (tamaño del repo: 0,4 GB) |
| Dimension de embedding | 768 |
| Libreria | sentence-transformers, text-embeddings-inference |
| Pipeline | sentence-similarity / feature-extraction |
| Descargas | 66 |
| Likes | 0 |
| Creado | 2026-12-08 |
| Actualizado | 2026-12-18 |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 12 capas con 768 dimensiones de embedding, heredado íntegramente de BAAI/bge-base-en-v1.5. No introduce cambios arquitectónicos: el ajuste es exclusivamente de pesos mediante fine-tuning supervisado sobre pares consulta-pasaje del dominio de la construcción.

El entrenamiento se realizó en una segunda ronda (Round 2) con, por cada pasaje, hasta dos consultas: una en frase completa y otra como búsqueda corta de palabras clave. Cada consulta se acompañó de un negativo duro seleccionado entre los pasajes de otras secciones situados en las posiciones 4 a 16 del ranking del modelo base. La función de pérdida fue CachedMultipleNegativesRankingLoss. Los pasajes provienen de guías de especificación UFGS (USACE/NAVFAC), 29 CFR 1926 (OSHA construcción), 48 CFR Part 52 (cláusulas FAR), todos de dominio público estadounidense, y documentos de licitación publicados por agencias públicas de EE. UU. Las consultas fueron generadas por Qwen3.5-4B. Se reservaron para evaluación 9 documentos de agencia, el 15 % de las secciones OSHA, el 15 % de las secciones UFGS y el 15 % de las cláusulas FAR. No se incluye texto documental en el repositorio.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de pasajes.
- Búsqueda de pasajes en manuales de proyecto, especificaciones, adendas y contratos.
- Recuperación sobre normativa OSHA 1926, guías UFGS y cláusulas FAR.
- Manejo de consultas en frase completa y búsquedas cortas de 2 a 8 palabras clave.
- Recuperación a partir de títulos de sección o de cláusula como consulta.
- Integración en pipelines RAG y motores de búsqueda documental.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Soporte de instrucción de consulta en el prefijo «Represent this sentence for searching relevant passages: » aplicado solo a las consultas.
- Sin capacidades de generación de texto, tool calling, agentes, visión ni audio: es un modelo exclusivamente de extracción de características.

## Casos de uso

- Búsqueda documental en manuales de proyecto: el modelo indexa pasajes de manuales de agencia y responde a consultas recuperando los fragmentos relevantes con nDCG@10 de 0,862 en documentos de agencia no vistos en entrenamiento.
- RAG sobre especificaciones UFGS: como recuperador en un pipeline RAG, permite que un LLM de generación responda citando secciones concretas de guías de especificación de USACE/NAVFAC.
- Cumplimiento normativo OSHA: localización rápida de requisitos de seguridad en 29 CFR 1926 a partir de consultas en lenguaje natural, con nDCG@10 de 0,9108 en normativa y especificaciones.
- Gestión de contratos y cláusulas FAR: recuperación de cláusulas de 48 CFR Part 52 relevantes para una estipulación contractual, útil para equipos legales y de adquisiciones.
- Búsqueda por palabras clave en obra: consultas cortas de 2 a 8 términos (por ejemplo, «grout water dye test») con nDCG@10 de 0,7839, adecuadas para operadores de campo que no escriben frases completas.
- Navegación por índice de secciones: uso de títulos reales de sección o cláusula como consulta para localizar cualquier pasaje de esa sección, con nDCG@10 de 0,7066.
- Detección de duplicados y coherencia entre adendas y manuales: comparación de similitud entre pasajes para señalar contradicciones o repeticiones entre documentos de un mismo expediente.

## Benchmarks y rendimiento

nDCG@10 sobre pasajes reservados para evaluación (mayor es mejor). Ninguno de los datos evaluados estuvo en entrenamiento.

| Test | Descripcion | bge-base-en-v1.5 | construction-embed-base | all-MiniLM-L6-v2 |
|---|---|---|---|---|
| Project documents | 599 consultas sobre 5.864 pasajes de 9 manuales y adendas reales de agencia no usados en entrenamiento | 0,7588 | 0,862 | 0,642 |
| Regulations and specs | 300 consultas sobre secciones OSHA 1926, secciones UFGS y cláusulas FAR reservadas | 0,8736 | 0,9108 | 0,8353 |
| Keyword searches | Búsquedas de 2 a 8 palabras sobre los mismos 5.864 pasajes | 0,6786 | 0,7839 | no evaluado |
| Section titles | 108 títulos reales de sección y de cláusula como consulta | 0,6498 | 0,7066 | 0,638 |
| SciFact (ciencia general) | Fuera de construcción: coste del fine-tune | 0,7367 | 0,7268 | 0,6451 |

Recall@10 en documentos de proyecto: pasó de 0,9098 (modelo base) a 0,9699.

Advertencias sobre la lectura de estos datos, según la propia model card:
- Las consultas de los dos primeros tests fueron generadas por Qwen3.5-4B a partir de cada pasaje, del mismo modo que las consultas de entrenamiento, por lo que esos tests favorecen el estilo de consulta del fine-tune.
- El test de títulos de sección usa títulos reales escritos por personas y muestra la misma mejora.
- El fine-tune es ligeramente peor fuera de construcción (SciFact); para búsqueda general debe usarse el modelo base.
- Evaluado únicamente sobre documentos de EE. UU.

No se han publicado otros resultados de benchmarks (MTEB, MMLU u otras tareas) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan unos 420 MB en fp32 (109,4 M de parámetros); en fp16 aproximadamente 220 MB. El pico de memoria en inferencia depende del tamaño de lote y de la longitud de los pasajes (máximo 256 tokens).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre es suficiente, incluida la serie GTX/RTX de gama básica. Para indexado a gran escala, A100, H100, L4 o T4 ofrecen mayor throughput.
- Cabe sin problemas en GPU de consumo: RTX 4090, RTX 3090, RTX 3060 e incluso iGPU con suficiente memoria compartida.
- Opciones de despliegue: sentence-transformers (Python), text-embeddings-inference (endpoints compatibles), vLLM no aplica a encoders de este tipo, llama.cpp solo si se convierte a GGUF, y Ollama únicamente mediante wrappers de embedding.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- CPU: por el tamaño reducido (109 M de parámetros) el modelo puede ejecutarse en CPU para volúmenes moderados de consultas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 (Project documents) | nDCG@10 (Regulations) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| construction-embed-base | 109,4 M | 256 tokens | 0,862 | 0,9108 | MIT | Hugging Face |
| BAAI/bge-base-en-v1.5 | ~109 M | 512 tokens | 0,7588 | 0,8736 | MIT | Hugging Face |
| all-MiniLM-L6-v2 | ~22,7 M | 256 tokens | 0,642 | 0,8353 | Apache 2.0 | Hugging Face |

`construction-embed-base` supera a bge-base-en-v1.5 en todas las métricas del dominio de construcción (entre +0,037 y +0,105 de nDCG@10) y lo iguala o supera ampliamente frente a all-MiniLM-L6-v2, con un coste ligeramente mayor en tamaño que este último. Frente a bge-base-en-v1.5 pierde 0,0099 de nDCG@10 en SciFact, fuera de dominio.

## Limitaciones y advertencias

- Solo inglés: no está entrenado ni evaluado en castellano ni en otros idiomas.
- Solo documentos de EE. UU.: las métricas se obtuvieron íntegramente con manuales de agencia, OSHA 1926, UFGS y FAR estadounidenses; su comportamiento con normativa europea o castellana es desconocido.
- Longitud máxima de 256 tokens: los pasajes se entrenaron con hasta unas 160 palabras; documentos con fragmentos más largos deben trocearse.
- Sin capacidades generativas: no produce texto, no hace tool calling ni razonamiento multi-paso.
- Dependencia de la instrucción de consulta: el prefijo «Represent this sentence for searching relevant passages: » debe anteponerse solo a las consultas; omitirlo o aplicarlo a los pasajes degrada la recuperación.
- Sesgo de evaluación: los tests de documentos de proyecto y normativa usan consultas generadas por LLM con el mismo estilo que las de entrenamiento, lo que puede inflar la mejora reportada; el test de títulos de sección, con títulos humanos, confirma la tendencia pero con una ganancia menor (+0,0568).
- Posible sesgo de vocabulario estadounidense en unidades (psi, pulgadas, códigos CFR) que puede perjudicar la recuperación con terminología métrica o de otros marcos regulatorios.
- Riesgo de alucinación no aplica como en modelos generativos, pero sí existe riesgo de recuperar pasajes plausibles no pertinentes en consultas ambiguas; se recomienda re-ranking posterior en producción.
- Licencia MIT: permite uso comercial sin restricciones significativas, manteniendo aviso de copyright y licencia.
- Poca tracción pública: 66 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de terceros.
- El repositorio no incluye los datos de entrenamiento; la reproducibilidad del ajuste no es completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/constructelligence/construction-embed-base
- Modelo base BAAI/bge-base-en-v1.5: https://huggingface.co/BAAI/bge-base-en-v1.5
- ConstructBench (benchmark de IA para construcción): https://huggingface.co/datasets/constructelligence/ConstructBench
- Keystone AEC 27B GGUF: https://huggingface.co/constructelligence/Keystone-AEC-27B-GGUF
- Keystone AEC 35B GGUF: https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF
- construction-site-safety-hazards: https://huggingface.co/constructelligence/construction-site-safety-hazards
