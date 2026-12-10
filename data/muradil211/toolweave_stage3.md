# muradil211/ToolWeave_stage3

## Resumen

ToolWeave Stage 3 es un ajuste fino (fine-tuning) del modelo base Qwen3-4B-Instruct, desarrollado por el usuario muradil211, orientado especificamente a la capacidad de tool calling multi-turno en agentes conversacionales. El modelo se presenta como la etapa final de un curriculum de entrenamiento por refuerzo denominado "Boundary-Guided Online Reinforcement Learning", cuyo objetivo es mejorar la deteccion de limites de capacidad del modelo y la sintesis verificada de datos en linea durante el entrenamiento.

La propuesta tecnica central es el uso de sintesis de datos online verificada combinada con una recompensa de progreso (Progress Reward) multi-turno, junto con validacion estricta de ejecucion y semantica, replay dinamico y credito combinado global/local para las llamadas a herramientas. El resultado es un modelo de aproximadamente 4.400 millones de parametros (4.411.424.256 segun los pesos en safetensors) que hereda la arquitectura transformer de la familia Qwen3.

Su relevancia radica en que aborda uno de los problemas practicos mas dificiles de los agentes basados en LLM: decidir cuando una funcion no existe, cuando falta un parametro obligatorio o cuando el contexto es insuficiente, en lugar de inventar llamadas plausibles pero incorrectas. El modelo se evalua con la suite BFCL Multi-Turn sobre un conjunto equilibrado de 400 entradas, obteniendo un 55,00 % de precision global.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,8 GB |
| Modelo base | Qwen3-4B-Instruct |
| Etapa de curriculum | Stage 3 (Boundary-Guided Online RL) |
| Punto de partida | ToolWeave Stage 2 update 25 |
| Senal de entrenamiento | Sintesis online verificada + Progress Reward multi-turno |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct, un transformer decoder-only de la familia Qwen3, y se entrena mediante un curriculum por refuerzo en tres etapas, de las cuales esta es la final. La contribucion metodologica de la etapa 3 es la deteccion de limites de capacidad (capability-boundary detection): el sistema identifica situaciones en las que el modelo falla o esta cerca de fallar y genera datos de entrenamiento sinteticos en linea especificamente para esos casos, que despues se filtran mediante validacion estricta de ejecucion y validacion semantica.

El entrenamiento utiliza una recompensa de progreso multi-turno (R_P) y un esquema de credito combinado global/local para las llamadas a herramientas, junto con replay dinamico de episodios. La model card distingue explicitamente entre la Progress Reward usada durante el entrenamiento y las metricas de evaluacion BFCL, que son precisiones de entrada completa (complete-entry accuracy), no valores de recompensa. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional multi-turno en formato compatible con Qwen3.
- Tool calling y function calling con esquemas de funciones proporcionados por el usuario.
- Razonamiento agentico multi-paso: encadenamiento de llamadas a herramientas a lo largo de varios turnos.
- Deteccion de funciones inexistentes (categoria "Missing Function" de BFCL).
- Deteccion de parametros obligatorios ausentes (categoria "Missing Parameter").
- Manejo de contextos largos dentro de una conversacion con herramientas (categoria "Long Context").
- Capacidad de sintesis de datos online verificada (relevante en el contexto del entrenamiento, no como capacidad de inferencia).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de atencion al cliente con integracion de APIs: el modelo puede gestionar conversaciones multi-turno en las que debe decidir que funcion invocar, con que parametros y cuando responder que falta informacion, gracias a su entrenamiento especifico en las categorias "Missing Parameter" y "Missing Function".
- Orquestacion de flujos RPA o back-office: integrado en un pipeline que expone funciones de consulta y escritura sobre sistemas internos, el modelo decide la secuencia de llamadas y evita invocar herramientas inexistentes.
- Asistentes de consulta sobre bases de datos empresariales: el modelo traduce preguntas en lenguaje natural a llamadas a funciones de consulta, y su entrenamiento en deteccion de limites reduce el riesgo de inventar tablas o campos.
- Automatizacion de soporte tecnico de nivel 1: con un catalogo de herramientas de diagnostico (reinicio de servicios, consulta de estado, escalado de tickets), el modelo encadena varios turnos hasta resolver o escalar.
- Evaluacion y benchmarking de agentes: util como checkpoint de referencia para medir la mejora en BFCL Multi-Turn frente al Qwen3-4B-Instruct base en experimentos de investigacion sobre RL para tool use.
- Prototipado de agentes en entornos con recursos limitados: con 4.400 millones de parametros, es viable en una unica GPU de consumo para pruebas de integracion antes de escalar a modelos mayores.
- Generacion de datos sinteticos de tool calling: el enfoque de sintesis online verificada documentado en el proyecto puede reutilizarse para construir datasets de entrenamiento de agentes.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto equilibrado de 400 entradas retenidas (held-in) de BFCL Multi-Turn: 100 entradas de cada categoria (Base, Missing Function, Missing Parameter, Long Context). Los valores son precisiones de entrada completa, no la Progress Reward de entrenamiento.

| Modelo | Global (%) | Base (%) | Missing Function (%) | Missing Parameter (%) | Long Context (%) | Entradas correctas |
|---|---:|---:|---:|---:|---:|---:|
| ToolWeave Stage 3 | 55,00 | 62,00 | 59,00 | 46,00 | 53,00 | 220 / 400 |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, ni comparaciones directas con el modelo base Qwen3-4B-Instruct en las mismas condiciones.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8,8 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica, entre 10 y 12 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4,5 a 5 GB para los pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2,5 a 3 GB para los pesos.
- GPU recomendadas para produccion: A100 40/80 GB, H100 o L40S para despliegues con concurrencia alta; una RTX 4090 (24 GB) es suficiente para inferencia en bf16 con contexto amplio.
- GPU de consumo: cabe en RTX 3090, RTX 4090, RTX 4080 y, con cuantizacion de 4 bits, en GPU de 8 a 12 GB como RTX 3060 Ti o RTX 4070.
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (etiqueta presente en el repositorio), vLLM, llama.cpp y Ollama si se generan pesos GGUF, aunque el repositorio solo publica safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ToolWeave Stage 3 | 4.411 M | no disponible | Tool calling multi-turno con RL | no disponible | Hugging Face |
| Qwen3-4B-Instruct (base) | 4.000 M aprox. | no disponible | Instruccion general | Apache 2.0 (segun el modelo base) | Hugging Face |
| Qwen2.5-7B-Instruct | 7.600 M aprox. | 128K (segun el modelo original) | Instruccion general con tool use | Apache 2.0 | Hugging Face |
| ToolACE / modelos especializados en tool calling | variable | variable | Tool calling sintetico | variable | Hugging Face |

No se dispone de resultados comparativos publicados en la informacion proporcionada entre ToolWeave Stage 3 y estos modelos bajo el mismo protocolo BFCL. La comparacion con el modelo base Qwen3-4B-Instruct es la mas relevante para medir el efecto del entrenamiento, pero no se aportan sus cifras en la model card.

## Limitaciones y advertencias

- Precision global moderada: el 55,00 % en BFCL Multi-Turn implica que casi la mitad de las entradas evaluadas no se resuelven correctamente; no es un modelo apto para produccion sin supervision o validacion externa.
- Peor categoria: Missing Parameter con un 46,00 %, lo que indica dificultades para detectar y solicitar parametros obligatorios ausentes.
- Evaluacion limitada: las cifras provienen de un conjunto held-in de 400 entradas, no de un test set independiente; el rendimiento real en dominios no vistos puede ser inferior.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Al derivar de Qwen3-4B-Instruct, conviene verificar la licencia del modelo base antes de cualquier despliegue.
- Idiomas no especificados: no hay garantia de comportamiento multilingue fuera del ingles, idioma habitual en los benchmarks BFCL.
- Longitud de contexto no documentada: aunque se evalua la categoria Long Context, no se indica la ventana maxima soportada.
- Riesgo de alucinacion en llamadas a herramientas: pese al entrenamiento en deteccion de limites, el modelo puede generar llamadas plausibles a funciones inexistentes o con parametros inventados.
- Formato de inferencia dependiente de esquemas: requiere proporcionar los esquemas de funciones y usar el formato de tool call compatible con Qwen3; un formato incorrecto degrada gravemente el rendimiento.
- Modelo de investigacion con traccion minima: 20 descargas y 2 likes en el momento de la consulta, sin publicacion revisada por pares asociada en la informacion disponible.
- Sesgos: no documentados en la informacion proporcionada; al heredar el modelo base, es probable que arrastre sesgos de Qwen3-4B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/muradil211/ToolWeave_stage3
- Repositorio del proyecto ToolWeave: https://github.com/Muradil-mamat-211/ToolWeave
- Modelo base Qwen3-4B-Instruct: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
