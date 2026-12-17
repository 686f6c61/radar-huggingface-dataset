# mcemri/commenv-task-docs-seed2

## Resumen

`mcemri/commenv-task-docs-seed2` es un conjunto de checkpoints de investigación publicados por el usuario mcemri, consistentes en Qwen3-4B ajustado mediante aprendizaje por refuerzo (GRPO) para operar como un equipo de tres agentes que colaboran resolviendo preguntas de razonamiento multi-salto sobre documentos divididos. Cada agente recibe tres de nueve párrafos de Wikipedia y debe comunicarse con los otros a través de un tablero compartido durante un máximo de seis turnos para llegar a la respuesta correcta.

El modelo no es un producto final, sino una réplica con semilla distinta (`trainer.seed=43`) de un experimento previo (`mcemri/commenv-task-docs`). El interés radica en que evalúa si las ganancias de un ajuste RL multi-agente se reproducen al cambiar la semilla: en las tareas entrenadas (HotpotQA y MuSiQue) sí se replican, pero en tareas no vistas (HiddenBench, búsqueda en Wikipedia) no. El repositorio ocupa 151,8 GB e incluye múltiples checkpoints intermedios de hasta 120 pasos de entrenamiento.

La relevancia actual es metodológica: documenta con intervalos de confianza el efecto de la semilla en RL multi-agente y muestra que el equipo de tres agentes sigue rindiendo por debajo de un único agente con acceso a todos los párrafos (47,8% frente a 56,6% a 120 pasos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) |
| Parametros totales | ~4B (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (heredados del modelo base Qwen3-4B) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato Transformers); checkpoints del trainer en 4 shards |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only de aproximadamente 4.000 millones de parámetros. El ajuste se realiza con GRPO (Group Relative Policy Optimization), un algoritmo de RL sin crítico separado que compara respuestas dentro de un grupo para estimar ventajas. Se entrenan tres copias del modelo que actúan como agentes; cada una dispone de tres de nueve párrafos de Wikipedia y las preguntas requieren párrafos repartidos entre agentes distintos. Los agentes se comunican mediante un tablero compartido durante hasta seis turnos y cada uno debe emitir la respuesta final.

Los datos de entrenamiento provienen de las particiones de entrenamiento de HotpotQA y MuSiQue. El ajuste comenzó con 30 pasos, se continuó a 60 pasos con preguntas nuevas y finalmente a 120 pasos con 1.920 preguntas adicionales de las mismas fuentes. El repositorio publica checkpoints en pasos 10, 20, 30, 40, 50, 60, 80, 100 y 120 en formato Transformers (8,8 GB cada uno), además de los checkpoints del trainer en pasos 30, 60 y 120 (22,5 GB cada uno, con estado del optimizador). No se documentan innovaciones arquitectónicas propias: la contribución es el protocolo de entrenamiento multi-agente y su evaluación con múltiples semillas.

## Capacidades

- Generación de texto y razonamiento multi-salto sobre documentos divididos entre agentes.
- Comunicación multi-agente a través de un tablero compartido con un límite de seis turnos.
- Resolución de preguntas HotpotQA y MuSiQue en modo equipo (tres agentes) o en modo agente único con todos los párrafos.
- Capacidad de responder de forma individual cada agente al final del episodio.
- Capacidades heredadas del modelo base Qwen3-4B (generación, código, matemáticas, multilingüismo) no verificadas en esta ficha.
- No se documenta soporte de tool calling, function calling, visión ni audio.
- No se documenta modo de razonamiento extendido (etiquetas think) en la información proporcionada.

## Casos de uso

- Investigación en RL multi-agente: usar los checkpoints para reproducir y comparar el efecto de la semilla en protocolos de comunicación entre agentes, con métricas ya publicadas (HotpotQA 53%, MuSiQue 34% a 30 pasos).
- Estudio de comunicación emergente: analizar los mensajes intercambiados en el tablero compartido para caracterizar cómo se reparte la información entre agentes con vistas parciales.
- Evaluación de brechas entre entrenamiento y generalización: comparar el rendimiento en HotpotQA/MuSiQue frente a HiddenBench y búsqueda en Wikipedia para medir transferencia.
- Línea base para nuevos algoritmos de RL multi-agente: los checkpoints en pasos 10 a 120 permiten estudiar la curva de aprendizaje y comparar con variantes propias.
- Análisis del coste de la coordinación: comparar el equipo de tres agentes (47,8% a 120 pasos) con un agente único con todos los párrafos (56,6%) para cuantificar la penalización por comunicación.
- Reproducibilidad de experimentos: los checkpoints del trainer en pasos 30, 60 y 120 permiten continuar el entrenamiento y verificar los resultados publicados.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentaje de agentes con la respuesta correcta jugando como equipo):

| Conjunto | Antes del RL | 30 pasos | 60 pasos | 120 pasos |
|---|---|---|---|---|
| HotpotQA (400 preguntas reservadas) | 43% | 53% | no disponible | no disponible |
| MuSiQue (400 preguntas reservadas) | 28% | 34% | no disponible | no disponible |
| HotpotQA + MuSiQue (800 preguntas) | 36% | 43% | 45% | 47,8% |
| Un agente con los nueve párrafos (mismo conjunto de 800) | 53% | 55% | 55% | 56,6% |

Otros datos publicados:

- A 120 pasos, los tres agentes aciertan en el 42,8% de los equipos (40,8% a 60 pasos; +2,0 puntos, intervalo del 95% de -0,9 a 4,9).
- La ganancia del equipo a 120 pasos frente a 60 es de +2,7 puntos (intervalo del 95% de 0,2 a 5,2).
- Media de las dos semillas a 120 pasos: 49,7% de agentes correctos como equipo (+2,4 puntos frente a 60 pasos, intervalo de 0,7 a 4,0).
- Tareas no entrenadas: HiddenBench 34% antes y 37% en esta semilla (la primera semilla alcanzó 45%); búsqueda en Wikipedia 36% antes y 38% en esta semilla (la primera semilla alcanzó 41%).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: alrededor de 8-9 GB para el modelo de 4B (los safetensors publicados ocupan 8,8 GB).
- GPU recomendadas: A100, H100, L40S o RTX 4090 para inferencia; para continuar el entrenamiento con los checkpoints del trainer (22,5 GB con optimizador) se recomienda al menos una GPU de 40-80 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con holgura en bf16; en GPUs de 12-16 GB con cuantización a 8 o 4 bits (no se publican versiones cuantizadas).
- Opciones de despliegue: Transformers con `AutoModelForCausalLM.from_pretrained` usando el subdirectorio `export/global_step_N/policy`; vLLM, TGI o llama.cpp son compatibles con el formato Transformers de Qwen3-4B, aunque no se documenta su uso en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcemri/commenv-task-docs-seed2 | ~4B | no disponible | 47,8% equipo en 800 preguntas a 120 pasos | Apache-2.0 | Hugging Face |
| mcemri/commenv-task-docs (semilla 1) | ~4B | no disponible | 55% HotpotQA, 37% MuSiQue a 30 pasos; 45% HiddenBench | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | ~4B | no disponible | 36% equipo en 800 preguntas antes del RL | Apache-2.0 | Hugging Face |

La comparación relevante es con la primera semilla del mismo experimento y con el modelo base sin ajustar. No se dispone de comparativas con otros modelos multi-agente de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Checkpoints de investigación, no un producto: no están pensados para uso en producción.
- El equipo de tres agentes rinde por debajo de un agente único con todos los párrafos (8,9 puntos de diferencia a 120 pasos), por lo que el protocolo de comunicación no compensa la pérdida de contexto.
- Las ganancias en tareas no entrenadas no se replican entre semillas (HiddenBench 45% en la primera semilla frente a 37% en esta), lo que indica alta varianza y poca generalización.
- Riesgo de alucinación no evaluado en la información proporcionada; el modelo responde preguntas sobre documentos y puede emitir respuestas incorrectas con confianza.
- Sesgos conocidos: no disponibles; se heredan los del modelo base Qwen3-4B.
- Idiomas soportados: no disponibles en la información proporcionada; los datos de entrenamiento (HotpotQA, MuSiQue) son en inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el estado de checkpoint de investigación y la falta de evaluación de seguridad desaconsejan su uso en producción.
- El repositorio ocupa 151,8 GB por la acumulación de checkpoints; descargar solo el subdirectorio `export/global_step_N/policy` necesario.
- Los archivos `trainer_state.pt` no están incluidos, lo que puede complicar la reanudación exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-docs-seed2
- Primera semilla del experimento: https://huggingface.co/mcemri/commenv-task-docs
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
