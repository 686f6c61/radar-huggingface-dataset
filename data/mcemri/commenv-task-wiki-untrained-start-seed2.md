# mcemri/commenv-task-wiki-untrained-start-seed2

## Resumen

Este repositorio contiene un checkpoint de investigación derivado de Qwen3-4B, un modelo de lenguaje de 4 mil millones de parámetros desarrollado por el equipo Qwen de Alibaba. El autor, mcemri, lo ha afinado mediante aprendizaje por refuerzo con el algoritmo GRPO para una tarea muy concreta: coordinar tres copias del modelo como un equipo de agentes que deben responder preguntas de HotpotQA buscando en colecciones fragmentadas de párrafos de Wikipedia. No es un producto, sino un artefacto experimental que ilustra cómo el RL puede inducir comunicación entre agentes.

La relevancia de este checkpoint es metodológica: demuestra que un modelo base sin entrenamiento previo en la tarea puede mejorar su rendimiento colaborativo tras solo 30 pasos de RL, pasando del 36 % al 46 % de acierto en equipo. Además, el autor publica el mismo experimento con otra semilla (esta es la segunda), lo que permite evaluar la estabilidad del entrenamiento. El repositorio incluye tanto los pesos en formato Transformers como el checkpoint completo del entrenador.

El tamaño del repositorio (33 GB) se explica por la inclusión de ambos artefactos: los pesos exportados (8,8 GB) y el estado del entrenador (22,5 GB). La licencia Apache-2.0 del modelo base se mantiene, lo que facilita su reutilización con fines de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parámetros totales | 4 mil millones (modelo base Qwen3-4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen3-4B soporta hasta 32 768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantización | no disponible (el autor solo publica safetensors en fp32/bf16; no se mencionan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carpeta `export/global_step_30/policy`) y checkpoint del entrenador (carpeta `ckpt/global_step_30`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only con atención estándar y 4 mil millones de parámetros. Sobre esta base, el autor aplica un proceso de fine-tuning con aprendizaje por refuerzo utilizando GRPO (Group Relative Policy Optimization), un algoritmo que entrena políticas sin necesidad de un modelo crítico separado, estimando la ventaja relativa dentro de un grupo de respuestas muestreadas. El entrenamiento se realiza durante 30 pasos, partiendo de un modelo "no entrenado" (untrained start) y utilizando la semilla `trainer.seed=43`.

La tarea de entrenamiento es un entorno multiagente de comunicación: tres copias del modelo deben responder conjuntamente a preguntas de HotpotQA. Cada agente puede realizar tres búsquedas, con tres coincidencias cada una, pero solo sobre un tercio del corpus de 66 581 párrafos de Wikipedia. Los dos párrafos necesarios para responder cada pregunta se encuentran en tercios distintos, lo que obliga a los agentes a compartir información mediante mensajes. El conjunto de evaluación consta de 600 preguntas reservadas. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá de HotpotQA y los párrafos de Wikipedia.

## Capacidades

- Generación de texto y respuesta a preguntas extractivas sobre Wikipedia (HotpotQA).
- Comunicación multiagente: el modelo ha sido entrenado para emitir mensajes que otros agentes del equipo pueden interpretar y utilizar.
- Búsqueda fragmentada: cada agente consulta solo su tercio del corpus y debe coordinar los hallazgos con los demás.
- Razonamiento multi-paso en equipo: la respuesta final requiere integrar información de dos párrafos localizados por agentes distintos.
- No se documentan capacidades de tool calling genérico, function calling, visión, audio ni modo de razonamiento explícito (thinking mode) en la información proporcionada.
- Capacidades multilingües: no disponibles (el modelo base Qwen3-4B es multilingüe, pero no se detalla en esta ficha).

## Casos de uso

- Investigación en sistemas multiagente: el checkpoint sirve como punto de partida para estudiar cómo el RL induce protocolos de comunicación emergentes entre agentes que comparten un mismo modelo base. Se usaría cargando tres instancias y ejecutando el bucle de comunicación definido en el repositorio del autor.
- Reproducción de experimentos de aprendizaje por refuerzo: dado que se incluye el checkpoint completo del entrenador (`ckpt/global_step_30`), un investigador puede continuar el entrenamiento con la misma configuración y semilla para validar resultados o explorar variantes.
- Evaluación de robustez ante semillas: al existir una primera semilla (`commenv-task-wiki-untrained-start`) y esta segunda (`seed2`), se puede comparar la varianza en el rendimiento (43 % vs. 46 % en equipo) y analizar la estabilidad del algoritmo GRPO en tareas de comunicación.
- Estudio de degradación por fragmentación de contexto: el modelo permite medir cuánto pierde un agente cuando solo accede a un tercio del corpus (46 % en equipo) frente a cuando accede a todo (50 % en solitario), lo que informa sobre el coste de la especialización en sistemas distribuidos.
- Análisis de conversaciones puntuadas: el autor publica todas las conversaciones evaluadas en el repositorio de GitHub, lo que permite analizar cualitativamente los fallos de coordinación y las estrategias de búsqueda aprendidas.
- Docencia en cursos de RL y agentes: como ejemplo práctico y reproducible de entrenamiento con GRPO en un entorno multiagente con recompensa basada en acierto final.

## Benchmarks y rendimiento

Los únicos datos de rendimiento proporcionados por el autor son los siguientes, medidos sobre 600 preguntas de HotpotQA reservadas y un corpus de 66 581 párrafos:

| Configuración | Antes del entrenamiento | Después de 30 pasos |
|---|---|---|
| Tres agentes en equipo (esta semilla, seed2) | 36 % | 46 % |
| Tres agentes en equipo (primera semilla) | no disponible | 43 % |
| Un solo agente con acceso a todo el corpus | 43 % | 50 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 8,8 GB, lo que en precisión bf16 requiere aproximadamente 9-10 GB de VRAM solo para los pesos. Para ejecutar tres instancias simultáneas (el escenario de equipo) se necesitarían al menos 27-30 GB de VRAM en total, o bien compartir pesos entre instancias si el framework lo permite.
- GPU recomendadas: una NVIDIA RTX 4090 (24 GB) puede alojar una instancia en bf16 con margen para el contexto; para tres instancias se recomienda una A100 (40/80 GB) o H100.
- Cabe en GPU de consumo: sí, una sola instancia cabe en GPUs con 12 GB o más si se usa cuantización a 8 bits (no se proporcionan archivos GGUF, pero se podría convertir). En bf16, una RTX 3090/4090 es suficiente para una instancia.
- Opciones de despliegue: al estar en formato Transformers, se puede cargar con `transformers` directamente (el autor incluye el código de carga). Para servir en producción se podría usar vLLM o TGI, aunque no se ha validado en la información proporcionada. No hay archivos GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcemri/commenv-task-wiki-untrained-start-seed2 (este) | 4 B | no disponible | 46 % en equipo (600 preguntas) | Apache-2.0 | Hugging Face |
| mcemri/commenv-task-wiki-untrained-start (primera semilla) | 4 B | no disponible | 43 % en equipo (600 preguntas) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (modelo base) | 4 B | 32 768 tokens (según documentación del base, no confirmado aquí) | no evaluado en esta tarea | Apache-2.0 | Hugging Face |

No se dispone de otros modelos comparables en la misma tarea de comunicación multiagente con corpus fragmentado en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación, no un producto: el autor lo describe explícitamente como "research checkpoints, not a product". No ha pasado por un proceso de alineación para uso general ni por evaluaciones de seguridad.
- Rendimiento limitado: un 46 % de acierto en equipo sobre HotpotQA indica que más de la mitad de las preguntas se responden incorrectamente. No es adecuado para aplicaciones de producción que requieran fiabilidad.
- Sesgos: al estar entrenado sobre HotpotQA y párrafos de Wikipedia, puede heredar sesgos de cobertura y sesgos editoriales de Wikipedia. No se han documentado evaluaciones de sesgo.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar respuestas plausibles pero incorrectas, especialmente cuando la información recuperada es ambigua o incompleta.
- Limitaciones de idioma: no se especifican los idiomas soportados; el entrenamiento se realiza sobre un corpus en inglés (HotpotQA), por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al ser un checkpoint experimental sin garantías, el uso comercial conlleva riesgos técnicos no evaluados.
- Dependencia del entorno: el modelo está entrenado para un protocolo de comunicación y un formato de búsqueda concretos; fuera de ese entorno, su comportamiento puede degradarse.
- Tamaño del repositorio: 33 GB, de los cuales 22,5 GB corresponden al checkpoint del entrenador, que no es necesario para inferencia pero puede disuadir a usuarios con ancho de banda limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mcemri/commenv-task-wiki-untrained-start-seed2
- Primera semilla del experimento: https://huggingface.co/mcemri/commenv-task-wiki-untrained-start
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Código, resultados y conversaciones puntuadas: https://github.com/mert-cemri/mas_research (carpeta `marl`)
