# DeepLethe/MAG-4B

## Resumen

MAG-4B (Model as RAG) es un modelo de recuperación de evidencia para preguntas multi-salto desarrollado por DeepLethe, construido sobre el modelo base Qwen/Qwen3.5-4B. Su propuesta principal es integrar en un único conjunto de pesos todo el pipeline de RAG: recuperación de primera etapa, reranking y un agente de búsqueda multi-turno, eliminando la necesidad de un modelo de embeddings y un reranker separados.

La arquitectura aprovecha tres profundidades de lectura del mismo transformer: las capas 1-4 producen representaciones para late interaction (MaxSim) sobre los primeros 128 dimensiones, las capas 1-12 ofrecen una salida temprana para reranking con un logit sí/no, y las 32 capas completas gestionan el agente de búsqueda, la reparación de saltos faltantes y la selección final. Todo el pipeline se ejecuta en un único motor vLLM sobre una GPU de 24 GB.

Con 4.659.865.088 parámetros, licencia Apache-2.0 y entrenamiento exclusivamente en inglés sobre MuSiQue, 2WikiMultihopQA y HotpotQA, MAG-4B es relevante porque demuestra una alternativa compacta y desplegable a los pipelines RAG multi-componente tradicionales, simplificando la infraestructura y reduciendo la latencia global.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptador LoRA fusionado y salidas tempranas en capas 4 y 12 |
| Parametros totales | 4.659.865.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, tamaño del repo 9,3 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

MAG-4B parte de Qwen/Qwen3.5-4B y le aplica un adaptador LoRA de rango 64 sobre las capas de atención completa y todas las capas feed-forward, que posteriormente se fusiona en los pesos publicados. El modelo explota tres profundidades de lectura del mismo backbone: las capas 1-4 generan estados para late interaction (MaxSim) sobre los primeros 128 dimensiones, fusionados con BM25 para la recuperación de primera etapa sin cabeza adicional; las capas 1-12 proporcionan una salida temprana que puntúa cada candidato con un logit binario sí/no para el reranking; y las 32 capas completas ejecutan el agente de búsqueda multi-turno, el rescoring a profundidad completa, el ranking de la pool, la reparación de saltos faltantes y la selección final.

El entrenamiento se realizó en tres etapas desde un adaptador nuevo, cada una a un número fijo de pasos sin selección de checkpoint: 4.000 pasos sobre pares de relevancia, estados de selección, ejemplos de reparación y trayectorias de búsqueda; 1.200 pasos añadiendo el conjunto actual de trayectorias; y 1.200 pasos conjuntos que incorporan la salida temprana de la capa 12 y la recuperación de primera etapa. Los datos provienen de los splits de entrenamiento de MuSiQue (CC BY 4.0), 2WikiMultihopQA (Apache-2.0) y HotpotQA (CC BY-SA 4.0). Las trayectorias de búsqueda se generaron sobre preguntas de entrenamiento con un agente anterior y solo se conservaron las que recuperaron todos los pasajes gold. No se usaron preguntas de evaluación ni de desarrollo para el entrenamiento, aunque algunos pasajes gold de los conjuntos de evaluación aparecen en entrenamiento como pasajes de otras preguntas.

## Capacidades

- Recuperación de evidencia para preguntas multi-salto: devuelve pasajes rankeados que un lector posterior (persona o LLM) necesita para responder.
- Recuperación de primera etapa mediante late interaction (MaxSim) sobre estados de la capa 4, fusionada con BM25.
- Reranking mediante salida temprana en la capa 12 con un logit sí/no por candidato.
- Agente de búsqueda multi-turno con razonamiento multi-paso a profundidad completa (32 capas).
- Reparación de saltos faltantes en cadenas de razonamiento multi-hop.
- Ranking de pool y selección final de evidencia.
- No escribe la respuesta final: el uso previsto es exclusivamente el ranking de evidencia.
- Soporte de tool calling y function calling: no disponible explícitamente en la información.
- Capacidades multilingües: solo inglés; otros idiomas no han sido probados.
- Capacidades de visión o audio: no disponibles (pese al tag image-text-to-text del Hub, la model card no describe entrada de imagen).

## Casos de uso

- Sistemas de question answering multi-salto sobre Wikipedia o corpus documentales: dado un conjunto de documentos, MAG-4B devuelve los pasajes relevantes ordenados que un LLM lector utiliza para construir la respuesta final, evitando mantener un pipeline separado de embeddings + reranker.
- Asistentes de investigación documental: para preguntas que requieren encadenar hechos de varios artículos (por ejemplo, comparar entidades a través de múltiples documentos), el agente de búsqueda multi-turno y la reparación de saltos faltantes permiten recuperar la cadena completa de evidencia en una sola llamada al motor.
- Despliegue en infraestructura de gama media: al ejecutarse todo el pipeline en un único motor vLLM sobre una GPU de 24 GB, encaja en servidores con una sola RTX 4090 o A10, reduciendo el coste operativo frente a soluciones con múltiples modelos.
- Pipelines RAG con presupuesto de latencia ajustado: al eliminar la orquestación entre modelo de embeddings, reranker y agente, se reduce el número de saltos de red y la latencia total de la etapa de recuperación.
- Evaluación y benchmarking de recuperación: los tres puntos de lectura (capa 4, capa 12 y profundidad completa) permiten analizar por separado la calidad de la primera etapa, del reranking y del agente, útil para investigación sobre arquitecturas RAG unificadas.
- Herramientas de búsqueda aumentada para agentes LLM: el modelo puede actuar como componente de recuperación dentro de un agente mayor, proporcionando evidencia rankeada y cadenas de relación completas para que el agente planificador decida la respuesta.
- Filtrado y priorización de candidatos en motores de búsqueda internos: la fusión de late interaction con BM25 y el reranking temprano permiten reordenar resultados de un índice aproximado antes de pasarlos a un lector.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 24 GB para el pipeline completo (según la model card, todo el pipeline corre en una GPU CUDA de unos 24 GB). El tamaño del repo (9,3 GB en safetensors) sugiere que en cuantización de 16 bits los pesos ocupan del orden de 9-10 GB, pero la model card no detalla requisitos por cuantización.
- GPU recomendadas: el pipeline completo está pensado para GPUs de 24 GB (por ejemplo, RTX 4090, A10, L4 con 24 GB); no se especifican GPUs de gama superior (A100, H100) en la información disponible.
- Cabe en consumer GPU: sí, en GPUs de 24 GB como la RTX 4090, según la model card.
- Opciones de despliegue: vLLM (motor principal, con plugin para las salidas de capa 4 y capa 12 desde el repositorio de código); el modelo es compatible con transformers y con endpoints del Hub. Otros motores (llama.cpp, Ollama, TGI) no se mencionan.
- Latencia y throughput estimados: no disponibles.
- A millones de pasajes, los vectores por token se mantienen en memoria host detrás de un índice aproximado (ver repositorio de código).

## Comparativa con modelos similares

No se dispone de resultados de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, MAG-4B se diferencia de pipelines RAG convencionales (modelo de embeddings + reranker + agente) por unificar las tres funciones en un único modelo de 4,66 mil millones de parámetros con licencia Apache-2.0. No se han encontrado en la información disponible modelos comparables directos con la misma arquitectura de triple profundidad de lectura.

## Limitaciones y advertencias

- Solo inglés; entrenado sobre preguntas multi-salto basadas en Wikipedia. Otros idiomas no han sido probados.
- El agente de búsqueda a veces se detiene un salto antes o escribe una cadena de relación incompleta, lo que constituye la principal fuente de error restante según el autor.
- Riesgo de alucinación: el modelo no genera la respuesta final, pero puede devolver evidencia incompleta o mal ordenada si la cadena de razonamiento falla.
- Restricciones de licencia: Apache-2.0, uso comercial permitido; los datasets de entrenamiento tienen licencias propias (MuSiQue CC BY 4.0, 2WikiMultihopQA Apache-2.0, HotpotQA CC BY-SA 4.0), lo que puede imponer obligaciones de atribución o share-alike sobre datos derivados.
- Algunos pasajes gold de los conjuntos de evaluación aparecen en entrenamiento como pasajes de otras preguntas, lo que puede inflar ligeramente las métricas de evaluación.
- El pipeline completo requiere una GPU CUDA de unos 24 GB; a millones de pasajes, los vectores por token se almacenan en memoria host detrás de un índice aproximado, con el coste de memoria y latencia asociado.
- El modelo está pensado para ranking de evidencia, no para generación de respuestas finales; usarlo como generador directo no es su uso previsto.
- Longitud de contexto no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/DeepLethe/MAG-4B
- Repositorio de código, paquete de serving y API HTTP: https://github.com/deeplethe/mag
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper: "The RAG Pipeline Inside One Model" (próximamente, sin enlace disponible)
- Datasets: MuSiQue (CC BY 4.0), 2WikiMultihopQA (Apache-2.0), HotpotQA (CC BY-SA 4.0)
