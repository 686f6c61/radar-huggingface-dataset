# DavidSeyserHF/ouro-1.4b-tool-rl

## Resumen

Ouro-1.4B Tool-RL es un checkpoint afinado con aprendizaje por refuerzo (RL) sobre el modelo base Ouro-1.4B, publicado por el usuario DavidSeyserHF en Hugging Face. El modelo está especializado en razonamiento estructurado y uso de herramientas: genera bloques de razonamiento con etiquetas think y llamadas a funciones con etiquetas tool_call, lo que lo orienta a flujos de agentes y function calling. Con 1.434.669.057 parámetros (aproximadamente 1,4 mil millones), se posiciona en la gama ligera, apta para despliegue en hardware modesto.

La arquitectura es singular: se trata de un Universal Transformer con lazos recurrentes (looped transformer), implementado en la clase `OuroForCausalLM`. Consta de 24 capas compartidas que se aplican hasta 4 pasos recurrentes (`total_ut_steps = 4`), con una compuerta de salida temprana aprendida (early-exit gate) que permite al modelo decidir dinámicamente cuántos pasos de cómputo emplear según la tarea. La dimensión oculta es de 2048, con 16 cabezas de atención y una longitud máxima de posición de 65536 tokens.

Su relevancia actual radica en dos factores: por un lado, demuestra que los transformers recurrentes con profundidad adaptativa pueden competir en tareas de tool calling con modelos densos de tamaño similar, ajustando el coste computacional por consulta; por otro, su licencia Apache 2.0 y su integración con vLLM 0.26.0 lo hacen directamente desplegable en producción. El checkpoint reporta una precisión del 88,1 % en esquemas de herramientas no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Universal Transformer recurrente (looped) con compuerta de salida temprana aprendida; clase `OuroForCausalLM` |
| Parametros totales | 1.434.669.057 |
| Parametros activos | No aplica (no es MoE); 24 capas compartidas con hasta 4 pasos recurrentes |
| Longitud de contexto | 65.536 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en bfloat16; repo de 2,9 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, `custom_code`) |

## Arquitectura y entrenamiento

El modelo se basa en un Universal Transformer: en lugar de apilar 24 capas distintas, dispone de 24 capas cuyos pesos se comparten y se aplican de forma recurrente hasta 4 veces (`total_ut_steps = 4`). Esta compartición reduce el número de parámetros únicos mientras incrementa la profundidad efectiva de cómputo. La innovación clave es la compuerta de salida temprana aprendida, que permite al modelo detenerse antes de completar los 4 pasos cuando la tarea lo permite. Según las métricas de evaluación incluidas en el repositorio (`rl_eval_metrics.json`), el paso medio de salida es de 3,012; en tareas de herramienta baja a 2,751 y en tareas normales sube a 3,227, lo que indica que el modelo aprende a gastar menos cómputo en llamadas a herramientas.

El checkpoint ha sido afinado mediante aprendizaje por refuerzo sobre el modelo base Ouro-1.4B, con el objetivo de producir razonamiento estructurado (etiquetas think) y llamadas a herramientas (etiquetas tool_call). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas adicionales como DPO o RLHF supervisado más allá del RL mencionado. Tampoco se detalla la composición lingüística del corpus de entrenamiento.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Razonamiento estructurado mediante bloques con etiquetas think antes de responder.
- Llamada a herramientas y funciones con bloques tool_call, compatible con el parser `hermes` de vLLM.
- Razonamiento multi-paso orientado a agentes, con profundidad de computo adaptativa segun la tarea.
- Manejo de esquemas de herramientas no vistos durante el entrenamiento (88,1 % de precision reportada).
- Razonamiento matematico general (100 % reportado en la metrica `general_math`).
- Contexto largo de hasta 65.536 tokens, util para conversaciones extensas o documentos largos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Agentes de atencion al cliente: el modelo puede mantener conversaciones multi-turno con contexto de hasta 65.536 tokens, recordando el historial completo de la sesion y decidiendo cuando invocar herramientas como consultas a bases de datos o APIs de pedidos.
- Orquestacion de herramientas en pipelines internos: gracias a su soporte nativo de tool calling y al parser `hermes` de vLLM, se puede integrar en un servidor de inferencia que exponga funciones a un agente y ejecute las llamadas generadas por el modelo.
- Razonamiento con verificacion intermedia: el uso de etiquetas think permite obtener trazas de razonamiento auditables antes de la respuesta final, util en entornos donde se requiere trazabilidad de decisiones.
- Despliegue en hardware de gama media: con 1,4 mil millones de parametros y pesos en bfloat16, cabe en GPUs de consumo con suficiente VRAM, lo que permite prototipado local de agentes sin infraestructura de datacenter.
- Automatizacion de tareas con esquemas cambiantes: la precision del 88,1 % en esquemas no vistos sugiere su uso en integraciones donde las APIs de herramientas evolucionan con frecuencia y no se puede reentrenar el modelo por cada cambio.
- Asistentes de calculo y matematicas aplicadas: el rendimiento reportado del 100 % en `general_math` lo hace adecuado para tareas de resolucion de problemas numericos con pasos intermedios.
- Enrutamiento y clasificacion con llamadas a funciones: puede decidir que herramienta invocar segun la intencion del usuario, actuando como capa de enrutamiento en sistemas con multiples servicios.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision en esquemas de herramientas no vistos | 88,1 % |
| Precision en matemticas generales (`general_math`) | 100 % |
| Paso medio de salida (`eval_avg_exit_step`) | 3,012 |
| Paso medio de salida en tareas de herramienta (`eval_tool_exit_step`) | 2,751 |
| Paso medio de salida en tareas normales (`eval_normal_exit_step`) | 3,227 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,9 GB solo para pesos, mas memoria para cache KV; con contexto de 65.536 tokens la cache KV puede crecer de forma significativa y requerir GPUs con 16-24 GB o mas.
- GPU recomendadas: A100 o H100 para contexto completo y alto throughput; RTX 4090 (24 GB) para contexto largo; RTX 3090 o RTX 4080 para contextos moderados.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB para contextos cortos en bfloat16; con cuantizacion a 8 o 4 bits cabria en GPUs de 6-8 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: vLLM 0.26.0 con soporte nativo de `OuroForCausalLM` (recomendado, con `--enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser hermes` y `--reasoning-parser qwen3`); transformers 4.54.1 con `trust_remote_code=True`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El mecanismo de salida temprana reduce el computo medio a 3,012 pasos sobre 4 posibles, lo que implica un ahorro de aproximadamente el 25 % frente al peor caso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouro-1.4B Tool-RL | 1,43 B | 65.536 | Universal Transformer recurrente con tool calling por RL | Apache 2.0 | Hugging Face, vLLM 0.26.0 |
| Ouro-1.4B (base) | 1,43 B | 65.536 | Universal Transformer recurrente sin afinado de herramientas | No disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 | Transformer denso con instrucciones | Apache 2.0 | Hugging Face, vLLM, llama.cpp, Ollama |
| Llama-3.2-1B-Instruct | 1,2 B | 131.072 | Transformer denso con instrucciones | Llama 3.2 Community License | Hugging Face, vLLM, llama.cpp, Ollama |

La comparativa con modelos densos de tamano similar muestra que Ouro-1.4B Tool-RL ofrece un contexto amplio y un enfoque arquitectonico diferenciado (recurrencia con salida temprana), aunque carece de la documentacion de benchmarks y del ecosistema de cuantizaciones de las alternativas. No se dispone de datos de rendimiento comparativo directo con estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que impide evaluar riesgos de sesgo de genero, etnicos o culturales.
- Riesgo de alucinacion inherente a los modelos de 1,4 mil millones de parametros, especialmente en tareas de conocimiento factual y en llamadas a herramientas con argumentos inventados.
- Idiomas soportados no documentados: el rendimiento fuera del ingles (o de los idiomas del corpus de entrenamiento) es desconocido y podria degradarse notablemente.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor del modelo; conviene auditar el codigo antes de desplegarlo en produccion.
- Dependencia de versiones concretas: transformers 4.54.1 y vLLM 0.26.0; versiones distintas pueden no soportar `UniversalTransformerCache` y fallar en la carga.
- El contexto de 65.536 tokens exige una cache KV considerable; en GPUs de consumo puede provocar desbordamiento de memoria si se usa el contexto completo.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware con poca VRAM y en runtimes como llama.cpp u Ollama.
- El modelo tiene 0 likes y 333 descargas en el momento de la consulta: es un checkpoint reciente y poco validado por la comunidad, por lo que la robustez en produccion no esta contrastada.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidSeyserHF/ouro-1.4b-tool-rl
- Modelo base Ouro-1.4B: no disponible en la informacion proporcionada
- Documentacion de vLLM: https://docs.vllm.ai
- Documentacion de transformers: https://huggingface.co/docs/transformers
- Paper del Universal Transformer: no disponible en la informacion proporcionada
- Repositorio de codigo, blog o demo: no disponibles en la informacion proporcionada
