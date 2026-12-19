# furiosa-ai/Qwen3-Reranker-0.6B

## Resumen

Qwen3-Reranker-0.6B es un modelo de reranking de 0,6 mil millones de parámetros construido sobre el backbone transformer denso de Qwen3. Dado un par consulta-documento, produce una puntuación de relevancia que se emplea para reordenar los resultados de una primera fase de recuperación, lo que lo convierte en la segunda etapa habitual de pipelines de RAG y búsqueda. El modelo original lo desarrolla el equipo Qwen (Alibaba), y esta ficha corresponde al repositorio de FuriosaAI, que empaqueta los pesos junto con un Furiosa Executable Bundle (FXB) para ejecutarlo en el acelerador FuriosaAI RNGD mediante Furiosa-LLM.

La relevancia de esta variante es de despliegue: mantiene el uso previsto del modelo upstream, pero añade un formato compilado específico para hardware RNGD con paralelismo tensorial de 8 PEs, que se mapea en una única tarjeta. El modelo se distribuye en precisión nativa BF16 sin cuantización, con licencia Apache 2.0 y etiquetado para inglés. El repositorio acumula 670 descargas y un tamaño de 2,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 densa (transformer) |
| Parametros totales | 595.776.512 (~0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se ejecuta en BF16 nativo) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio) y Furiosa Executable Bundle (FXB) para RNGD |

## Arquitectura y entrenamiento

El modelo emplea el backbone transformer denso de Qwen3 y se especializa en una tarea de clasificación de texto: puntuar la relevancia de un documento respecto a una consulta. La salida no es texto generativo, sino una puntuación de relevancia por par consulta-documento, expuesta a través de endpoints `/v1/rerank` y `/v1/score` compatibles con la API de Cohere/Jina y con vLLM. En RNGD se ejecuta con tensor-parallel de tamaño 8 PEs (una tarjeta) y en BF16 sin cuantización.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá del empaquetado FXB para Furiosa-LLM. El modelo es un fine-tune del upstream Qwen/Qwen3-Reranker-0.6B, orientado a ejecución en hardware FuriosaAI.

## Capacidades

- Reranking de documentos: reordena una lista de candidatos según su relevancia para una consulta, devolviendo `relevance_score` por documento.
- Puntuación directa de pares consulta-documento mediante el endpoint `/v1/score`.
- Integración como segunda etapa de pipelines de RAG y búsqueda (recuperación densa o léxica seguida de reranking).
- Filtrado por `top_n` para conservar solo los documentos más relevantes.
- Servidor compatible con OpenAI vía `furiosa-llm serve` y uso offline mediante la API Python `LLM`.
- Soporte de inglés como único idioma declarado.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling ni visión: la tarea es exclusivamente de clasificación/puntuación de relevancia.

## Casos de uso

- Reranking en pipelines de RAG: tras una primera recuperación con un modelo de embeddings, el reranker reordena los fragmentos candidatos antes de pasarlos al LLM generador, mejorando la precisión de las respuestas con un coste de 0,6B parámetros.
- Búsqueda semántica en producción: se integra como etapa de refinamiento en un motor de búsqueda para reordenar resultados de una consulta recuperada por BM25 o vectores, usando el endpoint `/v1/rerank`.
- Atención al cliente basada en base de conocimiento: se puntúan artículos candidatos frente a la pregunta del usuario para seleccionar los más relevantes antes de componer la respuesta.
- Filtrado de contexto para agentes: antes de inyectar documentos en la ventana de contexto de un agente, el reranker descarta los irrelevantes y reduce el consumo de tokens.
- Evaluación de calidad de recuperación: el endpoint `/v1/score` permite obtener puntuaciones de relevancia para construir conjuntos de evaluación o calibrar umbrales de recuperación.
- Despliegue en hardware FuriosaAI RNGD: el FXB permite ejecutar el reranker en una única tarjeta RNGD con Furiosa-LLM, sin necesidad de cuantización ni de GPUs convencionales.
- Reordenación de resultados en motores de recomendación de contenido textual: se puntúan títulos o descripciones frente a una consulta o perfil de interés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo tiene ~0,6B parámetros; en BF16 (2 bytes por parámetro) los pesos ocupan aproximadamente 1,2 GB, más overhead de activaciones y KV cache. El repositorio completo ocupa 2,2 GB.
- GPU recomendadas: no se especifican GPUs concretas en la información disponible; el destino principal es el acelerador FuriosaAI RNGD (una tarjeta, tensor-parallel de 8 PEs).
- Compatibilidad con GPU de consumo: no confirmada explícitamente en la información proporcionada; el modelo upstream se ejecuta en Sentence Transformers, vLLM y Transformers, lo que sugiere que un modelo de 0,6B en BF16 cabría en GPUs de consumo con suficiente memoria, pero no se aportan cifras verificadas.
- Opciones de despliegue: Furiosa-LLM (`furiosa-llm serve` con endpoints `/v1/rerank` y `/v1/score`, o API Python `LLM`); el modelo upstream soporta además Sentence Transformers, vLLM y Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| furiosa-ai/Qwen3-Reranker-0.6B | ~0,6B | no disponible | apache-2.0 | Hugging Face (repo FuriosaAI) |
| Qwen/Qwen3-Reranker-0.6B | ~0,6B | no disponible | apache-2.0 | Hugging Face (upstream) |
| Otros rerankers de la familia Qwen3-Reranker | no disponible | no disponible | no disponible | no disponible |

La diferencia principal frente al upstream Qwen/Qwen3-Reranker-0.6B es el empaquetado FXB y la integración con Furiosa-LLM y RNGD; el uso previsto y la licencia son los mismos. No se dispone de datos de rendimiento comparado entre ambos.

## Limitaciones y advertencias

- Idioma: solo se declara inglés (`en`); el rendimiento en castellano u otros idiomas no está garantizado.
- Tarea restringida: es un modelo de reranking/puntuación, no un generador; no debe usarse para generar respuestas ni para razonamiento multi-paso.
- Longitud de contexto: no disponible en la información proporcionada, por lo que no se puede garantizar el manejo de documentos largos.
- Riesgo de alucinación: al no generar texto, el riesgo se traslada a la puntuación; un score mal calibrado puede priorizar documentos irrelevantes.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución.
- Dependencia de hardware: la variante FXB está pensada para FuriosaAI RNGD; para otros entornos debe usarse el modelo upstream con Sentence Transformers, vLLM o Transformers.
- Sin cuantización: se ejecuta en BF16 nativo; no se ofrecen variantes cuantizadas en este repositorio.
- Sesgos: no se documentan sesgos conocidos en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/furiosa-ai/Qwen3-Reranker-0.6B
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Documentación Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Furiosa-LLM Server: https://developer.furiosa.ai/latest/en/furiosa_llm/furiosa-llm-serve.html
- Instalación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- FuriosaAI: https://furiosa.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
