# mcemri/commenv-e1-t2-combined-seed2

## Resumen

`mcemri/commenv-e1-t2-combined-seed2` es un checkpoint de investigación derivado de Qwen/Qwen3-4B, publicado por el investigador mert-cemri (usuario de Hugging Face `mcemri`). No es un modelo de propósito general ni un producto: es el resultado de un experimento de aprendizaje por refuerzo (GRPO) orientado a comunicación multiagente. Un mismo modelo de 4.000 millones de parámetros interpreta a la vez el papel de tres agentes que colaboran para resolver puzles de lógica, repartiendo pistas entre ellos y conversando a través de un tablero compartido.

El entrenamiento parte de un checkpoint previo (`commenv-e1-c1-alone-seed2`) en el que el modelo resolvía los mismos puzles en solitario, con todas las pistas disponibles, y después se le somete a 40 pasos adicionales de RL como equipo de tres agentes. Este repositorio es la segunda semilla (seed) del experimento combinado, con `trainer.seed=43`, y sirve para comprobar la reproducibilidad de los resultados obtenidos con la primera semilla.

Su relevancia es metodológica: documenta cómo un modelo pequeño puede mejorar sustancialmente en tareas de razonamiento distribuido y comunicación estructurada mediante RL, y publica conversaciones puntuadas y código en un repositorio de GitHub. La model card es explícita al señalar que son checkpoints de investigación, no un producto listo para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B); ajustada con GRPO para comunicación multiagente |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; los pesos se publican en safetensors con `torch_dtype="auto"` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato Transformers) en `export/global_step_*`; checkpoint del entrenador en `ckpt/global_step_40` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-4B y se ajusta con GRPO (Group Relative Policy Optimization), una variante de RL sin modelo de recompensa explícito que compara respuestas dentro de un grupo. El proceso tiene dos fases: primero 40 pasos como agente único que sostiene todas las pistas (checkpoint `commenv-e1-c1-alone-seed2`), y después 40 pasos como equipo de tres agentes que comparten un tablero de comunicación. Un único modelo interpreta los tres roles, cada uno con un subconjunto de pistas.

El entrenamiento se realiza sobre puzles de lógica divididos, con 400 puzles reservados para evaluación. El repositorio incluye checkpoints intermedios en los pasos 10, 20, 30 y 40 de la fase de equipo (equivalentes a los pasos 50, 60, 70 y 80 del cómputo total). No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset ni detalles sobre RLHF/DPO adicionales.

## Capacidades

- Resolución de puzles de lógica con pistas repartidas entre varios agentes.
- Comunicación multiagente a través de un tablero compartido, con un solo modelo interpretando los tres roles.
- Razonamiento en solitario cuando un único agente dispone de todas las pistas.
- Generalización a rejillas de mayor tamaño no vistas durante el entrenamiento (74,3% de acierto como equipo).
- Adaptación a variantes de tarea no entrenadas: decisiones grupales, preguntas sobre documentos, reglas ocultas, barridos de ajuste y experimentos (mejora clara frente al equipo sin entrenar en 10 de 14 variantes).
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo thinking en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en aprendizaje por refuerzo multiagente: el checkpoint permite reproducir y extender el experimento de comunicación con GRPO, comparando semillas y fases de entrenamiento.
- Estudio de comunicación emergente: las conversaciones puntuadas publicadas en el repositorio de GitHub permiten analizar qué protocolos de comunicación aprende el modelo al repartir pistas.
- Evaluación de generalización: los checkpoints intermedios (pasos 10 a 40) sirven para trazar curvas de aprendizaje y medir la transferencia a rejillas mayores.
- Baseline para experimentos de colaboración: al ser un modelo de 4B con licencia Apache-2.0, puede usarse como referencia en estudios comparativos de sistemas multiagente.
- Docencia y divulgación: el caso ilustra de forma concreta cómo un modelo pequeño mejora en tareas distribuidas tras un ajuste RL acotado (40 pasos).
- Reproducibilidad: la segunda semilla permite verificar la estabilidad de los resultados de la primera (96,4% frente a 96,8% en la métrica principal de equipo).

## Benchmarks y rendimiento

Resultados sobre los 400 puzles reservados, según la model card:

| Metrica | Sin entrenar | Primera semilla | Este modelo | 80 pasos de equipo sin fase en solitario |
|---|---|---|---|---|
| Agente en equipo de tres: rejilla completa correcta | 25,2% | 96,8% | 96,4% | 94,7% |
| Agente único con todas las pistas: correcto | 69,2% | 93,2% | 93,5% | 78,0% |
| Equipo en rejillas mayores no entrenadas | 7,8% | 80,4% | 74,3% | 72,2% |

En 14 variantes de tarea no vistas, el equipo de esta semilla supera claramente al equipo sin entrenar en 10 variantes y al de la primera semilla en 9; 8 de ellas son las mismas tareas.

## Requisitos de hardware

- VRAM estimada: cada export en safetensors ocupa 8,8 GB, por lo que la inferencia en precisión completa (fp16/bf16) requiere aproximadamente 9-10 GB de VRAM más el espacio para el contexto.
- Cabe en GPU de consumo: una RTX 4090 (24 GB) o RTX 3090 (24 GB) pueden alojar el modelo en bf16; con cuantización a 8 bits o 4 bits cabría en GPUs de 8-12 GB, aunque no se documentan cuantizaciones oficiales.
- GPU profesionales: A100, H100 o L40S son adecuadas para entrenamiento o evaluación por lotes.
- Despliegue: el formato es Transformers (safetensors), cargable con `AutoModelForCausalLM` y `AutoTokenizer` indicando el subfolder `export/global_step_40/policy`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- El checkpoint del entrenador (`ckpt/global_step_40`, 22,5 GB) solo es necesario para continuar el entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (seed 2) | 4B | no disponible | 96,4% equipo / 93,5% solitario / 74,3% rejillas mayores | Apache-2.0 | Hugging Face |
| commenv-e1-t2-combined (seed 1) | 4B | no disponible | 96,8% / 93,2% / 80,4% | Apache-2.0 | Hugging Face |
| commenv-e1-c1-alone-seed2 (fase previa) | 4B | no disponible | no reportado de forma aislada | Apache-2.0 | Hugging Face |
| Qwen3-4B sin ajuste | 4B | no disponible | 25,2% / 69,2% / 7,8% | Apache-2.0 | Hugging Face |

La comparación con modelos de propósito general no es significativa: este checkpoint está especializado en una tarea concreta y no se han publicado evaluaciones en benchmarks estándar (MMLU, HumanEval, GSM8K).

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo describe explícitamente como material de estudio, no como producto.
- Especialización estrecha: el ajuste RL se centra en puzles de lógica con pistas repartidas; no hay evidencia de rendimiento en tareas generales.
- Riesgo de alucinación: no evaluado; al ser un ajuste RL sobre una tarea cerrada, el comportamiento fuera de distribución es incierto.
- Idiomas y contexto: no documentados en la información disponible.
- Licencia Apache-2.0: permite uso comercial del artefacto, pero el modelo base Qwen3-4B mantiene su propia licencia Apache-2.0, que conviene revisar.
- Sin datos de sesgo: no se han publicado evaluaciones de sesgo ni de seguridad.
- El repositorio ocupa 59,4 GB e incluye checkpoints intermedios y del entrenador; conviene descargar solo el subfolder necesario.
- La reproducibilidad depende de la semilla (`trainer.seed=43`); los resultados pueden variar entre semillas, como muestra la diferencia con la primera (80,4% frente a 74,3% en rejillas mayores).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-e1-t2-combined-seed2
- Primera semilla: https://huggingface.co/mcemri/commenv-e1-t2-combined
- Checkpoint previo (fase en solitario): https://huggingface.co/mcemri/commenv-e1-c1-alone-seed2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Código, resultados y conversaciones puntuadas: https://github.com/mert-cemri/mas_research (carpeta `marl`)
