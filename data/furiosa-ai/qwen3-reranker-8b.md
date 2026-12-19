# furiosa-ai/Qwen3-Reranker-8B

## Resumen

Qwen3-Reranker-8B es un modelo de reranking de 8.188.548.096 parametros construido sobre el backbone transformer denso de Qwen3. Dado un par consulta-documento, produce una puntuacion de relevancia que se emplea para reordenar los resultados de una primera fase de recuperacion, un componente habitual en pipelines de RAG y busqueda. El modelo original lo desarrolla Qwen (Alibaba), y esta ficha corresponde a la publicacion de FuriosaAI, que distribuye los pesos junto con un Furiosa Executable Bundle (FXB) para ejecucion en su acelerador RNGD mediante la libreria Furiosa-LLM.

La relevancia de esta variante es de despliegue: mantiene el modelo en precision nativa BF16 sin cuantizacion y lo empaqueta para un hardware especifico, con estrategia de paralelismo tensorial de 8 PEs que se mapea a una unica tarjeta RNGD. El repositorio ocupa 32,7 GB y se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer denso) |
| Parametros totales | 8.188.548.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card indica que se ejecuta en BF16 nativo, sin cuantizacion) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria furiosa-llm, incluye Furiosa Executable Bundle) |

## Arquitectura y entrenamiento

El modelo emplea un backbone transformer denso de la familia Qwen3, con 8.188.548.096 parametros. La tarea es de clasificacion de texto: recibe pares de consulta y documento y devuelve una puntuacion de relevancia. La model card de esta variante no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde a la model card del modelo base Qwen/Qwen3-Reranker-8B, que aqui no se reproduce.

La innovacion tecnica de esta publicacion es de infraestructura, no de arquitectura: FuriosaAI empaqueta los pesos como Furiosa Executable Bundle (FXB) para su acelerador RNGD y aplica paralelismo tensorial de 8 PEs, que ocupa una sola tarjeta RNGD (8 PEs por tarjeta). El modelo se sirve en BF16 nativo, sin cuantizacion.

## Capacidades

- Reranking de documentos: puntua pares consulta-documento y reordena los candidatos por relevancia.
- Endpoint `/v1/rerank` compatible con la API de Cohere y Jina (tambien usada por vLLM), con soporte de `top_n`.
- Endpoint `/v1/score` para puntuar pares consulta-documento directamente sin reordenar.
- API Python offline mediante el constructor `LLM` de Furiosa-LLM y el metodo `score`.
- Servidor compatible con OpenAI para despliegue online (`furiosa-llm serve`).
- Entrada y salida: texto (pares consulta-documento) y puntuacion de relevancia.
- Capacidades multilingues: solo ingles segun los metadatos del modelo.
- No se documentan capacidades de generacion, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso: el modelo esta especializado en puntuacion de relevancia.

## Casos de uso

- Segunda fase de RAG: tras la recuperacion inicial con un retriever vectorial o BM25, el modelo reordena los documentos candidatos por relevancia antes de pasarlos al modelo generador. Es adecuado porque su salida es una puntuacion calibrada por par consulta-documento.
- Busqueda empresarial: reordenar resultados de un buscador interno para mejorar la precision en los primeros puestos, usando el endpoint `/v1/rerank` con `top_n` para limitar el numero de documentos devueltos.
- Filtrado de contexto para agentes: seleccionar los fragmentos mas relevantes de una base documental antes de construir el prompt de un modelo de generacion, reduciendo el ruido en el contexto.
- Puntuacion de pares sin reordenar: usar `/v1/score` o `llm.score` para asignar relevancia a pares consulta-documento en tareas de evaluacion, deduplicacion o clasificacion de candidatos.
- Despliegue en hardware FuriosaAI RNGD: entornos que ya operan aceleradores RNGD pueden servir el modelo con un FXB y paralelismo de 8 PEs en una tarjeta, sin cuantizacion adicional.
- Integracion en pipelines de recuperacion con API compatible con Cohere/Jina: clientes que ya consumen esa interfaz pueden apuntar al endpoint `/v1/rerank` del servidor Furiosa-LLM sin reescribir su logica de cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. El repositorio ocupa 32,7 GB y el modelo se ejecuta en BF16 nativo sin cuantizacion, por lo que el peso de los parametros en BF16 ronda los 16,4 GB (8.188.548.096 parametros x 2 bytes).
- GPU recomendadas: el hardware soportado explicitamente es FuriosaAI RNGD, con paralelismo tensorial de 8 PEs que ocupa una sola tarjeta RNGD.
- Cabe en GPU consumer: no disponible. La model card no documenta ejecucion en GPU consumer; indica que el modelo tambien funciona en otros frameworks (Sentence Transformers, vLLM y Transformers), pero sin detallar requisitos de memoria.
- Opciones de despliegue: Furiosa-LLM (`furiosa-llm serve` con endpoints `/v1/rerank` y `/v1/score`, o API Python `LLM`); segun la model card, tambien Sentence Transformers, vLLM y Transformers mediante el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| furiosa-ai/Qwen3-Reranker-8B | 8.188.548.096 | no disponible | apache-2.0 | FuriosaAI RNGD (FXB) | Variante empaquetada para Furiosa-LLM, BF16 nativo |
| Qwen/Qwen3-Reranker-8B | 8.188.548.096 | no disponible | apache-2.0 | Generico (Sentence Transformers, vLLM, Transformers) | Modelo base upstream del anterior |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros rerankers en la informacion proporcionada |

## Limitaciones y advertencias

- Idiomas: los metadatos indican solo ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto: no disponible, lo que impide valorar el truncado de documentos largos en pipelines reales.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la puntuacion de relevancia puede ser imprecisa en dominios especializados; no hay benchmarks publicados que lo cuantifiquen.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia: Apache 2.0, sin restricciones conocidas para uso comercial.
- Dependencia de hardware: el FXB incluido esta orientado a FuriosaAI RNGD; para otros entornos hay que acudir al modelo base upstream y a sus requisitos.
- Caveat de produccion: la model card no proporciona latencias, throughput ni limites de longitud de entrada, por lo que conviene medirlos antes de desplegar.
- El repositorio no incluye datos de entrenamiento ni evaluacion; cualquier afirmacion sobre calidad debe validarse contra el modelo base Qwen/Qwen3-Reranker-8B.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/furiosa-ai/Qwen3-Reranker-8B
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3-Reranker-8B
- FuriosaAI: https://furiosa.ai
- Documentacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Furiosa-LLM Server (`furiosa-llm serve`): https://developer.furiosa.ai/latest/en/furiosa_llm/furiosa-llm-serve.html
- Instalacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
