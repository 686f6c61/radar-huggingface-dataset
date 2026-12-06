# mcemri/commenv-task-pile

## Resumen

`mcemri/commenv-task-pile` es un checkpoint de investigación derivado de Qwen3-4B (4.000 millones de parámetros, licencia Apache-2.0) que ha sido ajustado con aprendizaje por refuerzo (GRPO) durante 30 pasos para operar como un equipo de tres agentes que colaboran en tareas de razonamiento multi-hop sobre un conjunto de 108 párrafos de Wikipedia. El problema que aborda es concreto: responder preguntas de HotpotQA y MuSiQue cuando la pila de documentos supera la ventana de contexto que un agente puede leer en una sola llamada (8.192 tokens). Cada una de las tres copias del modelo retiene 36 párrafos y se comunica con las otras mediante un tablero compartido durante un máximo de seis turnos, con publicaciones de hasta 96 tokens.

El modelo no es un producto: el autor lo describe explícitamente como checkpoints de investigación. Su relevancia radica en que documenta un resultado negativo interesante para la comunidad de sistemas multiagente: entrenar un equipo sobre la pila no supera a un único agente que lee la pila por partes en varias llamadas. En las 800 preguntas reservadas, el equipo entrenado acierta un 36,7 % frente al 41,4 % del agente único con lectura fragmentada (diferencia de -2,0 puntos, intervalo del 95 % de -4,9 a 0,9).

La arquitectura subyacente es la de Qwen3-4B, un transformer denso de la familia Qwen3, con modo de razonamiento configurable (etiquetas think) y ventana de contexto nativa de 32.768 tokens en el modelo base, aunque en este ajuste el autor limita la lectura por llamada a 8.192 tokens. El repositorio ocupa 33 GB e incluye tanto los pesos exportados en safetensors (8,8 GB) como el checkpoint del entrenador con estado del optimizador (22,5 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B) con ajuste GRPO |
| Parametros totales | 4.000 millones (aproximado, heredado de Qwen3-4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; 8.192 tokens por llamada en el entorno de entrenamiento |
| Tipos de cuantizacion | No disponible (el repo solo publica safetensors en precisión original) |
| Idiomas soportados | No disponible (el modelo base Qwen3-4B soporta multiples idiomas, pero la model card no lo detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (export/global_step_30/policy, 8,8 GB) y checkpoint del entrenador (ckpt/global_step_30, 22,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso con atención estándar y modo de razonamiento activable mediante etiquetas think. Sobre esa base, el autor aplica GRPO (Group Relative Policy Optimization) durante 30 pasos, partiendo del modelo sin entrenar. El entorno de entrenamiento simula un equipo de tres agentes: cada copia del modelo recibe 36 de los 108 párrafos de Wikipedia asociados a una pregunta de HotpotQA o MuSiQue, y los agentes se comunican a través de un tablero compartido durante un máximo de seis turnos, con mensajes de hasta 96 tokens. La recompensa se asigna únicamente a la respuesta final de cada agente, no a la calidad de la comunicación intermedia.

Los datos de entrenamiento son las 2.000 preguntas de `mcemri/commenv-task-docs` (que en su ejecución original usa 9 párrafos por pregunta) ampliadas con la pila de 108 párrafos. No se documenta el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de esa descripción. La innovación técnica destacable no es arquitectónica sino metodológica: el experimento mide si el entrenamiento con RL de un protocolo de comunicación multiagente aporta ventaja frente a la lectura fragmentada por un solo agente, y la conclusión publicada es que no la aporta de forma consistente.

## Capacidades

- Generación de texto y razonamiento multi-hop sobre documentos: responde preguntas que requieren combinar información de dos a cuatro párrafos dispersos.
- Comunicación multiagente: emite y consume mensajes de hasta 96 tokens en un tablero compartido durante hasta seis turnos.
- Razonamiento con etiquetas think: hereda el modo de razonamiento de Qwen3-4B.
- Lectura fragmentada de documentos: puede procesar la pila por partes en llamadas sucesivas de hasta 8.192 tokens.
- Respuesta final con recompensa propia: cada agente del equipo produce su propia respuesta evaluable.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión, audio o multimodalidad: no disponibles.
- Capacidades multilingües específicas: no documentadas en la model card.

## Casos de uso

- Investigación en sistemas multiagente: sirve como checkpoint de referencia para reproducir el experimento de comunicación por tablero compartido y comparar con el agente único (`mcemri/commenv-task-pile-alone`) y con la segunda semilla (`mcemri/commenv-task-pile-seed2`).
- Estudio de protocolos de comunicación entre agentes: permite analizar cómo evoluciona la calidad de los mensajes de 96 tokens tras 30 pasos de GRPO y si la recompensa final incentiva comunicación útil o redundante.
- Evaluación de arquitecturas de lectura fragmentada: útil para comparar el rendimiento de un equipo de tres agentes frente a un solo agente que hace seis llamadas con notas propias sobre el mismo corpus.
- Reproducción de resultados de razonamiento multi-hop: con las 800 preguntas reservadas (400 HotpotQA, 400 MuSiQue) y los archivos de resultados del repositorio de código, se puede replicar la tabla de aciertos publicada.
- Docencia sobre RLHF/GRPO: el checkpoint del entrenador (22,5 GB con estado del optimizador) permite continuar el entrenamiento y mostrar el efecto de pasos adicionales.
- Análisis de coste computacional en sistemas multiagente: el experimento cuantifica que tres copias del modelo más comunicación no superan a un agente único con varias llamadas, dato relevante para decisiones de despliegue en producción.

## Benchmarks y rendimiento

Resultados sobre 800 preguntas reservadas (400 HotpotQA, 400 MuSiQue) con 108 párrafos. Porcentaje de respuestas correctas:

| Configuracion | Sin entrenar | Este modelo | Segunda semilla |
|---|---|---|---|
| Un agente del equipo de tres | 29,6 % | 36,7 % | 31,4 % |
| Un agente único leyendo la pila por partes (6 llamadas, con notas) | 41,4 % | 38,8 % | 41,0 % |
| Un agente único con la parte de la pila que cabe en una llamada | 30,1 % | 29,5 % | 28,5 % |
| Un agente único con los 108 párrafos completos | 43,0 % | 46,8 % | 44,6 % |

Comparaciones con intervalos de confianza al 95 % (10.000 remuestreos de las 800 preguntas):

| Comparacion | Diferencia | Intervalo 95 % |
|---|---|---|
| Equipo entrenado vs. equipo sin entrenar (este modelo) | +7,1 puntos | 4,5 a 9,9 |
| Equipo entrenado vs. equipo sin entrenar (segunda semilla) | +1,8 puntos | -0,7 a 4,3 |
| Equipo entrenado vs. equipo sin entrenar (media de dos semillas) | +4,5 puntos | 2,2 a 6,8 |
| Equipo entrenado vs. agente único fragmentado (este modelo) | -2,0 puntos | -4,9 a 0,9 |
| Equipo entrenado vs. agente único fragmentado (media de dos semillas) | -5,8 puntos | -7,9 a -3,7 |

El equipo entrenado sobre 9 párrafos acierta un 36,5 % con 108 párrafos (media de tres semillas); las dos semillas entrenadas sobre la pila quedan 2,4 puntos por debajo (intervalo 0,8 a 4,1).

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (bf16/fp16): aproximadamente 8-9 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, 12-16 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 4-5 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones basadas en el tamaño del modelo base, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en precisión original; RTX 4060 Ti 16 GB o superiores para cuantizaciones.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 con contexto corto, y en 8 GB o más con cuantización de 8 o 4 bits.
- Opciones de despliegue: Transformers (carga documentada con `AutoModelForCausalLM` y `subfolder="export/global_step_30/policy"`), vLLM y TGI para servir el modelo base; llama.cpp y Ollama requerirían conversión a GGUF, no publicada en el repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcemri/commenv-task-pile | 4.000 M | 8.192 tokens por llamada en entrenamiento (32.768 en base) | Equipo de 3 agentes con GRPO sobre pila de 108 párrafos | Apache-2.0 | Hugging Face, 0 descargas |
| mcemri/commenv-task-pile-alone | 4.000 M | 8.192 tokens por llamada | Un agente entrenado a responder en una llamada | Apache-2.0 | Hugging Face |
| mcemri/commenv-task-pile-seed2 | 4.000 M | 8.192 tokens por llamada | Segunda semilla del mismo experimento | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4.000 M | 32.768 tokens | Modelo base denso con modo de razonamiento | Apache-2.0 | Hugging Face |

La comparación relevante es interna al experimento: el equipo entrenado (36,7 %) queda por debajo del agente único fragmentado (38,8 %) y del agente único con la pila completa (46,8 %). Frente al modelo base sin ajustar como equipo (29,6 %), la mejora es de +7,1 puntos.

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un producto: el autor lo declara explícitamente y no hay garantías de robustez fuera del entorno de entrenamiento.
- Resultado negativo documentado: el equipo entrenado no supera a un agente único que lee la pila por partes en varias llamadas (-2,0 puntos, intervalo -4,9 a 0,9), lo que cuestiona la utilidad del protocolo de comunicación aprendido.
- La segunda semilla no muestra mejora significativa frente al equipo sin entrenar (+1,8 puntos, intervalo -0,7 a 4,3), lo que indica alta varianza entre ejecuciones.
- Solo 30 pasos de GRPO: el ajuste es muy corto y los pesos pueden estar lejos de converger.
- Entrenado exclusivamente sobre HotpotQA y MuSiQue con párrafos de Wikipedia en inglés; el rendimiento en otros dominios o idiomas no está evaluado.
- Riesgo de alucinación: no se reportan métricas de fidelidad factual más allá del acierto en la respuesta final; el modelo puede generar respuestas plausibles pero incorrectas.
- Sesgos conocidos: no documentados en la model card; hereda los sesgos del corpus de Wikipedia y de Qwen3-4B.
- Licencia Apache-2.0 permite uso comercial, pero el estado de investigación y la falta de evaluación fuera del benchmark desaconsejan su despliegue en producción.
- El repo incluye 22,5 GB de checkpoint del entrenador que solo es necesario para continuar el entrenamiento; descargarlo completo no es necesario para inferencia.
- El archivo `trainer_state.pt` no está incluido, lo que puede complicar la reanudación exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-pile
- Segunda semilla: https://huggingface.co/mcemri/commenv-task-pile-seed2
- Agente único entrenado: https://huggingface.co/mcemri/commenv-task-pile-alone
- Dataset de preguntas de entrenamiento: https://huggingface.co/mcemri/commenv-task-docs
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Código, archivos de resultados y conversaciones puntuadas: https://github.com/mert-cemri/mas_research (carpeta `marl`)
