# momo0729/ruri-v3-reranker-310m-qhop

## Resumen

ruri-v3-reranker-310m-qhop es un modelo de reranking (reordenación de resultados de búsqueda) para japonés, desarrollado por el usuario momo0729 como un ajuste fino del modelo cl-nagoya/ruri-v3-reranker-310m. Su propósito es mejorar la recuperación en pipelines de RAG (generación aumentada por recuperación) cuando las consultas son de tipo multi-hop, es decir, preguntas que requieren combinar evidencia de varios fragmentos o razonar en cadena. El modelo mantiene exactamente la arquitectura y el tokenizador del modelo base; solo se han reentrenado los pesos.

La innovación principal es el entrenamiento específico con consultas "qhop": preguntas originales, primeras mitades de preguntas, preguntas reconstruidas a partir de una respuesta intermedia más una segunda mitad, y subpreguntas descompuestas. Para cada consulta se entrena con entropía cruzada sobre un positivo (el fragmento de evidencia correcto) y varios negativos (fragmentos recuperados que no son evidencia). Los datos provienen de Wikipedia en japonés y de los conjuntos cl-nagoya/auto-wiki-qa y JEMHopQA.

Con 315 millones de parámetros, es un modelo compacto y desplegable en hardware modesto, relevante para equipos que construyen sistemas de búsqueda o RAG en japonés y necesitan un reranker ligero especializado en consultas complejas. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (según el tag del repositorio; estructura idéntica al modelo base ruri-v3-reranker-310m) |
| Parametros totales | 315.203.329 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas por el autor) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura del modelo base cl-nagoya/ruri-v3-reranker-310m, etiquetado como ModernBERT en el repositorio. Se trata de un encoder transformer de 315 millones de parámetros que produce una puntuación de relevancia para un par consulta-documento, típico de un cross-encoder de reranking. No se modifican la estructura ni el tokenizador; el ajuste afecta únicamente a los pesos.

El entrenamiento se centra en consultas multi-hop construidas de forma mecánica a partir de resultados de búsqueda sobre fragmentos distribuidos de Wikipedia en japonés. Para cada consulta se generan variantes: la pregunta original, su primera mitad, una pregunta nueva que une una respuesta intermedia con la segunda mitad, y subpreguntas descompuestas (solo las que aparecen en los datos de entrenamiento). La función de pérdida es entropía cruzada sobre un positivo (fragmento de evidencia) y varios negativos (fragmentos recuperados que no son evidencia). Las fuentes de datos son cl-nagoya/auto-wiki-qa (CC BY-SA 4.0), JEMHopQA de RIKEN (CC BY-SA 4.0) y el conjunto de fragmentos distribuidos derivado de Wikipedia en japonés (CC BY-SA 4.0). No se documenta el número de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Reranking de pares consulta-documento en japonés: asigna una puntuación de relevancia para reordenar resultados de un retriever.
- Manejo de consultas multi-hop: entrenado específicamente con preguntas que requieren combinar evidencia de varios fragmentos.
- Robustez ante consultas parciales o descompuestas: primeras mitades de pregunta, subpreguntas y preguntas reconstruidas con una respuesta intermedia.
- Integración en pipelines de RAG: pensado para la segunda etapa de recuperación tras un retriever denso o léxico.
- Especialización en dominio Wikipedia en japonés: los datos de entrenamiento provienen de ese corpus.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento explícito; es un modelo de puntuación, no un generador.

## Casos de uso

- RAG sobre Wikipedia en japonés: usar el modelo como reranker de los fragmentos recuperados por un retriever denso, reordenando por relevancia antes de pasarlos al generador. Su entrenamiento con fragmentos de Wikipedia lo hace adecuado para este dominio.
- Preguntas multi-hop en asistentes documentales: cuando la respuesta exige combinar dos o más artículos, el modelo puntúa mejor los fragmentos de evidencia que los recuperados pero no pertinentes, gracias al entrenamiento con consultas qhop.
- Búsqueda empresarial en japonés: reordenar resultados de un buscador interno sobre documentación en japonés, usando el modelo como cross-encoder de segunda etapa para mejorar la precisión del top-k.
- Descomposición de consultas complejas: en un pipeline que divide una pregunta en subpreguntas, el modelo puede puntuar cada subconsulta contra los fragmentos candidatos, ya que fue entrenado con subpreguntas descompuestas.
- Filtrado de candidatos en sistemas de QA extractivo: dado un conjunto de pasajes recuperados, seleccionar los que contienen la evidencia antes de aplicar un modelo de lectura o extracción de respuesta.
- Evaluación y ajuste de retrievers: usar las puntuaciones del reranker como señal para comparar la calidad de distintos retrievers o configuraciones de chunking en corpus japoneses.
- Prototipado en hardware modesto: con 315 millones de parámetros, puede desplegarse en una GPU de consumo para experimentar con pipelines de reranking sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan aproximadamente 1,3 GB en fp32 (315 M de parámetros) y unos 0,6 GB en fp16. El tamaño del repositorio (7,6 GB) incluye artefactos adicionales y no refleja el peso del modelo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM en fp16 para inferencia por lotes pequeños; A100, H100 o RTX 4090 ofrecen mayor throughput para lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, GTX 1660 en fp16), y en CPU para volúmenes moderados.
- Opciones de despliegue: no se documentan integraciones específicas; al ser un modelo de tipo encoder con pesos safetensors, puede servirse con frameworks compatibles con transformers (por ejemplo, un servidor de inferencia propio o Text Embeddings Inference si el formato es compatible). No hay confirmación de soporte en vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| ruri-v3-reranker-310m-qhop | 315 M | no disponible | ja | Apache 2.0 | Ajuste fino multi-hop del modelo base |
| cl-nagoya/ruri-v3-reranker-310m | no disponible | no disponible | ja | según model card del original | Modelo base sin ajuste multi-hop |
| Otros rerankers multilingües (p. ej., familia BGE reranker) | variable | variable | multilingüe | variable | Alternativas genéricas; no especializadas en multi-hop japonés |

La comparación cuantitativa de rendimiento con el modelo base u otras alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Especialización en japonés: el modelo está entrenado y pensado para consultas y documentos en japonés; su rendimiento en otros idiomas no está documentado.
- Dominio limitado a Wikipedia en japonés: los datos de entrenamiento provienen de ese corpus, por lo que puede generalizar peor en dominios muy distintos (documentación técnica, jurídica, conversacional).
- Modelo de puntuación, no generador: no produce texto; debe integrarse en un pipeline con un retriever y, si se desea, un generador.
- Riesgo de alucinación no aplicable directamente: al no generar texto, el riesgo se traslada al sistema que consume sus puntuaciones; un reranking erróneo puede degradar la calidad del RAG.
- Licencia: Apache 2.0 en este repositorio, pero la model card advierte de que la licencia debe verificarse en la model card del modelo base antes de su uso; los datos de entrenamiento son CC BY-SA 4.0, lo que puede imponer obligaciones de atribución y compartir igual sobre derivados de esos datos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base en la información disponible.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento con documentos muy largos.
- Advertencia de la model card: el autor indica que la licencia sigue la del modelo original y que debe comprobarse antes de la subida; conviene revisar la model card de cl-nagoya/ruri-v3-reranker-310m.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/momo0729/ruri-v3-reranker-310m-qhop
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- Dataset cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JEMHopQA (RIKEN): https://github.com/aiishii/JEMHopQA
- Paper JEMHopQA (Ishii et al., LREC-COLING 2024): no disponible como enlace directo en la información proporcionada
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
