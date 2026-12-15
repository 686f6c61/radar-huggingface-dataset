# hulehule/DuoLM-Books

## Resumen
DuoLM-Books es un modelo de ranking de texto (pipeline `text-ranking`) orientado a recomendación personalizada de libros, desarrollado por el usuario `hulehule` y publicado en Hugging Face bajo licencia Apache 2.0. El modelo se construye mediante ajuste fino y destilación de conocimiento sobre la base `Qwen/Qwen3-0.6B-Base`, con `Qwen/Qwen3-Embedding-0.6B` como referencia adicional en el ecosistema de embeddings de Qwen3. Su propósito es puntuar y ordenar candidatos (libros) frente a un contexto de usuario, combinando señales textuales y de personalización.

Con 1.191.827.456 parámetros en pesos completos (1,19 mil millones) y un repositorio de 4,8 GB, es un modelo compacto pensado para despliegues de ranking en producción, no para generación abierta. La ficha técnica de Hugging Face lo etiqueta con las tareas `recommendation`, `personalization`, `personalized-recommendation`, `candidate-ranking`, `knowledge-distillation` y `text-ranking`, y lo asocia al paper arXiv:2610.24481. El acceso es restringido (gated): requiere aceptar las condiciones en la página del repositorio antes de descargar los pesos.

El modelo es relevante porque aplica destilación de conocimiento a un transformer de 0,6B para una tarea de ranking específica de dominio (libros), lo que reduce drásticamente el coste de inferencia frente a usar un LLM grande como re-ranker, manteniendo la capacidad de ordenar candidatos con contexto de usuario. No obstante, la información pública disponible es escasa y no se han publicado benchmarks, datos de entrenamiento ni detalles de arquitectura más allá de los metadatos del Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-0.6B-Base (familia Qwen3); detalles internos no disponibles |
| Parámetros totales | 1.191.827.456 (1,19 mil millones) |
| Parámetros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ/GPTQ no publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La información disponible indica que DuoLM-Books se basa en `Qwen/Qwen3-0.6B-Base` (modelo base de la familia Qwen3) y que se ha obtenido mediante ajuste fino sobre ese modelo base, con `Qwen/Qwen3-Embedding-0.6B` listado también como modelo relacionado. Los tags incluyen `knowledge-distillation` y `candidate-ranking`, lo que sugiere que el entrenamiento combina destilación de conocimiento desde un modelo profesor (no especificado) con una tarea de ranking de candidatos para recomendación personalizada de libros. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.).

El pipeline declarado es `text-ranking`, lo que implica que el modelo está diseñado para producir puntuaciones de relevancia u ordenación sobre pares o listas de candidatos, no para generar texto libre. El tamaño de 1,19 mil millones de parámetros en pesos completos es coherente con un transformer denso de la familia Qwen3-0.6B con cabezas adicionales de ranking o embedding, aunque no se detalla la arquitectura exacta de la cabeza de salida.

## Capacidades
- Ranking de candidatos (libros) frente a un contexto de usuario, con salida de puntuaciones u ordenación.
- Recomendación personalizada en el dominio de libros, orientada a sistemas de recuperación y re-ranking.
- Destilación de conocimiento aplicada a la tarea de ranking, según los tags del repositorio.
- Procesamiento de texto en inglés (único idioma declarado).
- Integración en pipelines de búsqueda/recomendación como re-ranker de segunda etapa.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think).

## Casos de uso
- Re-ranking en un motor de recomendación de libros: tras una recuperación inicial por embeddings (por ejemplo, con `Qwen3-Embedding-0.6B`), DuoLM-Books puntúa la lista de candidatos y reordena los resultados según la afinidad con el perfil del usuario, aprovechando su tamaño compacto para mantener latencias bajas.
- Personalización de catálogo en tiendas online: el modelo puede ordenar listados de libros por relevancia para cada usuario en función de su historial o descripción de preferencias, integrándose como servicio de scoring en el backend.
- Sistemas de descubrimiento literario: dado un texto descriptivo del lector (gustos, libros leídos, género preferido), el modelo ordena un conjunto de títulos candidatos y devuelve los más afines.
- Filtrado de candidatos en pipelines de búsqueda semántica: como segunda etapa tras la recuperación vectorial, reduce el coste frente a usar un LLM generativo grande como re-ranker.
- Evaluación offline de sistemas de recomendación: el modelo sirve para puntuar pares usuario-libro en experimentos de ranking y comparar estrategias de recuperación.
- Integración en plataformas de bibliotecas digitales: ordenación de resultados de búsqueda por relevancia personalizada con un modelo de 1,19B parámetros desplegable en una sola GPU.
- Prototipado de investigación en recomendación personalizada: por su licencia Apache 2.0 y su tamaño reducido, es adecuado para experimentos académicos con destilación de conocimiento y ranking de texto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 4,8 GB de pesos, más overhead de activaciones y contexto; en fp16/bf16, en torno a 2,4 GB de pesos.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,2-1,5 GB; en 4 bits: alrededor de 0,7-1,0 GB (estimaciones basadas en el número de parámetros, no en cuantizaciones publicadas).
- GPU recomendadas: cualquier GPU consumer moderna con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) es suficiente en fp16; para despliegue en servidor, A100, H100 o L40S ofrecen margen sobrado.
- Cabe en GPU consumer: sí, en tarjetas con 6 GB o más en fp16, y en 4 GB o más con cuantización de 8/4 bits.
- Opciones de despliegue: al ser un modelo de ranking con pipeline `text-ranking`, el despliegue típico es vía Hugging Face `transformers` o `text-embeddings-inference`; no se ha confirmado soporte en vLLM, llama.cpp, Ollama o TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuoLM-Books | 1,19B | no disponible | Ranking de candidatos / recomendación de libros | Apache 2.0 | Gated en Hugging Face |
| Qwen3-0.6B-Base | 0,6B | no disponible | Modelo base generativo | Apache 2.0 | Público en Hugging Face |
| Qwen3-Embedding-0.6B | 0,6B | no disponible | Embeddings de texto | Apache 2.0 | Público en Hugging Face |
| BGE-reranker-base | ~0,28B | no disponible | Re-ranking de texto | MIT | Público en Hugging Face |

La comparativa se limita a los modelos relacionados declarados en los metadatos (`Qwen3-0.6B-Base` y `Qwen3-Embedding-0.6B`) y a un re-ranker genérico de referencia; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede bloquear pipelines automatizados.
- Solo inglés: el modelo declara únicamente el idioma `en`; su uso con textos en castellano u otros idiomas no está soportado oficialmente.
- Dominio específico (libros): el ajuste está orientado a recomendación de libros; su comportamiento fuera de ese dominio no está documentado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (NDCG, MRR, precisión@k) frente a alternativas.
- Riesgo de sesgo y alucinación: al ser un modelo de ranking, puede amplificar sesgos presentes en los datos de entrenamiento y en el modelo base; no se han documentado análisis de sesgo.
- Sin datos de entrenamiento: se desconoce la composición del dataset, el modelo profesor usado en la destilación y el número de tokens, lo que dificulta evaluar riesgos de contaminación o sobreajuste.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del acceso gated y las obligaciones de atribución.
- No se han publicado cuantizaciones (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos con llama.cpp u Ollama.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: proyecto de baja adopción y sin validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/hulehule/DuoLM-Books
- Paper asociado (arXiv:2610.24481): https://arxiv.org/abs/2610.24481
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Modelo de embeddings relacionado: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
