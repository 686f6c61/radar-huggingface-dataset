# aideven/e2e-docs-qwen3-8b-grpo

## Resumen

`aideven/e2e-docs-qwen3-8b-grpo` es un ajuste fino de Qwen3-8B desarrollado por aideven para actuar como asistente de documentacion de E2E Cloud (plataformas MyAccount y TIR y sus API). Deriva del modelo SFT `aideven/e2e-docs-qwen3-8b` y se ha entrenado con GRPO, una tecnica de aprendizaje por refuerzo, para responder preguntas utilizando exclusivamente extractos de documentacion recuperados mediante RAG.

El modelo resuelve un problema concreto: que un asistente tecnico responda sobre detalles especificos (etiquetas de interfaz, pasos, parametros, endpoints y limites) sin inventar informacion. Con 8.190.735.360 parametros y pesos en bf16 (16,4 GB), la arquitectura es transformer densa Qwen3, sin mezcla de expertos. El checkpoint publicado corresponde al paso 200 de entrenamiento, seleccionado tras evaluar los pasos 100, 150 y 200.

Es relevante porque demuestra el uso de RL con reward de juez LLM para mejorar tareas de generacion aumentada por recuperacion, incluyendo el comportamiento de abstenerse cuando los extractos no cubren la pregunta: el porcentaje de respuestas puntuadas con 1 baja del 3,0% en el modelo SFT al 0,3% en este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa Qwen3 (modelo base Qwen3-8B, sin MoE) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No especificada en la model card; en vLLM se recomienda `--max-model-len 16384` y permite al menos 8k tokens. En entrenamiento los prompts llegaban a 7.168 tokens |
| Tipos de cuantizacion | bf16 (checkpoint publicado, 16,4 GB). No se indican otros formatos |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; compatible con vLLM y text-generation-inference) |

## Arquitectura y entrenamiento

El modelo es un Qwen3-8B denso con pesos en bf16, entrenado en dos fases. La fase 1 fue un SFT de parametros completos sobre 6.927 pares pregunta-respuesta sinteticos del dataset `aideven/e2e-cloud-docs-qa`. La fase 2 aplico GRPO sobre esos mismos 6.927 prompts construidos como los generaria un servidor RAG real: recuperacion, reranking y seleccion de las 4 secciones mejor puntuadas. En el 93% de los prompts la seccion fuente de la pregunta estaba en los extractos; en un 10% (727 prompts) se eliminaron todas las secciones de la pagina fuente para que la respuesta correcta fuera declarar que la documentacion no cubre la pregunta.

La recompensa combino tres componentes con pesos 1,0 / 0,5 / 0,2: (1) un juez (DeepSeek V4.1 Flash en E2E Token Factory, BlazeInfer) que puntua la respuesta de 1 a 5 frente a la respuesta de referencia, con recompensa binaria 1/0 en los prompts de abstitucion; (2) grounding, medido como la proporcion de detalles especificos de la respuesta (etiquetas en negrita, fragmentos en codigo, URL) que aparecen en los extractos; y (3) longitud, con penalizacion descendente tras superar max(600 caracteres, 2,5 veces la referencia).

El entrenamiento utilizo TRL 0.24 `GRPOTrainer` con perdida DAPO, sin penalizacion KL (`beta=0`) y generacion vLLM colocada, sobre 8 GPU NVIDIA B200 con FSDP2. El lote por paso fue de 16 preguntas x 8 respuestas muestreadas = 128 completaciones, con learning rate 1e-6 constante, 10 pasos de warmup, muestreo a temperatura 0,9 y hasta 640 tokens nuevos. Se ejecutaron 200 pasos en unas 2 horas y se detuvo la ejecucion hacia el paso 219, cuando la entropia de muestreo cayo de 0,36 a 0,07.

La ventana de contexto secciones en inferencia se alinea con el formatode prompt fijado en entrenamiento: instrucciones en el system prompt y los extractos numerados antes de la pregunta. La recuperacion de referencia usa Qwen3-Embedding-8B sobre los 30 candidatos mejores y Qwen3-Reranker-8B, aunque la model card indica que cualquier retriever es valido.

## Capacidades

- Generacion de texto conversacional orientada a documentacion tecnica de E2E Cloud (MyAccount, TIR y sus API).
- Respuesta condicionada a extractos recuperados (RAG), con formato estructurado: pasos numerados para procedimientos, negrita para etiquetas de interfaz y backticks para parametros, valores y endpoints.
- Abstitucion fiable: cuando los extractos no cubren la pregunta, el modelo indica que la documentacion proporcionada no lo trata en lugar de suponer.
- Grounding reforzado explicitamente durante el RL, lo que reduce detalles inventados fuera de los extractos.
- Soporte de chat multi-turno mediante plantilla de mensajes (system + user); la plantilla incluida desactiva el modo de razonamiento por defecto.
- Endpoint compatible con OpenAI a traves de vLLM (`/v1/chat/completions`).
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Capacidad multilingue limitada al ingles segun el campo `language` de la model card.

## Casos de uso

- Soporte tecnico de primer nivel para clientes de E2E Cloud: el modelo responde preguntas sobre MyAccount y TIR usando solo los extractos recuperados de la documentacion, con pasos numerados y parametros en codigo, y se abstiene cuando la documentacion no contiene la respuesta.
- Asistente en la consola web o en un portal de ayuda: una interfaz de chat que inyecta las secciones relevantes recuperadas por Qwen3-Embedding-8B y Qwen3-Reranker-8B en cada peticion y muestra la respuesta con referencias de URL.
- Automatizacion de respuestas a tickets de soporte: el modelo puede redactar borradores de respuesta para un agente humano, indicando explicitamente cuando falta documentacion para contestar.
- Generacion de guias paso a paso: procedimientos de creacion de notebooks, nodos o configuracion de API con etiquetas de interfaz destacadas y comandos en backticks.
- Validacion de calidad de documentacion: al detectar preguntas frecuentes en las que el modelo se abstiene por no encontrar respuesta en los extractos, se identifican huecos de cobertura en la documentacion.
- Evaluacion interna de pipelines RAG: el checkpoint sirve como referencia para medir si un cambio de retriever o reranker mejora la calidad de respuesta, dado que el modelo fue optimizado con la misma distribucion de prompts que genera el servidor RAG.
- Base para ajustes similares en otros dominios: la receta de GRPO con reward de juez LLM, grounding y longitud es reutilizable para otros corpus de documentacion.

## Benchmarks y rendimiento

Evaluacion sobre 300 preguntas reservadas, no vistas en SFT ni GRPO, con el mismo pipeline de recuperacion a temperatura 0. Juez: GPT OSS 120B (externo al entrenamiento), escala 1-5.

| Modelo (mismo pipeline RAG) | Media (1-5) | Puntuadas 4-5 | Puntuadas 1 |
|---|---|---|---|
| SFT + RAG + reranker | 4,05 | 72,3% | 3,0% |
| Este modelo + RAG + reranker | 4,44 | 83,7% | 0,3% |

La model card indica ademas que las puntuaciones provienen de GPT OSS 120B y de un segundo juez sobre E2E Token, aunque el texto disponible se interrumpe antes de completar esa seccion. No se publican resultados estandar de benchmarks como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,4 GB de pesos en bf16; con KV cache para ventanas de 8k-16k tokens y el margen habitual de vLLM, se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: NVIDIA B200 (usadas para entrenar), H100 o A100 de 40/80 GB para produccion con concurrencia. En la model card se menciona el uso de `VLLM_ATTENTION_BACKEND=TRITON_ATTN` en GPUs Blackwell (B200/GB200) con vLLM 0.11, porque el backend FlashInfer por defecto fallaba bajo carga concurrente en sus pruebas.
- Cab en GPU consumer: si, en GPUs con 24 GB o mas (por ejemplo RTX 4090/3090) en bf16, siempre que se modere la concurrencia y la longitud de contexto; con cuantizacion a 8 bits o 4 bits el requisito bajaría, aunque este checkpoint no se ha publicado en GGUF ni en int8/int4.
- Opciones de despliegue: vLLM 0.11.0 (probado, comando `vllm serve aideven/e2e-docs-qwen3-8b-grpo --served-model-name e2e-docs-rag --max-model-len 16384 --port 8000`), text-generation-inference y transformers. No se documenta despliegue con llama.cpp u Ollama ni pesos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En la evaluacion se usa temperatura 0 y `max_tokens=640`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| aideven/e2e-docs-qwen3-8b-grpo (este) | 8,19 B | >=8k tokens recomendados (16k en vLLM) | RAG + GRPO sobre documentacion de E2E Cloud | Apache 2.0 |
| aideven/e2e-docs-qwen3-8b (SFT base) | 8,19 B | igual al base | SFT sin RL; no exige RAG pero rinde peor con extractos | Apache 2.0 |
| Qwen3-8B (modelo base original) | ~8 B | Contexto de Qwen3-8B | Uso general, sin ajuste a dominio | Apache 2.0 |

La comparacion cuantitativa disponible es la de la seccion de benchmarks: el modelo GRPO supera al SFT (4,44 frente a 4,05 de media, y 83,7% frente a 72,3% de respuestas con 4-5). No hay datos comparativos frente a Qwen3-8B sin ajustar ni frente a otros asistentes de documentacion.

## Limitaciones y advertencias

- El modelo esta pensado para usarse con recuperacion: espera extractos de documentacion en cada peticion con el formato exacto de prompt documentado. Sin recuperacion o con un formato distinto, la calidad caera y se recomienda usar el modelo SFT.
- La calidad de la respuesta depende de que la seccion correcta este entre los extractos; la model card advierte de ello.
- Solo ingles: el campo `language` es `en` y no hay datos de rendimiento en castellano u otros idiomas.
- Dominio muy acotado (documentacion de E2E Cloud: MyAccount y TIR); fuera de ese dominio el modelo tiende a abstenerse o a responder con menos precision.
- Riesgo de alucinacion reducido pero no nulo: el entrenamiento penaliza detalles no presentes en los extractos, pero no hay garantia formal de fidelidad.
- El checkpoint publicado corresponde al paso 200 de una ejecucion detenida hacia el paso 219 por caida de entropia de muestreo (de 0,36 a 0,07), lo que puede limitar la diversidad de las respuestas generadas.
- En inferencia se recomienda temperatura 0, como en la evaluacion; temperaturas altas estan fuera de la distribucion evaluada.
- En GPUs Blackwell con vLLM 0.11 es necesario fijar `VLLM_ATTENTION_BACKEND=TRITON_ATTN`; el backend por defecto fallaba bajo carga concurrente.
- No se detectan restricciones comerciales adicionales: licencia Apache 2.0, heredada de Qwen3-8B.
- El modelo no documenta soporte de tool calling ni de agentes; no debe asumirse esa capacidad.
- La model card esta parcialmente truncada en la seccion de evaluacion, por lo que el detalle del segundo juez no esta disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aideven/e2e-docs-qwen3-8b-grpo
- Modelo base SFT: https://huggingface.co/aideven/e2e-docs-qwen3-8b
- Dataset de entrenamiento: https://huggingface.co/datasets/aideven/e2e-cloud-docs-qa
- Documentacion de E2E Cloud: https://docs.e2enetworks.com
- Embedder usado en recuperacion: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Reranker usado en recuperacion: https://huggingface.co/Qwen/Qwen3-Reranker-8B
- Seccion de despliegue con vLLM del modelo SFT: https://huggingface.co/aideven/e2e-docs-qwen3-8b#run-with-vllm
