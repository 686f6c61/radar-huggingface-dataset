# doiceladev/ateneo-bge-m3-ecuador-v4

## Resumen

Ateneo-BGE-M3-Ecuador v4 es un modelo de embeddings de frases especializado en texto clínico en español, desarrollado por doiceladev. Se construye mediante ajuste fino (fine-tuning) del modelo base BAAI/bge-m3, un transformer de arquitectura XLM-RoBERTa con 567.754.752 parámetros, orientado a tareas de recuperación de información en el dominio de la medicina ecuatoriana.

El modelo resuelve el problema de la baja precisión de los embeddings genéricos al recuperar fragmentos normativos y clínicos del contexto sanitario de Ecuador. Para ello se entrena con aprendizaje contrastivo sobre 52 documentos normativos oficiales (guías de práctica clínica del MSP, AIEPI, CNMB y protocolos nacionales), fragmentados en 9.082 chunks deduplicados. Su relevancia radica en que mejora de forma medible la recuperación frente al modelo base en un test ciego de 381 consultas clínicas, lo que lo hace útil para pipelines de RAG clínico en español.

La ficha describe un modelo de recuperación densa (no generativo), con licencia Apache 2.0, distribuido en formato safetensors y compatible con la librería sentence-transformers. Su tamaño de 2,3 GB en repositorio y su naturaleza de encoder lo sitúan en el rango de modelos que caben en GPU de consumo para inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer, base BAAI/bge-m3) |
| Parámetros totales | 567.754.752 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-m3, un encoder transformer basado en XLM-RoBERTa con 567,7 millones de parámetros, y se ajusta mediante aprendizaje contrastivo con la función de pérdida `MultipleNegativesRankingLoss` (temperatura τ = 0,02). El entrenamiento se realizó en precisión `bf16`, con `batch_size=32`, durante 5 épocas sobre una NVIDIA A100-SXM4 de 40 GB.

El corpus de entrenamiento está compuesto por 52 documentos normativos oficiales de medicina del Ecuador (guías de práctica clínica del MSP, AIEPI, CNMB y protocolos clínicos nacionales), fragmentados en 9.082 chunks deduplicados. La model card no detalla el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de esa descripción. No se menciona el uso de RLHF ni DPO, coherente con un modelo de embeddings y no generativo. La innovación principal es la especialización de dominio: el ajuste contrastivo desplaza el espacio de representaciones hacia la terminología y estructura de la normativa clínica ecuatoriana.

## Capacidades

- Generación de embeddings de frases y fragmentos de texto para recuperación densa (dense retrieval).
- Búsqueda semántica sobre corpus clínicos y normativos en español.
- Recuperación de información para pipelines de RAG (retrieval-augmented generation) en el dominio médico.
- Indexación y búsqueda sobre colecciones de chunks (evaluado sobre 9.082 fragmentos).
- Capacidad de combinarse en un ensamble híbrido con BM25 mediante Reciprocal Rank Fusion (RRF), según la evaluación del autor.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: limitadas al español según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- RAG clínico sobre normativa ecuatoriana: el modelo indexa los 9.082 chunks de guías y protocolos y recupera los fragmentos relevantes ante una consulta clínica; su Hit@5 del 89,5 % en el test ciego lo hace adecuado para alimentar un generador con contexto normativo verificado.
- Búsqueda semántica en portales de salud pública: permite a un buscador interno del MSP recuperar la guía o protocolo correcto a partir de descripciones en lenguaje natural de profesionales sanitarios.
- Asistencia a la codificación clínica: dado un texto de historia clínica, el modelo recupera los protocolos y criterios diagnósticos aplicables para apoyar la codificación CIE y la validación de procedimientos.
- Ensamble híbrido con BM25: en producción puede combinarse con búsqueda léxica mediante RRF, configuración que en la evaluación del autor alcanza Hit@5 del 91,34 % y MRR@5 del 75,98 %.
- Construcción de bases de conocimiento vectoriales: genera embeddings para almacenar en bases vectoriales (FAISS, Qdrant, pgvector) y servir consultas de baja latencia en aplicaciones de consulta normativa.
- Filtrado y deduplicación semántica de documentación clínica: el modelo permite agrupar fragmentos con contenido equivalente para mantener corpus normativos actualizados y sin redundancias.
- Evaluación de sistemas de recuperación en dominio médico: sirve como referencia especializada para comparar pipelines de búsqueda frente al modelo base bge-m3.

## Benchmarks y rendimiento

Evaluación comparativa en test ciego v4 (N = 381 consultas clínicas sobre 9.082 chunks), según la model card:

| Modelo / arquitectura | Hit@1 (%) | Hit@3 (%) | Hit@5 (%) | MRR@5 (%) | NDCG@5 (%) |
|---|---:|---:|---:|---:|---:|
| BM25 puro | 51,71 | 69,82 | 75,85 | 61,65 | 65,24 |
| BAAI/bge-m3 (base) | 49,61 | 72,44 | 80,84 | 61,61 | 66,42 |
| Ateneo-BGE-M3 v3 | 68,77 | 82,94 | 88,98 | 76,33 | 79,48 |
| Ateneo-BGE-M3 v4 (FT) | 65,62 | 84,51 | 89,5 | 75,23 | 78,83 |
| Ensamble híbrido RRF v4 | 65,88 | 85,3 | 91,34 | 75,98 | 79,84 |

Prueba de Wilcoxon signed-rank sobre MRR@5:
- v4 frente a BAAI/bge-m3 (base): W = 1824,0, p = 4,54e-13.
- v4 frente a Ateneo-BGE-M3 v3: W = 1471,0, p = 0,214.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 567,7 millones de parámetros; en fp32 ocupa aproximadamente 2,3 GB de pesos, y en fp16/bf16 alrededor de 1,1 GB, más memoria para activaciones y lote.
- GPU recomendadas: NVIDIA A100-SXM4-40GB fue la usada en entrenamiento; para inferencia basta una GPU de gama media, ya que el modelo cabe en tarjetas de consumo.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4-6 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) para lotes moderados.
- Opciones de despliegue: sentence-transformers (librería nativa), y potencialmente servidores de embeddings compatibles con modelos sentence-transformers; la model card no detalla integraciones con vLLM, llama.cpp, Ollama ni TGI (no disponible para estos entornos).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ateneo-BGE-M3-Ecuador v4 | 567,7 M | no disponible | Clínico Ecuador (es) | Apache 2.0 | Hugging Face |
| BAAI/bge-m3 (base) | 567,7 M | no disponible | General multilingüe | MIT (según su model card) | Hugging Face |
| Ateneo-BGE-M3 v3 | no disponible | no disponible | Clínico Ecuador (es) | no disponible | no disponible |
| BM25 (referencia léxica) | no aplica | no aplica | No neuronal | no aplica | Librerías estándar |

En el test ciego del autor, v4 supera al base bge-m3 en Hit@3 (84,51 frente a 72,44), Hit@5 (89,5 frente a 80,84) y MRR@5 (75,23 frente a 61,61), con significación estadística (p = 4,54e-13). Frente a v3, las diferencias en MRR@5 no son estadísticamente significativas (p = 0,214).

## Limitaciones y advertencias

- Sesgos conocidos: el corpus de entrenamiento se limita a normativa oficial ecuatoriana; puede infrarrepresentar terminología de otros sistemas sanitarios o de literatura médica internacional.
- Riesgo de alucinación: al ser un modelo de embeddings no genera texto, pero un RAG construido sobre él puede recuperar fragmentos irrelevantes si la consulta se sale del dominio normativo; la recuperación no garantiza veracidad del contenido recuperado.
- Limitaciones de contexto o idioma: la model card solo declara español y no especifica la longitud máxima de contexto; el rendimiento fuera del dominio clínico ecuatoriano no está evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base BAAI/bge-m3 y de los documentos normativos utilizados en el entrenamiento.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa; la evaluación se basa en un único test ciego del propio autor (N = 381) y no hay resultados de benchmarks estándar (MMLU, HumanEval, etc.) al no ser un modelo generativo.
- La fecha de creación indicada (2026-12-07) es posterior a la elaboración habitual de fichas; conviene confirmar la vigencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doiceladev/ateneo-bge-m3-ecuador-v4
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Librería sentence-transformers: https://sbert.net
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
