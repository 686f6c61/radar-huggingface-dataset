# Anannya31/adaption_tool_use_action_decisions

## Resumen

`adaption_tool_use_action_decisions` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3.5-4B`. Lo publica el usuario Anannya31 y el entrenamiento se ha realizado con AutoScientist de Adaption Labs sobre el dataset `tool_use_action_decisions`, orientado a decisiones de accion en el uso de herramientas (tool use).

El adaptador se centra en un unico dominio, tecnologia (100 % de los datos), con 1.087 filas de entrenamiento en formato chat. Su proposito es especializar al modelo base de 4.000 millones de parametros en la seleccion de acciones y llamadas a herramientas, un componente critico en pipelines de agentes.

Es relevante como ejemplo de adaptacion ligera y de bajo coste: el repositorio ocupa 0,2 GB, los pesos del adaptador se guardan en FP32 y se pueden fusionar con el modelo base mediante `merge_and_unload()` para inferencia sin sobrecoste de adaptador. No obstante, la ganancia reportada frente al modelo base es moderada (8 % de win rate en tecnologia) y no hay datos publicados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA; base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible; el adaptador se guarda en FP32 sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA sobre el modelo base Qwen3.5-4B con rango `lora_r=32`, `lora_alpha=64` y `lora_dropout=0`. Los modulos entrenables son `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`, es decir, las proyecciones de atencion y de la MLP del transformer. El entrenamiento se realizo con SFT en precision mixta BF16, manteniendo los pesos entrenables como master weights en FP32 y guardando el adaptador directamente en FP32.

Los hiperparametros registrados incluyen 3 epocas, `learning_rate=0.0001`, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.1`, `weight_decay=0`, `max_grad_norm=1`, `min_lr_ratio=0.1`, `batch_size=max` y `train_on_inputs=false`. El dataset de entrenamiento consta de 1.087 filas en formato chat, con distribucion de dominio tecnologia al 100 %. No se documenta el numero de tokens ni la composicion detallada del dataset, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Qwen3.5-4B.
- Especializacion en decisiones de accion para uso de herramientas (tool use action decisions), el objetivo declarado del adaptador.
- Soporte de conversaciones en formato chat multi-turno (el ejemplo de uso emplea una lista de mensajes con roles).
- Razonamiento y codigo: no disponible de forma especifica para el adaptador; depende de las capacidades del modelo base.
- Tool calling / function calling: el adaptador esta orientado a este ambito, aunque no se documentan formatos concretos de llamada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Orquestacion de agentes con herramientas: el adaptador puede decidir que accion ejecutar en cada paso de un flujo de agente, aprovechando el entrenamiento especifico en decisiones de tool use sobre datos de tecnologia.
- Automatizacion de asistencia tecnica: en conversaciones de soporte de dominio tecnologico, el modelo puede seleccionar acciones como consultar documentacion, abrir tickets o escalar, con un formato de chat multi-turno.
- Pipelines de function calling en produccion: al fusionar el adaptador con el modelo base, se obtiene un unico modelo de 4B desplegable en infraestructura modesta para enrutar peticiones a APIs.
- Prototipado rapido de agentes: el tamano reducido del adaptador (0,2 GB) permite iterar y comparar variantes de especializacion sin reentrenar el modelo base.
- Clasificacion de intenciones y seleccion de herramienta: como paso previo a un router de herramientas, el modelo evalua el contexto y elige la accion adecuada.
- Investigacion sobre adaptacion ligera: sirve como referencia reproducible de un entrenamiento LoRA con AutoScientist, con hiperparametros y configuracion completos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica evaluacion reportada es una tasa de victorias (win rate) frente al modelo base en un conjunto de prueba especifico de dominio:

| Dominio | Win rate vs. modelo base |
|---|---|
| technology | 8 % |

La model card indica que se evaluo sobre un conjunto de test held-out in-distribution y un conjunto de test mas amplio de dominio especifico, pero solo se publica el resultado de tecnologia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 4B, el requisito viene determinado por el modelo base y la precision empleada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; depende del modelo base Qwen3.5-4B y de la cuantizacion elegida.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` con `peft` y `accelerate`, cargando el modelo base con `device_map="auto"` y fusionando el adaptador mediante `merge_and_unload()`. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Ganancia limitada: el win rate frente al modelo base es del 8 % en el dominio evaluado (tecnologia), por lo que la mejora es modesta.
- Dominio muy restringido: el entrenamiento se realizo exclusivamente con datos de tecnologia (100 %), lo que puede degradar el comportamiento en otros dominios.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta documentado.
- Licencia "other": no se detallan los terminos concretos, por lo que es necesario revisar las condiciones antes de un uso comercial.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica; el riesgo hereda el del modelo base.
- Dependencia del modelo base: el adaptador requiere Qwen/Qwen3.5-4B y no es autonomo.
- Datos de evaluacion incompletos: no hay benchmarks estandar ni resultados de generalizacion fuera del dominio de tecnologia.
- Longitud de contexto y cuantizaciones no documentadas: deben consultarse en la model card del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anannya31/adaption_tool_use_action_decisions
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs: https://adaptionlabs.ai
