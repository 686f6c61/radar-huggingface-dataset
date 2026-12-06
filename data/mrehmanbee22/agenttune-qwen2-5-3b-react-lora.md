# mrehmanbee22/agenttune-qwen2.5-3b-react-lora

## Resumen

AgentTune Qwen2.5-3B ReAct LoRA es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo base Qwen/Qwen2.5-3B-Instruct, publicado por el usuario mrehmanbee22 en Hugging Face. Su objetivo es ensenar a un modelo pequeno de 3.000 millones de parametros a ejecutar razonamiento de agente multi-paso siguiendo el esquema ReAct (Thought, Action, Observation, Answer), es decir, alternar razonamiento explicito con llamadas a herramientas y observaciones del entorno antes de emitir una respuesta final.

El adaptador es relevante porque aborda uno de los cuellos de botella practicos de los modelos pequenos: la seleccion correcta de herramientas en flujos de agente. Segun la model card, el ajuste eleva la tasa de exito en tareas del 93,3% al 100% y la precision de seleccion de herramienta del 30% al 100% en el conjunto evaluado, con un entrenamiento de apenas 500 trayectorias ReAct y unos 10 minutos en una GPU L4.

Al ser un adaptador y no un modelo completo, su huella es minima (0,1 GB en el repositorio) y se combina con los pesos del Qwen2.5-3B-Instruct original. La licencia es MIT, lo que facilita su uso comercial, aunque hereda las caracteristicas y limitaciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | 3.000 millones (modelo base) + adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4 con doble cuantizacion; el adaptador puede combinarse con cuantizaciones del modelo base (no se detallan) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. El ajuste se realiza con QLoRA: cuantizacion 4-bit NF4 con doble cuantizacion del modelo base, rango LoRA de 16 con alpha 32, y modulos objetivo que cubren todas las proyecciones de atencion y MLP. Se usan 500 trayectorias ReAct, 3 epocas, tasa de aprendizaje 2e-4 con schedule coseno, alcanzando una perdida final de 0,419. El tiempo de entrenamiento reportado es de aproximadamente 10 minutos en una GPU L4.

La innovacion principal no esta en la arquitectura sino en el formato de datos: las trayectorias siguen el bucle ReAct (Thought, Action, Observation, Answer), lo que ensena al modelo a intercalar razonamiento y ejecucion de herramientas. No se detalla en la informacion disponible si hubo RLHF o DPO; el entrenamiento parece ser exclusivamente supervisado sobre trayectorias.

## Capacidades

- Razonamiento de agente multi-paso siguiendo el esquema ReAct (pensamiento, accion, observacion, respuesta).
- Seleccion de herramientas (tool selection) en entornos con multiples funciones disponibles.
- Generacion de llamadas a herramientas con coincidencia exacta de la herramienta esperada.
- Generacion de texto y razonamiento general heredados del modelo base Qwen2.5-3B-Instruct.
- Soporte de conversaciones multi-turno (heredado del modelo base Instruct).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan modos de pensamiento extendido, vision ni audio.

## Casos de uso

- Agentes de automatizacion de tareas: el adaptador permite que un modelo de 3B ejecute bucles ReAct sobre APIs internas, eligiendo la herramienta correcta en cada paso y razonando sobre la observacion devuelta, lo que reduce errores de seleccion en pipelines de agentes.
- Orquestacion de funciones en asistentes de codigo: integrar el adaptador en un asistente que decida entre buscar en documentacion, ejecutar tests o consultar un repositorio, aprovechando la alta precision de seleccion de herramienta reportada.
- Prototipado rapido de agentes en hardware modesto: al ser un adaptador pequeno sobre un modelo de 3B, permite desplegar agentes ReAct en GPUs de consumo o entornos con presupuesto limitado.
- Enrutamiento de consultas en sistemas de soporte: el modelo puede decidir que herramienta (base de conocimiento, sistema de tickets, calculadora) usar antes de responder, mejorando la trazabilidad del razonamiento.
- Educacion e investigacion en agentes: sirve como referencia reproducible de como ajustar un modelo pequeno con ReAct usando solo 500 trayectorias y pocos minutos de GPU.
- Evaluacion de pipelines de tool calling: util como componente de bajo coste para validar infraestructura de agentes (parsing de acciones, ejecucion de herramientas) antes de escalar a modelos mayores.
- Automatizacion de flujos con multiples pasos: tareas como reservas, consultas a bases de datos o generacion de informes donde el modelo debe encadenar varias acciones y observar resultados intermedios.

## Benchmarks y rendimiento

Resultados reportados en la model card (conjunto de evaluacion no detallado):

| Metrica | Zero-shot | Fine-tuned | Mejora |
|---|---|---|---|
| Tasa de exito en tareas | 93,3% | 100% | +6,7% |
| Precision de seleccion de herramienta | 30,0% | 100% | +70,0% |
| Coincidencia exacta de herramienta | 30,0% | 100% | +70,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores corresponden a una evaluacion propia del autor y deben interpretarse con cautela por el tamano reducido del conjunto.

## Requisitos de hardware

- El adaptador en si ocupa 0,1 GB; el coste real proviene del modelo base Qwen2.5-3B-Instruct.
- VRAM estimada para inferencia: aproximadamente 6-8 GB en FP16 para el modelo base de 3B, y en torno a 2-3 GB con cuantizacion 4-bit (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: L4 (usada en entrenamiento), RTX 3090/4090, A10, A100. Cabe en GPUs de consumo con al menos 6-8 GB de VRAM en cuantizacion.
- Opciones de despliegue: transformers con peft para cargar el adaptador; para servir en produccion, combinarlo con el modelo base y usar vLLM, TGI o llama.cpp tras fusionar el adaptador (merge) en los pesos, aunque la informacion disponible no documenta procedimientos de fusion ni soporte en esos motores.
- Latencia y throughput: no disponibles. El entrenamiento reportado (~10 minutos en L4) no es indicativo de rendimiento en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentTune Qwen2.5-3B ReAct LoRA | 3B + adaptador | no disponible | Agente ReAct sobre Qwen2.5-3B | MIT | Hugging Face (95 descargas) |
| Qwen2.5-3B-Instruct | 3B | no disponible | Modelo instructivo generalista | Apache 2.0 (segun modelo base) | Hugging Face |
| Otros adaptadores ReAct para modelos pequenos | variable | no disponible | Agente ReAct | variable | no disponible |

La comparativa con alternativas especificas de adaptadores ReAct no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia clave es la especializacion en tool selection y bucles ReAct, a costa de un conjunto de entrenamiento muy reducido.

## Limitaciones y advertencias

- La evaluacion se basa en un conjunto propio no documentado; los resultados del 100% deben tomarse con cautela y no garantizan generalizacion.
- Entrenado con solo 500 trayectorias, lo que puede limitar la diversidad de herramientas y escenarios cubiertos.
- Riesgo de alucinacion heredado del modelo base de 3B, especialmente en razonamientos largos o herramientas no vistas en entrenamiento.
- Idiomas soportados no documentados; el ajuste ReAct probablemente esta orientado al ingles, aunque no se confirma.
- Longitud de contexto no especificada en la informacion disponible; conviene consultar la del modelo base.
- Licencia MIT para el adaptador, pero el uso comercial debe verificar tambien la licencia del modelo base Qwen2.5-3B-Instruct.
- El enlace de uso en la model card apunta a un identificador distinto (Cheng-1/agenttune-qwen2.5-3b-react-lora) y a repositorios de GitHub de otro autor (XIECHENG6), lo que sugiere posibles inconsistencias de atribucion que conviene verificar antes de usarlo en produccion.
- No se documentan procedimientos de fusion del adaptador ni soporte en motores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/mrehmanbee22/agenttune-qwen2.5-3b-react-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- GitHub (referenciado en la model card): https://github.com/XIECHENG6/agenttune
- GitHub fase 1 (referenciado en la model card): https://github.com/XIECHENG6/small-llms-tool-use
