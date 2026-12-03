# kanippa/llm2026-r2-trio-ruri-reranker-310m

## Resumen

R2_TRIO es un cross-encoder de reordenación (reranking) para japonés desarrollado por el usuario kanippa. Se trata de un ajuste fino del checkpoint kanippa/llm2026-r2-pair-ruri-reranker-310m, que a su vez deriva del conocido Ruri-v3 reranker de 310M del grupo cl-nagoya. La particularidad de este modelo es que no puntúa un par pregunta-pasaje, sino una terna compuesta por un pasaje padre, un pasaje hijo y un pasaje nieto, lo que lo orienta a la reordenación de evidencias en tareas de question answering multi-salto (three-hop).

El modelo continúa el entrenamiento de R2_PAIR mediante LoRA de rango 8 sobre 696 preguntas de entrenamiento, con 719 tripletas positivas y 4.176 negativas, en 174 actualizaciones. La arquitectura subyacente es ModernBERT, con 315.203.329 parámetros totales según los pesos en safetensors y un repositorio de 1,3 GB. Está publicado bajo licencia Apache 2.0 y su pipeline declarado es text-classification.

Su relevancia radica en que aborda un hueco poco cubierto: los rerankers convencionales operan sobre pares y no explotan la estructura jerárquica de evidencias (padre-hijo-nieto) típica de los corpus de QA multi-salto en japonés. Al puntuar la terna completa, el modelo puede discriminar evidencias que solo son relevantes en combinación con sus ancestros o descendientes, algo que un reranker de pares no captura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder) |
| Parametros totales | 315.203.329 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ja (japonés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, un transformer encoder con mecanismos de atención eficientes, adaptado aquí como cross-encoder para clasificación de pares/ternas pregunta-evidencia. Sobre el checkpoint base R2_PAIR se aplicó un ajuste con LoRA de rango 8, lo que implica que los pesos finales incorporan la actualización de bajo rango fusionada sobre el modelo original. El entrenamiento se realizó en 174 actualizaciones sobre 696 preguntas, con 719 tripletas positivas y 4.176 negativas, empleando negativos específicos por rol (role-specific negatives).

Los datos de entrenamiento provienen de fuentes de QA en japonés: auto-wiki-qa, JaQuAD, JSQuAD (JGLUE), JEMHopQA y NIILC. Los pasajes de evidencia se extraen del llamado course corpus (bumbuboon/llm-course-final-2026). El grupo de entrenamiento enlaza QA japonés de tres saltos, de ahí la estructura padre-hijo-nieto. No se documenta en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; al ser un cross-encoder de clasificación, es esperable que el objetivo sea una pérdida de clasificación binaria o de ranking, pero no se confirma en la model card.

## Capacidades

- Reordenación (reranking) de evidencias en japonés para pipelines de recuperación aumentada (RAG).
- Puntuación de ternas pregunta + pasaje padre + pasaje hijo + pasaje nieto, capturando relevancia contextual jerárquica.
- Clasificación de texto orientada a ranking (pipeline text-classification).
- Integración con Text Embeddings Inference (tag text-embeddings-inference) y endpoints compatibles.
- Manejo de negativos específicos por rol, lo que sugiere capacidad para discriminar evidencias parcialmente relevantes.
- Soporte exclusivo de japonés; no se declaran capacidades multilingües.
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- RAG multi-salto en japonés: el modelo se coloca como segunda etapa de reordenación tras un retriever denso, puntuando ternas de pasajes jerárquicos para seleccionar la cadena de evidencia correcta antes de pasarla al generador.
- Búsqueda documental jerárquica: en corpus con estructura de secciones y subsecciones (padre-hijo-nieto), el reranker permite priorizar fragmentos que solo son relevantes en el contexto de su sección contenedora.
- Atención al cliente sobre base de conocimiento japonesa: tras recuperar candidatos, el modelo reordena las respuestas potenciales considerando la jerarquía de artículos de ayuda, mejorando la precisión del contexto enviado al LLM.
- Verificación de hechos (fact-checking) en japonés: dado un claim y una cadena de evidencias, el modelo puntúa la terna para decidir si el soporte documental es suficiente.
- Sistemas de preguntas y respuestas sobre documentación técnica: integrado en un pipeline de recuperación en dos etapas, filtra los pasajes candidatos y reduce el ruido antes de la generación.
- Evaluación de calidad de recuperación: como componente de scoring en pipelines de evaluación offline, permite medir si el retriever devuelve cadenas de evidencia coherentes en lugar de pasajes aislados.
- Despliegue en servicios de inferencia: gracias a su tamaño de 310M y a la compatibilidad con Text Embeddings Inference, puede servirse en infraestructura modesta con latencia baja para reordenar lotes de candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB solo de pesos, más overhead de activaciones; en la práctica, entre 2 y 3 GB para lotes pequeños.
- En fp16/bf16: alrededor de 0,7 GB de pesos, con un consumo total típico de 1,5 a 2,5 GB según longitud de secuencia y tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para throughput alto, A100 o H100 no son necesarias dado el tamaño del modelo, pero permiten lotes grandes.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4090 y equivalentes.
- Opciones de despliegue: transformers, Text Embeddings Inference (TEI), endpoints compatibles; no se documenta soporte explícito de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| R2_TRIO (este) | 315 M | no disponible | ja | apache-2.0 | Cross-encoder de ternas padre-hijo-nieto |
| cl-nagoya/ruri-v3-reranker-310m | 310 M | no disponible | ja | no disponible en la ficha | Reranker de pares upstream, base del linaje |
| kanippa/llm2026-r2-pair-ruri-reranker-310m | ~310 M | no disponible | ja | no disponible en la ficha | Variante de pares, checkpoint base directo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta japonés; no es adecuado para otros idiomas sin un ajuste adicional.
- Es un cross-encoder de clasificación, no un modelo generativo: no produce texto ni responde preguntas directamente.
- El conjunto de entrenamiento es reducido (696 preguntas, 174 actualizaciones), lo que puede limitar la generalización a dominios distintos del corpus de QA empleado.
- Riesgo de sobreajuste a la estructura de ternas padre-hijo-nieto del course corpus; su comportamiento fuera de esa jerarquía no está documentado.
- No se documentan evaluaciones de sesgo ni de robustez ante entradas adversariales.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream Ruri-v3 y de los datasets empleados.
- No se especifican la longitud máxima de contexto ni los formatos de cuantización soportados, lo que complica la planificación de despliegue en producción.
- El modelo tiene muy pocas descargas y ningún like en el momento de la consulta, lo que indica escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kanippa/llm2026-r2-pair-ruri-reranker-310m
- Modelo base directo (pair): https://huggingface.co/kanippa/llm2026-r2-pair-ruri-reranker-310m
- Upstream Ruri-v3 reranker: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset JaQuAD: https://huggingface.co/datasets/SkelterLabsInc/JaQuAD
- Dataset JSQuAD (JGLUE): https://huggingface.co/datasets/yahoojapan/JGLUE
- Repositorio JEMHopQA: https://github.com/aiishii/JEMHopQA
- Repositorio NIILC QA: https://github.com/mynlp/niilc-qa
- Corpus de evidencias (course corpus): https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
