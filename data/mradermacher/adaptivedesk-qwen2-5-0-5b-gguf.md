# mradermacher/AdaptiveDesk-Qwen2.5-0.5B-GGUF

## Resumen

AdaptiveDesk-Qwen2.5-0.5B-GGUF es una version cuantizada en formato GGUF del modelo AdaptiveDesk-Qwen2.5-0.5B, un ajuste fino con LoRA del modelo Qwen2.5-0.5B orientado a tareas de atencion al cliente. La cuantizacion ha sido realizada por el usuario mradermacher, mientras que el modelo base ajustado pertenece a provanshh. El ajuste se ha llevado a cabo sobre el dataset Bitext-customer-support-llm-chatbot-training-dataset, un corpus en ingles de conversaciones de soporte al cliente.

El modelo esta pensado para su uso en entornos conversacionales de atencion al cliente, con capacidad de ejecucion en hardware muy modesto gracias a su tamano de 0.5B parametros y a la disponibilidad de cuantizaciones desde Q2_K hasta f16. Es relevante para desarrolladores que necesiten desplegar un asistente de soporte ligero en local o en entornos con recursos limitados, aunque su reducido tamano implica limitaciones claras de razonamiento y conocimiento general.

La ficha se centra en la version GGUF distribuida por mradermacher, que ofrece 12 variantes de cuantizacion estaticas (Q2_K a f16) listas para usar con llama.cpp y herramientas compatibles. El modelo conserva la licencia Apache 2.0 del modelo base Qwen2.5-0.5B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-0.5B, ajuste fino con LoRA) |
| Parametros totales | 0.5B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-0.5B mediante LoRA, segun las etiquetas de la model card (`lora`, `fine-tuned`). La arquitectura subyacente es la de Qwen2.5-0.5B, un transformer decoder-only de la familia Qwen2.5. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El entrenamiento se ha realizado sobre el dataset Bitext-customer-support-llm-chatbot-training-dataset, orientado a conversaciones de soporte al cliente en ingles. La model card no proporciona detalles sobre hiperparametros, duracion del entrenamiento ni metricas de evaluacion. La cuantizacion GGUF la ha realizado mradermacher con cuantizaciones estaticas (no se ofrecen cuantizaciones ponderadas/imatrix en el momento de la publicacion).

## Capacidades

- Generacion de texto conversacional en ingles orientada a soporte al cliente.
- Ajuste especifico para dominios de atencion al cliente gracias al dataset Bitext.
- Capacidad de ejecucion en local mediante llama.cpp y herramientas compatibles con GGUF.
- Soporte de cuantizaciones multiples para adaptarse a distintos presupuestos de memoria.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones de soporte basicas gracias a su ajuste especifico sobre el dataset Bitext, adecuado para respuestas frecuentes y clasificacion de consultas.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (0.5 GB) y Q3_K_S (0.4 GB) permiten ejecutar el modelo en CPUs y GPUs de gama baja, ideal para prototipos o entornos edge.
- Clasificacion y enrutamiento de tickets: el modelo puede usarse para etiquetar consultas de clientes por categoria o intencion en pipelines de soporte.
- Generacion de respuestas sugeridas para agentes humanos: integrado en una interfaz de helpdesk, el modelo puede proponer borradores de respuesta que el agente revisa antes de enviar.
- Chatbot de FAQ para sitios web: con una ventana de contexto reducida, el modelo es adecuado para responder preguntas frecuentes en ingles en aplicaciones web ligeras.
- Experimentacion academica y hackathons: por su tamano y licencia Apache 2.0, es util para prototipos rapidos de asistentes conversacionales y para estudiar el efecto del ajuste fino LoRA en modelos pequenos.
- Evaluacion de tecnicas de cuantizacion: las 12 variantes GGUF permiten comparar calidad y rendimiento entre cuantizaciones en un modelo de 0.5B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.4-0.6 GB para cuantizaciones Q2_K a Q8_0; 1.1 GB para f16 (segun los tamanos de archivo publicados).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe en GPUs integradas y en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPUs sin GPU dedicada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base tambien puede cargarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano de 0.5B se espera baja latencia en hardware consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AdaptiveDesk-Qwen2.5-0.5B-GGUF | 0.5B | no disponible | apache-2.0 | GGUF | Ajuste fino para soporte al cliente en ingles |
| Qwen2.5-0.5B base | 0.5B | no disponible en esta ficha | apache-2.0 | safetensors, GGUF | Modelo generalista sin ajuste de dominio |
| provanshh/AdaptiveDesk-Qwen2.5-0.5B | 0.5B | no disponible | apache-2.0 | transformers | Modelo base sin cuantizar del que deriva esta version |
| Otros modelos de 0.5B para soporte | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos |

## Limitaciones y advertencias

- Tamano muy reducido (0.5B): capacidad limitada de razonamiento, conocimiento factual y coherencia en conversaciones largas.
- Entrenado unicamente en ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion elevado en preguntas fuera del dominio de soporte al cliente.
- No se documenta la longitud de contexto; se recomienda validar el comportamiento en conversaciones multi-turno antes de produccion.
- Ajuste fino sobre un dataset especifico (Bitext): puede degradar el rendimiento en tareas generales respecto al Qwen2.5-0.5B original.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del dataset Bitext utilizado en el entrenamiento.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- El recuento de parametros no esta verificado y procede del nombre del modelo.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia de uso en produccion.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/AdaptiveDesk-Qwen2.5-0.5B-GGUF
- Modelo base ajustado: https://huggingface.co/provanshh/AdaptiveDesk-Qwen2.5-0.5B
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#AdaptiveDesk-Qwen2.5-0.5B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
