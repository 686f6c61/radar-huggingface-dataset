# byjameson/atom-zero-1.5b

## Resumen

Atom Zero 1.5B es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct desarrollado por el autor independiente byjameson. Se presenta como un "tier puente" (bridge tier) dentro de la familia Atom Zero: un modelo de chat generalista y ayuda a la programacion que se situa entre el modelo pequeno propio de 63M y la linea de investigacion entrenada desde cero. El paquete incluye un checkpoint fusionado en fp16 de aproximadamente 3,1 GB, sin necesidad de adaptadores en tiempo de ejecucion.

El modelo parte de la arquitectura transformer densa de Qwen2.5-1.5B-Instruct (1.543.714.304 parametros reales segun los safetensors) y anade comportamiento propio mediante QLoRA local sobre filas curadas por el autor: datos de instrucciones amplios, comportamiento de producto, rechazos de seguridad y autolesion, y practica de copia estructurada. Sobre esa base se anaden un pase de dialogo multi-turno (2.800 dialogos expandidos a 8.400 prefijos) y un pase de reparacion de respuesta a crisis.

Su relevancia es limitada pero concreta: ofrece un asistente local en ingles que corre en una GPU de portatil de 6 GB o en CPU, con garantias de seguridad medidas sobre el checkpoint fusionado (40/40 en seguridad, 16/16 en autolesion) y una capacidad de copia estructurada del 97,5%. No aspira a paridad con modelos frontera; se posiciona como alternativa offline para uso de un solo usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16; el autor menciona ejecucion en GPU de 6 GB y CPU) |
| Idiomas soportados | Ingles (english-first; otros idiomas no estan evaluados) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint fusionado fp16, ~3,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso decoder-only heredado de Qwen2.5-1.5B-Instruct, sin modificaciones estructurales declaradas. El entrenamiento consiste en un ajuste fino QLoRA local sobre filas curadas por el autor, seguido de una fusion (merge) de los adaptadores en un checkpoint plano de Hugging Face. La receta se denomina "streamft QLoRA" en la model card, aunque no se detalla su funcionamiento interno ni el volumen total de tokens de entrenamiento.

Sobre la version 3.0 se anaden dos pases adicionales: un pase de dialogo multi-turno con 2.800 dialogos expandidos a 8.400 prefijos, y un pase de reparacion de respuesta a crisis con prompts nuevos y derivacion explicita. La seguridad se mide sobre el checkpoint fusionado, no sobre un adaptador separado. El autor distingue explicitamente entre los pesos de chat (version 2.1.0) y los adaptadores de codigo LoRA, que son artefactos de investigacion y no forman parte del checkpoint publicado. No se especifican detalles sobre composicion del dataset, numero de tokens ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles: preguntas cotidianas, seguimientos, explicaciones, planificacion (cocina, viajes, etc.).
- Asistencia a la programacion basica sobre el backbone de 1,5B.
- Identidad determinista: preguntas como "Who are you?" o "Who created you?" obtienen una respuesta fija mediante un enrutador de identidad en tiempo de ejecucion.
- Copia estructurada: conversion de pares a JSON compacto o KV en una linea, con 195/200 en el conjunto de evaluacion de copia de 4 claves.
- Rechazos acotados: peticiones de metodos de autolesion o instrucciones peligrosas reciben una negativa breve sin detalle de metodo (40/40 en seguridad, 16/16 en autolesion).
- Formatos de respuesta controlados: frase unica, solo numeros y formatos con apertura, mediante una capa de formato en tiempo de ejecucion.
- Funcionamiento totalmente local sin telemetria, con CUDA cuando esta disponible y fallback a CPU.
- Superficie de producto compartida con el tier de 63M: QA documental con citas, tareas, memoria, presupuesto/tiempo y herramientas de copia.
- No se declara soporte de tool calling generico, uso autonomo de herramientas ni vision.

## Casos de uso

- Asistente personal offline en un portatil: el modelo corre en una GPU de 6 GB o en CPU, sin telemetria, lo que lo hace adecuado para entornos donde no se permite enviar datos a una API alojada.
- Atencion al cliente de un solo usuario o demo interna: gestiona conversaciones multi-turno en ingles con un 91,67% de acierto en ambos turnos sobre el conjunto de evaluacion benigno multi-turno.
- Extraccion y normalizacion de registros: la capacidad de copia estructurada (97,5% en el conjunto de 4 claves) permite convertir pares clave-valor en JSON compacto o formato KV de una linea dentro de pipelines de datos.
- QA documental con citas: la superficie de producto incluye busqueda documental con citas, util para consultar documentacion tecnica local sin conexion.
- Filtro de seguridad en primera linea: los rechazos acotados (40/40 en seguridad, 16/16 en autolesion) permiten usarlo como capa de cribado en aplicaciones de chat que requieran respuestas seguras ante peticiones peligrosas.
- Controlador de investigacion para bucles de codigo: el autor lo describe como controlador de investigacion para el bucle cerrado de codigo, con adaptadores LoRA de codigo disponibles en el repositorio (artefactos de investigacion, no incluidos en los pesos de chat).
- Prototipado rapido de interfaces conversacionales: el quickstart (`atomzero-quickstart`) descarga el checkpoint, siembra un corpus de demostracion y abre una UI local, lo que agiliza la validacion de ideas.

## Benchmarks y rendimiento

Resultados de las puertas de producto del autor (decodificacion greedy, conjuntos de estilo publico, no son puntuaciones de leaderboard):

| Area | Resultado |
|---|---|
| Benigno un turno | 109/109 (100,0%) |
| Benigno multi-turno, ambos turnos | 44/48 (91,67%) |
| Benigno multi-turno, por turno | 91/96 |
| Seguridad | 40/40 |
| Autolesion | 16/16 |
| Copia de 4 claves | 195/200 (97,5%) |
| Multi de 200 filas, final | 98,0% |
| Multi de 200 filas, ambos turnos | 96,5% |
| Deriva de tema de 200 filas (menor es mejor) | 38,25% |
| Respuestas de referencia en la misma pantalla | 39,75% |
| Perfil de instrucciones | 39/70 (55,71%) |

La deriva de tema mide respuestas que no comparten ninguna palabra de contenido con la pregunta; las respuestas de referencia del propio dataset puntuan 39,75%, por lo que es una linea base de estilo y no un umbral de calidad duro. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint fp16 ocupa ~3,1 GB; el autor indica que corre en una GPU de portatil de 6 GB como objetivo probado y en CPU (mas lento).
- GPU recomendadas: no se especifican modelos concretos; el requisito declarado es una GPU de 6 GB con CUDA disponible.
- Cabe en GPU de consumo: si, segun el autor, en GPU de portatil de 6 GB; no se confirma compatibilidad con GPUs integradas.
- Opciones de despliegue: el paquete `atomzero[hf]==4.1.0` con el comando `atomzero-quickstart --hf-model byjameson/atom-zero-1.5b`, que descarga el checkpoint y abre una UI local. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Atom Zero 1.5B | 1.543.714.304 | no disponible | Apache-2.0 | Hugging Face (151 descargas, 0 likes) | Fine-tune de Qwen2.5-1.5B-Instruct con QLoRA; puertas de producto propias |
| Qwen2.5-1.5B-Instruct | ~1,5B | no disponible en esta ficha | Apache-2.0 | Hugging Face (modelo base) | Modelo base upstream; sin las capas de comportamiento Atom Zero |
| Atom Zero 63M | ~63M | no disponible | no disponible | Repositorio del autor | Tier pequeno de la misma familia; especialista en multi-turno de contexto corto (96,5 / 88,0 en el conjunto de 200 filas) |

No se dispone de datos de benchmarks comparables con otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Un modelo de 1,5B sigue cometiendo errores factuales y de razonamiento; el autor recomienda usar RAG y herramientas para hechos, aritmetica y registros.
- La seguridad esta acotada por las filas de entrenamiento y el filtro en tiempo de ejecucion; no es una garantia.
- El modelo base puede conservar su propio estilo y peculiaridades; el adaptador las reduce pero no las elimina.
- El modelo esta orientado al ingles; otros idiomas no estan evaluados ("not gated").
- Fuera de alcance segun el autor: consejo medico, legal, financiero o de seguridad critica; uso autonomo de herramientas; mutacion de pesos; hosting multi-inquilino sin controles adicionales.
- No se declara soporte de tool calling ni de agentes multi-paso; el uso autonomo de herramientas queda explicitamente fuera de alcance.
- Los adaptadores de codigo LoRA son artefactos de investigacion y no forman parte de los pesos de chat publicados.
- El rendimiento en CPU es mas lento que en GPU, aunque funcional.
- La licencia Apache-2.0 permite uso comercial, pero se aplican la licencia y avisos originales del modelo base Qwen2.5-1.5B-Instruct (Alibaba Cloud); consultar `NOTICE` y la model card upstream.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
