# Kta-jpn/llm2026-rr-c098-cross5

## Resumen

llm2026-rr-c098-cross5 es un modelo de reranking en japonés desarrollado por el usuario Kta-jpn, obtenido mediante ajuste fino (fine-tuning) del modelo cl-nagoya/ruri-v3-reranker-310m. Se distribuye como pesos fusionados standalone, es decir, sin adaptador LoRA separado, manteniendo la arquitectura ModernBERT del modelo base con 315.203.329 parámetros totales. Su propósito es reordenar pares consulta-documento según su relevancia, una tarea clave en pipelines de recuperación aumentada (RAG) y búsqueda semántica sobre corpus japoneses.

El modelo forma parte de lo que el autor denomina "Ruri Cross-5 reranker C098", presumiblemente una variante entrenada con estrategias de cross-encoding sobre cinco fuentes o configuraciones de datos. El entrenamiento se apoya en un conjunto de datasets japoneses de control de calidad (NIILC QA, auto-wiki-qa, JaQuAD, JSQuAD/JGLUE, JEMHopQA, TyDi QA y fragmentos de Wikipedia japonesa), todos ellos con licencias compatibles con CC BY-SA 4.0 o Apache-2.0. El modelo se publica bajo licencia cc-by-sa-4.0, lo que condiciona su uso comercial.

Es relevante ahora porque los rerankers compactos de ~300M de parámetros permiten desplegar la segunda fase de un pipeline RAG en hardware modesto, con latencias bajas y sin necesidad de GPUs de datacenter. No obstante, la información pública disponible es muy escasa (27 descargas, 0 likes, sin pipeline declarado ni idiomas especificados), por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, heredada del modelo base ruri-v3-reranker-310m) |
| Parametros totales | 315.203.329 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/ONNX no confirmadas) |
| Idiomas soportados | no disponible (el modelo base y los datos de entrenamiento son predominantemente japoneses) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (pesos fusionados standalone, sin adapter_config.json) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del base cl-nagoya/ruri-v3-reranker-310m, un encoder transformer optimizado para secuencias largas con atención eficiente y sin sesgo posicional absoluto clásico. Al tratarse de un reranker cross-encoder, procesa conjuntamente la consulta y el documento para producir una puntuación de relevancia, en lugar de comparar embeddings independientes. Los pesos se han fusionado en un checkpoint standalone, lo que simplifica el despliegue pero impide separar el adaptador original.

El entrenamiento se realizó sobre un pipeline de competición que combinó NIILC QA, cl-nagoya/auto-wiki-qa, JaQuAD, JSQuAD/JGLUE, JEMHopQA, TyDi QA y fragmentos distribuidos de Wikipedia japonesa, además de datos sintéticos autogenerados con Qwen/Qwen3.5-0.8B y sus derivados. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa. Tampoco se detalla la innovación técnica concreta que justifica el sufijo "cross5".

## Capacidades

- Reranking de pares consulta-documento en japonés: asigna una puntuación de relevancia a cada par, permitiendo reordenar los resultados de un recuperador inicial (BM25, embeddings densos, etc.).
- Cross-encoding: evalúa conjuntamente consulta y documento, capturando interacciones léxicas y semánticas que los modelos bi-encoder no detectan.
- Procesamiento de preguntas y respuestas: entrenado sobre datasets de QA extractivo y de opción múltiple (NIILC QA, JaQuAD, JSQuAD, JEMHopQA, TyDi QA).
- Soporte multilingüe: no confirmado; los datos de entrenamiento son mayoritariamente japoneses, con TyDi QA como única fuente multilingüe.
- Tool calling / function calling: no disponible; no es una capacidad esperada en un reranker.
- Agentes y razonamiento multi-paso: no disponible; el modelo no está diseñado para generación de texto ni razonamiento autónomo.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Segunda fase de un pipeline RAG en japonés: tras recuperar los 50-100 documentos candidatos con un bi-encoder o BM25, el reranker reordena los resultados y se seleccionan los 5-10 mejores para el LLM generador. Su tamaño de ~315M permite ejecutarlo en la misma GPU que el generador o en una GPU auxiliar.
- Búsqueda semántica en bases documentales japonesas: reordenar resultados de un motor de búsqueda interna sobre manuales, contratos o documentación técnica en japonés, mejorando la precisión en la parte alta del ranking.
- Atención al cliente con FAQ: dado un conjunto de preguntas frecuentes y la consulta del usuario, el modelo puntúa qué respuesta es más relevante antes de mostrarla o de pasarla a un LLM.
- Evaluación de calidad de datasets de QA: usar el reranker para filtrar pares pregunta-respuesta mal alineados en corpus japoneses, descartando aquellos con baja puntuación de relevancia.
- Sistemas de recomendación de contenido textual: puntuar la afinidad entre el perfil o la consulta del usuario y artículos, noticias o entradas de blog en japonés.
- Investigación en recuperación de información: servir como baseline o componente en experimentos de cross-encoding sobre benchmarks japoneses (JGLUE, JaQuAD, JEMHopQA), dado que el autor lo publica como parte de un pipeline de competición.
- Filtrado previo en pipelines de anotación: priorizar documentos candidatos para revisión humana en proyectos de etiquetado de corpus japoneses.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,63 GB solo para pesos (315M × 2 bytes), más overhead de activaciones y batch; en la práctica, 1-2 GB para batches pequeños.
- VRAM estimada en int8: alrededor de 0,32 GB para pesos; en int4, unos 0,16 GB, aunque no se confirman cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); también cabe en GPUs de datacenter (A100, H100) pero no las requiere.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM; también puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), Text Embeddings Inference (TEI) si se adapta la arquitectura, ONNX Runtime, o vLLM si se confirma compatibilidad con ModernBERT; llama.cpp/Ollama no están confirmados para este checkpoint.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera un throughput alto en GPU (cientos de pares por segundo en batches grandes), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| llm2026-rr-c098-cross5 | 315M | no disponible | cc-by-sa-4.0 | Hugging Face (27 descargas) |
| cl-nagoya/ruri-v3-reranker-310m (base) | ~310M | no disponible | no disponible en esta ficha | Hugging Face, ampliamente usado |
| BAAI/bge-reranker-v2-m3 | ~568M | 8192 | Apache-2.0 | Hugging Face, muy extendido |
| jinaai/jina-reranker-v2-base-multilingual | ~278M | 1024 | CC BY-NC 4.0 | Hugging Face |

El modelo se posiciona como una variante especializada en japonés del reranker de cl-nagoya, con licencia CC BY-SA 4.0 (más restrictiva para uso comercial que Apache-2.0). Frente a bge-reranker-v2-m3, ofrece menos parámetros y presumiblemente mejor ajuste al japonés, pero carece de la documentación y el soporte multilingüe del modelo de BAAI. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Información pública muy escasa: sin pipeline declarado, sin idiomas especificados, sin benchmarks y con solo 27 descargas, lo que dificulta evaluar su calidad real.
- Licencia cc-by-sa-4.0: permite uso comercial pero obliga a compartir obras derivadas bajo la misma licencia y a atribuir; puede ser incompatible con productos propietarios que no quieran liberar sus modificaciones.
- Riesgo de sesgo: los datos de entrenamiento provienen de Wikipedia japonesa y datasets académicos, lo que puede infrarepresentar dominios especializados o registros coloquiales.
- Riesgo de alucinación: aunque es un reranker y no genera texto, puede asignar puntuaciones altas a documentos irrelevantes si la consulta está fuera de la distribución de entrenamiento.
- Limitaciones de contexto: la longitud máxima de secuencia no está documentada; ModernBERT suele soportar hasta 8192 tokens, pero no se confirma para este checkpoint.
- Enfoque en japonés: no hay evidencia de buen rendimiento en otros idiomas; TyDi QA es la única fuente multilingüe y su peso en el entrenamiento es desconocido.
- Pesos fusionados sin adaptador: no es posible separar el ajuste fino del modelo base, lo que limita la interpretabilidad y la reutilización del adaptador.
- Sin garantías de producción: al no haber benchmarks ni documentación de latencia, se recomienda evaluar en el dominio concreto antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kta-jpn/llm2026-rr-c098-cross5
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- NIILC QA: https://github.com/mynlp/niilc-qa
- cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- TyDi QA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Dataset de competición: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Qwen3.5-0.8B (generador de datos sintéticos): https://huggingface.co/Qwen/Qwen3.5-0.8B
