# mcemri/commenv-task-docs-alone

## Resumen

`mcemri/commenv-task-docs-alone` es un checkpoint de investigación derivado de Qwen/Qwen3-4B, publicado por el investigador mcemri (Mert Cemri). No es un producto ni un modelo de propósito general: es el brazo de control de un experimento de aprendizaje por refuerzo multiagente. En concreto, se afina Qwen3-4B con GRPO durante 30 pasos para que actúe como un único agente que recibe los nueve párrafos de Wikipedia asociados a una pregunta y emite una respuesta final. Su pareja experimental es `mcemri/commenv-task-docs`, donde tres copias del mismo modelo se entrenan como equipo con un tablero compartido.

El problema que aborda es metodológico: aislar el efecto de la coordinación frente al del entrenamiento individual. Con el mismo presupuesto de cómputo (96 preguntas por paso, 8 repeticiones por pregunta), el modelo entrenado en solitario mejora como lector individual (60 % de acierto frente al 53 % del modelo sin entrenar) pero rinde peor como miembro de un equipo (42 % frente al 46 % del modelo entrenado en equipo). El checkpoint es relevante para quienes investigan sistemas multiagente basados en LLM, ya que ofrece una línea base reproducible con resultados y conversaciones puntuadas publicadas.

Arquitectura y tamaño heredados de Qwen3-4B: transformer denso de aproximadamente 4 000 millones de parámetros. El repositorio ocupa 50,6 GB porque incluye tres exportaciones en safetensors (pasos 10, 20 y 30, 8,8 GB cada una) más el checkpoint del entrenador con estado del optimizador (22,5 GB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B) |
| Parámetros totales | ~4 000 millones (modelo base Qwen3-4B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (la del modelo base Qwen3-4B no se detalla aquí) |
| Tipos de cuantización | no disponible (el autor solo publica pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el entrenamiento usa HotpotQA y MuSiQue, en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) en `export/global_step_{10,20,30}/policy`; checkpoint del entrenador en `ckpt/global_step_30` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de tipo decoder-only, y se afina con aprendizaje por refuerzo mediante GRPO (Group Relative Policy Optimization). El entrenamiento dura 30 pasos y arranca desde el modelo sin entrenar, no desde un SFT previo. Cada paso contiene 96 preguntas con 8 repeticiones (plays) por pregunta, igualando el presupuesto de cómputo del experimento en equipo. La recompensa se calcula únicamente sobre la respuesta final del propio agente, sin señal de coordinación.

Los datos de entrenamiento provienen de las particiones de entrenamiento de HotpotQA y MuSiQue, dos benchmarks de question answering multi-hop sobre Wikipedia. En este brazo del experimento, el agente recibe los nueve párrafos de contexto de una vez y produce una única respuesta, en contraste con el brazo de equipo, donde tres agentes reciben tres párrafos cada uno y comparten un tablero. La evaluación se realiza sobre 800 preguntas reservadas (400 de HotpotQA y 400 de MuSiQue).

## Capacidades

- Question answering multi-hop sobre documentos: recibe un conjunto de párrafos de Wikipedia y genera una respuesta final.
- Razonamiento sobre evidencia distribuida en varios documentos, con los nueve párrafos disponibles en el contexto.
- Generación de texto y respuesta en formato de conversación heredada de Qwen3-4B.
- Capacidad multilingüe heredada del modelo base, aunque el ajuste se ha realizado exclusivamente con datos en inglés.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico multi-paso en la información disponible.
- No se documenta modo de razonamiento explícito (etiquetas think) en el ajuste, aunque el modelo base Qwen3 sí lo incorpora.

## Casos de uso

- Investigación en sistemas multiagente: sirve como línea base de un solo agente para comparar contra configuraciones de equipo con el mismo presupuesto de entrenamiento y la misma semilla.
- Estudio de dinámicas de coordinación: permite medir si el entrenamiento individual degrada el rendimiento cuando el modelo se inserta después en un equipo de tres agentes (42 % frente a 46 % del modelo entrenado en equipo).
- Reproducción de experimentos de RL con GRPO: el repositorio incluye checkpoints intermedios (pasos 10, 20 y 30) y el estado del optimizador para continuar el entrenamiento.
- Evaluación de QA multi-hop: útil para analizar el comportamiento de un lector único sobre HotpotQA y MuSiQue con contexto completo de nueve párrafos.
- Análisis de recompensas y curvas de aprendizaje: los archivos de resultados y las conversaciones puntuadas del repositorio de GitHub permiten auditar cómo evoluciona el acierto por paso.
- Docencia y divulgación: ejemplo reproducible y de tamaño moderado (4B) para explicar diferencias entre entrenamiento individual y cooperativo en LLM.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 800 preguntas reservadas (400 HotpotQA, 400 MuSiQue):

| Configuración | Sin entrenar | Este modelo (solo) | Entrenado en equipo (misma semilla) |
|---|---|---|---|
| Un agente con los nueve párrafos: acierto | 53 % | 60 % | 54 % |
| Agente en equipo de tres (tres párrafos cada uno, tablero compartido): acierto | 36 % | 42 % | 46 % |
| Equipos con los tres agentes acertando | 25 % | 31 % | 38 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (bf16/fp16): en torno a 8-9 GB para los pesos de un checkpoint de 4B, más memoria para el contexto y el runtime.
- GPU recomendadas: A100, H100 o L40S para servir con vLLM o TGI; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para un checkpoint en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más si se cuantiza a 8 bits o 4 bits (la cuantización no la proporciona el autor y habría que generarla).
- Opciones de despliegue: Transformers (carga documentada con `subfolder="export/global_step_30/policy"`), vLLM, TGI y llama.cpp tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el repositorio completo ocupa 50,6 GB; para inferencia basta con descargar una de las exportaciones (8,8 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcemri/commenv-task-docs-alone | ~4B | no disponible | RL (GRPO) para QA multi-hop en solitario | Apache-2.0 | Hugging Face |
| mcemri/commenv-task-docs | ~4B | no disponible | RL (GRPO) multiagente con tablero compartido | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B | ~4B | no disponible en esta ficha | Modelo base de propósito general | Apache-2.0 | Hugging Face |

Los tres comparten la misma arquitectura y tamaño; la diferencia está en el ajuste y en el objetivo experimental. No se dispone de comparaciones con otros modelos de QA multi-hop en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación, no un producto: el autor lo describe explícitamente como tal y no está pensado para uso en producción.
- Entrenamiento muy corto (30 pasos de GRPO) y sobre dos datasets concretos (HotpotQA y MuSiQue), lo que limita la generalización.
- El ajuste se realiza solo en inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación inherente al modelo base y no mitigado por el ajuste; la recompensa solo premia la respuesta final correcta.
- Sesgos del modelo base Qwen3-4B y de los corpus de Wikipedia utilizados, no documentados en la model card.
- El modelo entrenado en solitario rinde peor como miembro de un equipo que el entrenado en equipo, por lo que no debe sustituir a `commenv-task-docs` en escenarios cooperativos.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de evaluación fuera del dominio experimental desaconseja ese uso.
- El repositorio incluye estado del optimizador (22,5 GB) innecesario para inferencia; conviene descargar solo la subcarpeta de la exportación deseada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-docs-alone
- Modelo de equipo (contraparte experimental): https://huggingface.co/mcemri/commenv-task-docs
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Código, resultados y conversaciones puntuadas: https://github.com/mert-cemri/mas_research (carpeta `marl`)
