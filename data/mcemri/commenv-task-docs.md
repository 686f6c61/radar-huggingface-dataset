# mcemri/commenv-task-docs

## Resumen

`mcemri/commenv-task-docs` es un conjunto de checkpoints de investigación publicados por el usuario mcemri, consistentes en Qwen3-4B ajustado mediante aprendizaje por refuerzo (GRPO) para resolver tareas de razonamiento multiagente sobre documentos divididos. El escenario de entrenamiento (run `task_docs`) instancia tres copias del modelo, cada una con tres de nueve párrafos de Wikipedia, que deben comunicarse a través de un tablero compartido durante un máximo de seis turnos para que cada agente emita la respuesta correcta. Las preguntas de entrenamiento proceden de HotpotQA y MuSiQue (2.000 en la primera fase).

El interés del repositorio es metodológico: documenta cómo evoluciona la precisión en equipo frente a la de un único agente con acceso a todo el contexto, con curvas de entrenamiento hasta 120 pasos y evaluaciones en conjuntos reservados (400 preguntas por dataset) más pruebas de generalización en HiddenBench y puzles lógicos divididos. Los propios autores lo describen explícitamente como checkpoints de investigación, no como un producto listo para producción.

El modelo base es Qwen3-4B (Apache-2.0), por lo que hereda su arquitectura transformer densa de 4.000 millones de parámetros y su tokenizador. El repositorio ocupa 200,1 GB debido a que incluye tanto los pesos exportados en formato Transformers (8,8 GB por checkpoint) como los estados del entrenador (22,5 GB por checkpoint en cuatro shards).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-4B) |
| Parametros totales | 4.000 millones (heredados de Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en fp/bf16; no hay GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato Transformers); checkpoints del entrenador en 4 shards |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B sin ajuste supervisado previo y se entrena con GRPO (Group Relative Policy Optimization) durante 30 pasos iniciales sobre 2.000 preguntas de las particiones de entrenamiento de HotpotQA y MuSiQue. El entorno de comunicación (`commenv`) simula tres agentes, cada uno con tres de nueve párrafos de Wikipedia; los párrafos necesarios para responder están repartidos entre agentes distintos, que intercambian mensajes en un tablero compartido durante hasta seis turnos antes de emitir cada uno su respuesta. La recompensa se calcula sobre la corrección de las respuestas individuales y del equipo.

El entrenamiento se prolongó en dos fases adicionales: el 2026-12-02 hasta el paso 60 con preguntas nuevas, y el 2026-12-03 hasta el paso 120 con 1.920 preguntas adicionales de las mismas fuentes. El repositorio publica exportaciones en Transformers en los pasos 10, 20, 30, 40, 50, 60, 80, 100 y 120, además de checkpoints del entrenador (pesos y estado del optimizador) en los pasos 10, 20, 30, 60 y 120. No se mencionan innovaciones arquitectónicas propias: el cambio respecto al modelo base es exclusivamente de ajuste por refuerzo.

## Capacidades

- Generación de texto y razonamiento multi-turno en el rol de agente dentro de un entorno de comunicación estructurado.
- Comunicación mediante un tablero compartido con otros agentes (hasta seis turnos por episodio).
- Resolución de preguntas de razonamiento multi-salto sobre documentos divididos (HotpotQA, MuSiQue).
- Generalización a tareas de decisión grupal no vistas en entrenamiento (HiddenBench) y a puzles lógicos divididos.
- Emisión de una respuesta final individual tras la fase de comunicación.
- Capacidades heredadas de Qwen3-4B (generación, código, matemáticas, etiquetas think) no verificadas específicamente en este ajuste.
- No se documenta soporte de tool calling, visión, audio ni agentes genéricos fuera del entorno `commenv`.

## Casos de uso

- Investigación en aprendizaje por refuerzo multiagente: el repositorio permite reproducir y extender el entrenamiento GRPO con el entorno `commenv`, comparando checkpoints en los pasos 10 a 120 para estudiar la dinámica de coordinación.
- Estudio de protocolos de comunicación entre LLM: los checkpoints permiten analizar qué mensajes emergen en el tablero compartido y cómo afectan a la precisión del equipo frente al agente único con contexto completo.
- Evaluación de razonamiento multi-salto distribuido: útil para medir la brecha entre un agente con todos los documentos (57,1% en el paso 120) y un equipo de tres con documentos repartidos (51,6%).
- Benchmarking de métodos de RL para coordinación: sirve como línea base para comparar GRPO con otras técnicas (DPO, SFT, RL con recompensas de equipo) en el mismo entorno.
- Análisis de generalización fuera de distribución: los resultados en HiddenBench (34% a 45%) y en puzles lógicos divididos (25% a 33%) permiten estudiar transferencia de habilidades de coordinación.
- Docencia y divulgación: ejemplo reproducible de un pipeline completo de RL con verificación de recompensas sobre datasets públicos de QA multi-salto.
- No se recomienda su uso como asistente generalista en producción: los propios autores lo etiquetan como checkpoints de investigación.

## Benchmarks y rendimiento

| Evaluacion | Base (paso 0) | Paso 30 | Paso 60 | Paso 120 |
|---|---|---|---|---|
| HotpotQA, equipo (400 preguntas reservadas) | 43% | 55% | no disponible | no disponible |
| MuSiQue, equipo (400 preguntas reservadas) | 28% | 37% | no disponible | no disponible |
| HiddenBench, decision grupal | 34% | 45% | no disponible | no disponible |
| Puzles logicos divididos, agentes totalmente correctos | 25% | 33% | no disponible | no disponible |
| HotpotQA, agente unico con 9 parrafos | 59% | 60% | no disponible | no disponible |
| 800 preguntas reservadas (HotpotQA + MuSiQue), equipo | 36% | 46% | 49,6% | 51,6% |
| 800 preguntas reservadas, agente unico con 9 parrafos | 53% | 54% | 55,4% | 57,1% |
| 800 preguntas reservadas, los tres agentes correctos | no disponible | no disponible | 44,0% | 47,4% |

El paso 120 mejora +2,0 puntos sobre el paso 60 en precisión de equipo (intervalo de confianza del 95%: -0,3 a 4,3) y +3,4 puntos en equipos con los tres agentes correctos (0,5 a 6,1). La brecha entre equipo y agente único con todo el contexto se mantiene en torno a 5,5-5,8 puntos. En el paso 100 la precisión de equipo fue del 50,0% y en el paso 80 del 49,2%.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,8 GB por checkpoint en precisión nativa (bf16/fp16); aproximadamente 5-6 GB en cuantización de 8 bits y 2,5-3 GB en 4 bits, aunque el repositorio no publica pesos cuantizados.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para servir varios agentes en paralelo (tres copias del modelo en un mismo entorno `commenv` requieren ~27 GB en bf16).
- Compatible con GPU de consumo: una RTX 4090 (24 GB) puede alojar un agente en bf16 o los tres en cuantización de 8 bits; una RTX 3090/4080 (16 GB) permite un agente en bf16 o tres en 4 bits.
- Opciones de despliegue: Transformers (carga directa con `AutoModelForCausalLM` desde el subdirectorio `export/global_step_X/policy`), vLLM o TGI para servir el checkpoint exportado. No hay GGUF ni integración con Ollama o llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada. El repositorio ocupa 200,1 GB por incluir estados del entrenador; para inferencia solo hace falta descargar el subdirectorio del checkpoint deseado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcemri/commenv-task-docs | 4.000 M | no disponible | RL multiagente sobre Qwen3-4B | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4.000 M | no disponible | LLM generalista | Apache-2.0 | Hugging Face |
| Otros runs de la serie commenv | no disponible | no disponible | RL multiagente (puzles lógicos y otras tareas) | no disponible | mismo autor, no listados en la informacion |

La comparación más directa es contra Qwen3-4B sin ajustar: el ajuste GRPO mejora la precisión en equipo de 36% a 51,6% en las 800 preguntas reservadas, a costa de una ligera mejora también en el agente único (53% a 57,1%), lo que sugiere que el entrenamiento refuerza habilidades de razonamiento general además de la coordinación. No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) para comparar con otros modelos de 4.000 millones de parámetros.

## Limitaciones y advertencias

- Checkpoint de investigación: los autores indican explícitamente que no es un producto; no hay garantías de robustez ni de comportamiento fuera del entorno `commenv`.
- Sesgos: no se documentan análisis de sesgo; al derivar de Qwen3-4B hereda los sesgos del modelo base.
- Alucinación: el modelo responde preguntas de QA multi-salto con tasas de error del 43-48% en equipo, por lo que no es fiable como sistema de respuesta sin verificación.
- Contexto e idioma: la información proporcionada no detalla la ventana de contexto efectiva tras el ajuste ni los idiomas soportados; los datos de entrenamiento son en inglés (HotpotQA, MuSiQue).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3-4B impone sus propios términos; conviene revisar la licencia del base model antes de desplegar.
- Entrenamiento limitado: solo 120 pasos de GRPO sobre unos 3.920 ejemplos en total; el rendimiento en dominios distintos a QA multi-salto no está caracterizado.
- El repositorio de 200,1 GB incluye estados del entrenador innecesarios para inferencia; descargar solo el subdirectorio `export/global_step_X/policy` (8,8 GB) es imprescindible para un uso práctico.
- No se publican pesos cuantizados ni formatos GGUF, lo que limita el despliegue en entornos con poca VRAM sin cuantización manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-docs
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
