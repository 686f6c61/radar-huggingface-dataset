# 2tkmpe/llm2026-ruri-reranker-hop2-v1

## Resumen

`2tkmpe/llm2026-ruri-reranker-hop2-v1` es un modelo de reranking para recuperación aumentada (RAG) en japonés, desarrollado por el usuario 2tkmpe como proyecto final del curso LLM 2026. Se trata de un fine-tuning de `cl-nagoya/ruri-v3-reranker-310m`, un cross-encoder basado en la arquitectura ModernBERT, especializado en la segunda etapa de recuperación multi-hop sobre una base de datos de Wikipedia en japonés.

El modelo resuelve un problema concreto: en pipelines RAG con preguntas que requieren encadenar varios saltos de razonamiento (multi-hop), el reranker de primer salto no basta. Este modelo se ha ajustado específicamente para puntuar pares consulta-pasaje correspondientes al segundo salto de la cadena, reordenando candidatos recuperados de fragmentos de Wikipedia.

Con 315 millones de parámetros, un tamaño de repositorio de 1,3 GB y licencia Apache 2.0, es un modelo compacto pensado para integrarse como componente de reranking en sistemas RAG japoneses. Su relevancia es acotada: es un artefacto educativo de un curso, con 45 descargas y sin datos de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder para reranking) |
| Parametros totales | 315.203.329 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `cl-nagoya/ruri-v3-reranker-310m`, un reranker cross-encoder de la familia ModernBERT con 310 millones de parámetros. ModernBERT introduce mejoras sobre el transformer clásico: atención con RoPE, alternancia de capas de atención global y local, y un contexto extendido respecto a BERT original. Al ser un cross-encoder, recibe el par (consulta, pasaje) de forma conjunta y produce una puntuación de relevancia, lo que lo hace adecuado para reranking de precisión sobre un conjunto reducido de candidatos.

El fine-tuning se realizó sobre pares consulta-pasaje de segundo salto construidos mecánicamente a partir de varias fuentes: JEMHopQA (RIKEN, CC BY-SA 4.0), JSQuAD de JGLUE (Yahoo Japan, CC BY-SA 4.0), `auto-wiki-qa` (CL Research Group de Nagoya, CC BY-SA 4.0) y una colección distribuida de fragmentos de Wikipedia japonesa (`bumbuboon/llm-course-final-2026`, CC BY-SA 4.0). Los negativos duros se recuperaron de los fragmentos de Wikipedia. Todo el procesamiento y el entrenamiento se ejecutaron en Google Colab de forma mecánica, sin anotación humana. No se documentan el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reranking de pares consulta-pasaje en japonés para la segunda etapa de recuperación multi-hop.
- Puntuación de relevancia en pipelines RAG de dos saltos sobre corpus de Wikipedia.
- Manejo de negativos duros recuperados de colecciones de fragmentos de Wikipedia.
- Especialización en consultas de tipo bridge y multi-hop (preguntas que requieren encadenar entidades).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: limitada al japonés según la model card.

## Casos de uso

- Reranking de segundo salto en RAG multi-hop: tras una primera recuperación, el modelo reordena los pasajes candidatos del segundo salto para preguntas que requieren encadenar dos entidades, aprovechando su ajuste específico sobre pares de segundo salto.
- Búsqueda documental sobre Wikipedia japonesa: integrado como cross-encoder final en un pipeline de recuperación sobre fragmentos de Wikipedia, mejora la precisión de los pasajes devueltos al generador.
- Asistentes de pregunta-respuesta en japonés: como componente de reranking previo al LLM generador, reduce el ruido en el contexto inyectado y disminuye el riesgo de respuestas incorrectas por pasajes irrelevantes.
- Sistemas de atención al cliente con base de conocimiento en japonés: reordena artículos candidatos recuperados por un retriever denso antes de pasarlos al modelo generador.
- Evaluación de pipelines RAG educativos: sirve como referencia para comparar estrategias de reranking multi-hop en proyectos de curso o investigación reproducible.
- Filtrado de candidatos en motores de búsqueda internos: al ser un cross-encoder de 315 M de parámetros, puede puntuar un conjunto acotado de documentos con coste moderado en CPU o GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación (nDCG, MRR, precisión@k ni comparativas con el modelo base).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,7-1 GB para los pesos (315 M de parámetros), más overhead de activaciones y batch; en la práctica, 2-4 GB según tamaño de lote y longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para lotes pequeños; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: al ser un cross-encoder de la familia ModernBERT, es compatible con librerías de transformers y con frameworks de inferencia que soporten ModernBERT; no se documenta compatibilidad explícita con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| 2tkmpe/llm2026-ruri-reranker-hop2-v1 | 315 M | no disponible | ja | Apache 2.0 | Fine-tuning para segundo salto multi-hop |
| cl-nagoya/ruri-v3-reranker-310m | 310 M | no disponible | ja | Apache 2.0 | Modelo base, reranker general en japonés |
| BAAI/bge-reranker-v2-m3 | no disponible | no disponible | multilingue | Apache 2.0 | Reranker multilingüe de referencia, no específico de japonés |

La comparativa con otros rerankers japoneses específicos de multi-hop no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo educativo: desarrollado como proyecto final de un curso, sin validación en producción ni benchmarks publicados.
- Especialización estrecha: ajustado para el segundo salto de recuperación multi-hop; su rendimiento en reranking de primer salto o en dominios distintos a Wikipedia japonesa no está documentado.
- Idioma: solo japonés; no se garantiza comportamiento en otros idiomas.
- Riesgo de alucinación: al ser un reranker, no genera texto, pero puede puntuar incorrectamente pasajes ambiguos o fuera de distribución.
- Sesgos: los datos de entrenamiento provienen de Wikipedia japonesa y de datasets derivados, por lo que hereda sus sesgos de cobertura y representación.
- Licencia: Apache 2.0 permite uso comercial, pero los datasets de entrenamiento tienen licencia CC BY-SA 4.0; conviene revisar las obligaciones de atribución y compartir igual si se redistribuyen derivados.
- Contexto máximo no documentado: se desconoce la longitud máxima de secuencia soportada, lo que limita la planificación de pipelines con pasajes largos.
- Sin datos de latencia ni throughput: no es posible estimar costes operativos a partir de la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/2tkmpe/llm2026-ruri-reranker-hop2-v1
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Colección de fragmentos de Wikipedia: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
