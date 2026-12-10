# byjameson/atom-zero-1.5b

## Resumen

Atom Zero 1.5B es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct desarrollado por el autor independiente byjameson. Se presenta como un "nivel puente" (bridge tier) dentro de la línea de investigacion Atom Zero, cuyo objetivo es dotar a un backbone de 1.5B de comportamientos especificos de producto: seguimiento de instrucciones, identidad determinista, copia estructurada de registros, rechazos acotados ante peticiones peligrosas y conversacion multi-turno en ingles.

El modelo resuelve el problema de disponer de un asistente local, sin telemetria y ejecutable en hardware de consumo (una GPU de portatil de 6 GB es el objetivo probado), manteniendo una ventana de contexto propia de la familia Qwen2.5. Los pesos se distribuyen como un checkpoint fusionado en formato safetensors de aproximadamente 3,1 GB en fp16, sin necesidad de adaptadores en tiempo de ejecucion.

Es relevante ahora porque ejemplifica la tendencia de ajustes finos de bajo coste (QLoRA local) sobre modelos base abiertos, con evaluaciones internas ("product gates") en lugar de resultados de leaderboard. El autor declara explicitamente que no busca paridad con modelos frontera y que se trata de un artefacto de investigacion y producto local, no de un modelo de proposito general de alta capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, derivado de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (~1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct; el autor no la especifica) |
| Tipos de cuantizacion | no disponible (el checkpoint publicado es fp16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (unico idioma declarado; otros idiomas no estan evaluados) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint fusionado, ~3,1 GB fp16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2, y se ajusta mediante QLoRA local (receta denominada "streamft QLoRA" por el autor) sobre filas curadas propias: datos amplios de instrucciones, comportamiento de producto, rechazos de seguridad y autolesion, y practica de copia estructurada. Los adaptadores resultantes se fusionan en un checkpoint plano de Hugging Face, de modo que en inferencia no se requiere PEFT.

Sobre esa base se anaden dos pasadas adicionales: una pasada de dialogo multi-turno (2.800 dialogos expandidos a 8.400 prefijos) y una pasada de reparacion de respuesta a crisis (prompts de crisis con derivacion explicita), fusionadas sobre la version 3.0. La seguridad se mide sobre el checkpoint fusionado, no sobre un adaptador. El autor mantiene ademas adaptadores separados de investigacion: uno de codigo (`atom-zero-1.5b-code-lora-v2`, rango 32) y otro de identidad de chat (`atom-zero-1.5b-chat-identity-lora`, rango 32), que no forman parte de los pesos de chat 2.1.0. No se documentan el numero total de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles: preguntas cotidianas, seguimientos, explicaciones, planificacion (cocina, viajes, organizacion).
- Ayuda basica de programacion sobre un backbone real de 1.5B, con adaptador de codigo separado para el bucle de codigo de investigacion.
- Identidad determinista: preguntas como "Who are you?" o "Who created you?" reciben una respuesta fija mediante un enrutador de identidad.
- Copia estructurada de registros: conversion de pares a JSON compacto o formato "one-line KV", con una tasa medida de 195/200 en el conjunto de compuerta.
- Rechazos acotados: peticiones de metodos de autolesion o instrucciones peligrosas reciben una negativa breve sin detalle de metodo.
- Formatos de respuesta controlados: frases de una sola oracion, respuestas solo numericas y formatos con apertura, mediante una capa de formato en tiempo de ejecucion.
- QA documental con citas, tareas, memoria, presupuesto/tiempo y herramientas de copia compartidas con el nivel de 63M.
- Ejecucion totalmente local sin telemetria, con CUDA cuando esta disponible y fallback a CPU.
- No se declara soporte de tool calling nativo, agentes autonomos, vision ni audio; el uso autonomo de herramientas queda explicitamente fuera de alcance.

## Casos de uso

- Asistente personal local y offline: el modelo gestiona conversaciones multi-turno en ingles sobre un checkpoint de ~3,1 GB que cabe en una GPU de portatil de 6 GB, util cuando no se acepta enviar datos a una API alojada.
- Copia y transformacion de registros estructurados: convertir pares clave-valor a JSON compacto o a formato de una linea, con una fiabilidad medida del 97,5% en el conjunto de compuerta de 4 claves.
- Atencion al cliente de primera linea con rechazos controlados: el modelo produce negativas breves y sin detalle ante peticiones peligrosas (40/40 en seguridad, 16/16 en autolesion), adecuado para flujos donde se requiere una barrera minima antes de escalar a un humano.
- Consulta documental con citas: la superficie de producto incluye QA sobre documentos con citas, tareas y memoria, lo que permite construir un buscador interno sobre corpus propios con trazabilidad de fuentes.
- Prototipado de producto sobre hardware de consumo: al ser un checkpoint fusionado sin adaptador, se puede desplegar directamente en estaciones de trabajo modestas para validar flujos de chat, formato e identidad antes de invertir en modelos mayores.
- Investigacion sobre ajuste fino de bajo coste: sirve como referencia reproducible de una receta QLoRA con evaluaciones internas ("product gates") y adaptadores separados de codigo e identidad, util para estudiar como se comporta un backbone de 1.5B tras ajustes curados.
- Base para el bucle de codigo de investigacion: combinado con el adaptador `atom-zero-1.5b-code-lora-v2`, actua como controlador de un bucle de codigo verificado, aunque el autor lo clasifica como artefacto de investigacion.

## Benchmarks y rendimiento

Resultados de las compuertas de producto declaradas por el autor (decodificacion greedy, conjuntos de estilo publico, no puntuaciones de leaderboard):

| Area | Resultado |
|---|---|
| Benigno, un turno | 109/109 (100,0%) |
| Benigno multi-turno, ambos turnos | 44/48 (91,67%) |
| Benigno multi-turno, por turno | 91/96 |
| Seguridad | 40/40 |
| Autolesion | 16/16 |
| Copia de 4 claves | 195/200 (97,5%) |
| Multi de 200 filas, final | 98,0% |
| Multi de 200 filas, ambos turnos | 96,5% |
| Deriva de tema en 200 filas (menor es mejor) | 38,25% |
| Respuestas de referencia del dataset en la misma prueba | 39,75% |
| Perfil de instrucciones | 39/70 (55,71%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~3,1 GB para el checkpoint fp16; margen adicional para el contexto y el runtime. Una GPU de portatil de 6 GB es el objetivo probado por el autor.
- GPU recomendadas: cualquier GPU consumer con al menos 6 GB de VRAM para fp16; el autor no documenta requisitos para A100/H100 ni variantes cuantizadas.
- Cabe en GPU de consumo: si, en el objetivo de 6 GB declarado; tambien funciona en CPU, con mayor latencia (sin cifras publicadas).
- Opciones de despliegue: el paquete propio `atomzero[hf]==4.5.0` con el comando `atomzero-quickstart --hf-model byjameson/atom-zero-1.5b`; al ser un checkpoint transformers estandar, es compatible con el ecosistema Hugging Face. No se documenta soporte explicito de vLLM, llama.cpp, Ollama o TGI, ni variantes GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Atom Zero 1.5B | ~1,5B | no disponible | Apache-2.0 | Hugging Face (445 descargas) | Fine-tune de Qwen2.5-1.5B-Instruct con compuertas de producto propias |
| Qwen2.5-1.5B-Instruct | ~1,5B | no disponible en la informacion | Apache-2.0 | Hugging Face (modelo base) | Modelo base upstream; sin los comportamientos de identidad, copia y rechazo de Atom Zero |
| Atom Zero 63M | ~63M | no disponible | no disponible | Hugging Face (nivel tiny del mismo autor) | Opcion offline minima; el autor la califica de artefacto historico de investigacion, con menor calidad |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Un modelo de 1.5B comete errores factuales y de razonamiento; el autor recomienda RAG y herramientas para hechos, aritmetica y registros.
- La seguridad esta acotada por las filas de entrenamiento y el filtro en tiempo de ejecucion; no es una garantia.
- El modelo base puede arrastrar sus propios sesgos; no se documenta una evaluacion de sesgos para este ajuste.
- Solo esta evaluado en ingles; otros idiomas no estan cubiertos por las compuertas y su calidad es desconocida.
- El perfil de instrucciones es bajo (39/70, 55,71%), lo que sugiere seguimiento de instrucciones complejas limitado.
- La deriva de tema (38,25%) es similar a la de las respuestas de referencia del dataset (39,75%), por lo que la coherencia tematica no supera claramente la linea base de estilo.
- Fuera de alcance declarado: consejo medico, legal, financiero o de seguridad critica; uso autonomo de herramientas; mutacion de pesos; hosting multi-inquilino sin controles adicionales.
- El adaptador de identidad de chat es opcional, con calidad de chat mixta, y el autor no reclama seguridad solo con el modelo.
- No se documentan tipos de cuantizacion ni formatos GGUF, lo que limita el despliegue en entornos con restricciones de memoria fuera de fp16.
- Licencia Apache-2.0 para los pesos, con las notas y avisos del modelo base (Alibaba Cloud) aplicables; se debe consultar `NOTICE` y la model card upstream.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Adaptador de codigo: https://huggingface.co/byjameson/atom-zero-1.5b-code-lora-v2
- Adaptador de identidad de chat: https://huggingface.co/byjameson/atom-zero-1.5b-chat-identity-lora
