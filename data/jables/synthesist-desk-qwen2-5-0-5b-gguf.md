# Jables/synthesist-desk-qwen2.5-0.5b-GGUF

## Resumen

Synthesist Desk es un ajuste fino mediante LoRA de Qwen/Qwen2.5-0.5B-Instruct, fusionado y cuantizado a GGUF por el autor Jables. Su proposito es muy concreto: operar como el asistente de la mesa de redaccion de *The Daily Synthesis*, un periodico ficticio que se ejecuta en una pestana del navegador. El modelo recibe un prompt de sistema extenso (instrucciones del editor, una instantanea de la edicion del dia y 24 herramientas) y debe decidir si llama a la herramienta adecuada, responde a partir de la instantanea o indica que la respuesta no esta disponible.

Con 0,5 mil millones de parametros, el modelo cabe en cualquier equipo y se distribuye en un unico archivo GGUF Q4_K_M de 398 MB. Su interes radica en que demuestra como un ajuste fino pequeno y muy dirigido puede superar ampliamente a modelos base mas grandes en una tarea de tool calling con contexto largo: obtiene 45/54 (83%) en su benchmark propio, frente a 28/54 (52%) de Qwen2.5 1.5B y 20/54 (37%) de Qwen2.5 0.5B sin ajustar. Es relevante como ejemplo de especializacion extrema en agentes ligeros y despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B-Instruct) con adaptador LoRA fusionado |
| Parametros totales | 0,5 mil millones (aproximado, heredado del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; el benchmark usa prompts de 13.000 caracteres) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros, y se ajusta con LoRA de rango 16 sobre 16 capas, batch size 1 y perdida calculada solo sobre la respuesta (answer-only loss) durante 1.000 pasos. El adaptador se fusiona con los pesos base y el resultado se cuantiza a GGUF Q4_K_M.

El entrenamiento se realizo con filas sinteticas en el formato exacto de la pagina: cada fila incluye una instantanea de edicion inventada, de modo que las respuestas deben leerse del prompt y no pueden recuperarse de la memoria del modelo. El constructor del dataset verifica que ninguna pregunta ni dato de benchmark aparezca en los datos de entrenamiento y se niega a escribir si lo detecta. No se menciona el uso de RLHF ni DPO. La innovacion principal es el formato de tool calling especifico: las herramientas se listan en un bloque de etiquetas tools y el modelo responde con etiquetas tool_call que contienen un JSON con nombre y argumentos; los resultados vuelven en etiquetas tool_response dentro de un turno de usuario.

## Capacidades

- Generacion de texto en ingles orientada a la tarea de la mesa de redaccion.
- Tool calling con formato propio basado en etiquetas tool_call y JSON con nombre y argumentos.
- Seleccion entre 24 herramientas descritas en el prompt de sistema.
- Respuesta a partir de una instantanea de edicion incluida en el contexto (13.000 caracteres en el benchmark).
- Deteccion de preguntas cuya respuesta no esta en la instantanea (trampas).
- Razonamiento de un paso y de varios pasos con eleccion entre herramientas similares.
- Capacidad multilingue limitada al ingles.
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente de mesa de redaccion en navegador: el modelo esta entrenado para el prompt y las 24 herramientas de *The Daily Synthesis*; se integraria en la pestana web recibiendo la instantanea del dia y devolviendo llamadas a herramientas o respuestas directas.
- Demostracion de tool calling en local: con 398 MB en Q4_K_M puede ejecutarse en portatiles y Raspberry Pi, sirviendo como ejemplo didactico de agentes ligeros con llama.cpp u Ollama.
- Clasificacion de intenciones con herramientas: el modelo decide entre invocar una herramienta, responder desde el contexto o rechazar la pregunta, util en enrutadores de consultas de bajo coste.
- Prototipado de agentes especializados: su metodologia (LoRA de rango 16, 1.000 pasos, datos sinteticos en el formato exacto) es replicable para crear asistentes de dominio con un modelo base de 0,5B.
- Evaluacion de formatos de tool calling: permite comparar el rendimiento de un formato de etiquetas frente a otros esquemas en tareas de seleccion de herramientas.
- Filtrado de preguntas fuera de alcance: la tasa de 11/18 en preguntas trampa lo hace adecuado para escenarios donde debe rechazar consultas cuya respuesta no figura en el contexto proporcionado.
- Educacion e investigacion: caso de estudio de sobreajuste controlado a un prompt y un conjunto de herramientas concretos, con benchmark propio reproducible.

## Benchmarks y rendimiento

Resultados en Desk bench: 54 preguntas lanzadas contra el prompt real de 13.000 caracteres de la pagina, con las respuestas leidas por el parser de la propia pagina.

| Modelo | Puntuacion |
|---|---|
| Synthesist Desk Q4_K_M | 45/54 (83%) |
| Qwen2.5 1.5B sin ajustar, Q4 | 28/54 (52%) |
| Qwen2.5 0.5B sin ajustar | 20/54 (37%) |

Desglose por nivel del modelo ajustado: 18/18 en preguntas de un paso, 16/18 en preguntas que requieren elegir entre herramientas similares o extraer un dato de la instantanea, y 11/18 en preguntas trampa. Fuera del formato de tool calling de Qwen, el modelo obtiene 37% en el mismo benchmark.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB para el archivo Q4_K_M de 398 MB, mas la memoria del contexto.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es sobrada.
- Cabe en GPU consumer y en dispositivos de borde; tambien en Raspberry Pi y telefonos con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; vLLM y TGI no estan indicados para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Desk bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synthesist Desk (Qwen2.5 0.5B LoRA) | 0,5B | no disponible | 45/54 (83%) | Apache 2.0 | GGUF Q4_K_M |
| Qwen2.5 1.5B Instruct sin ajustar | 1,5B | no disponible | 28/54 (52%) | Apache 2.0 | amplia (GGUF, safetensors) |
| Qwen2.5 0.5B Instruct sin ajustar | 0,5B | no disponible | 20/54 (37%) | Apache 2.0 | amplia (GGUF, safetensors) |

La comparativa se limita al benchmark propio del autor; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) para este modelo.

## Limitaciones y advertencias

- Entrenado para el prompt y las herramientas de una sola pagina; no es un asistente general y su conocimiento general es inferior al del modelo base.
- Miscopia numeros largos (por ejemplo, un total de diez digitos) al pasarlos a una herramienta.
- El benchmark usa la instantanea de un solo dia; el 83% corresponde a una unica ejecucion con temperatura 0.
- Fuera del formato de tool calling de Qwen obtiene 37% en el mismo benchmark.
- No proporciona asesoramiento financiero y no debe usarse para ello.
- Solo soporta ingles.
- Si se renombra el archivo, debe conservarse "qwen" en el nombre, porque la pagina elige el formato de tool calling a partir del nombre del modelo.
- Riesgo de alucinacion en datos no presentes en la instantanea, aunque el entrenamiento penaliza ese comportamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Descargas y likes registrados: 0 en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Jables/synthesist-desk-qwen2.5-0.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
