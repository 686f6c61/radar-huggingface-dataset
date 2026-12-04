# ajay-narayanan/navisense-lfm2.5-1.2b

## Resumen

NaviSense LFM2.5 1.2B es un ajuste fino del modelo instructivo LiquidAI/LFM2.5-1.2B-Instruct, desarrollado por el usuario ajay-narayanan, orientado a una tarea muy concreta: la busqueda conversacional de objetos con invocacion de herramientas. El modelo decide en cada turno si debe llamar a la funcion `find_object_and_guide(object_name=...)`, pedir una aclaracion al usuario o responder con una contestacion fundamentada en las observaciones de la herramienta.

El entrenamiento combina SFT (supervised fine-tuning) seguido de GRPO (Group Relative Policy Optimization), partiendo de un adaptador LoRA que posteriormente se fusiona en un checkpoint BF16. El conjunto de datos es propio: 5.000 casos seleccionados repartidos en 3.000 de entrenamiento, 1.000 de validacion y 1.000 de test, que cubren 40 familias de escenarios con observaciones de herramienta simuladas.

Su relevancia es acotada pero clara: demuestra como un modelo pequeno de 1,17 mil millones de parametros puede especializarse con RL para una politica de uso de herramientas casi determinista. En el conjunto de test original alcanza un 97,9% de acierto frente al 29,1% del modelo base, con cero llamadas a herramientas no deseadas y cero respuestas invalidas o truncadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM2, base LiquidAI/LFM2.5-1.2B-Instruct) |
| Parametros totales | 1.170.340.608 (1,17 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; sin GGUF en el repo) |
| Idiomas soportados | ingles (en) |
| Licencia | lfm1.0 (other, heredada del modelo base) |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM2 del checkpoint LiquidAI/LFM2.5-1.2B-Instruct, un transformer de 1,17 mil millones de parametros. Sobre esa base se aplico un ajuste fino en dos fases: primero SFT, que supervisa unicamente los tokens del asistente, y despues GRPO, que aprende a partir de respuestas muestreadas con historiales de referencia fijos. El adaptador LoRA resultante se fusiono en un unico checkpoint BF16 que se carga directamente con Transformers.

La senal de recompensa de GRPO combina comprobaciones deterministas en Python sobre gramatica, accion y objetivo (el nombre del objeto) con un juez semantico sin referencia basado en Qwen. El dataset de entrenamiento procede de ajay-narayanan/navisense-conversation-tooluse (5.000 casos, 40 familias de escenarios compartidas entre splits, con observaciones de herramienta simuladas). Las revisiones fijadas son `ea958f1549b83e82141e558e34eb8d106122651f` para el dataset y `b9d816ab510f9a28dca37cb182e9da8b0226e13c` para el modelo base. El uso correcto requiere el `system_prompt.txt` incluido y el renderizador nativo `formatting.py`, tokenizando los prompts renderizados con `add_special_tokens=False`; la llamada a herramienta completa debe ocupar toda la respuesta del asistente.

## Capacidades

- Generacion de texto conversacional en ingles con historial multi-turno.
- Decision de politica de herramienta: llamar a `find_object_and_guide(object_name=...)`, pedir aclaracion o responder sin llamada.
- Formato de llamada a herramienta estricto y nativo, validado por el renderizador `formatting.py`.
- Respuestas fundamentadas en las observaciones devueltas por la herramienta simulada.
- Razonamiento de un solo paso orientado a la accion (no es un modelo de razonamiento multi-paso general).
- Capacidades multilingues: no disponibles; el modelo esta entrenado y evaluado solo en ingles.
- Sin soporte documentado de vision, audio ni modo de pensamiento explicito.
- Sin soporte documentado de agentes genericos ni de function calling arbitrario fuera de la herramienta entrenada.

## Casos de uso

- Asistente de busqueda de objetos en interiores: el modelo recibe la peticion del usuario ("donde esta el mando de la television") y emite la llamada `find_object_and_guide` con el nombre del objeto, integrandose en un pipeline que ejecuta la busqueda fisica o en un mapa y devuelve la observacion.
- Desambiguacion conversacional: cuando la peticion es ambigua ("el cargador"), el modelo pide aclaracion en lugar de invocar la herramienta, lo que reduce llamadas erroneas en produccion (cero llamadas no deseadas en el test original).
- Robotica de asistencia y navegacion guiada: el modelo actua como capa de politica lenguaje-accion en un sistema mayor, traduciendo lenguaje natural a una accion estructurada que un planificador de navegacion ejecuta.
- Prototipado rapido de interfaces de voz o chat para entornos domesticos: al ser un modelo de 1,17 B en BF16, puede servirse en una sola GPU consumer para demos interactivas con latencia baja.
- Evaluacion de pipelines de tool use: sirve como referencia de politica especializada para comparar con modelos generalistas en tareas de invocacion de herramienta restringida.
- Investigacion en RL para agentes: el par SFT + GRPO sobre un dataset pequeno y controlado es un caso reproducible para estudiar como la recompensa programatica y el juez semantico moldean la politica de llamada.
- Filtrado previo en sistemas de atencion al usuario: el modelo puede clasificar si una consulta requiere busqueda de objeto, aclaracion o respuesta directa antes de derivar a un sistema mayor.

## Benchmarks y rendimiento

Resultados publicados en la model card. Cada columna usa su split original de 1.000 casos; la metrica es la generacion de la siguiente respuesta con historial de referencia fijo.

| Entrenamiento | Validacion | Test |
|---|---:|---:|
| Base (LFM2.5-1.2B-Instruct) | 31,2% | 29,1% |
| SFT | 92,1% | 91,8% |
| Solo GRPO | 76,7% | 75,2% |
| SFT + GRPO | 97,9% | 97,9% |

GRPO mejora la linea base SFT en test en 6,1 puntos porcentuales. En el test original el modelo final registra cero llamadas a herramientas no deseadas, una busqueda omitida y cero respuestas invalidas o truncadas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,4 GB solo para pesos (1,17 B x 2 bytes), mas cache KV y overhead; en la practica unos 4-6 GB con contexto moderado.
- Cuantizacion: el repo no incluye GGUF ni pesos cuantizados; habria que generarlos a partir del checkpoint BF16.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); para servicio concurrente, A10G, L4, A100 o H100.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas en BF16 o FP16.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM` y `device_map="auto"`; compatible con endpoints. Para vLLM, llama.cpp u Ollama seria necesario convertir los pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NaviSense LFM2.5 1.2B | 1,17 B | no disponible | Tool use especializado (busqueda de objetos) | lfm1.0 | Hugging Face, 12 descargas |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,17 B | no disponible | Instructivo generalista | lfm1.0 | Hugging Face (modelo base) |
| Modelos instructivos de ~1-2 B (p. ej. Qwen2.5-1.5B-Instruct) | ~1,5 B | no disponible en esta ficha | Generalista con tool calling | Apache 2.0 en variantes comparables | Hugging Face |

La comparacion cuantitativa solo esta disponible frente al modelo base: 29,1% en test frente a 97,9% del ajuste, una diferencia de 68,8 puntos en la tarea especifica. Frente a modelos generalistas del mismo tamano no hay datos publicados en la informacion disponible.

## Limitaciones y advertencias

- El benchmark mide generacion de la siguiente respuesta con historial de referencia fijo, no exito fisico de localizacion de objetos; los resultados sinteticos no miden rendimiento en el mundo real.
- El conjunto de evaluacion tuvo exposicion previa durante el desarrollo, por lo que las cifras pueden estar infladas.
- Sensibilidad a la redaccion exacta del objetivo: pequenos cambios en el nombre del objeto pueden alterar la decision.
- Errores del juez semantico de Qwen en la fase de recompensa pueden introducir sesgos en la politica aprendida.
- Solo ingles; no hay soporte ni evaluacion multilingue.
- Restricciones de licencia: hereda la licencia LFM 1.0 del modelo base; es necesario revisar sus terminos antes de uso comercial.
- Uso muy restringido a la herramienta `find_object_and_guide`; no es un modelo generalista ni un agente multi-paso.
- Requiere el `system_prompt.txt` y el renderizador `formatting.py` incluidos; un formateo distinto degrada la politica de llamada.
- Las observaciones de herramienta del entrenamiento son simuladas, lo que puede generar un desajuste con sistemas reales.
- Riesgo de alucinacion en respuestas conversacionales fuera del dominio de busqueda de objetos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ajay-narayanan/navisense-lfm2.5-1.2b
- Dataset: https://huggingface.co/datasets/ajay-narayanan/navisense-conversation-tooluse
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Licencia: https://huggingface.co/ajay-narayanan/navisense-lfm2.5-1.2b/blob/main/LICENSE
