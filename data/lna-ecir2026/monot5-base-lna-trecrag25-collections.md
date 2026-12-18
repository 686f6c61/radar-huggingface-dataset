# lna-ecir2026/monot5-base.lna-trecrag25-collections

## Resumen

`lna-ecir2026/monot5-base.lna-trecrag25-collections` es una coleccion de clasificadores de nuggets (afirmaciones atomicas de evaluacion) construida sobre el modelo base `castorini/monot5-base-msmarco-10k`, un T5-base afinado para reranking. La desarrolla el equipo `lna-ecir2026` en el contexto de ECIR 2026 y su proposito es evaluar respuestas generadas por sistemas RAG: dado un nugget y la respuesta completa de una ejecucion RAG, el modelo devuelve la probabilidad de que la respuesta soporte dicho nugget.

El repositorio no contiene un unico modelo, sino una jerarquia de tres niveles: un modelo de nivel de dataset (D) afinado sobre todo el conjunto, 56 modelos de nivel de tema (DT) obtenidos afinando D sobre cada tema de TREC RAG 2024, y 779 adaptadores LoRA de nivel de nugget (DTN) montados sobre el modelo DT de su tema. La relevancia actual reside en que ofrece una alternativa open source y ligera (T5-base, ~220M de parametros) a los jueces LLM para evaluacion automatica de sistemas RAG, con licencia Apache 2.0 y sin dependencias de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder transformer), base |
| Parametros totales | ~220M (T5-base; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado explicito en la entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (backbone por tema) y safetensors LoRA (adaptadores por nugget) |

## Arquitectura y entrenamiento

El modelo parte de `castorini/monot5-base-msmarco-10k`, un MonoT5-base (T5-base adaptado como reranker de pasajes con salida binaria `true`/`false`). Sobre esa base se realiza un fine-tuning completo a nivel de dataset (etapa D), seguido de un fine-tuning completo adicional por tema (etapa DT, 56 temas de TREC RAG 2024) y, finalmente, un adaptador LoRA especifico por nugget (etapa DTN, 779 nuggets) que se aplica sobre el backbone DT de su tema. La entrada se construye con el formato `Query: {nugget} Document: {answer} Relevant:</s>`, truncando el cuerpo a 512 tokens y preservando siempre la cola ` Relevant:</s>`. La puntuacion es P(`true`) calculada como softmax sobre los logits de `▁false` y `▁true` en el primer paso del decoder.

En la variante `ragtime`, el lado del nugget se enriquece con respuestas de referencia en el formato `{nugget} (Reference answers) {a1}; {a2}`; en la variante `rag` se usa solo el enunciado del nugget. La etiqueta positiva (1) corresponde a asignacion `support`; `partial_support` y `not_support` se etiquetan como 0. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificacion binaria de soporte: dado un par (nugget, respuesta RAG), devuelve la probabilidad de que la respuesta soporte el nugget.
- Evaluacion de sistemas RAG a nivel de afirmacion atomica (nugget-level) y a nivel de tema (topic-level).
- Modo con respuestas de referencia (`ragtime`) y modo sin ellas (`rag`).
- Adaptacion especifica por tema y por nugget mediante fine-tuning completo y LoRA, respectivamente.
- Salida calibrada interpretable con umbral 0.5 para etiqueta binaria.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Evaluacion automatica de pipelines RAG: integrar el modelo como juez de cobertura de nuggets en un harness de evaluacion, sustituyendo a jueces LLM propietarios por un T5-base de ~220M con licencia Apache 2.0 y ejecutable en CPU.
- Monitorizacion de calidad en produccion: puntuar respuestas de un asistente RAG frente a nuggets predefinidos por tema para detectar regresiones tras cambios en el retriever o en el generador.
- Seleccion de respuestas (best-of-N): usar las probabilidades del modelo para ordenar varias respuestas candidatas de un mismo sistema RAG y elegir la que cubre mas nuggets.
- Investigacion en recuperacion y generacion: reproducir y extender los experimentos de TREC RAG 2024 con los 56 modelos DT y 779 adaptadores DTN ya entrenados.
- Construccion de datasets de evaluacion: emplear las puntuaciones como senal debil para filtrar o anotar pares (nugget, respuesta) antes de revision humana.
- Despliegue en entornos con restricciones de recursos: al ser T5-base, puede ejecutarse en CPU o en GPU consumer para evaluaciones por lotes de miles de pares sin coste de API.
- Auditoria de cobertura tematica: agregar las puntuaciones DTN por tema para obtener un desglose de que afirmaciones cubre y cuales omite un sistema RAG.

## Benchmarks y rendimiento

Evaluacion en el split de test (25% de ejecuciones reservadas, umbral 0.5, n = 8.532 pares). La model card solo muestra la fila de la etapa D de forma completa; las filas DT y DTN aparecen truncadas en la informacion disponible.

| Etapa | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|
| D | 0.909 | 0.877 | 0.893 | no disponible (truncado) |
| DT | no disponible | no disponible | no disponible | no disponible |
| DTN | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1 GB en fp32 para el backbone T5-base (~220M de parametros); menos de 1 GB en fp16/bf16. Los adaptadores LoRA anaden una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU con >= 2 GB de VRAM; funciona tambien en CPU para evaluacion por lotes.
- Cabe en GPU consumer: si, en cualquier RTX o GTX moderna, e incluso en portatiles con GPU integrada.
- Opciones de despliegue: `transformers` + `peft` + `huggingface_hub` (unico stack documentado por el autor); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y al ser un encoder-decoder T5 con subcarpetas y adaptadores LoRA el soporte en esos motores no esta garantizado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota sobre el repositorio: el tamano del repo es de 70,2 GB porque contiene 56 backbones DT completos y 779 adaptadores LoRA; conviene descargar solo las subcarpetas necesarias con `hf_hub_download` o `snapshot_download` con patrones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| monot5-base.lna-trecrag25-collections | ~220M (T5-base) | 512 tokens | Clasificacion de nuggets para evaluacion RAG | Apache 2.0 | Hugging Face |
| castorini/monot5-base-msmarco-10k | ~220M (T5-base) | 512 tokens | Reranking de pasajes | Apache 2.0 | Hugging Face |
| lna-ecir2026/monot5-base.lna-trecrag25-D | ~220M (T5-base) | 512 tokens | Clasificacion de nuggets a nivel de dataset | Apache 2.0 | Hugging Face |
| Jueces LLM genericos (p. ej. familias Llama, Qwen) | >= 7B tipicamente | >= 8k tokens | Evaluacion de respuestas RAG | variable | Hugging Face / APIs |

El modelo se diferencia de los jueces LLM genericos por su tamano dos ordenes de magnitud menor, su coste de inferencia muy reducido y su especializacion en la tarea concreta de soporte de nuggets en TREC RAG 2024, a costa de un contexto de solo 512 tokens y de estar limitado al ingles. Frente a su modelo base MonoT5, anade la jerarquia de adaptacion por tema y por nugget que permite evaluaciones mas finas.

## Limitaciones y advertencias

- Ventana de contexto de 512 tokens: las respuestas RAG largas se truncan, lo que puede perder evidencia relevante situada al final del documento.
- Solo ingles: no hay soporte declarado para otros idiomas.
- Etiquetado binario agresivo: `partial_support` se trata como 0, por lo que el modelo no distingue entre soporte parcial y ausencia de soporte.
- Riesgo de sobreajuste por tema y por nugget: los modelos DT y DTN estan afinados sobre temas y nuggets concretos de TREC RAG 2024 y no se garantiza su generalizacion a otros dominios o colecciones.
- Dependencia de la correspondencia exacta tema/nugget: para puntuar un nugget hay que cargar el backbone DT de su tema y, si se usa DTN, el adaptador LoRA del nugget; un nugget fuera del catalogo de 779 no tiene adaptador.
- Riesgo de alucinacion no aplica en sentido generativo (la salida se reduce a una probabilidad binaria), pero si existe riesgo de calibracion deficiente fuera de la distribucion de entrenamiento.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, siempre que se conserve el aviso de licencia.
- Repositorio de 70,2 GB: la descarga completa es costosa; en produccion conviene descargar solo las subcarpetas requeridas.
- La evaluacion publicada solo muestra la fila D de forma completa; el rendimiento de las etapas DT y DTN no esta disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lna-ecir2026/monot5-base.lna-trecrag25-collections
- Modelo de nivel de dataset (D): https://huggingface.co/lna-ecir2026/monot5-base.lna-trecrag25-D
- Coleccion LNA: https://huggingface.co/collections/lna-ecir2026/lna-6aff27c627a3d3478f245a88
- Modelo base: https://huggingface.co/castorini/monot5-base-msmarco-10k
- Repositorio del autor: https://huggingface.co/lna-ecir2026
