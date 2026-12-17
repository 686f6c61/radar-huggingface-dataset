# mcemri/commenv-task-wiki-untrained-start-seed2

## Resumen

`mcemri/commenv-task-wiki-untrained-start-seed2` es un checkpoint de investigación publicado por el autor independiente mcemri, consistente en Qwen/Qwen3-4B ajustado mediante aprendizaje por refuerzo (GRPO) durante 30 pasos (ampliado posteriormente hasta 60 pasos) para una tarea de comunicación multiagente. El escenario es HotpotQA sobre una colección de 66.581 párrafos de Wikipedia: tres copias del mismo modelo cooperan para responder una pregunta, y cada agente solo puede buscar en un tercio distinto de la colección (tres búsquedas de tres coincidencias cada una), de modo que los dos párrafos necesarios para responder están siempre en tercios diferentes.

El modelo resuelve un problema de investigación: medir si el ajuste con RL mejora la coordinación y la comunicación entre agentes cuando la información está particionada. Sobre 600 preguntas reservadas, el equipo de tres agentes acierta el 36 % antes del entrenamiento y el 46 % tras 30 pasos (46,1 % tras 60 pasos); el mismo modelo actuando como agente único con acceso a toda la colección pasa del 43 % al 50 % (51,5 % tras 60 pasos). La relevancia es metodológica: cuantifica la brecha entre cooperación y acceso completo, y publica todos los checkpoints, código y conversaciones puntuadas para reproducibilidad.

No es un producto: el autor lo etiqueta explícitamente como "research checkpoints, not a product". El repositorio ocupa 83,6 GB e incluye exportaciones en formato Transformers y checkpoints del entrenador en varios pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-4B) |
| Parametros totales | ~4B (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision original) |
| Idiomas soportados | no disponible (heredados del modelo base Qwen3-4B) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Transformers) y checkpoints del entrenador (22,5 GB por checkpoint) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only de aproximadamente 4.000 millones de parámetros, y se ajusta con aprendizaje por refuerzo mediante GRPO (Group Relative Policy Optimization) durante 30 pasos iniciales, con una extensión posterior hasta 60 pasos sobre los mismos datos de entrenamiento. El entorno de entrenamiento es multiagente: tres instancias del modelo responden conjuntamente a preguntas de HotpotQA, cada una restringida a un tercio de la colección de 66.581 párrafos de Wikipedia, con un presupuesto de tres búsquedas y tres coincidencias por búsqueda. Los dos párrafos necesarios para cada pregunta están siempre en tercios distintos, lo que fuerza la comunicación entre agentes.

Este checkpoint corresponde a la semilla `trainer.seed=43`, la segunda semilla de la misma ejecución que `mcemri/commenv-task-wiki-untrained-start`. El entrenamiento arranca desde el modelo sin ajustar ("untrained start"). El autor reporta que, promediando las tres semillas de la ejecución, los 30 pasos adicionales (de 30 a 60) aportan 2,2 puntos como equipo (intervalo de confianza del 95 %: 0,5 a 3,9), y que el equipo se mantiene aproximadamente 4 puntos por debajo del agente único con acceso completo. No se especifican en la información disponible detalles sobre la composición del dataset de RL, hiperparámetros de GRPO ni función de recompensa.

## Capacidades

- Generación de texto y respuesta a preguntas de tipo HotpotQA (multi-hop) en un entorno de búsqueda restringida.
- Comunicación multiagente: tres copias del modelo coordinan respuestas cuando la evidencia está particionada entre ellas.
- Búsqueda estructurada: cada agente ejecuta hasta tres búsquedas con tres coincidencias cada una sobre su tercio de la colección.
- Razonamiento multi-paso para combinar evidencia procedente de dos párrafos distintos.
- Capacidades heredadas de Qwen3-4B (generación, código, matemáticas, multilingüismo) no evaluadas ni documentadas en esta ficha.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Investigación en aprendizaje por refuerzo multiagente: el checkpoint sirve como punto de partida o referencia para reproducir experimentos de GRPO con recompensa basada en acierto de equipo sobre HotpotQA, comparando semillas y número de pasos.
- Estudio de la brecha cooperación versus acceso completo: permite medir cuánto pierde un sistema de tres agentes con información particionada frente a un agente único con acceso a toda la colección (46,1 % frente a 51,5 % tras 60 pasos).
- Análisis de protocolos de comunicación emergente: las conversaciones puntuadas publicadas en el repositorio permiten estudiar qué mensajes intercambian los agentes y cómo evolucionan con el entrenamiento.
- Evaluación de robustez entre semillas: al existir tres semillas de la misma ejecución, se puede cuantificar la varianza del entrenamiento RL en tareas de comunicación.
- Línea base para entornos de búsqueda particionada: útil para comparar algoritmos de RL (GRPO frente a alternativas) en entornos donde la evidencia está distribuida entre agentes.
- Docencia y divulgación: ejemplo reproducible y de código abierto (Apache-2.0) de un pipeline completo de RL multiagente con checkpoints intermedios en los pasos 30, 40, 50 y 60.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 600 preguntas reservadas de HotpotQA y 66.581 párrafos:

| Configuracion | Antes del entrenamiento | 30 pasos | 60 pasos |
|---|---|---|---|
| Equipo de tres agentes (aciertos por agente) | 36 % | 45,7 % | 46,1 % |
| Equipo de tres agentes (los tres aciertan) | no disponible | 39,5 % | 39,8 % |
| Agente unico con acceso completo | 43 % | 49,5 % | 51,5 % |

El autor indica que, promediando las tres semillas, los 30 pasos adicionales (30 a 60) añaden 2,2 puntos como equipo (IC 95 %: 0,5 a 3,9) y que el equipo permanece unos 4 puntos por debajo del agente único. La primera semilla alcanzó el 43 % como equipo tras 30 pasos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el export en Transformers ocupa 8,8 GB en safetensors, por lo que se necesitan aproximadamente 9-10 GB de VRAM en precisión original (fp16/bf16) para cargar el modelo; con cuantización a 8 bits o 4 bits (no publicada, pero aplicable con herramientas estándar) bajaría a unos 5 GB y 3 GB respectivamente.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia de alta concurrencia; para inferencia de un solo agente, RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes en precisión original.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en fp16 y en tarjetas de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: Transformers (carga documentada con `AutoModelForCausalLM.from_pretrained` y `subfolder`), vLLM, TGI y llama.cpp/Ollama tras conversión a GGUF (no se publican GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota de almacenamiento: el repositorio completo ocupa 83,6 GB debido a los múltiples checkpoints del entrenador (22,5 GB cada uno); para inferencia solo es necesario descargar el subdirectorio `export/global_step_*/policy`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcemri/commenv-task-wiki-untrained-start-seed2 | ~4B | no disponible | 46,1 % equipo / 51,5 % agente único (60 pasos) | Apache-2.0 | Hugging Face |
| mcemri/commenv-task-wiki-untrained-start (semilla 1) | ~4B | no disponible | 43 % equipo (30 pasos) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (modelo base sin ajustar) | ~4B | no disponible | línea base del entorno (36 % equipo antes de entrenar) | Apache-2.0 | Hugging Face |

No se dispone de otros modelos comparables de la misma categoría (RL multiagente con búsqueda particionada) en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación, no un producto: el autor lo declara explícitamente; no debe usarse en producción sin validación adicional.
- Rendimiento limitado: tras 60 pasos, el equipo solo acierta en el 46,1 % de las preguntas y los tres agentes coinciden en el 39,8 %; el agente único alcanza el 51,5 %.
- Brecha de cooperación: el equipo de tres agentes queda unos 4 puntos por debajo del agente único con acceso completo, incluso tras el entrenamiento.
- Ganancia marginal en la extensión: los pasos 30 a 60 añaden solo 0,3 puntos en esta semilla (IC 95 %: -2,3 a 2,9), es decir, la mejora no es concluyente en una sola semilla.
- Entrenado exclusivamente para el entorno HotpotQA con búsqueda particionada; su comportamiento fuera de ese escenario no está documentado.
- Idiomas soportados no disponibles en la información proporcionada; el entrenamiento se realizó sobre Wikipedia en inglés presumiblemente, pero no se confirma.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos: no documentados.
- Licencia Apache-2.0 permite uso comercial, pero al tratarse de un checkpoint de investigación sin garantías de calidad, el uso comercial no está respaldado por evaluaciones.
- El repositorio incluye checkpoints del entrenador de 22,5 GB cada uno; descargar el repositorio completo (83,6 GB) es innecesario para inferencia.
- El archivo `trainer_state.pt` no está incluido, lo que puede complicar la reanudación exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-wiki-untrained-start-seed2
- Modelo de la primera semilla: https://huggingface.co/mcemri/commenv-task-wiki-untrained-start
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Código, resultados y conversaciones puntuadas: https://github.com/mert-cemri/mas_research (carpeta `marl`)
