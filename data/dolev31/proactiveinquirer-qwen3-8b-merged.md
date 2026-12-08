# dolev31/ProactiveInquirer-Qwen3-8B-Merged

## Resumen

ProactiveInquirer-Qwen3-8B-Merged es un ajuste fino de Qwen3-8B desarrollado por Ido Levy (IBM Research y Weizmann Institute of Science) junto con Asaf Yehudai, Segev Shlomov, Asaf Adi y Leshem Choshen. El modelo implementa un "questioner" (formulador de preguntas) entrenado para agentes que deben decidir de forma proactiva que informacion solicitar al usuario o al entorno antes de resolver una tarea, en lugar de esperar pasivamente a que se le proporcione todo el contexto. El trabajo se describe en el articulo "Asking for What Was Never Requested: Horizontal and Vertical Proactivity in Agents".

Tecnicamente es un transformer denso de 8.190.735.360 parametros (8B), resultado de fusionar en float32 un adaptador LoRA sobre Qwen3-8B y almacenar los pesos en bfloat16. El resultado es un modelo de pesos completos que se carga sin PEFT y se sirve con vLLM, SGLang o TGI como cualquier Qwen3-8B. Su salida no es texto libre conversacional, sino una accion JSON por paso: `{"action": "ask", "question": ...}` o `{"action": "stop", ...}`.

Es relevante porque aborda un problema poco tratado en agentes: la proactividad en la formulacion de preguntas. En lugar de optimizar solo la respuesta final, el modelo aprende a identificar huecos de informacion y a emitir consultas de recuperacion o preguntas al usuario. Se entreno con DPO sobre datos derivados de MuSiQue, StrategyQA y 2WikiMultihopQA, y se evalua en escenarios de multi-hop QA y en tau2-bench. La licencia Apache 2.0 y su tamano lo hacen desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), adaptador LoRA fusionado en float32, pesos en bfloat16 |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen3-8B; el dato no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (dolev31/ProactiveInquirer-Qwen3-8B-GGUF); niveles concretos no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso con atencion por cabezas y modo de razonamiento ("thinking") opcional. El ajuste se realizo mediante un adaptador LoRA que posteriormente se fusiono en los pesos base en float32 y se almaceno en bfloat16. Segun la model card, la decodificacion greedy con este modelo fusionado reproduce caracter por caracter la salida del adaptador en el ejemplo de dos turnos de la ficha del adaptador, lo que indica que la fusion no degrada el comportamiento.

El entrenamiento emplea DPO (Direct Preference Optimization) sobre datos construidos a partir de MuSiQue, StrategyQA y 2WikiMultihopQA. El objetivo es ensenar al modelo a decidir que preguntar (proactividad "horizontal", hacia el entorno mediante consultas de recuperacion) y cuando preguntar al usuario (proactividad "vertical"). El prompt de entrenamiento esta disponible en `prompts/inquirer_prompted.txt` y debe rellenarse con los campos de estado (pregunta, instrucciones, evidencia, borrador, historial). Es imprescindible mantener el modo thinking de Qwen3 desactivado (`enable_thinking=False`), tal como se hizo en el entrenamiento. Este repositorio corresponde a la semilla de entrenamiento 1.

## Capacidades

- Generacion de acciones estructuradas en JSON: emite `{"action": "ask", "question": ..., "rationale": ...}` o `{"action": "stop", ...}` por paso.
- Formulacion proactiva de preguntas: identifica informacion faltante y genera consultas de recuperacion o preguntas al usuario.
- Razonamiento multi-hop: compone hechos de varias fuentes antes de responder.
- Consultas de recuperacion contra un pool cerrado de documentos (retrieval queries).
- Razonamiento de varios pasos dentro de un bucle de agente, con historial de acciones previas.
- Capacidad de parada: decide cuando dejar de preguntar y pasar a responder.
- Multilingue: no disponible; entrenado y evaluado solo en ingles.
- Vision, audio, tool calling generico: no disponible / no documentado en la informacion proporcionada.

## Casos de uso

- Agentes de recuperacion multi-hop: el modelo actua como planificador de consultas contra un indice documental, emitiendo preguntas de retrieval sucesivas hasta reunir evidencia suficiente para responder. Es adecuado porque fue entrenado especificamente sobre 2WikiMultihopQA y MuSiQue.
- Asistentes de atencion al cliente con datos incompletos: cuando el usuario no aporta el pedido, la cuenta o el producto, el questioner genera la pregunta concreta necesaria (por ejemplo, identificar el pedido antes de buscar el articulo), como ilustra el ejemplo de la model card con botas de talla 8.
- Desambiguacion en pipelines de busqueda empresarial: integrado como paso previo a un motor de busqueda, formula consultas de clarificacion para reducir resultados irrelevantes.
- Agentes de soporte tecnico multi-turno: solicita logs, versiones o configuracion faltante antes de proponer una solucion, usando el historial de acciones para no repetir preguntas.
- Evaluacion de agentes en tau2-bench: sirve como componente questioner en entornos simulados de atencion al cliente para medir la proactividad del sistema completo.
- Automatizacion de entrevistas estructuradas o formularios dinamicos: el modelo decide que campo preguntar a continuacion segun la informacion ya recogida.
- Investigacion sobre proactividad en agentes: linea base reproducible (semilla 1, pesos fusionados) para comparar estrategias de formulacion de preguntas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la seccion Results de la ficha del adaptador (dolev31/ProactiveInquirer-Qwen3-8B) y al articulo arXiv 2609.37236, pero no incluye cifras numericas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 16,4 GB de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas para contexto largo.
- Cuantizacion GGUF: disponible en repositorio separado para llama.cpp, Ollama y LM Studio; los niveles concretos y sus tamanos no estan detallados en la informacion proporcionada.
- GPU recomendadas: A100 40/80 GB, H100 para servicio de alta concurrencia; RTX 4090 (24 GB) para bfloat16 en un solo dispositivo; RTX 3090 (24 GB) posible con margen ajustado.
- GPU de consumo: si cabe en RTX 4090 y 3090 en bfloat16; en GPUs de 8-16 GB seria necesario recurrir a las versiones GGUF cuantizadas.
- Opciones de despliegue: vLLM (`vllm serve dolev31/ProactiveInquirer-Qwen3-8B-Merged`), SGLang, TGI, transformers, y llama.cpp/Ollama/LM Studio mediante el repositorio GGUF.
- Parametros de inferencia: temperatura 0 (greedy), `enable_thinking: false`, max_new_tokens en torno a 200 segun el ejemplo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProactiveInquirer-Qwen3-8B-Merged | 8,19B | no disponible | Questioner proactivo (DPO) | Apache 2.0 | HF (safetensors y GGUF) |
| Qwen3-8B (base) | 8B | no disponible | LLM generalista con thinking | Apache 2.0 | HF |
| ProactiveInquirer-Qwen3-8B (adaptador) | 8B + LoRA | no disponible | Mismo questioner, formato PEFT | Apache 2.0 | HF |

La comparacion con otros modelos especificos de formulacion de preguntas en agentes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Ha aprendido con mas facilidad que preguntar que cuando detenerse; puede prolongar el bucle de preguntas.
- La evidencia adicional recuperada no se traduce aun en mejores respuestas finales, segun el propio articulo.
- Los resultados orientados al usuario provienen de un cliente simulado, no de personas reales.
- Es un componente dentro de un agente: no es un asistente conversacional y debe invocarse con su plantilla de prompt.
- Entrenado y evaluado unicamente en ingles; no se garantiza comportamiento en castellano.
- Requiere mantener el modo thinking desactivado; activarlo desvia el formato de salida esperado.
- Este repositorio corresponde a una sola semilla de entrenamiento (semilla 1); la variabilidad entre semillas no esta documentada aqui.
- Riesgo de alucinacion en las preguntas generadas y en el razonamiento intermedio no cuantificado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos especificos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dolev31/ProactiveInquirer-Qwen3-8B-Merged
- Adaptador LoRA: https://huggingface.co/dolev31/ProactiveInquirer-Qwen3-8B
- Version GGUF: https://huggingface.co/dolev31/ProactiveInquirer-Qwen3-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Articulo: https://arxiv.org/abs/2609.37236
- Pagina del proyecto: https://dolev31.github.io/ProactiveInquirer/
- Codigo: https://github.com/dolev31/ProactiveInquirer
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
