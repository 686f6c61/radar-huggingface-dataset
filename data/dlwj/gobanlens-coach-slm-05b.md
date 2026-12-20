# dlwj/gobanlens-coach-slm-05b

## Resumen

GobanLens Coach SLM 0.5B es un modelo de lenguaje pequeno (SLM) derivado de Qwen2.5-0.5B, publicado por el usuario dlwj bajo el identificador `dlwj/gobanlens-coach-slm-05b`. Esta especializado en el juego del Go (weiqi) y disenado para actuar como entrenador o asistente conversacional sobre partidas, con un enfoque explicito en evitar alucinaciones sobre el tablero (el autor reporta una tasa de "badAnchors" del 0 % en su conjunto de evaluacion Blind-60).

El modelo se ha ajustado mediante una combinacion de SFT y GRPO (RLVR, aprendizaje por refuerzo con recompensa verificable) y se distribuye en formato ONNX cuantizado simetricamente a Q4 con `MatMulNBits` (`block_size=32`), pensado para ejecutarse en el navegador mediante WebGPU. Su relevancia practica radica en que demuestra un flujo completo de especializacion de un SLM de 0,5B para una tarea de dominio muy concreto, con distribucion ligera (277 MB en ONNX Q4) y despliegue en cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B) |
| Parametros totales | 0,5B (aproximadamente, segun el identificador del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4 simetrica (`MatMulNBits`, `block_size=32`), slabs TiedW8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`gobanlens_coach_05b_q4.onnx`, 277,09 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only con atencion causal estandar y atencion por ventana deslizante en algunas capas (caracteristica de la familia Qwen2.5), aunque la model card no detalla la configuracion exacta de capas ni la longitud de contexto efectiva tras el ajuste. Sobre esa base se ha realizado un proceso de especializacion en dos fases: primero un ajuste supervisado (SFT) y despues un ajuste con GRPO (Group Relative Policy Optimization) en el marco de RLVR (Reinforcement Learning with Verifiable Rewards).

La innovacion tecnica destacable es el uso de recompensas verificables para penalizar afirmaciones incorrectas sobre el estado del tablero (los llamados "badAnchors"), lo que se refleja en las metricas reportadas: la tasa de zero-hallucination en Blind-60 pasa del 90,0 % en el paso 0 al 100,0 % tras SFT, se mantiene en 100,0 % tras GRPO y baja ligeramente al 100,0 % en ORT Q4 (el autor indica 100,0 % tambien en la version cuantizada). La puntuacion compuesta (Blind-60 Composite) evoluciona de 0,5819 en el paso 0 a 1,0000 tras SFT y GRPO, y 0,9980 en ORT Q4. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno orientada a explicar posiciones, jugadas y conceptos de Go.
- Razonamiento sobre el estado del tablero con anclaje verificable (el modelo cita coordenadas y elementos del tablero y el autor mide la tasa de anclajes erroneos).
- Ajuste fino con RLVR/GRPO para reducir alucinaciones en el dominio del Go.
- Ejecucion en navegador mediante ONNX Runtime Web y WebGPU, con cuantizacion Q4 simetrica.
- Capacidades multilingues: no disponibles (la model card no las documenta).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente.
- Capacidades especiales: no disponibles (no se mencionan vision, audio ni modo de pensamiento).

## Casos de uso

- Entrenador de Go en navegador: el modelo se carga como ONNX Q4 (277 MB) en una aplicacion web con WebGPU y responde preguntas del usuario sobre la partida en curso sin enviar datos a un servidor, gracias a que la inferencia ocurre en el cliente.
- Analisis de jugadas tras una partida: el modelo puede explicar por que una jugada concreta fue buena o mala, citando coordenadas del tablero, con la garantia de anclaje verificable que el autor reporta (0 % de anclajes erroneos en Blind-60).
- Asistente educativo para principiantes: conversaciones guiadas sobre conceptos basicos (atari, ko, ojos, joseki) aprovechando el ajuste SFT sobre un modelo base de 0,5B, suficiente para respuestas cortas y contextualizadas.
- Integracion en aplicaciones de analisis de partidas SGF: el modelo puede recibir el estado del tablero como contexto y generar comentarios en lenguaje natural sobre momentos clave, con la ventaja de un tamano reducido que permite desplegarlo junto a un motor de analisis.
- Prototipado rapido de asistentes de dominio: el pipeline SFT + GRPO + exportacion a ONNX Q4 documentado por el autor sirve como plantilla para especializar otros SLM en tareas con recompensas verificables.
- Evaluacion de tecnicas de RLVR: el modelo y sus metricas (Blind-60 Composite, badAnchors) permiten reproducir y comparar el efecto de SFT frente a GRPO en un dominio acotado.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son las metricas internas del autor sobre el conjunto Blind-60:

| Metrica | Step-0 | SFT | GRPO | ORT Q4 |
|---|---|---|---|---|
| Blind-60 Zero-Hallucination (`badAnchors == 0`) | 90,0 % | 100,0 % | 100,0 % | 100,0 % |
| Blind-60 Composite | 0,5819 | 1,0000 | 1,0000 | 0,9980 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo ONNX Q4 ocupa 277,09 MB, por lo que la huella de memoria del modelo ronda los 300 MB, mas el overhead de activaciones y del runtime (no cuantificado en la model card).
- GPU recomendadas: no disponibles. El despliegue objetivo es WebGPU en navegador, lo que implica GPUs de consumo integradas o dedicadas con soporte WebGPU.
- Cabe en GPU de consumo: si, dado el tamano del archivo Q4 (277 MB), es compatible con practicamente cualquier GPU moderna con WebGPU, incluidas integradas.
- Opciones de despliegue: ONNX Runtime Web con WebGPU (objetivo principal documentado); el formato ONNX tambien permite otros runtimes de ONNX Runtime, aunque no se documentan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GobanLens Coach SLM 0.5B | 0,5B | No disponible | Entrenador de Go, ONNX Q4 WebGPU | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-0.5B (base) | 0,5B | No disponible en la informacion | Modelo generalista | Apache 2.0 | Ampliamente disponible |
| Alternativas especializadas en Go | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con otros modelos especializados en Go no esta disponible en la informacion proporcionada. Frente a su base Qwen2.5-0.5B, la diferencia principal es el ajuste SFT + GRPO con recompensas verificables y la exportacion a ONNX Q4 para WebGPU.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen2.5-0.5B hereda los sesgos del modelo base, no documentados en la model card.
- Riesgo de alucinacion: el autor reporta 0 % de anclajes erroneos en Blind-60, pero se trata de un conjunto interno de 60 casos; no hay evaluacion independiente ni datos fuera de ese conjunto.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados; el modelo base Qwen2.5-0.5B tiene una ventana limitada en comparacion con modelos mayores.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni evaluacion externa; el repo ocupa 0,3 GB y solo se documenta el archivo ONNX Q4, sin pesos en safetensors ni GGUF; la fecha de creacion indicada (2026-12-20) debe verificarse antes de confiar en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/dlwj/gobanlens-coach-slm-05b
