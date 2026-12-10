# BuildmindAI/Roleplay-Empire-v7-Qwen3-32B

## Resumen

Roleplay Empire v7 es un ajuste fino (fine-tune) del modelo Qwen3-32B desarrollado por BuildmindAI, orientado especificamente a la interpretacion de roles interactiva y de formato abierto en chino. Se distribuye como adaptador PEFT (LoRA) sobre el modelo base Qwen/Qwen3-32B, con un total de 32.762.123.264 parametros heredados del modelo base. El modelo resuelve el problema de mantener coherencia narrativa y progresion de escena en conversaciones de rol de multiples turnos, incorporando un formato de respuesta estructurado que separa la prosa narrativa del estado publico del personaje.

La relevancia de este checkpoint radica en su enfoque de entrenamiento en dos fases: un SFT inicial seguido de un DPO multi-turno que incorpora pares de preferencia anti-repeticion, disenados para que el modelo avance la trama en lugar de repetir formulaciones o giros argumentales ya usados. Ademas, el autor documenta una estrategia alternativa de inferencia denominada "Arm C", basada en un libro de estado rodante (rolling state ledger) que reduce la realimentacion de pasajes del asistente a cero turnos previos, con resultados de preferencia favorables en una evaluacion ciega limitada.

El modelo se publica bajo licencia Apache 2.0 y esta disponible tanto como adaptadores LoRA (SFT y DPO) como en formato GGUF cuantizado Q4_K_M de aproximadamente 18,4 GiB, lo que facilita su despliegue en llama.cpp o LM Studio. Su ambito de uso declarado es el roleplay creativo en chino e ingles, no tareas generales de razonamiento o codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-32B); ajuste mediante LoRA/PEFT |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la hereda del modelo base Qwen3-32B) |
| Tipos de cuantizacion | GGUF Q4_K_M (aproximadamente 18,4 GiB); adaptadores LoRA en safetensors |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT SFT y DPO), GGUF (Q4_K_M fusionado) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura del Qwen3-32B, un transformer decoder-only de 32.762 millones de parametros, sobre el que se aplica un ajuste mediante LoRA en dos etapas secuenciales. La primera etapa es un SFT (supervised fine-tuning) con 284 registros de entrenamiento y 34 de validacion, que cubren 348 y 51 turnos de asistente respectivamente, alcanzando una perdida de entrenamiento de 2,2707 y una perdida de validacion de 2,2310. La segunda etapa es un DPO (direct preference optimization) que continua desde el adaptador SFT, utilizando 378 pares de preferencia de entrenamiento y 57 de validacion, con una perdida de entrenamiento de 0,5162 y de validacion de 0,4919.

La innovacion principal del entrenamiento es la incorporacion de pares de preferencia multi-turno orientados a la progresion de la escena y a la evitacion de repeticiones de formulacion y de giros narrativos. El DPO alcanza una precision de preferencia en validacion de 57/57 (100%) y un margen de recompensa medio de +0,4919. El formato de respuesta entrenado incluye un encabezado de sistema compacto de aproximadamente 605 caracteres chinos, seguido de prosa narrativa y, a continuacion, un bloque `[[attribute]]` con el estado publico y un bloque `[[interaction]]` con acciones sugeridas. Adicionalmente, el autor documenta la estrategia "Arm C", que mantiene el estado de la historia en un libro de estado rodante y alimenta al modelo unicamente con el mensaje de sistema y la accion actual del jugador, sin realimentar pasajes previos del asistente.

## Capacidades

- Generacion de prosa narrativa en chino e ingles para escenarios de rol interactivo de multiples turnos.
- Estructuracion de la respuesta en bloques: prosa, estado publico (`[[attribute]]`) y acciones sugeridas (`[[interaction]]`).
- Progresion de la trama y reduccion de repeticiones gracias al entrenamiento DPO con pares anti-repeticion.
- Mantenimiento de coherencia de estado mediante la estrategia de libro de estado rodante (Arm C), implementada por la aplicacion llamante.
- Conversacion multi-turno con encabezado de sistema compacto de aproximadamente 605 caracteres.
- Capacidades generales heredadas del modelo base Qwen3-32B (razonamiento, codigo, matematicas) no estan validadas ni documentadas para este ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay interactivo por turnos en chino: el modelo esta entrenado especificamente para este escenario, con formato de respuesta que separa prosa, estado y acciones, lo que permite construir interfaces de juego conversacional con estado visible para el jugador.
- Motores de novela visual o ficcion interactiva: la estructura `[[attribute]]` / `[[interaction]]` facilita la integracion con sistemas de juego que necesitan leer el estado publico y ofrecer opciones de accion al usuario.
- Simulacion de personajes persistentes: mediante el libro de estado rodante de la estrategia Arm C, la aplicacion puede mantener la coherencia de un personaje a lo largo de decenas de turnos sin realimentar todo el historial, reduciendo el coste de contexto.
- Generacion de ficcion creativa asistida: el ajuste DPO anti-repeticion ayuda a evitar bucles de formulacion en sesiones largas de escritura colaborativa.
- Prototipado de experiencias conversacionales en chino: el modelo sirve como base para evaluar interfaces de rol antes de invertir en entrenamientos propios.
- Despliegue local en estaciones de trabajo: la version GGUF Q4_K_M (aproximadamente 18,4 GiB) permite ejecutar el modelo en llama.cpp o LM Studio en equipos con suficiente VRAM o memoria unificada, util para pruebas offline de guiones y dialogos.
- Investigacion sobre DPO multi-turno: los adaptadores SFT y DPO publicados por separado permiten reproducir y comparar ambas fases de entrenamiento sobre el mismo modelo base.

## Benchmarks y rendimiento

El autor no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). La unica evaluacion disponible es una comparacion ciega de 50 turnos ("Arm C") sobre un unico escenario en chino, con seis turnos muestreados (1, 9, 23, 27, 35 y 50) y dos jueces:

| Juez | Arm C (media) | Ventana deslizante original (media) |
|---|---:|---:|
| Gemini 4 Hydrogen | 85,5 | 50,5 |
| DeepSeek V4.1 Flash | 85,8 | 64,7 |

Ambos jueces favorecieron Arm C con un resultado de 5-1. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la version GGUF Q4_K_M ocupa aproximadamente 18,4 GiB, por lo que requiere al menos unos 20 GiB de VRAM o memoria unificada para cargar el modelo con margen para el contexto.
- En precision completa (fp16) el modelo de 32.762 millones de parametros requiere del orden de 65 GiB, lo que exige GPUs de 80 GB o configuraciones multi-GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para fp16; para la cuantizacion Q4_K_M, GPUs consumer de gama alta con 24 GB (RTX 3090, RTX 4090) pueden resultar ajustadas y dependeran de la longitud de contexto y del backend.
- Cabe en GPU consumer: la version Q4_K_M puede caber en GPUs de 24 GB solo con contextos reducidos y verificacion previa; en equipos con memoria unificada (por ejemplo, Apple Silicon de gama alta) es mas viable.
- Opciones de despliegue: llama.cpp y LM Studio para el GGUF; Transformers + PEFT para los adaptadores LoRA sobre Qwen/Qwen3-32B. No se documenta soporte especifico para vLLM o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roleplay Empire v7 (Qwen3-32B) | 32.762 millones | no disponible | Roleplay interactivo en chino, LoRA + DPO | Apache 2.0 | Adaptadores PEFT y GGUF Q4_K_M |
| Qwen3-32B (modelo base) | 32.762 millones | no disponible | Modelo generalista | Apache 2.0 | Pesos completos en Hugging Face |
| Roleplay Empire v5 (Qwen3-14B) | no disponible | no disponible | Roleplay interactivo, version anterior de la serie | Apache 2.0 | Pesos en Hugging Face |

La comparacion con alternativas de la misma categoria (otros fine-tunes de rol sobre Qwen3) no esta documentada con datos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- El autor reconoce que la evaluacion ciega cubre un unico escenario en chino y solo seis turnos muestreados; la revision completa de 50 turnos siguio detectando patrones de negociacion repetidos e inconsistencias en los titulos de los personajes.
- El modelo esta especializado en roleplay en chino e ingles; su uso para tareas generales de razonamiento, codigo o matematicas no esta validado y puede degradarse respecto al modelo base.
- Riesgo de alucinacion y de deriva narrativa en sesiones muy largas, especialmente si la aplicacion no implementa el libro de estado rodante de la estrategia Arm C.
- El formato de respuesta depende de un encabezado de sistema de aproximadamente 605 caracteres; desviarse de ese formato puede reducir la calidad de las respuestas.
- La reproduccion de la estrategia Arm C requiere que la aplicacion llamante mantenga el estado y construya los mensajes de cada turno, lo que anade complejidad de integracion.
- Los datos de entrenamiento son reducidos (284 registros SFT y 378 pares DPO), lo que limita la diversidad de escenarios cubiertos.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3-32B para cualquier restriccion adicional.
- No se documentan sesgos conocidos especificos del ajuste; los sesgos del modelo base Qwen3-32B pueden persistir.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuildmindAI/Roleplay-Empire-v7-Qwen3-32B
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Version v1 de la serie: https://huggingface.co/BuildmindAI/Roleplay-Empire-v1-Gemma4-E4B-LoRA
- Version v2 de la serie: https://huggingface.co/BuildmindAI/Roleplay-Empire-v2-Gemma4-E4B-LoRA
- Version v3 de la serie: https://huggingface.co/BuildmindAI/Roleplay-Empire-v3-Gemma4-E4B
- Version v4 de la serie: https://huggingface.co/BuildmindAI/Roleplay-Empire-v4-Qwen3-14B
- Version v4.2 DPO de la serie: https://huggingface.co/BuildmindAI/Roleplay-Empire-v4.2-Qwen3-14B-DPO
- Version v5 de la serie: https://huggingface.co/BuildmindAI/Roleplay-Empire-v5-Qwen3-14B
